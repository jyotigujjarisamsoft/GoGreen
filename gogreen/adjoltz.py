import json
import re
import time
from concurrent.futures import ThreadPoolExecutor

import requests
import frappe
from frappe.utils import cint, flt, getdate, now_datetime

BASE_URL = "https://app.adjoltz.com/api/v1"
DOCTYPE = "Monthly Invoice Creation"

# Long Text field on Monthly Invoice Creation that keeps the run log
# (all campaign ids, totals, failed batches). Add it once via Customize Form.
RUN_LOG_FIELD = "adjoltz_run_log"

# Batching (override in site_config.json: adjoltz_batch_size, adjoltz_batch_pause)
DEFAULT_BATCH_SIZE = 50        # rows per Adjoltz request
MAX_BATCH_SIZE = 200
DEFAULT_BATCH_PAUSE = 2        # seconds to wait between batches
MAX_RETRIES = 4                # attempts per batch on timeouts / 429 / 5xx
JOB_TIMEOUT = 6 * 60 * 60      # background job limit (seconds)
LOCK_KEY = "adjoltz_send_running"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def _headers():
    key = frappe.conf.get("adjoltz_api_key")
    if not key:
        frappe.throw("Adjoltz API key is not set in site config (adjoltz_api_key).")
    return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def _parse(r):
    try:
        data = r.json()
    except ValueError:
        data = {"error": "bad_response", "message": r.text[:300]}
    if not isinstance(data, dict):
        data = {"message": str(data)[:300]}
    return data


def _call(method, path, payload=None):
    """Single interactive call (used by the test message)."""
    try:
        r = requests.request(method, f"{BASE_URL}{path}", headers=_headers(),
                             json=payload, timeout=60)
    except requests.RequestException as e:
        frappe.throw(f"Could not reach Adjoltz: {e}")
    data = _parse(r)
    if r.status_code >= 400:
        frappe.throw(f"Adjoltz error ({r.status_code}): {data.get('message') or data.get('error')}")
    return data


def _post_with_retry(path, payload, headers):
    """POST one batch. Retries on network errors, timeouts, 408, 429 and 5xx.

    Every retry re-uses the same request_id, so Adjoltz can recognise a batch
    it already received. Returns (ok, data_or_error_text).
    """
    last_error = ""
    for attempt in range(1, MAX_RETRIES + 1):
        wait = min(60, 5 * 2 ** (attempt - 1))          # 5s, 10s, 20s ...
        try:
            r = requests.post(f"{BASE_URL}{path}", headers=headers, json=payload, timeout=90)
        except requests.RequestException as e:
            last_error = f"Network error: {e}"
        else:
            data = _parse(r)
            if r.status_code < 400:
                return True, data
            last_error = f"HTTP {r.status_code}: {data.get('message') or data.get('error')}"
            if r.status_code < 500 and r.status_code not in (408, 429):
                return False, last_error                  # real request error, retry won't help
            if r.status_code == 429:
                wait = max(wait, cint(r.headers.get("Retry-After")) or 30)
        if attempt < MAX_RETRIES:
            time.sleep(wait)
    return False, last_error


def _normalize_phone(raw):
    """Return the number in a form Adjoltz understands for any country."""
    s = (raw or "").strip()
    digits = re.sub(r"\D", "", s)
    if not digits:
        return ""
    if s.startswith("+"):
        return "+" + digits
    if digits.startswith("00"):
        return "+" + digits[2:]
    if digits.startswith("971") and len(digits) == 12:
        return "+" + digits
    if digits.startswith("91") and len(digits) == 12:
        return "+" + digits
    if len(digits) == 10 and digits[0] in "6789":     # Indian mobile without code
        return "+91" + digits
    if len(digits) == 9 and digits.startswith("5"):   # UAE mobile without leading 0
        return "+971" + digits
    return digits                                      # e.g. 05xxxxxxxx: Adjoltz adds +971


