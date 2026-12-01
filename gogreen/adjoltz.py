import re
import requests
import frappe
from frappe.utils import getdate

BASE_URL = "https://app.adjoltz.com/api/v1"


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
            "phone": _normalize_phone(doc.mobile_number),
            "amount": str(doc.total_amount or ""),
            "link": (doc.stripe_payment_link or "").strip(),
        })
    if not rows:
        frappe.throw("No Draft Payment Collections found.")
    if len(months) > 1:
        frappe.throw("Draft Payment Collections span more than one month: "
                     + ", ".join(sorted(months)) + ". Please fix before sending.")
    return months.pop(), rows, skipped


def _check_perm():
    frappe.has_permission("Monthly Invoice Creation", "write", throw=True)


def _month_start_template():
    """Name of the WhatsApp-approved month-start template, as it is called in Adjoltz.

    Set it once with:
        bench --site <site> set-config adjoltz_month_start_template "<template name>"
    """
    name = frappe.conf.get("adjoltz_month_start_template")
    if not name:
        frappe.throw("Month-start template is not set in site config "
                     "(adjoltz_month_start_template).")
    return name


def _send(docname, request_id, template=None, confirm_repeat=True):
    _check_perm()
    if not request_id:
        frappe.throw("request_id is required.")
    month, rows, skipped = _collect()
    payload = {
        "month": month,
        "request_id": request_id,
        "confirm_repeat": confirm_repeat,
        "rows": rows,
    }
    if template:
        payload["template"] = template   # Adjoltz field that picks the WhatsApp template
    result = _call("POST", "/paylinks/send", payload)
    if result.get("campaign_id") and frappe.db.exists("Monthly Invoice Creation", docname):
        frappe.db.set_value("Monthly Invoice Creation", docname, {
            "adjoltz_campaign_id": result["campaign_id"],
            "adjoltz_month": month,
        })
    return {"month": month, "skipped_local": skipped, "result": result}


# ---------------------------------------------------------------------------
# Weekly reminders (existing button "Send Reminders") – unchanged behaviour
# ---------------------------------------------------------------------------
@frappe.whitelist()
def send(docname, request_id):
    return _send(docname, request_id)   # Adjoltz default (weekly reminder) template


# ---------------------------------------------------------------------------
# Month-start payment links (new button "Send Month-Start Payment Links")
# Template text (approved by WhatsApp):
#   Hi {name}, Your Go Green car wash payable is ready: AED {amount}.
#   Tap {payment_link} below to pay securely by card.
#   Already paid? Kindly ignore this message. Go Green Car Wash
# {name} = first row customer_name, {amount} = total_amount,
# {payment_link} = stripe_payment_link of each Draft Payment Collection.
# ---------------------------------------------------------------------------
@frappe.whitelist()
def send_month_start(docname, request_id):
    return _send(docname, request_id,
                 template=_month_start_template(),
                 confirm_repeat=False)   # Adjoltz refuses a second month-start run for the same month


@frappe.whitelist()
def send_test(phone, month_start=0):
    _check_perm()
    month, rows, _ = _collect()
    phone = _normalize_phone(phone)
    row = dict(rows[0], phone=phone, amount="1")
    payload = {"phone": phone, "month": month, "row": row}
    if frappe.utils.cint(month_start):
        payload["template"] = _month_start_template()
    return _call("POST", "/paylinks/test", payload)


@frappe.whitelist()
def run_results(campaign_id):
    _check_perm()
    return _call("GET", f"/paylinks/runs/{campaign_id}")
