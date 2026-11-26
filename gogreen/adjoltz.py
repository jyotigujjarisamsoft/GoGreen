import requests
import frappe
from frappe.utils import getdate

BASE_URL = "https://app.adjoltz.com/api/v1"
STRIPE_PREFIX = "https://buy.stripe.com/"


def _headers():
    key = frappe.conf.get("adjoltz_api_key")
    if not key:
        frappe.throw("Adjoltz API key is not set in site config (adjoltz_api_key).")
    return {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}


def _call(method, path, payload=None):
    try:
        r = requests.request(method, f"{BASE_URL}{path}", headers=_headers(),
                             json=payload, timeout=60)
    except requests.RequestException as e:
        frappe.throw(f"Could not reach Adjoltz: {e}")
    try:
        data = r.json()
    except ValueError:
        data = {"error": "bad_response", "message": r.text[:300]}
    if r.status_code >= 400:
        frappe.throw(f"Adjoltz error ({r.status_code}): {data.get('message') or data.get('error')}")
    return data


def _collect():
    """Return (month, rows, skipped) from Draft Payment Collections."""
    names = frappe.get_all("Payment Collection", filters={"docstatus": 0},
                           pluck="name", order_by="creation asc")
    rows, skipped, months = [], [], set()
    for name in names:
        doc = frappe.get_doc("Payment Collection", name)
        children = doc.sales_invoice_collection or []
        dates = [getdate(c.posting_date) for c in children if c.posting_date]
        if not children or not dates:
            skipped.append({"name": name, "reason": "No invoice rows / posting date"})
            continue
        months.add(min(dates).strftime("%Y-%m"))
        rows.append({
            "customer": children[0].customer_name,
            "phone": doc.mobile_number or "",
            "amount": str(doc.total_amount or ""),
            "link": (doc.stripe_payment_link or "").strip(),
            "_name": name,   # local only, removed before sending
        })
    if not rows:
        frappe.throw("No Draft Payment Collections found.")
    if len(months) > 1:
        frappe.throw("Draft Payment Collections span more than one month: "
                     + ", ".join(sorted(months)) + ". Please fix before sending.")
    return months.pop(), rows, skipped


def _clean(rows):
    return [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]


def _check_perm():
    frappe.has_permission("Monthly Invoice Creation", "write", throw=True)


@frappe.whitelist()
def preview():
    _check_perm()
    month, rows, skipped = _collect()
    result = _call("POST", "/paylinks/check", {"month": month, "rows": _clean(rows)})
    return {"month": month, "total": len(rows), "skipped_local": skipped, "check": result}


@frappe.whitelist()
def send(docname, request_id):
    _check_perm()
    if not request_id:
        frappe.throw("request_id is required.")
    month, rows, skipped = _collect()
    result = _call("POST", "/paylinks/send", {
        "month": month,
        "request_id": request_id,
        "skip_already_sent": True,
        "rows": _clean(rows),
    })
    if result.get("campaign_id") and frappe.db.exists("Monthly Invoice Creation", docname):
        frappe.db.set_value("Monthly Invoice Creation", docname, {
            "adjoltz_campaign_id": result["campaign_id"],
            "adjoltz_month": month,
        })
    return {"month": month, "skipped_local": skipped, "result": result}


@frappe.whitelist()
def send_test(phone):
    _check_perm()
    month, rows, _ = _collect()
    row = _clean(rows)[0]
    row["phone"] = phone
    row["amount"] = "1"
    return _call("POST", "/paylinks/test", {"phone": phone, "month": month, "row": row})


@frappe.whitelist()
def run_results(campaign_id):
    _check_perm()
    return _call("GET", f"/paylinks/runs/{campaign_id}")