def _collect(check_month=True):
    """Return (month, rows, skipped) from Draft Payment Collections.

    Uses 2 bulk queries instead of one get_doc per record, so 3000+ records
    load in a second or two. Same rules as before: customer and month come
    from the FIRST row of Sales Invoice Collection; the top-level month is
    taken from the first Draft Payment Collection.
    """
    parents = frappe.get_all(
        "Payment Collection", filters={"docstatus": 0},
        fields=["name", "mobile_number", "total_amount", "stripe_payment_link"],
        order_by="creation asc", limit_page_length=0)
    if not parents:
        frappe.throw("No Draft Payment Collections found.")

    child_dt = frappe.get_meta("Payment Collection").get_field("sales_invoice_collection").options
    ct = frappe.qb.DocType(child_dt)
    first_rows = {}
    names = [p.name for p in parents]
    for i in range(0, len(names), 500):
        chunk = names[i:i + 500]
        for c in (frappe.qb.from_(ct)
                  .select(ct.parent, ct.idx, ct.customer_name, ct.posting_date)
                  .where(ct.parenttype == "Payment Collection")
                  .where(ct.parentfield == "sales_invoice_collection")
                  .where(ct.parent.isin(chunk))
                  .orderby(ct.parent).orderby(ct.idx)
                  .run(as_dict=True)):
            first_rows.setdefault(c.parent, c)            # lowest idx = first row

    rows, skipped = [], []
    for p in parents:
        first = first_rows.get(p.name)
        if not first or not first.posting_date:
            skipped.append({"name": p.name, "reason": "No invoice rows / posting date in first row"})
            continue
        rows.append({
            "customer": first.customer_name,
            "phone": _normalize_phone(p.mobile_number),
            "amount": str(p.total_amount or ""),
            "link": (p.stripe_payment_link or "").strip(),
            "month": getdate(first.posting_date).strftime("%Y-%m"),
        })
    if not rows:
        frappe.throw("No Draft Payment Collections found.")
    months = {r["month"] for r in rows}
    if check_month and len(months) > 1:
        frappe.throw("Draft Payment Collections span more than one month: "
                     + ", ".join(sorted(months)) + ". Please fix before sending.")
    return rows[0]["month"], rows, skipped


def _check_perm():
    frappe.has_permission(DOCTYPE, "write", throw=True)


MONTH_START_TEMPLATE_ID = "1174101521632945"   # Adjoltz template_id for the month-start message


def _month_start_template():
    """Adjoltz template_id of the WhatsApp-approved month-start template.

    Site config key adjoltz_month_start_template (if set) overrides the default.
    """
    return frappe.conf.get("adjoltz_month_start_template") or MONTH_START_TEMPLATE_ID


def _batch_size():
    n = cint(frappe.conf.get("adjoltz_batch_size")) or DEFAULT_BATCH_SIZE
    return max(1, min(n, MAX_BATCH_SIZE))


def _batch_pause():
    return max(0.0, flt(frappe.conf.get("adjoltz_batch_pause", DEFAULT_BATCH_PAUSE)))


# One send at a time for the whole site (every run sends ALL Draft Payment
# Collections, so two parallel runs would message customers twice).
def _lock_acquire(value):
    c = frappe.cache()
    return bool(c.set(c.make_key(LOCK_KEY), value, nx=True, ex=JOB_TIMEOUT))


def _lock_release():
    c = frappe.cache()
    c.delete(c.make_key(LOCK_KEY))


def _load_run(docname):
    raw = frappe.db.get_value(DOCTYPE, docname, RUN_LOG_FIELD) if docname else None
    try:
        return json.loads(raw) if raw else {}
    except ValueError:
        return {}


def _save_run(docname, run):
    values = {RUN_LOG_FIELD: json.dumps(run, default=str), "adjoltz_month": run.get("month")}
    if run.get("campaigns"):
        values["adjoltz_campaign_id"] = run["campaigns"][-1]
    frappe.db.set_value(DOCTYPE, docname, values, update_modified=False)
    frappe.db.commit()


# ---------------------------------------------------------------------------
# Start a background send
# ---------------------------------------------------------------------------
def _start(docname, request_id, kind, template=None, row_month=True, confirm_repeat=True):
    _check_perm()
    if not request_id:
        frappe.throw("request_id is required.")
    if not frappe.db.exists(DOCTYPE, docname):
        frappe.throw(f"{DOCTYPE} {docname} not found. Save the document first.")
    if not frappe.get_meta(DOCTYPE).has_field(RUN_LOG_FIELD):
        frappe.throw(f"Please add a Long Text field '{RUN_LOG_FIELD}' to {DOCTYPE} "
                     "(Customize Form) before sending.")
    _headers()                                   # fail now if the API key is missing

    month, rows, skipped = _collect(check_month=False)
    if not row_month:                            # month-start template has no month in it
        rows = [{k: v for k, v in r.items() if k != "month"} for r in rows]

    size = _batch_size()
    batches = []
    for i in range(0, len(rows), size):
        n = i // size + 1
        batches.append({"n": n, "request_id": f"{request_id}-B{n:03d}", "rows": rows[i:i + size]})

    if not _lock_acquire(request_id):
        frappe.throw("A WhatsApp send is already running in the background. "
                     "Please wait for it to finish (watch the progress bar or the timeline).")

    run = {
        "status": "running",
        "kind": kind,
        "month": month,
        "request_id": request_id,
        "template": template,
        "confirm_repeat": confirm_repeat,
        "total_rows": len(rows),
        "total_batches": len(batches),
        "batch_size": size,
        "queued": 0,
        "left_out": 0,
        "campaigns": [],
        "failed_batches": [],
        "skipped_local": skipped,
        "started": str(now_datetime()),
        "finished": None,
        "user": frappe.session.user,
    }
    try:
        _save_run(docname, run)
        frappe.enqueue("gogreen.adjoltz._run_batches", queue="long", timeout=JOB_TIMEOUT,
                       docname=docname, batches=batches)
    except Exception:
        _lock_release()
        raise

    return {"month": month, "total": len(rows), "batches": len(batches),
            "batch_size": size, "skipped_local": skipped}


def _run_batches(docname, batches):
    """Background job: send the batches one by one, saving progress after each."""
    run = _load_run(docname)
    user = run.get("user") or frappe.session.user
    total = len(batches)
    try:
        headers = _headers()
        pause = _batch_pause()
        for i, b in enumerate(batches):
            payload = {
                "month": run["month"],
                "request_id": b["request_id"],
                "confirm_repeat": run.get("confirm_repeat", True),
                "rows": b["rows"],
            }
            if run.get("template"):
                payload["template_id"] = run["template"]   # Adjoltz field that picks the WhatsApp template

            ok, res = _post_with_retry("/paylinks/send", payload, headers)
            if ok:
                run["queued"] = cint(run.get("queued")) + cint(res.get("queued"))
                run["left_out"] = cint(run.get("left_out")) + cint(res.get("left_out"))
                cid = res.get("campaign_id")
                if cid and cid not in run["campaigns"]:
                    run["campaigns"].append(cid)
            else:
                run["failed_batches"].append(dict(b, error=res))

            _save_run(docname, run)
            frappe.publish_realtime("adjoltz_progress", {
                "docname": docname, "done": i + 1, "total": total,
                "queued": run["queued"], "left_out": run["left_out"],
                "failed": len(run["failed_batches"]),
            }, user=user)

            if i < total - 1 and pause:
                time.sleep(pause)

        run["status"] = "finished_with_errors" if run["failed_batches"] else "finished"
    except Exception:
        run["status"] = "crashed"
        run["error"] = frappe.get_traceback()[-1500:]
        frappe.log_error(title="Adjoltz batch send crashed", message=frappe.get_traceback())
    finally:
        run["finished"] = str(now_datetime())
        try:
            _save_run(docname, run)
        except Exception:
            frappe.log_error(title="Adjoltz: could not save run log", message=frappe.get_traceback())
        _lock_release()
        _notify_done(docname, run, user)


def _notify_done(docname, run, user):
    failed = run.get("failed_batches") or []
    failed_rows = sum(len(f.get("rows") or []) for f in failed)
    summary = {
        "docname": docname,
        "status": run.get("status"),
        "kind": run.get("kind"),
        "month": run.get("month"),
        "total_rows": run.get("total_rows"),
        "queued": run.get("queued"),
        "left_out": run.get("left_out"),
        "campaigns": len(run.get("campaigns") or []),
        "failed_batches": len(failed),
        "failed_rows": failed_rows,
    }
    try:
        text = (f"WhatsApp {run.get('kind')} send {run.get('status')}: "
                f"queued {run.get('queued')}, left out {run.get('left_out')}, "
                f"failed batches {len(failed)} ({failed_rows} customers), "
                f"campaigns {summary['campaigns']}.")
        frappe.get_doc(DOCTYPE, docname).add_comment("Info", text)
        frappe.db.commit()
    except Exception:
        pass
    frappe.publish_realtime("adjoltz_done", summary, user=user)


# ---------------------------------------------------------------------------
# Weekly reminders (existing button "Send Reminders") – same behaviour, now batched
# ---------------------------------------------------------------------------
@frappe.whitelist()
def send(docname, request_id):
    return _start(docname, request_id, kind="reminder",   # Adjoltz default (weekly reminder) template
                  confirm_repeat=True)                    # always send, all Drafts, any month


# ---------------------------------------------------------------------------
# Month-start payment links (button "Send Payment Links")
# Template text (approved by WhatsApp):
#   Hi {name}, Your Go Green car wash payable is ready: AED {amount}.
#   Tap {payment_link} below to pay securely by card.
#   Already paid? Kindly ignore this message. Go Green Car Wash
# ---------------------------------------------------------------------------
@frappe.whitelist()
def send_month_start(docname, request_id):
    return _start(docname, request_id, kind="month_start",
                  template=_month_start_template(),
                  confirm_repeat=True,
                  row_month=False)                        # no month in the month-start message


@frappe.whitelist()
def retry_failed(docname):
    """Re-send only the batches that failed in the last run (same request_ids)."""
    _check_perm()
    run = _load_run(docname)
    failed = run.get("failed_batches") or []
    if not failed:
        frappe.throw("There are no failed batches to retry.")
    if not _lock_acquire(run.get("request_id") or "retry"):
        frappe.throw("A WhatsApp send is already running in the background. Please wait.")
    batches = [{"n": f["n"], "request_id": f["request_id"], "rows": f["rows"]} for f in failed]
    run.update(failed_batches=[], status="running (retry)", finished=None,
               user=frappe.session.user)
    try:
        _save_run(docname, run)
        frappe.enqueue("gogreen.adjoltz._run_batches", queue="long", timeout=JOB_TIMEOUT,
                       docname=docname, batches=batches)
    except Exception:
        _lock_release()
        raise
    return {"batches": len(batches), "rows": sum(len(b["rows"]) for b in batches)}


@frappe.whitelist()
def send_test(phone, month_start=0):
    _check_perm()
    month, rows, _ = _collect(check_month=False)
    phone = _normalize_phone(phone)
    row = dict(rows[0], phone=phone, amount="1")
    if cint(month_start):
        row.pop("month", None)           # month-start template has no month
    payload = {"phone": phone, "month": month, "row": row}
    if cint(month_start):
        payload["template_id"] = _month_start_template()
    return _call("POST", "/paylinks/test", payload)


@frappe.whitelist()
def run_results(campaign_id=None, docname=None):
    """Merge results of every campaign (one per batch) of the last run."""
    _check_perm()
    run = _load_run(docname)
    campaigns = run.get("campaigns") or ([campaign_id] if campaign_id else [])
    if not campaigns:
        frappe.throw("No campaign found for this document yet.")
    headers = _headers()

    def fetch(cid):
        try:
            r = requests.get(f"{BASE_URL}/paylinks/runs/{cid}", headers=headers, timeout=30)
            data = _parse(r)
            if r.status_code >= 400:
                return cid, None, f"HTTP {r.status_code}: {data.get('message') or data.get('error')}"
            return cid, data, None
        except requests.RequestException as e:
            return cid, None, str(e)

    with ThreadPoolExecutor(max_workers=5) as ex:      # fetch 5 campaigns at a time
        results = list(ex.map(fetch, campaigns))

    status_counts, attention, fetch_errors = {}, [], []
    for cid, data, err in results:
        if err:
            fetch_errors.append({"campaign_id": cid, "error": err})
            continue
        for line in (data.get("lines") or data.get("rows") or []):
            if not isinstance(line, dict):
                continue
            st = line.get("status") or "unknown"
            status_counts[st] = status_counts.get(st, 0) + 1
            if line.get("needs_attention") or line.get("issue"):
                attention.append(line)

    return {
        "status": run.get("status"),
        "kind": run.get("kind"),
        "month": run.get("month"),
        "campaigns": len(campaigns),
        "status_counts": status_counts,
        "attention": attention,
        "fetch_errors": fetch_errors,
        "failed_batches": [{"n": f.get("n"), "rows": len(f.get("rows") or []), "error": f.get("error")}
                           for f in (run.get("failed_batches") or [])],
    }
