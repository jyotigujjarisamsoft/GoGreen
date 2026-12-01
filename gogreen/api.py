import frappe
from twilio.rest import Client
import frappe
import json
import requests
from frappe.utils import getdate
from frappe import _
from frappe.utils import flt, today
from frappe.utils import get_first_day, get_last_day, getdate


@frappe.whitelist(allow_guest=True)
def create_or_update_customer():
    try:
        import json
        from frappe.utils import cstr

        reqData = json.loads(frappe.request.data or "{}")

        # ==========================================================
        # FIELDS (ONLY WHAT YOU REQUESTED)
        # ==========================================================
        #customer_id = reqData.get("customer_id")
        customer_name = cstr(reqData.get("customer_name")).strip()
        customer_type = reqData.get("type") or "Individual"

        custom_status = reqData.get("custom_status")
        custom_balance_updated_date = reqData.get("custom_balance_updated_date")
        custom_car_make = reqData.get("custom_car_make")
        custom_license_plate_no = reqData.get("custom_license_plate_no")
        custom_weekdays = reqData.get("custom_weekdays")
        custom_grandparent_name = reqData.get("custom_grandparent_name")
        custom_parent_name = reqData.get("custom_parent_name")
        custom_tower = reqData.get("custom_tower")
        custom_cluster = reqData.get("custom_cluster")
        custom_greatgrandparent_name = reqData.get("custom_greatgrandparent_name")
        custom_ledger_name = reqData.get("custom_ledger_name")
        custom_new_mobile_no = reqData.get("custom_new_mobile_no")
        custom_notes = reqData.get("custom_notes")
        custom_model = reqData.get("custom_model")
        custom_color = reqData.get("custom_color")
        custom_parking_bay = reqData.get("custom_parking_bay")
        custom_added_user = reqData.get("custom_added_user")
        custom_altered_date = reqData.get("custom_altered_date")
        custom_created_date = reqData.get("custom_created_date")
        custom_online_payment_status = reqData.get("custom_online_payment_status")
        custom_added_time = reqData.get("custom_added_time")
        custom_modified_time = reqData.get("custom_modified_time")
        custom_modified_user = reqData.get("custom_modified_user")
        custom_team_leader_name = reqData.get("custom_team_leader_name")
        custom_rate = reqData.get("custom_rate")
        custom_email = reqData.get("custom_email")
        custom_partial_start_date = reqData.get("custom_partial_start_date")
        custom_cleaner_name = reqData.get("custom_cleaner_name")
        custom_stop_reason = reqData.get("custom_stop_reason")
        custom_new_mobile_no_text = reqData.get("custom_new_mobile_no_text")
        custom_id = reqData.get("custom_id")
        custom_type_of_customer = reqData.get("custom_type_of_customer")
        customer_id = frappe.db.get_value(
    "Customer",
    {"custom_id": custom_id},
    "name"
)

        # ==========================================================
        # UPDATE CUSTOMER
        # ==========================================================
        if customer_id:

            if not frappe.db.exists("Customer", customer_id):
                return {"status": "error", "message": "Customer not found"}

            doc = frappe.get_doc("Customer", customer_id)

            # Update only required fields
            doc.customer_name = customer_name
            doc.customer_type = customer_type
            doc.custom_status = custom_status
            doc.custom_balance_updated_date = custom_balance_updated_date
            doc.custom_car_make = custom_car_make
            doc.custom_license_plate = custom_license_plate_no
            doc.custom_weekdays = custom_weekdays
            doc.custom_grandparent_name = custom_grandparent_name
            doc.custom_parent_name = custom_parent_name
            doc.custom_tower_name = custom_tower
            doc.custom_cluster_name = custom_cluster
            doc.custom_greatgrandparent_name = custom_greatgrandparent_name
            doc.custom_ledger_name = custom_ledger_name
            doc.custom_new_mobile_no = custom_new_mobile_no
            doc.custom_notes = custom_notes
            doc.custom_model = custom_model
            doc.custom_color = custom_color
            doc.custom_parking_bay = custom_parking_bay
            doc.custom_added_user = custom_added_user
            doc.custom_altered_date = custom_altered_date
            doc.custom_created_date = custom_created_date
            doc.custom_online_payment_status = custom_online_payment_status
            doc.custom_added_time = custom_added_time
            doc.custom_modified_time = custom_modified_time
            doc.custom_modified_user = custom_modified_user
            doc.custom_team_leader_name = custom_team_leader_name
            doc.custom_rate = custom_rate
            doc.custom_email = custom_email
            doc.custom_partial_start_date = custom_partial_start_date
            doc.custom_cleaner_name = custom_cleaner_name
            doc.custom_stop_reason = custom_stop_reason
            doc.custom_new_mobile_no_text = custom_new_mobile_no_text
            doc.custom_id = custom_id
            doc.custom_type_of_customer = custom_type_of_customer

            doc.save(ignore_permissions=True)
            frappe.db.commit()

            return {
                "status": "success",
                "message": "Customer updated successfully",
                "customer_id": doc.name
            }

        # ==========================================================
        # CREATE NEW CUSTOMER
        # ==========================================================
        else:

            if not customer_name:
                return {"status": "error", "message": "Customer Name is required"}

            doc = frappe.get_doc({
                "doctype": "Customer",
                "customer_name": customer_name,
                "customer_type": customer_type,
                "custom_status": custom_status,
                "custom_balance_updated_date": custom_balance_updated_date,
                "custom_car_make": custom_car_make,
                "custom_license_plate": custom_license_plate_no,
                "custom_weekdays": custom_weekdays,
                "custom_grandparent_name": custom_grandparent_name,
                "custom_parent_name": custom_parent_name,
                "custom_tower_name": custom_tower,
                "custom_cluster_name": custom_cluster,
                "custom_greatgrandparent_name": custom_greatgrandparent_name,
                "custom_ledger_name": custom_ledger_name,
                "custom_new_mobile_no": custom_new_mobile_no,
                "custom_notes": custom_notes,
                "custom_model": custom_model,
                "custom_color": custom_color,
                "custom_parking_bay": custom_parking_bay,
                "custom_added_user": custom_added_user,
                "custom_altered_date": custom_altered_date,
                "custom_created_date": custom_created_date,
                "custom_online_payment_status": custom_online_payment_status,
                "custom_added_time": custom_added_time,
                "custom_modified_time": custom_modified_time,
                "custom_modified_user": custom_modified_user,
                "custom_team_leader_name": custom_team_leader_name,
                "custom_rate": custom_rate,
                "custom_email": custom_email,
                "custom_partial_start_date": custom_partial_start_date,
                "custom_cleaner_name": custom_cleaner_name,
                "custom_stop_reason": custom_stop_reason,
                "custom_new_mobile_no_text": custom_new_mobile_no_text,
                "custom_id": custom_id,
                "custom_type_of_customer": custom_type_of_customer,
            })

            doc.insert(ignore_permissions=True)
            frappe.db.commit()

            return {
                "status": "success",
                "message": "Customer created successfully",
                "customer_id": doc.name
            }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Customer API Error")
        return {
            "status": "error",
            "message": str(e)
        }
        
@frappe.whitelist(allow_guest=True)
def old_create_sales_invoice():
    import frappe
    import json

    try:
        data = json.loads(frappe.request.data or "{}")

        ledger_id = data.get("ledger_id")
        zoho_invoice_id = data.get("zoho_invoice_id")

        customer = frappe.db.get_value(
            "Customer",
            {"custom_id": ledger_id},
            "name"
        )

        invoice_no_old = data.get("invoice_no_old")
        posting_date = data.get("invoice_date")
        billed_period = data.get("billed_period")
        company = data.get("company")
        invoice_status = data.get("invoice_status")

        paid_amount = float(data.get("paid_amount", 0))
        paid_date = data.get("paid_date")

        items = data.get("items")

        if not customer or not company or not items:
            frappe.throw("customer, company and items are required")

        # -------------------------
        # Fetch Customer Dimensions
        # -------------------------
        customer_data = frappe.db.get_value(
            "Customer",
            customer,
            [
                "custom_cluster",
                "custom_tower",
                "custom_parent_name",
                "custom_grandparent_name",
                "custom_greatgrandparent_name"
            ],
            as_dict=True
        )

        # -------------------------
        # Create Sales Invoice
        # -------------------------
        si = frappe.new_doc("Sales Invoice")
        si.customer = customer
        si.company = company
        si.posting_date = posting_date
        si.custom_invoice_status = invoice_status
        si.custom_invoice_no_old = invoice_no_old
        si.custom_billed_period = billed_period
        si.custom_zoho_invoice_id = zoho_invoice_id

        # Sales Tax Template
        si.taxes_and_charges = "UAE VAT 5% - GG"

        si.append("taxes", {
            "charge_type": "On Net Total",
            "account_head": "VAT 5% - GG",
            "description": "VAT 5%",
            "rate": 5.0,
            "included_in_print_rate": 0
        })

        # -------------------------
        # Set Accounting Dimensions
        # -------------------------
        if customer_data:
            si.cluster = customer_data.get("custom_cluster")
            si.tower = customer_data.get("custom_tower")
            si.parent_name = customer_data.get("custom_parent_name")
            si.grandparent_name = customer_data.get("custom_grandparent_name")
            si.greatgrandparent_name = customer_data.get("custom_greatgrandparent_name")

        # -------------------------
        # Add Items
        # -------------------------
        for d in items:
            si.append("items", {
                "item_code": d.get("item_code"),
                "qty": d.get("qty", 1),
                "rate": d.get("rate", 0)
            })

        si.insert(ignore_permissions=True)
        si.submit()

        

        return {
            "status": "success",
            "sales_invoice": si.name
           
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Create SI API")
        return {
            "status": "error",
            "message": str(e)
        }

@frappe.whitelist(allow_guest=True)
def create_sales_invoice():
    import frappe
    import json

    try:
        data = json.loads(frappe.request.data or "{}")

        ledger_id = data.get("ledger_id")
        zoho_invoice_id = data.get("zoho_invoice_id")
        custom_invoice_no = data.get("invoice_no")
        custom_zoho_invoice_no = data.get("zoho_invoice_no")

        customer = frappe.db.get_value(
            "Customer",
            {"custom_id": ledger_id},
            "name"
        )

        invoice_no_old = data.get("invoice_no_old")
        posting_date = data.get("invoice_date")
        billed_period = data.get("billed_period")
        company = data.get("company")
        invoice_status = data.get("invoice_status")

        paid_amount = float(data.get("paid_amount", 0))
        paid_date = data.get("paid_date")

        items = data.get("items")

        if not customer or not company or not items:
            frappe.throw("customer, company and items are required")

        # -------------------------
        # Fetch Customer Dimensions
        # -------------------------
        customer_data = frappe.db.get_value(
            "Customer",
            customer,
            [
                "custom_cluster",
                "custom_tower",
                "custom_parent_name",
                "custom_grandparent_name",
                "custom_greatgrandparent_name"
            ],
            as_dict=True
        )

        # -------------------------
        # Create Sales Invoice
        # -------------------------
        si = frappe.new_doc("Sales Invoice")
        si.customer = customer
        si.company = company
        si.posting_date = posting_date
        si.custom_invoice_status = invoice_status
        si.custom_invoice_no_old = invoice_no_old
        si.custom_billed_period = billed_period
        si.custom_zoho_invoice_no = custom_zoho_invoice_no
        si.custom_invoice_no = custom_invoice_no

        # Sales Tax Template
        si.taxes_and_charges = "UAE VAT 5% - GG"

        si.append("taxes", {
            "charge_type": "On Net Total",
            "account_head": "VAT 5% - GG",
            "description": "VAT 5%",
            "rate": 5.0,
            "included_in_print_rate": 0
        })

        # -------------------------
        # Set Accounting Dimensions
        # -------------------------
        if customer_data:
            si.cluster = customer_data.get("custom_cluster")
            si.tower = customer_data.get("custom_tower")
            si.parent_name = customer_data.get("custom_parent_name")
            si.grandparent_name = customer_data.get("custom_grandparent_name")
            si.greatgrandparent_name = customer_data.get("custom_greatgrandparent_name")

        # -------------------------
        # Add Items
        # -------------------------
        for d in items:
            si.append("items", {
                "item_code": d.get("item_code"),
                "qty": d.get("qty", 1),
                "rate": d.get("rate", 0)
            })

        si.insert(ignore_permissions=True)
        si.submit()

        

        return {
            "status": "success",
            "sales_invoice": si.name
           
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Create SI API")
        return {
            "status": "error",
            "message": str(e)
        }        
@frappe.whitelist(allow_guest=True)
def create_payment_entry():
    import frappe
    import json
    from frappe.utils import flt, getdate

    try:

        # ------------------------------------------------
        # IMPORTANT
        # ------------------------------------------------
        frappe.set_user("Administrator")

        # ------------------------------------------------
        # Read Payload
        # ------------------------------------------------
        data = json.loads(frappe.request.data or "{}")

        ledger_id = data.get("ledger_id")

        customer = frappe.db.get_value(
            "Customer",
            {"custom_id": ledger_id},
            "name"
        )

        if not customer:
            return {
                "status": "error",
                "message": f"Customer not found for ledger_id: {ledger_id}"
            }

        # ------------------------------------------------
        # Fetch Customer Master Details
        # ------------------------------------------------
        customer_data = frappe.db.get_value(
            "Customer",
            customer,
            [
                "custom_cluster",
                "custom_tower",
                "custom_parent_name",
                "custom_grandparent_name",
                "custom_greatgrandparent_name"
            ],
            as_dict=True
        )

        company = data.get("company")
        posting_date = data.get("posting_date")

        invoices = data.get("sales_invoices", [])

        if not invoices:
            return {
                "status": "error",
                "message": "sales_invoices array is required"
            }

        # ------------------------------------------------
        # Get Company Default Cash Account
        # ------------------------------------------------
        paid_to_account = frappe.db.get_value(
            "Company",
            company,
            "default_cash_account"
        )

        if not paid_to_account:
            return {
                "status": "error",
                "message": "Default Cash Account not found in Company"
            }

        # ------------------------------------------------
        # Currency Details
        # ------------------------------------------------
        account_currency = frappe.db.get_value(
            "Account",
            paid_to_account,
            "account_currency"
        )

        company_currency = frappe.db.get_value(
            "Company",
            company,
            "default_currency"
        )

        # ------------------------------------------------
        # Create Payment Entry
        # ------------------------------------------------
        pe = frappe.new_doc("Payment Entry")

        pe.flags.ignore_permissions = True
        pe.flags.ignore_mandatory = True

        pe.payment_type = "Receive"
        pe.party_type = "Customer"
        pe.party = customer
        pe.company = company

        pe.posting_date = getdate(posting_date)

        pe.mode_of_payment = data.get("mode_of_payment") or "Cash"

        pe.paid_to = paid_to_account

        pe.paid_to_account_currency = account_currency
        pe.target_exchange_rate = 1

        # ------------------------------------------------
        # Autofill Custom Fields from Customer
        # ------------------------------------------------
        if customer_data:

            pe.cluster = customer_data.get(
                "custom_cluster"
            )

            pe.tower = customer_data.get(
                "custom_tower"
            )

            pe.parent_name = customer_data.get(
                "custom_parent_name"
            )

            pe.grandparent_name = customer_data.get(
                "custom_grandparent_name"
            )

            pe.greatgrandparent_name = customer_data.get(
                "custom_greatgrandparent_name"
            )

        total_paid_amount = 0
        receivable_account = None

        # ------------------------------------------------
        # Process Sales Invoices
        # ------------------------------------------------
        for inv in invoices:

            zoho_invoice_id = inv.get(
                "custom_zoho_invoice_no"
            )

            allocated_amount = flt(
                inv.get("allocated_amount")
            )

            if not zoho_invoice_id:
                continue

            # ------------------------------------------------
            # Fetch Sales Invoice
            # ------------------------------------------------
            sales_invoice = frappe.db.get_value(
                "Sales Invoice",
                {
                    "custom_zoho_invoice_no": zoho_invoice_id
                },
                "name"
            )

            if not sales_invoice:
                frappe.throw(
                    f"Sales Invoice not found for Zoho Invoice ID: {zoho_invoice_id}"
                )

            si = frappe.get_doc(
                "Sales Invoice",
                sales_invoice
            )

            if si.docstatus != 1:
                frappe.throw(
                    f"Sales Invoice {sales_invoice} is not submitted"
                )

            # ------------------------------------------------
            # Receivable Account
            # ------------------------------------------------
            if not receivable_account:
                receivable_account = si.debit_to

            total_paid_amount += allocated_amount

            # ------------------------------------------------
            # Add References
            # ------------------------------------------------
            pe.append("references", {
                "reference_doctype": "Sales Invoice",
                "reference_name": si.name,
                "due_date": si.due_date,
                "total_amount": si.grand_total,
                "outstanding_amount": si.outstanding_amount,
                "allocated_amount": allocated_amount
            })

        # ------------------------------------------------
        # Source Account
        # ------------------------------------------------
        pe.paid_from = receivable_account

        pe.paid_from_account_currency = company_currency

        pe.source_exchange_rate = 1

        # ------------------------------------------------
        # Amounts
        # ------------------------------------------------
        pe.paid_amount = total_paid_amount
        pe.received_amount = total_paid_amount
        pe.reference_no="AUTO-REF"
        pe.reference_date=getdate(posting_date)

        # ------------------------------------------------
        # SAVE ONLY
        # ------------------------------------------------
        pe.insert(ignore_permissions=True)

        frappe.db.commit()

        return {
            "status": "success",
            "payment_entry": pe.name,
            "customer": customer,
            "docstatus": pe.docstatus,
            "total_paid_amount": total_paid_amount
        }

    except Exception as e:

        frappe.db.rollback()

        frappe.log_error(
            frappe.get_traceback(),
            "Create Payment Entry API"
        )

        return {
            "status": "error",
            "message": str(e)
        }
        
@frappe.whitelist(allow_guest=True)
def update_sales_invoice():
    import frappe
    import json

    try:

        frappe.set_user("Administrator")

        # =====================================================
        # READ REQUEST DATA
        # =====================================================
        data = json.loads(frappe.request.data or "{}")

        ledger_id = data.get("ledger_id")
        zoho_invoice_id = data.get("zoho_invoice_id")

        custom_invoice_no = data.get("invoice_no")
        custom_zoho_invoice_no = data.get("zoho_invoice_no")

        invoice_no_old = data.get("invoice_no_old")

        posting_date = data.get("invoice_date")
        billed_period = data.get("billed_period")

        company = data.get("company")
        invoice_status = data.get("invoice_status")

        items = data.get("items") or []

        # =====================================================
        # VALIDATIONS
        # =====================================================
        if not ledger_id:
            frappe.throw("ledger_id is required")

        if not company:
            frappe.throw("company is required")

        if not items:
            frappe.throw("items are required")

        # =====================================================
        # GET CUSTOMER
        # =====================================================
        customer = frappe.db.get_value(
            "Customer",
            {"custom_id": ledger_id},
            "name"
        )

        if not customer:
            frappe.throw(
                f"Customer not found for ledger_id: {ledger_id}"
            )

        # =====================================================
        # FETCH CUSTOMER DIMENSIONS
        # =====================================================
        customer_data = frappe.db.get_value(
            "Customer",
            customer,
            [
                "custom_cluster",
                "custom_tower",
                "custom_parent_name",
                "custom_grandparent_name",
                "custom_greatgrandparent_name"
            ],
            as_dict=True
        )

        # =====================================================
        # CHECK EXISTING SUBMITTED INVOICE
        # =====================================================
        existing_si_name = frappe.db.get_value(
            "Sales Invoice",
            {
                "custom_zoho_invoice_no": zoho_invoice_id,
                "docstatus": 1
            },
            "name"
        )

        amended_from = None

        # =====================================================
        # CANCEL OLD INVOICE
        # =====================================================
        if existing_si_name:

            old_si = frappe.get_doc(
                "Sales Invoice",
                existing_si_name
            )

            old_si.cancel()

            amended_from = old_si.name

        # =====================================================
        # CREATE NEW AMENDED INVOICE
        # =====================================================
        si = frappe.new_doc("Sales Invoice")

        si.flags.ignore_permissions = True

        # IMPORTANT
        if amended_from:
            si.amended_from = amended_from

        # =====================================================
        # COMMON FIELDS
        # =====================================================
        si.customer = customer
        si.company = company

        si.posting_date = posting_date

        si.custom_invoice_status = invoice_status
        si.custom_invoice_no_old = invoice_no_old

        si.custom_billed_period = billed_period

        si.custom_zoho_invoice_no = custom_zoho_invoice_no
        si.custom_invoice_no = custom_invoice_no

        #si.custom_zoho_invoice_id = zoho_invoice_id

        # =====================================================
        # TAX TEMPLATE
        # =====================================================
        si.taxes_and_charges = "UAE VAT 5% - GG"

        si.append("taxes", {
            "charge_type": "On Net Total",
            "account_head": "VAT 5% - GG",
            "description": "VAT 5%",
            "rate": 5.0,
            "included_in_print_rate": 0
        })

        # =====================================================
        # ACCOUNTING DIMENSIONS
        # =====================================================
        if customer_data:

            si.cluster = customer_data.get(
                "custom_cluster"
            )

            si.tower = customer_data.get(
                "custom_tower"
            )

            si.parent_name = customer_data.get(
                "custom_parent_name"
            )

            si.grandparent_name = customer_data.get(
                "custom_grandparent_name"
            )

            si.greatgrandparent_name = customer_data.get(
                "custom_greatgrandparent_name"
            )

        # =====================================================
        # ADD ITEMS
        # =====================================================
        for d in items:

            si.append("items", {
                "item_code": d.get("item_code"),
                "qty": d.get("qty", 1),
                "rate": d.get("rate", 0)
            })

        # =====================================================
        # SAVE & SUBMIT
        # =====================================================
        si.insert(ignore_permissions=True)

        si.submit()

        frappe.db.commit()

        return {
            "status": "success",
            "sales_invoice": si.name,
            "amended_from": amended_from
        }

    except Exception as e:

        frappe.db.rollback()

        frappe.log_error(
            frappe.get_traceback(),
            "Update Sales Invoice API"
        )

        return {
            "status": "error",
            "message": str(e)
        }
        
import frappe
from frappe import _
from frappe.utils import flt, today
@frappe.whitelist(allow_guest=True)
def stripe_webhook():

    # -----------------------------------------
    # Get Stripe Request Body
    # -----------------------------------------

    payload = frappe.request.get_json()

    frappe.log_error(
        json.dumps(payload, indent=4),
        "Stripe Webhook"
    )

    if not payload:
        frappe.throw(_("Invalid Stripe Payload"))

    # -----------------------------------------
    # Get Event Type
    # -----------------------------------------

    event_type = payload.get("type")

    # -----------------------------------------
    # Get Stripe Object
    # -----------------------------------------

    data = payload.get("data") or {}
    stripe_data = data.get("object") or {}

    # -----------------------------------------
    # Process Checkout Session Completed
    # -----------------------------------------

    if event_type == "checkout.session.completed":

        frappe.set_user("Administrator")

        return create_documents_from_stripe_payload(
            payload=stripe_data
        )

    # -----------------------------------------
    # Ignore Other Events
    # -----------------------------------------

    return {
        "success": True,
        "message": f"Event {event_type} received"
    }


@frappe.whitelist(allow_guest=True)
def create_documents_from_stripe_payload(payload=None):

    # -----------------------------------------
    # Get Payload
    # -----------------------------------------

    if not payload:
        payload = frappe.request.get_json()

    if not payload:
        frappe.throw(_("Invalid Payload"))

    # If payload is received as JSON string
    if isinstance(payload, str):
        payload = frappe.parse_json(payload)

    # -----------------------------------------
    # Detect Stripe Object
    # -----------------------------------------

    stripe_object = payload.get("object")

    # -----------------------------------------
    # Variables
    # -----------------------------------------

    customer_name = None
    email = None
    phone = None

    car_plate = None
    tower_name = None
    flat_no = None

    amount = 0
    currency = "AED"

    stripe_payment_id = None

    # -----------------------------------------
    # CHECKOUT SESSION PAYLOAD
    # -----------------------------------------

    if stripe_object == "checkout.session":

        # -----------------------------------------
        # Payment Validation
        # -----------------------------------------

        if payload.get("status") != "complete":
            frappe.throw(_("Payment not successful"))

        if payload.get("payment_status") != "paid":
            frappe.throw(_("Payment not successful"))

        # -----------------------------------------
        # Payment Intent
        # -----------------------------------------

        stripe_payment_id = payload.get("payment_intent")

        if not stripe_payment_id:
            frappe.throw(_("Stripe Payment Intent not found"))

        # -----------------------------------------
        # Amount
        # -----------------------------------------

        amount = flt(payload.get("amount_total", 0)) / 100

        if amount <= 0:
            frappe.throw(_("Invalid payment amount"))

        # -----------------------------------------
        # Currency
        # -----------------------------------------

        currency = (
            payload.get("currency") or "aed"
        ).upper()

        # -----------------------------------------
        # Customer Details
        # -----------------------------------------

        customer_details = payload.get("customer_details") or {}

        email = customer_details.get("email")
        customer_name = customer_details.get("name")
        phone = customer_details.get("phone")

        # -----------------------------------------
        # Stripe Custom Fields
        # -----------------------------------------

        custom_fields = payload.get("custom_fields") or []

        for field in custom_fields:

            field_key = field.get("key")

            text_data = field.get("text") or {}

            field_value = text_data.get("value")

            # -------------------------------------
            # Car Plate
            # -------------------------------------

            if field_key == "carplate":
                car_plate = field_value

            # -------------------------------------
            # Tower Name
            # -------------------------------------

            elif field_key == "towername":
                tower_name = field_value

            # -------------------------------------
            # Flat No
            # -------------------------------------

            elif field_key == "flatno":
                flat_no = field_value

    # -----------------------------------------
    # Unsupported Stripe Object
    # -----------------------------------------

    else:

        frappe.throw(
            _("Unsupported Stripe object: {0}").format(
                stripe_object
            )
        )

    # -----------------------------------------
    # Basic Validation
    # -----------------------------------------

    if not stripe_payment_id:
        frappe.throw(_("Stripe payment ID not found"))

    if amount <= 0:
        frappe.throw(_("Invalid payment amount"))

    # -----------------------------------------
    # Company
    # -----------------------------------------

    company = "Go Green Cleaning Services"

    # -----------------------------------------
    # Check Duplicate Payment
    # -----------------------------------------

    existing_payment = frappe.db.exists(
        "Payment Entry",
        {
            "reference_no": stripe_payment_id
        }
    )

    if existing_payment:

        return {
            "success": True,
            "message": "Payment already imported",
            "stripe_payment_id": stripe_payment_id,
            "payment_entry": existing_payment
        }

    # -----------------------------------------
    # Find Customer By Email
    # -----------------------------------------

    customer = None

    if email:

        customer = frappe.db.get_value(
            "Customer",
            {
                "custom_customer_email_id": email
            },
            "name"
        )

    # -----------------------------------------
    # Create Customer
    # -----------------------------------------

    if not customer:

        # -----------------------------------------
        # Customer Validation
        # -----------------------------------------

        if not customer_name:
            customer_name = email or "Stripe Customer"

        if not car_plate:
            car_plate = "NO-PLATE"

        # -----------------------------------------
        # Create Customer
        # -----------------------------------------

        customer_doc = frappe.get_doc({
            "doctype": "Customer",

            "customer_name": customer_name,

            "customer_type": "Individual",

            "custom_phone_no": phone,

            "custom_customer_email_id": email,

            "custom_license_plate": car_plate,

            "custom_car_plate": car_plate,

            "custom_created_by_stripe": 1,

            "custom_stripe_tower_name": tower_name,

            "custom_flat_no": flat_no
        })

        customer_doc.insert(
            ignore_permissions=True
        )

        customer = customer_doc.name

    # -----------------------------------------
    # Update Existing Customer
    # -----------------------------------------

    else:

        customer_doc = frappe.get_doc(
            "Customer",
            customer
        )

        customer_doc.custom_created_by_stripe = 1

        if phone:
            customer_doc.custom_phone_no = phone

        if car_plate:
            customer_doc.custom_license_plate = car_plate
            customer_doc.custom_car_plate = car_plate

        if tower_name:
            customer_doc.custom_stripe_tower_name = tower_name

        if flat_no:
            customer_doc.custom_flat_no = flat_no

        customer_doc.save(
            ignore_permissions=True
        )

    # -----------------------------------------
    # Sales Invoice
    # -----------------------------------------

    invoice = frappe.get_doc({

        "doctype": "Sales Invoice",

        "company": company,

        "customer": customer,

        "currency": currency,

        "disable_rounded_total": 1,

        "items": [
            {
                "item_code": "Go Green Service",

                "qty": 1,

                "rate": amount
            }
        ]
    })

    # -----------------------------------------
    # VAT
    # -----------------------------------------

    invoice.taxes_and_charges = "UAE VAT 5% - GG"

    invoice.append("taxes", {

        "charge_type": "On Net Total",

        "account_head": "VAT 5% - GG",

        "description": "VAT 5%",

        "rate": 5,

        "included_in_print_rate": 1
    })

    # -----------------------------------------
    # Insert Invoice
    # -----------------------------------------

    invoice.insert(
        ignore_permissions=True
    )

    # -----------------------------------------
    # Submit Invoice
    # -----------------------------------------

    invoice.submit()

    # -----------------------------------------
    # Payment Entry
    # -----------------------------------------

    payment = frappe.get_doc({

        "doctype": "Payment Entry",

        "payment_type": "Receive",

        "company": company,

        "party_type": "Customer",

        "party": customer,

        "mode_of_payment": "Stripe",

        "paid_amount": invoice.grand_total,

        "received_amount": invoice.grand_total,

        "reference_no": stripe_payment_id,

        "reference_date": today(),

        "references": [
            {
                "reference_doctype": "Sales Invoice",

                "reference_name": invoice.name,

                "allocated_amount": invoice.grand_total
            }
        ]
    })

    # -----------------------------------------
    # Exchange Rate
    # -----------------------------------------

    payment.target_exchange_rate = 1
    payment.source_exchange_rate = 1

    # -----------------------------------------
    # Paid To Account
    # -----------------------------------------

    payment.paid_to = "Stripe Clearing - GG"

    # -----------------------------------------
    # Insert Payment
    # -----------------------------------------

    payment.insert(
        ignore_permissions=True
    )

    # -----------------------------------------
    # Submit Payment
    # -----------------------------------------

    payment.submit()

    # -----------------------------------------
    # Commit
    # -----------------------------------------

    frappe.db.commit()

    # -----------------------------------------
    # Response
    # -----------------------------------------

    return {

        "success": True,

        "stripe_object": stripe_object,

        "stripe_payment_id": stripe_payment_id,

        "customer": customer,

        "customer_name": customer_name,

        "email": email,

        "phone": phone,

        "car_plate": car_plate,

        "tower_name": tower_name,

        "flat_no": flat_no,

        "sales_invoice": invoice.name,

        "payment_entry": payment.name,

        "amount": amount,

        "currency": currency
    }
@frappe.whitelist(allow_guest=True)
def oldd_create_documents_from_stripe_payload(payload):

    payload = frappe.request.get_json()

    if not payload:
        frappe.throw(_("Invalid Payload"))

    if payload.get("status") != "succeeded":
        frappe.throw(_("Payment not successful"))

    source = payload.get("source", {})

    customer_name = source.get("customer") or source.get("name")
    email = source.get("email")
    phone = source.get("phone")

    amount = flt(payload.get("amount")) / 100
    stripe_charge_id = payload.get("id")
    currency = "AED"

    company = "Go Green Cleaning Services"

    # -----------------------------------------
    # Check duplicate payment
    # -----------------------------------------

    if frappe.db.exists(
        "Payment Entry",
        {"reference_no": stripe_charge_id}
    ):
        return {
            "message": "Payment already imported"
        }

    # -----------------------------------------
    # Customer
    # -----------------------------------------

    customer = None

    if email:
        customer = frappe.db.get_value(
            "Customer",
            {"email_id": email},
            "name"
        )

    if not customer:

        customer_doc = frappe.get_doc({
            "doctype": "Customer",
            "customer_name": customer_name,
            "customer_type": "Individual",
            "custom_phone_no": email,
            "custom_customer_email_id": phone
        })

        customer_doc.insert(ignore_permissions=True)

        customer = customer_doc.name

    # -----------------------------------------
    # Sales Invoice
    # -----------------------------------------

    invoice = frappe.get_doc({

        "doctype": "Sales Invoice",

        "company": company,

        "customer": customer,

        "currency": currency,

        "disable_rounded_total": 1,
        

        

        "items": [
            {
                "item_code": "Go Green Service",
                "qty": 1,
                "rate": amount
            }
        ]
    })
    invoice.taxes_and_charges = "UAE VAT 5% - GG"
    invoice.append("taxes", {
    "charge_type": "On Net Total",
    "account_head": "VAT 5% - GG",
    "description": "VAT 5%",
    "rate": 5
})

    invoice.insert(ignore_permissions=True)
    invoice.submit()

    # -----------------------------------------
    # Payment Entry
    # -----------------------------------------

    payment = frappe.get_doc({

        "doctype": "Payment Entry",

        "payment_type": "Receive",

        "company": company,

        "party_type": "Customer",

        "party": customer,

        "mode_of_payment": "Stripe",

        "paid_amount": invoice.grand_total,

        "received_amount": invoice.grand_total,

        "reference_no": stripe_charge_id,

        "reference_date": today(),

        "references": [
            {
                "reference_doctype": "Sales Invoice",
                "reference_name": invoice.name,
                "allocated_amount": invoice.grand_total
            }
        ]
    })
    payment.target_exchange_rate = 1
    payment.source_exchange_rate = 1
    payment.paid_to = "Stripe Clearing - GG"

    payment.insert(ignore_permissions=True)
    payment.submit()

    frappe.db.commit()

    return {
        "customer": customer,
        "sales_invoice": invoice.name,
        "payment_entry": payment.name
    }
@frappe.whitelist(allow_guest=True)
def create_documents_from_stripe():

    payload = frappe.request.get_json()

    if not payload:
        frappe.throw(_("Invalid Payload"))

    if payload.get("status") != "succeeded":
        frappe.throw(_("Payment not successful"))

    source = payload.get("source", {})

    customer_name = source.get("customer") or source.get("name")
    email = source.get("email")
    phone = source.get("phone")

    amount = flt(payload.get("amount")) / 100
    stripe_charge_id = payload.get("id")
    currency = "AED"

    company = "Go Green Cleaning Services"

    # -----------------------------------------
    # Check duplicate payment
    # -----------------------------------------

    if frappe.db.exists(
        "Payment Entry",
        {"reference_no": stripe_charge_id}
    ):
        return {
            "message": "Payment already imported"
        }

    # -----------------------------------------
    # Customer
    # -----------------------------------------

    customer = None

    if email:
        customer = frappe.db.get_value(
            "Customer",
            {"email_id": email},
            "name"
        )

    if not customer:

        customer_doc = frappe.get_doc({
            "doctype": "Customer",
            "customer_name": customer_name,
            "customer_group": "All Customer Groups",
            "territory": "All Territories",
            "customer_type": "Individual",
            "email_id": email,
            "mobile_no": phone
        })

        customer_doc.insert(ignore_permissions=True)

        customer = customer_doc.name

    # -----------------------------------------
    # Sales Invoice
    # -----------------------------------------

    invoice = frappe.get_doc({

        "doctype": "Sales Invoice",

        "company": company,

        "customer": customer,

        "currency": currency,

        "disable_rounded_total": 1,
        

        

        "items": [
            {
                "item_code": "Go Green Service",
                "qty": 1,
                "rate": amount
            }
        ]
    })
    invoice.taxes_and_charges = "UAE VAT 5% - GG"
    invoice.append("taxes", {
    "charge_type": "On Net Total",
    "account_head": "VAT 5% - GG",
    "description": "VAT 5%",
    "rate": 5
})

    invoice.insert(ignore_permissions=True)
    invoice.submit()

    # -----------------------------------------
    # Payment Entry
    # -----------------------------------------

    payment = frappe.get_doc({

        "doctype": "Payment Entry",

        "payment_type": "Receive",

        "company": company,

        "party_type": "Customer",

        "party": customer,

        "mode_of_payment": "Stripe",

        "paid_amount": invoice.grand_total,

        "received_amount": invoice.grand_total,

        "reference_no": stripe_charge_id,

        "reference_date": today(),

        "references": [
            {
                "reference_doctype": "Sales Invoice",
                "reference_name": invoice.name,
                "allocated_amount": invoice.grand_total
            }
        ]
    })
    payment.target_exchange_rate = 1
    payment.source_exchange_rate = 1
    payment.paid_to = "Stripe Clearing - GG"

    payment.insert(ignore_permissions=True)
    payment.submit()

    frappe.db.commit()

    return {
        "customer": customer,
        "sales_invoice": invoice.name,
        "payment_entry": payment.name
    }
    
import frappe
from frappe import _


import frappe
from frappe import _
from decimal import Decimal


# =========================================================
# START API
# =========================================================

@frappe.whitelist()
def new_generate_monthly_sales_invoices(docname):

    """
    This API only starts the background job.

    It does NOT create invoices inside the web request.
    """

    if not frappe.db.exists(
        "Monthly Invoice Creation",
        docname
    ):
        frappe.throw(
            _("Monthly Invoice Creation {0} does not exist.")
            .format(docname)
        )

    # -----------------------------------------------------
    # CHECK CURRENT STATUS
    # -----------------------------------------------------

    current_status = frappe.db.get_value(
        "Monthly Invoice Creation",
        docname,
        "status"
    )

    if current_status == "Processing":

        return {
            "status": "already_processing",
            "message": "Invoice creation is already running."
        }

    # -----------------------------------------------------
    # SET STATUS
    # -----------------------------------------------------

    frappe.db.set_value(
        "Monthly Invoice Creation",
        docname,
        "status",
        "Processing"
    )

    frappe.db.commit()

    # -----------------------------------------------------
    # QUEUE BACKGROUND JOB
    # -----------------------------------------------------

    frappe.enqueue(
        "gogreen.api.create_monthly_sales_invoices_background",
        queue="long",
        timeout=3600,
        is_async=True,
        docname=docname
    )

    return {
        "status": "queued",
        "message": (
            "Sales Invoice creation has "
            "started in background."
        )
    }


# =========================================================
# BACKGROUND JOB
# =========================================================

def create_monthly_sales_invoices_background(docname):

    print("=" * 100)
    print("STARTING MONTHLY SALES INVOICE CREATION")
    print("Document:", docname)
    print("=" * 100)

    created = 0
    skipped = 0
    failed = 0

    try:

        # -------------------------------------------------
        # GET MONTHLY INVOICE CREATION DOCUMENT
        # -------------------------------------------------

        doc = frappe.get_doc(
            "Monthly Invoice Creation",
            docname
        )

        print(
            "Customer Type:",
            doc.customer_type
        )

        print(
            "Billed Period:",
            doc.billed_period
        )

        print(
            "Posting Date:",
            doc.date
        )

        # -------------------------------------------------
        # GET CUSTOMERS
        # -------------------------------------------------

        customers = frappe.get_all(
            "Customer",

            filters={
                "custom_customer_typee": doc.customer_type,
                "custom_status": "Active"
            },

            fields=[
                "name",
                "customer_name",
                "custom_rate",
                "custom_cluster",
                "custom_tower",
                "custom_parent_name",
                "custom_grandparent_name",
                "custom_greatgrandparent_name",
                "custom_status"
            ],

            order_by="name asc"
        )

        total_customers = len(customers)

        print(
            "Total Customers:",
            total_customers
        )

        # -------------------------------------------------
        # PROCESS ONE CUSTOMER AT A TIME
        # -------------------------------------------------

        for index, customer in enumerate(
            customers,
            start=1
        ):

            print("")
            print("=" * 100)

            print(
                f"Processing Customer "
                f"{index}/{total_customers}"
            )

            print(
                f"Customer ID   : "
                f"{customer.name}"
            )

            print(
                f"Customer Name : "
                f"{customer.customer_name}"
            )

            print(
                f"Rate          : "
                f"{customer.custom_rate}"
            )

            print(
                f"GreatGrandParent : "
                f"{customer.custom_greatgrandparent_name}"
            )

            print("=" * 100)

            try:

                # =========================================
                # CHECK EXISTING SALES INVOICE
                # =========================================

                # -----------------------------------------
                # GET MONTH START AND MONTH END
                # -----------------------------------------

                month_start = frappe.utils.get_first_day(
                    doc.date
                )

                month_end = frappe.utils.get_last_day(
                    doc.date
                )

                print(
                    f"Checking duplicate invoice for month: "
                    f"{month_start} to {month_end}"
                )

                # -----------------------------------------
                # CHECK CUSTOMER + BILLED PERIOD
                # + SAME POSTING MONTH
                # -----------------------------------------

                existing_invoice = frappe.db.exists(
                    "Sales Invoice",
                    {
                        "customer": customer.name,

                        "posting_date":
                            ["between", [
                                month_start,
                                month_end
                            ]],

                        "docstatus":
                            ["!=", 2]
                    }
                )

                if existing_invoice:

                    print(
                        "Invoice already exists:",
                        existing_invoice
                    )

                    print(
                        f"Duplicate month: "
                        f"{month_start} to {month_end}"
                    )

                    skipped += 1

                    continue

                # =========================================
                # VALIDATE RATE
                # =========================================

                rate = float(
                    customer.custom_rate or 1
                )

                if rate <= 0:

                    raise Exception(
                        f"Invalid rate for customer "
                        f"{customer.name}: {rate}"
                    )

                # =========================================
                # GREAT GRANDPARENT
                # =========================================

                greatgrandparent_name = (
                    customer.custom_greatgrandparent_name
                    or ""
                ).strip()

                # =========================================
                # INCOME ACCOUNT MAPPING
                # =========================================

                income_account_map = {

                    "Downtown":
                        "Sales-Downtown - GG",

                    "Golden Miles":
                        "Sales-Golden Miles - GG",

                    "Shoreline Apartments":
                        "Sales-Shoreline Apartments - GG",

                    "Dubai Hills":
                        "Sales-Dubai Hills - GG",

                    "JLT":
                        "Sales-JLT - GG",
                        
                    "Dubai Marina":
                        "Sales-Dubai Marina - GG",
                        
                     "The Greens&Views":
                        "Sales-Greens Car Wash - GG",

                    "Palm Jumeirah":
                        "Sales-Palm Jumeirah - GG",

                    "Creek Harbour":
                        "Sales-Creek Harbour - GG"
                }

                # -----------------------------------------
                # GET INCOME ACCOUNT
                # -----------------------------------------

                income_account = income_account_map.get(
                    greatgrandparent_name,
                    "Temporary Opening - GG"
                )

                print(
                    f"Great Grandparent : "
                    f"{greatgrandparent_name}"
                )

                print(
                    f"Income Account    : "
                    f"{income_account}"
                )

                # =========================================
                # CREATE SALES INVOICE
                # =========================================

                print(
                    "Creating Sales Invoice..."
                )

                si = frappe.new_doc(
                    "Sales Invoice"
                )

                # -----------------------------------------
                # COMPANY
                # -----------------------------------------

                si.company = (
                    "Go Green Cleaning Services"
                )

                # -----------------------------------------
                # CURRENCY
                # -----------------------------------------

                si.currency = "AED"

                # -----------------------------------------
                # CUSTOMER
                # -----------------------------------------

                si.customer = customer.name
                si.set_posting_time = 1

                # -----------------------------------------
                # POSTING DATE
                # -----------------------------------------

                si.posting_date = doc.date
                si.due_date = doc.date

                # =========================================
                # CUSTOM FIELDS
                # =========================================

                si.custom_billed_period = (
                    doc.billed_period
                )

                si.cluster = (
                    customer.custom_cluster
                )

                si.tower = (
                    customer.custom_tower
                )

                si.parent_name = (
                    customer.custom_parent_name
                )

                si.grandparent_name = (
                    customer.custom_grandparent_name
                )

                # -------------------------------------------------
                # IMPORTANT:
                # Screenshot shows field name:
                #
                # greatgrandparent_name
                # -------------------------------------------------

                si.greatgrandparent_name = (
                    customer.custom_greatgrandparent_name
                )

                si.disable_rounded_total = 1

                # =========================================
                # TAX
                # =========================================

                si.taxes_and_charges = (
                    "UAE VAT 5% - GG"
                )

                si.append(
                    "taxes",
                    {
                        "charge_type":
                            "On Net Total",

                        "account_head":
                            "VAT 5% - GG",

                        "description":
                            "VAT 5%",

                        "rate":
                            5
                    }
                )

                # =========================================
                # ITEM
                # =========================================

                print(
                    "Adding item..."
                )

                si.append(
                    "items",
                    {
                        "item_code":
                            "Go Green Service",

                        "qty":
                            1,

                        "rate":
                            rate,

                        # ---------------------------------
                        # INCOME ACCOUNT
                        # ---------------------------------

                        "income_account":
                            income_account
                    }
                )

                print(
                    "Item added successfully."
                )

                print(
                    f"Item Income Account: "
                    f"{income_account}"
                )

                # =========================================
                # INSERT
                # =========================================

                print(
                    "Inserting Sales Invoice..."
                )

                si.insert(
                    ignore_permissions=True
                )

                print(
                    "Invoice inserted:",
                    si.name
                )

                # =========================================
                # CALCULATE TAXES AND TOTALS
                # =========================================

                print(
                    "Calculating taxes and totals..."
                )

                si.calculate_taxes_and_totals()

                print(
                    "Net Total:",
                    si.net_total
                )

                print(
                    "Tax Total:",
                    si.total_taxes_and_charges
                )

                print(
                    "Grand Total:",
                    si.grand_total
                )

                # =========================================
                # SAVE
                # =========================================

                si.save(
                    ignore_permissions=True
                )

                # =========================================
                # COMMIT THIS INVOICE
                # =========================================

                #frappe.db.commit()
                si.submit()
                frappe.db.commit()
                

                created += 1

                print(
                    f"SUCCESS: {si.name}"
                )

                print(
                    f"GreatGrandParent: "
                    f"{greatgrandparent_name}"
                )

                print(
                    f"Income Account: "
                    f"{income_account}"
                )

                print(
                    f"Progress: "
                    f"{index}/{total_customers}"
                )

            except Exception:

                failed += 1

                error_message = (
                    frappe.get_traceback()
                )

                print("")
                print(
                    f"FAILED CUSTOMER: "
                    f"{customer.name}"
                )

                print(
                    error_message
                )

                frappe.log_error(
                    error_message,
                    (
                        "Monthly Sales Invoice "
                        f"Creation Failed - "
                        f"{customer.name}"
                    )
                )

                # -----------------------------------------
                # ROLLBACK CURRENT TRANSACTION
                # -----------------------------------------

                frappe.db.rollback()

                # -----------------------------------------
                # CONTINUE NEXT CUSTOMER
                # -----------------------------------------

                continue

        # -------------------------------------------------
        # FINAL COMMIT
        # -------------------------------------------------

        frappe.db.commit()

        # -------------------------------------------------
        # UPDATE STATUS
        # -------------------------------------------------

        frappe.db.set_value(
            "Monthly Invoice Creation",
            docname,
            "status",
            "Completed"
        )

        frappe.db.commit()

        # -------------------------------------------------
        # FINAL LOG
        # -------------------------------------------------

        print("")
        print("=" * 100)

        print(
            "MONTHLY SALES INVOICE CREATION COMPLETED"
        )

        print("=" * 100)

        print(
            "Total Customers:",
            total_customers
        )

        print(
            "Created:",
            created
        )

        print(
            "Skipped:",
            skipped
        )

        print(
            "Failed:",
            failed
        )

        print("=" * 100)

        return {

            "total_customers":
                total_customers,

            "created":
                created,

            "skipped":
                skipped,

            "failed":
                failed
        }

    except Exception:

        error_message = (
            frappe.get_traceback()
        )

        print("")
        print(
            "MONTHLY INVOICE JOB FAILED"
        )

        print(
            error_message
        )

        frappe.log_error(
            error_message,
            "Monthly Sales Invoice Background Job"
        )

        # -------------------------------------------------
        # UPDATE STATUS TO FAILED
        # -------------------------------------------------

        try:

            frappe.db.set_value(
                "Monthly Invoice Creation",
                docname,
                "status",
                "Failed"
            )

            frappe.db.commit()

        except Exception:

            pass

        return {
            "status":
                "failed",

            "error":
                error_message
        }
import frappe
import requests


@frappe.whitelist()
def create_payment_links_for_billed_period(docname):

    print("\n" + "=" * 100)
    print("STARTING PAYMENT LINK CREATION")
    print("=" * 100)

    # ---------------------------------------------------------
    # GET MONTHLY INVOICE CREATION DOCUMENT
    # ---------------------------------------------------------

    print(f"[1] Getting Monthly Invoice Creation document: {docname}")

    doc = frappe.get_doc(
        "Monthly Invoice Creation",
        docname
    )

    billed_period = doc.name

    print(f"[2] Monthly Invoice Creation : {doc.name}")
    print(f"[3] Billed Period             : {billed_period}")

    # ---------------------------------------------------------
    # STRIPE KEY
    # ---------------------------------------------------------

    print("[4] Checking Stripe Secret Key...")

    stripe_secret_key = frappe.conf.get(
        "stripe_secret_key"
    )

    if not stripe_secret_key:
        print("[ERROR] Stripe Secret Key is NOT configured!")

        frappe.throw(
            "Stripe Secret Key is not configured."
        )

    print("[5] Stripe Secret Key found.")

    stripe_url = (
        "https://api.stripe.com/v1/checkout/sessions"
    )

    created = 0
    failed = 0
    batch_number = 0

    # ---------------------------------------------------------
    # KEEP TAKING 50 RECORDS
    # ---------------------------------------------------------

    print("\n" + "-" * 100)
    print("STARTING BATCH PROCESSING")
    print("Batch Size : 50")
    print("-" * 100)

    while True:

        batch_number += 1

        print("\n")
        print("#" * 100)
        print(f"BATCH {batch_number} STARTED")
        print("#" * 100)

        # -----------------------------------------------------
        # GET NEXT 50 INVOICES
        # -----------------------------------------------------

        print(
            f"[Batch {batch_number}] Fetching next 50 Sales Invoices..."
        )

        invoices = frappe.get_all(
            "Sales Invoice",
            filters={
                "custom_billed_period": billed_period,
                "docstatus": ["!=", 2],

                # IMPORTANT:
                # Only get invoices which don't have payment link
                "custom_payment_link": ["is", "not set"]
            },
            fields=[
                "name",
                "customer",
                "customer_name",
                "grand_total"
            ],
            order_by="creation asc",
            limit_page_length=50
        )

        print(
            f"[Batch {batch_number}] Invoices fetched: "
            f"{len(invoices)}"
        )

        # -----------------------------------------------------
        # NO MORE INVOICES
        # -----------------------------------------------------

        if not invoices:

            print("\n" + "=" * 100)
            print("NO MORE INVOICES FOUND")
            print("=" * 100)

            break

        # -----------------------------------------------------
        # SHOW BATCH DETAILS
        # -----------------------------------------------------

        print(
            f"[Batch {batch_number}] Processing "
            f"{len(invoices)} invoices..."
        )

        print(
            f"[Batch {batch_number}] First Invoice : "
            f"{invoices[0].name}"
        )

        print(
            f"[Batch {batch_number}] Last Invoice  : "
            f"{invoices[-1].name}"
        )

        # -----------------------------------------------------
        # PROCESS EACH INVOICE
        # -----------------------------------------------------

        for index, invoice in enumerate(invoices, start=1):

            print("\n")
            print("-" * 90)

            print(
                f"[Batch {batch_number}] "
                f"Invoice {index}/{len(invoices)}"
            )

            print(
                f"Invoice Name   : {invoice.name}"
            )

            print(
                f"Customer       : {invoice.customer}"
            )

            print(
                f"Customer Name  : {invoice.customer_name}"
            )

            print(
                f"Grand Total    : {invoice.grand_total}"
            )

            print("-" * 90)

            try:

                # -------------------------------------------------
                # GET CUSTOMER EMAIL
                # -------------------------------------------------

                print(
                    f"[{invoice.name}] Getting customer email..."
                )

                customer_email = frappe.db.get_value(
                    "Customer",
                    invoice.customer,
                    "custom_email"
                )

                print(
                    f"[{invoice.name}] Customer Email: "
                    f"{customer_email}"
                )

                # -------------------------------------------------
                # CHECK AMOUNT
                # -------------------------------------------------

                print(
                    f"[{invoice.name}] Calculating Stripe amount..."
                )

                stripe_amount = int(
                    round(
                        float(invoice.grand_total) * 1
                    )
                )

                print(
                    f"[{invoice.name}] ERPNext Amount: "
                    f"{invoice.grand_total}"
                )

                print(
                    f"[{invoice.name}] Stripe Amount: "
                    f"{stripe_amount}"
                )

                if stripe_amount <= 0:

                    print(
                        f"[{invoice.name}] ERROR: "
                        f"Invalid Stripe amount!"
                    )

                    failed += 1

                    frappe.log_error(
                        f"Invalid Stripe amount: "
                        f"{stripe_amount}",
                        f"Payment Link Error - {invoice.name}"
                    )

                    continue

                # -------------------------------------------------
                # CREATE STRIPE PAYLOAD
                # -------------------------------------------------

                print(
                    f"[{invoice.name}] Preparing Stripe payload..."
                )

                payload = {

                    "line_items[0][price_data][product_data][name]":
                        "Go Green Service",

                    "line_items[0][quantity]":
                        "1",

                    "line_items[0][price_data][unit_amount]":
                        str(stripe_amount),

                    "line_items[0][price_data][currency]":
                        "aed",

                    "mode":
                        "payment",

                    "customer_email":
                        customer_email or "",

                    # -------------------------------------------------
                    # SALES INVOICE METADATA
                    # -------------------------------------------------

                    "metadata[sales_invoice_no]":
                        invoice.name,

                    "metadata[internal_reference]":
                        invoice.name,

                    # -------------------------------------------------
                    # PAYMENT INTENT METADATA
                    # -------------------------------------------------

                    "payment_intent_data[metadata][sales_invoice_no]":
                        invoice.name,

                    "payment_intent_data[metadata][order_id]":
                        invoice.name,

                    "success_url":
                        "https://gogreen.frappe.cloud/success",

                    "cancel_url":
                        "https://gogreen.frappe.cloud/cancel"
                }

                print(
                    f"[{invoice.name}] Stripe payload prepared."
                )

                # -------------------------------------------------
                # CALL STRIPE
                # -------------------------------------------------

                print(
                    f"[{invoice.name}] Sending request to Stripe..."
                )

                response = requests.post(
                    stripe_url,

                    headers={
                        "Authorization":
                            f"Bearer {stripe_secret_key}",

                        "Content-Type":
                            "application/x-www-form-urlencoded"
                    },

                    data=payload,

                    timeout=30
                )

                print(
                    f"[{invoice.name}] Stripe HTTP Status: "
                    f"{response.status_code}"
                )

                # -------------------------------------------------
                # RESPONSE
                # -------------------------------------------------

                try:

                    data = response.json()

                    print(
                        f"[{invoice.name}] Stripe response received."
                    )

                except Exception:

                    print(
                        f"[{invoice.name}] ERROR: "
                        f"Stripe response is not valid JSON."
                    )

                    print(
                        f"[{invoice.name}] Raw response:"
                    )

                    print(response.text)

                    failed += 1

                    frappe.log_error(
                        response.text,
                        f"Stripe Invalid Response - {invoice.name}"
                    )

                    continue

                # -------------------------------------------------
                # STRIPE ERROR
                # -------------------------------------------------

                if response.status_code >= 400:

                    print(
                        f"[{invoice.name}] STRIPE ERROR!"
                    )

                    print(
                        f"[{invoice.name}] Stripe Response:"
                    )

                    print(
                        frappe.as_json(data)
                    )

                    failed += 1

                    frappe.log_error(
                        frappe.as_json(data),
                        f"Stripe Error - {invoice.name}"
                    )

                    continue

                # -------------------------------------------------
                # GET STRIPE SESSION ID
                # -------------------------------------------------

                checkout_session_id = data.get("id")

                print(
                    f"[{invoice.name}] "
                    f"Stripe Checkout Session: "
                    f"{checkout_session_id}"
                )

                # -------------------------------------------------
                # GET PAYMENT LINK
                # -------------------------------------------------

                payment_link = data.get("url")

                print(
                    f"[{invoice.name}] "
                    f"Payment Link: "
                    f"{payment_link}"
                )

                if not payment_link:

                    print(
                        f"[{invoice.name}] ERROR: "
                        f"Payment link missing from Stripe response!"
                    )

                    print(
                        f"[{invoice.name}] Full Stripe Response:"
                    )

                    print(
                        frappe.as_json(data)
                    )

                    failed += 1

                    frappe.log_error(
                        frappe.as_json(data),
                        f"Payment Link Missing - {invoice.name}"
                    )

                    continue

                # -------------------------------------------------
                # UPDATE SALES INVOICE
                # -------------------------------------------------

                print(
                    f"[{invoice.name}] "
                    f"Updating custom_payment_link..."
                )

                frappe.db.set_value(
                    "Sales Invoice",
                    invoice.name,
                    "custom_payment_link",
                    payment_link,
                    update_modified=False
                )

                print(
                    f"[{invoice.name}] "
                    f"Payment link updated successfully."
                )

                created += 1

                print(
                    f"[{invoice.name}] SUCCESS"
                )

                print(
                    f"Total Created : {created}"
                )

                print(
                    f"Total Failed  : {failed}"
                )

            except Exception:

                failed += 1

                error_message = frappe.get_traceback()

                print("\n")
                print("!" * 100)

                print(
                    f"EXCEPTION FOR INVOICE: {invoice.name}"
                )

                print("!" * 100)

                print(error_message)

                frappe.log_error(
                    error_message,
                    f"Payment Link Error - {invoice.name}"
                )

                continue

        # ---------------------------------------------------------
        # COMMIT AFTER EACH 50
        # ---------------------------------------------------------

        print("\n")
        print("-" * 100)

        print(
            f"BATCH {batch_number} COMPLETED"
        )

        print(
            f"Batch Size       : {len(invoices)}"
        )

        print(
            f"Total Created    : {created}"
        )

        print(
            f"Total Failed     : {failed}"
        )

        print(
            f"Committing Batch {batch_number}..."
        )

        frappe.db.commit()

        print(
            f"Batch {batch_number} COMMITTED SUCCESSFULLY"
        )

        print("-" * 100)

    # ---------------------------------------------------------
    # FINAL COMMIT
    # ---------------------------------------------------------

    print("\n")
    print("=" * 100)
    print("PAYMENT LINK CREATION COMPLETED")
    print("=" * 100)

    frappe.db.commit()

    print(
        f"Billed Period : {billed_period}"
    )

    print(
        f"Total Created : {created}"
    )

    print(
        f"Total Failed  : {failed}"
    )

    print(
        f"Total Batches : {batch_number}"
    )

    print("=" * 100)

    return {
        "billed_period": billed_period,
        "created": created,
        "failed": failed,
        "batches": batch_number
    }  
    
    
import concurrent.futures
import time
import requests
import frappe

from decimal import Decimal, ROUND_HALF_UP


import concurrent.futures
import time
import requests
import frappe

from decimal import Decimal, ROUND_HALF_UP


# =================================================================
# MAIN FUNCTION
# Frappe DB operations happen ONLY in this main thread
# =================================================================

import frappe
import requests
import concurrent.futures
import time

from decimal import Decimal, ROUND_HALF_UP


# =================================================================
# CREATE STRIPE PAYMENT LINKS FOR BILLED PERIOD
# =================================================================

@frappe.whitelist()
def stripe_create_payment_links_for_billed_period(docname):

    print("\n" + "=" * 100)
    print("STARTING STRIPE PAYMENT LINK CREATION")
    print("=" * 100)

    # -------------------------------------------------------------
    # GET MONTHLY INVOICE CREATION DOCUMENT
    # -------------------------------------------------------------

    print(
        f"[1] Getting Monthly Invoice Creation document: {docname}"
    )

    doc = frappe.get_doc(
        "Monthly Invoice Creation",
        docname
    )

    billed_period = doc.name

    print(
        f"[2] Monthly Invoice Creation : {doc.name}"
    )

    print(
        f"[3] Billed Period             : {billed_period}"
    )

    # -------------------------------------------------------------
    # STRIPE SECRET KEY
    # -------------------------------------------------------------

    print("[4] Checking Stripe Secret Key...")

    stripe_secret_key = frappe.conf.get(
        "stripe_secret_key"
    )

    if not stripe_secret_key:

        print(
            "[ERROR] Stripe Secret Key is NOT configured!"
        )

        frappe.throw(
            "Stripe Secret Key is not configured."
        )

    print(
        "[5] Stripe Secret Key found."
    )

    # -------------------------------------------------------------
    # STRIPE PAYMENT LINKS API
    # -------------------------------------------------------------

    stripe_url = (
        "https://api.stripe.com/v1/payment_links"
    )

    # -------------------------------------------------------------
    # COUNTERS
    # -------------------------------------------------------------

    created = 0
    failed = 0
    batch_number = 0

    # -------------------------------------------------------------
    # BATCH SETTINGS
    # -------------------------------------------------------------

    BATCH_SIZE = 50
    MAX_WORKERS = 10

    print("\n" + "-" * 100)
    print("STARTING BATCH PROCESSING")
    print(f"Batch Size    : {BATCH_SIZE}")
    print(f"Workers       : {MAX_WORKERS}")
    print(f"Stripe API    : {stripe_url}")
    print("-" * 100)

    # =============================================================
    # KEEP PROCESSING UNTIL NO INVOICES ARE LEFT
    # =============================================================

    while True:

        batch_number += 1

        print("\n")
        print("#" * 100)
        print(
            f"BATCH {batch_number} STARTED"
        )
        print("#" * 100)

        # ---------------------------------------------------------
        # GET NEXT 50 SALES INVOICES
        #
        # IMPORTANT:
        # This DB query is executed in MAIN Frappe thread.
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Fetching next {BATCH_SIZE} Sales Invoices..."
        )

        invoices = frappe.get_all(
            "Sales Invoice",

            filters={
                "custom_billed_period": billed_period,

                # Draft invoices
                # Change to 1 if you want submitted invoices
                "docstatus": 0,

                # Do not create duplicate payment links
                "custom_payment_link": ["is", "not set"]
            },

            fields=[
                "name",
                "customer",
                "customer_name",
                "grand_total"
            ],

            order_by="creation asc",

            limit_page_length=BATCH_SIZE
        )

        print(
            f"[Batch {batch_number}] "
            f"Invoices fetched: {len(invoices)}"
        )

        # ---------------------------------------------------------
        # NO MORE INVOICES
        # ---------------------------------------------------------

        if not invoices:

            print("\n" + "=" * 100)
            print("NO MORE INVOICES FOUND")
            print("=" * 100)

            break

        print(
            f"[Batch {batch_number}] "
            f"Processing {len(invoices)} invoices..."
        )

        print(
            f"[Batch {batch_number}] "
            f"First Invoice : {invoices[0].name}"
        )

        print(
            f"[Batch {batch_number}] "
            f"Last Invoice  : {invoices[-1].name}"
        )

        batch_created = 0
        batch_failed = 0

        # =========================================================
        # FETCH ALL CUSTOMER EMAILS BEFORE THREADING
        #
        # IMPORTANT:
        # No Frappe DB access inside worker threads.
        # =========================================================

        print("\n")

        print(
            f"[Batch {batch_number}] "
            f"Loading customer emails..."
        )

        invoice_tasks = []

        for index, invoice in enumerate(
            invoices,
            start=1
        ):

            try:

                # -------------------------------------------------
                # MAIN THREAD - SAFE Frappe DB CALL
                # -------------------------------------------------

                customer_email = frappe.db.get_value(
                    "Customer",
                    invoice.customer,
                    "custom_email"
                )

                print(
                    f"[Batch {batch_number}] "
                    f"[{invoice.name}] "
                    f"Customer Email: "
                    f"{customer_email}"
                )

                # -------------------------------------------------
                # STORE EVERYTHING REQUIRED BY WORKER
                # -------------------------------------------------

                invoice_tasks.append({

                    "invoice": invoice,

                    "customer_email":
                        customer_email,

                    "index":
                        index
                })

            except Exception:

                batch_failed += 1
                failed += 1

                error_message = frappe.get_traceback()

                print(
                    f"[{invoice.name}] "
                    f"Failed to get customer email"
                )

                print(error_message)

                frappe.log_error(
                    error_message,
                    f"Customer Email Error - {invoice.name}"
                )

        # =========================================================
        # START 10 CONCURRENT STRIPE WORKERS
        # =========================================================

        print("\n")

        print(
            f"[Batch {batch_number}] "
            f"Starting {MAX_WORKERS} concurrent workers..."
        )

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            future_to_invoice = {}

            # -----------------------------------------------------
            # SUBMIT STRIPE REQUESTS
            # -----------------------------------------------------

            for task in invoice_tasks:

                invoice = task["invoice"]

                customer_email = task[
                    "customer_email"
                ]

                index = task["index"]

                print(
                    f"[Batch {batch_number}] "
                    f"Submitting "
                    f"Invoice {index}/{len(invoices)}: "
                    f"{invoice.name}"
                )

                future = executor.submit(

                    create_single_payment_link,

                    invoice,

                    customer_email,

                    stripe_secret_key,

                    stripe_url,

                    batch_number,

                    index,

                    len(invoices)
                )

                future_to_invoice[future] = invoice

                # -------------------------------------------------
                # SMALL RATE LIMITING DELAY
                # -------------------------------------------------

                time.sleep(0.05)

            # -----------------------------------------------------
            # PROCESS COMPLETED STRIPE REQUESTS
            # -----------------------------------------------------

            for future in concurrent.futures.as_completed(
                future_to_invoice
            ):

                invoice = future_to_invoice[
                    future
                ]

                try:

                    result = future.result()

                    # =================================================
                    # SUCCESS
                    # =================================================

                    if result.get("success"):

                        payment_link = result.get(
                            "payment_link"
                        )

                        payment_link_id = result.get(
                            "payment_link_id"
                        )

                        print("\n")

                        print(
                            f"[{invoice.name}] "
                            f"SUCCESS"
                        )

                        print(
                            f"[{invoice.name}] "
                            f"Payment Link ID: "
                            f"{payment_link_id}"
                        )

                        print(
                            f"[{invoice.name}] "
                            f"Payment Link: "
                            f"{payment_link}"
                        )

                        # -------------------------------------------------
                        # MAIN THREAD - SAFE Frappe DB UPDATE
                        # -------------------------------------------------

                        frappe.db.set_value(

                            "Sales Invoice",

                            invoice.name,

                            "custom_payment_link",

                            payment_link,

                            update_modified=False
                        )

                        batch_created += 1
                        created += 1

                        print(
                            f"[{invoice.name}] "
                            f"custom_payment_link updated."
                        )

                        print(
                            f"Total Created : {created}"
                        )

                    # =================================================
                    # FAILED
                    # =================================================

                    else:

                        batch_failed += 1
                        failed += 1

                        error_message = result.get(
                            "error",
                            "Unknown error"
                        )

                        print("\n")

                        print(
                            f"[{invoice.name}] "
                            f"FAILED"
                        )

                        print(
                            f"[{invoice.name}] "
                            f"Error: "
                            f"{error_message}"
                        )

                        frappe.log_error(
                            error_message,
                            f"Payment Link Error - {invoice.name}"
                        )

                except Exception:

                    batch_failed += 1
                    failed += 1

                    error_message = frappe.get_traceback()

                    print("\n")
                    print("!" * 100)

                    print(
                        f"EXCEPTION FOR INVOICE: "
                        f"{invoice.name}"
                    )

                    print("!" * 100)

                    print(error_message)

                    frappe.log_error(
                        error_message,
                        f"Payment Link Exception - {invoice.name}"
                    )

        # =========================================================
        # COMMIT AFTER EACH BATCH
        #
        # MAIN FRAPPE THREAD
        # =========================================================

        print("\n")
        print("-" * 100)

        print(
            f"BATCH {batch_number} COMPLETED"
        )

        print(
            f"Batch Size       : {len(invoices)}"
        )

        print(
            f"Batch Created    : {batch_created}"
        )

        print(
            f"Batch Failed     : {batch_failed}"
        )

        print(
            f"Total Created    : {created}"
        )

        print(
            f"Total Failed     : {failed}"
        )

        print(
            f"Committing Batch {batch_number}..."
        )

        frappe.db.commit()

        print(
            f"Batch {batch_number} "
            f"COMMITTED SUCCESSFULLY"
        )

        print("-" * 100)

    # =============================================================
    # FINAL COMMIT
    # =============================================================

    print("\n")
    print("=" * 100)

    print(
        "PAYMENT LINK CREATION COMPLETED"
    )

    print("=" * 100)

    frappe.db.commit()

    print(
        f"Billed Period : {billed_period}"
    )

    print(
        f"Total Created : {created}"
    )

    print(
        f"Total Failed  : {failed}"
    )

    print(
        f"Total Batches : {batch_number}"
    )

    print("=" * 100)

    return {

        "billed_period":
            billed_period,

        "created":
            created,

        "failed":
            failed,

        "batches":
            batch_number
    }


# =================================================================
# STRIPE PAYMENT LINK WORKER
#
# IMPORTANT:
# This function must NOT call:
#
# frappe.db.get_value()
# frappe.db.set_value()
# frappe.get_doc()
# frappe.get_all()
# frappe.db.commit()
#
# It only communicates with Stripe.
# =================================================================


def create_single_payment_link(

    invoice,

    customer_email,

    stripe_secret_key,

    stripe_url,

    batch_number,

    index,

    total

):

    max_retries = 3

    retry_delay = 1

    for attempt in range(
        1,
        max_retries + 1
    ):

        try:

            print(
                f"[Batch {batch_number}] "
                f"[{invoice.name}] "
                f"Attempt {attempt}/{max_retries}"
            )

            # -----------------------------------------------------
            # CUSTOMER
            # -----------------------------------------------------

            print(
                f"[{invoice.name}] "
                f"Customer: {invoice.customer}"
            )

            print(
                f"[{invoice.name}] "
                f"Customer Name: {invoice.customer_name}"
            )

            print(
                f"[{invoice.name}] "
                f"Customer Email: {customer_email}"
            )

            # -----------------------------------------------------
            # CALCULATE STRIPE AMOUNT
            # -----------------------------------------------------

            amount = Decimal(
                str(invoice.grand_total)
            )

            stripe_amount = int(

                (
                    amount *
                    Decimal("100")
                ).quantize(

                    Decimal("1"),

                    rounding=ROUND_HALF_UP
                )
            )

            print(
                f"[{invoice.name}] "
                f"ERPNext Amount: "
                f"{invoice.grand_total}"
            )

            print(
                f"[{invoice.name}] "
                f"Stripe Amount: "
                f"{stripe_amount}"
            )

            if stripe_amount <= 0:

                return {

                    "success":
                        False,

                    "invoice":
                        invoice.name,

                    "error":
                        (
                            f"Invalid Stripe amount: "
                            f"{stripe_amount}"
                        )
                }

            # =====================================================
            # STRIPE PAYMENT LINK PAYLOAD
            # =====================================================

            payload = {

                # -------------------------------------------------
                # LINE ITEM
                #
                # Creates the price dynamically.
                # -------------------------------------------------

                "line_items[0][price_data][product_data][name]":
                    "Go Green Service",

                "line_items[0][price_data][unit_amount]":
                    str(stripe_amount),

                "line_items[0][price_data][currency]":
                    "aed",

                "line_items[0][quantity]":
                    "1",
                    
                 "restrictions[completed_sessions][limit]":"1",   

                # -------------------------------------------------
                # PAYMENT INTENT METADATA
                # -------------------------------------------------

                "payment_intent_data[metadata][sales_invoice_no]":
                    invoice.name,

                "payment_intent_data[metadata][customer_id]":
                    invoice.customer,

                # -------------------------------------------------
                # PAYMENT LINK METADATA
                # -------------------------------------------------

                "metadata[sales_invoice_no]":
                    invoice.name,

                "metadata[customer_id]":
                    invoice.customer,

                # -------------------------------------------------
                # AFTER COMPLETION
                # -------------------------------------------------

                "after_completion[type]":
                    "hosted_confirmation"
            }

            # -----------------------------------------------------
            # OPTIONAL:
            # If you want Stripe to collect customer email,
            # uncomment this:
            #
            # "customer_creation":
            #     "always"
            #
            # Note:
            # Payment Links do not use Checkout Session's
            # customer_email parameter in the same way.
            # -----------------------------------------------------

            print(
                f"[{invoice.name}] "
                f"Stripe Payment Link payload prepared."
            )

            print(
                f"[{invoice.name}] "
                f"Sending request to Stripe..."
            )

            # =====================================================
            # STRIPE REQUEST
            # =====================================================

            response = requests.post(

                stripe_url,

                headers={

                    "Authorization":
                        f"Bearer {stripe_secret_key}",

                    "Content-Type":
                        "application/x-www-form-urlencoded",

                    # -------------------------------------------------
                    # IDEMPOTENCY KEY
                    #
                    # Same invoice = same key.
                    #
                    # If Stripe receives the request but ERPNext
                    # doesn't receive the response, retrying will
                    # not create another Payment Link.
                    # -------------------------------------------------

                    "Idempotency-Key":
                        (
                            "erpnext-payment-link-"
                            f"{invoice.name}"
                        )
                },

                data=payload,

                timeout=30
            )

            print(
                f"[{invoice.name}] "
                f"Stripe HTTP Status: "
                f"{response.status_code}"
            )

            # =====================================================
            # PARSE STRIPE RESPONSE
            # =====================================================

            try:

                data = response.json()

                print(
                    f"[{invoice.name}] "
                    f"Stripe response received."
                )

            except Exception:

                print(
                    f"[{invoice.name}] "
                    f"Stripe response is not valid JSON."
                )

                if attempt < max_retries:

                    print(
                        f"[{invoice.name}] "
                        f"Retrying in "
                        f"{retry_delay} seconds..."
                    )

                    time.sleep(
                        retry_delay
                    )

                    continue

                return {

                    "success":
                        False,

                    "invoice":
                        invoice.name,

                    "error":
                        (
                            "Invalid JSON response from Stripe: "
                            f"{response.text[:500]}"
                        )
                }

            # =====================================================
            # STRIPE ERROR
            # =====================================================

            if response.status_code >= 400:

                error_data = data.get(
                    "error",
                    {}
                )

                error_type = error_data.get(
                    "type",
                    "unknown"
                )

                error_message = error_data.get(
                    "message",
                    "Unknown Stripe error"
                )

                print(
                    f"[{invoice.name}] "
                    f"Stripe Error Type: "
                    f"{error_type}"
                )

                print(
                    f"[{invoice.name}] "
                    f"Stripe Error Message: "
                    f"{error_message}"
                )

                # -------------------------------------------------
                # RATE LIMIT
                # -------------------------------------------------

                if (

                    error_type ==
                    "rate_limit_error"

                    and

                    attempt <
                    max_retries

                ):

                    wait_time = (
                        retry_delay * 2
                    )

                    print(
                        f"[{invoice.name}] "
                        f"Rate limit reached."
                    )

                    print(
                        f"[{invoice.name}] "
                        f"Retrying in "
                        f"{wait_time} seconds..."
                    )

                    time.sleep(
                        wait_time
                    )

                    continue

                # -------------------------------------------------
                # TEMPORARY STRIPE ERROR
                # -------------------------------------------------

                if (

                    error_type in [

                        "api_error",

                        "api_connection_error"

                    ]

                    and

                    attempt <
                    max_retries

                ):

                    print(
                        f"[{invoice.name}] "
                        f"Temporary Stripe error."
                    )

                    print(
                        f"[{invoice.name}] "
                        f"Retrying in "
                        f"{retry_delay} seconds..."
                    )

                    time.sleep(
                        retry_delay
                    )

                    continue

                # -------------------------------------------------
                # PERMANENT ERROR
                # -------------------------------------------------

                return {

                    "success":
                        False,

                    "invoice":
                        invoice.name,

                    "error":
                        (
                            f"Stripe Error "
                            f"({error_type}): "
                            f"{error_message}"
                        )
                }

            # =====================================================
            # PAYMENT LINK CREATED
            # =====================================================

            payment_link_id = data.get(
                "id"
            )

            print(
                f"[{invoice.name}] "
                f"Payment Link ID: "
                f"{payment_link_id}"
            )

            # =====================================================
            # GET PAYMENT LINK URL
            # =====================================================

            payment_link = data.get(
                "url"
            )

            print(
                f"[{invoice.name}] "
                f"Payment Link URL: "
                f"{payment_link}"
            )

            # =====================================================
            # VALIDATE PAYMENT LINK
            # =====================================================

            if not payment_link:

                return {

                    "success":
                        False,

                    "invoice":
                        invoice.name,

                    "error":
                        (
                            "Payment link URL missing "
                            "from Stripe response. "
                            f"Payment Link ID: "
                            f"{payment_link_id}"
                        )
                }

            # =====================================================
            # SUCCESS
            # =====================================================

            print(
                f"[{invoice.name}] "
                f"Stripe Payment Link "
                f"created successfully."
            )

            return {

                "success":
                    True,

                "invoice":
                    invoice.name,

                "payment_link":
                    payment_link,

                "payment_link_id":
                    payment_link_id
            }

        # =========================================================
        # TIMEOUT
        # =========================================================

        except requests.exceptions.Timeout:

            print(
                f"[{invoice.name}] "
                f"Stripe request timeout."
            )

            if attempt < max_retries:

                print(
                    f"[{invoice.name}] "
                    f"Retrying in "
                    f"{retry_delay} seconds..."
                )

                time.sleep(
                    retry_delay
                )

                continue

            return {

                "success":
                    False,

                "invoice":
                    invoice.name,

                "error":
                    (
                        f"Stripe request timeout "
                        f"after {max_retries} attempts"
                    )
            }

        # =========================================================
        # NETWORK ERROR
        # =========================================================

        except requests.exceptions.RequestException as e:

            print(
                f"[{invoice.name}] "
                f"Network error: "
                f"{str(e)}"
            )

            if attempt < max_retries:

                print(
                    f"[{invoice.name}] "
                    f"Retrying in "
                    f"{retry_delay} seconds..."
                )

                time.sleep(
                    retry_delay
                )

                continue

            return {

                "success":
                    False,

                "invoice":
                    invoice.name,

                "error":
                    (
                        f"Network error: "
                        f"{str(e)}"
                    )
            }

        # =========================================================
        # UNEXPECTED ERROR
        # =========================================================

        except Exception as e:

            print(
                f"[{invoice.name}] "
                f"Unexpected error: "
                f"{str(e)}"
            )

            return {

                "success":
                    False,

                "invoice":
                    invoice.name,

                "error":
                    (
                        f"Unexpected error: "
                        f"{str(e)}"
                    )
            }

    # =============================================================
    # MAX RETRIES EXHAUSTED
    # =============================================================

    return {

        "success":
            False,

        "invoice":
            invoice.name,

        "error":
            (
                f"Failed after "
                f"{max_retries} attempts"
            )
    }




import frappe
from frappe.utils import today


@frappe.whitelist(allow_guest=True)
def payment_stripe_webhook():

    original_user = frappe.session.user

    try:

        # -----------------------------------------
        # Get Stripe Payload
        # -----------------------------------------

        payload = frappe.request.get_json()

        if not payload:
            frappe.throw("Empty Stripe payload")

        event_type = payload.get("type")

        data = payload.get("data") or {}

        stripe_data = data.get("object") or {}

        # -----------------------------------------
        # Only Process Successful Payment Intent
        # -----------------------------------------

        if event_type != "payment_intent.succeeded":

            return {
                "success": True,
                "message": f"Event {event_type} ignored"
            }

        # -----------------------------------------
        # Stripe Payment Intent ID
        # -----------------------------------------

        stripe_payment_id = stripe_data.get("id")

        if not stripe_payment_id:

            frappe.throw(
                "Stripe Payment Intent ID not found"
            )

        # -----------------------------------------
        # Check Payment Status
        # -----------------------------------------

        if stripe_data.get("status") != "succeeded":

            frappe.throw(
                "Stripe payment is not successful"
            )

        # -----------------------------------------
        # Get Metadata
        # -----------------------------------------

        metadata = stripe_data.get("metadata") or {}

        invoice_name = metadata.get(
            "sales_invoice_no"
        )

        if not invoice_name:

            frappe.throw(
                "Sales Invoice number not found in Stripe metadata"
            )

        # -----------------------------------------
        # Get Sales Invoice
        # -----------------------------------------

        if not frappe.db.exists(
            "Sales Invoice",
            invoice_name
        ):

            frappe.throw(
                f"Sales Invoice {invoice_name} does not exist"
            )

        invoice = frappe.get_doc(
            "Sales Invoice",
            invoice_name
        )

        # -----------------------------------------
        # Check Invoice Submitted
        # -----------------------------------------

        if invoice.docstatus != 1:

            frappe.throw(
                f"Sales Invoice {invoice_name} is not submitted"
            )

        # -----------------------------------------
        # Customer
        # -----------------------------------------

        customer = invoice.customer

        company = invoice.company

        # -----------------------------------------
        # Payment Amount
        # -----------------------------------------

        stripe_amount = (
            stripe_data.get("amount_received")
            or stripe_data.get("amount")
            or 0
        )

        # -----------------------------------------
        # Stripe Amount is in smallest unit
        #
        # 15000 = AED 150.00
        # -----------------------------------------

        payment_amount = float(stripe_amount) / 100

        if payment_amount <= 0:

            frappe.throw(
                "Stripe payment amount is zero"
            )

        # -----------------------------------------
        # Currency Check
        # -----------------------------------------

        stripe_currency = (
            stripe_data.get("currency") or ""
        ).upper()

        invoice_currency = (
            invoice.currency or ""
        ).upper()

        if stripe_currency != invoice_currency:

            frappe.throw(
                f"Currency mismatch. "
                f"Stripe: {stripe_currency}, "
                f"Invoice: {invoice_currency}"
            )

        # -----------------------------------------
        # Check Duplicate Payment
        # -----------------------------------------

        existing_payment = frappe.db.exists(
            "Payment Entry",
            {
                "reference_no": stripe_payment_id
            }
        )

        if existing_payment:

            return {
                "success": True,
                "message": "Payment Entry already exists",
                "payment_entry": existing_payment,
                "stripe_payment_id": stripe_payment_id
            }

        # -----------------------------------------
        # Check Outstanding Amount
        # -----------------------------------------

        outstanding_amount = float(
            invoice.outstanding_amount or 0
        )

        if outstanding_amount <= 0:

            return {
                "success": True,
                "message": "Invoice is already fully paid",
                "sales_invoice": invoice.name,
                "outstanding_amount": outstanding_amount
            }

        # -----------------------------------------
        # Do not allocate more than outstanding
        # -----------------------------------------

        if payment_amount > outstanding_amount:

            payment_amount = outstanding_amount

        # -----------------------------------------
        # IMPORTANT
        #
        # Webhook is called by Guest.
        # Switch to Administrator before
        # creating/submitting Payment Entry.
        # -----------------------------------------

        frappe.set_user("Administrator")

        # -----------------------------------------
        # Create Payment Entry
        # -----------------------------------------

        payment = frappe.get_doc({

            "doctype": "Payment Entry",

            "payment_type": "Receive",

            "company": company,

            "party_type": "Customer",

            "party": customer,

            "mode_of_payment": "Stripe",

            "paid_amount": payment_amount,

            "received_amount": payment_amount,

            "reference_no": stripe_payment_id,

            "reference_date": today(),

            "references": [
                {
                    "reference_doctype": "Sales Invoice",

                    "reference_name": invoice.name,

                    "allocated_amount": payment_amount
                }
            ]
        })

        # -----------------------------------------
        # Exchange Rate
        # -----------------------------------------

        payment.target_exchange_rate = 1

        payment.source_exchange_rate = 1

        # -----------------------------------------
        # Paid To Account
        # -----------------------------------------

        payment.paid_to = (
            "Bank of Baroda- Go Green - GG"
        )

        # -----------------------------------------
        # Paid From Account
        # -----------------------------------------

        payment.paid_from = invoice.debit_to

        # -----------------------------------------
        # Insert Payment
        # -----------------------------------------

        payment.insert(
            ignore_permissions=True
        )

        # -----------------------------------------
        # Submit Payment
        # -----------------------------------------

        payment.submit()

        # -----------------------------------------
        # Commit
        # -----------------------------------------

        frappe.db.commit()

        # -----------------------------------------
        # Response
        # -----------------------------------------

        return {

            "success": True,

            "message":
                "Payment Entry created successfully",

            "payment_entry":
                payment.name,

            "sales_invoice":
                invoice.name,

            "customer":
                customer,

            "amount":
                payment_amount,

            "currency":
                stripe_currency,

            "mode_of_payment":
                "Stripe",

            "paid_to":
                payment.paid_to,

            "stripe_payment_id":
                stripe_payment_id
        }

    except Exception as e:

        # -----------------------------------------
        # Rollback
        # -----------------------------------------

        frappe.db.rollback()

        # -----------------------------------------
        # Log Full Error
        # -----------------------------------------

        error = frappe.get_traceback()

        frappe.log_error(
            error,
            "Stripe Payment Entry Error"
        )

        # -----------------------------------------
        # Return Error
        # -----------------------------------------

        return {

            "success": False,

            "error": str(e),

            "traceback": error
        }

    finally:

        # -----------------------------------------
        # Restore Original User
        # -----------------------------------------

        frappe.set_user(original_user)
        
import frappe


@frappe.whitelist(allow_guest=True)
def get_towers_by_greatgrandparent(greatgrandparent_name):

    if not greatgrandparent_name:
        return []

    towers = frappe.get_all(
        "Tower",
        filters={
            "greatgrandparent_name": greatgrandparent_name
        },
        fields=["name"],
        order_by="name asc"
    )

    return [tower.name for tower in towers]
    


import frappe

from frappe.utils import (
    getdate
)

@frappe.whitelist(allow_guest=True)
def old_create_partial_invoice_and_payment(customer_name):
    """
    Create partial Sales Invoice and Payment Entry
    for a customer created from the 105 AED Customer Web Form.

    Guest user -> temporarily switch to Administrator
    so Sales Invoice and Payment Entry can be created/submitted.
    """

    # ---------------------------------------------------------
    # SAVE CURRENT USER
    # ---------------------------------------------------------

    original_user = frappe.session.user

    try:

        # ---------------------------------------------------------
        # SWITCH TO ADMINISTRATOR
        # ---------------------------------------------------------

        frappe.set_user("Administrator")

        print(
            "Original User:",
            original_user
        )

        print(
            "Current User:",
            frappe.session.user
        )

        # ---------------------------------------------------------
        # GET CUSTOMER
        # ---------------------------------------------------------

        if not customer_name:
            frappe.throw(
                "Customer name is required"
            )

        customer = frappe.get_doc(
            "Customer",
            customer_name
        )

        # ---------------------------------------------------------
        # GET MONTHLY RATE
        # ---------------------------------------------------------

        monthly_rate = float(
            customer.get("custom_rate") or 0
        )

        if monthly_rate <= 0:
            frappe.throw(
                "Customer Rate must be greater than 0"
            )

        monthly_rate = round(
            monthly_rate,
            2
        )

        # ---------------------------------------------------------
        # GET PARTIAL START DATE
        # ---------------------------------------------------------

        partial_start_date = customer.get(
            "custom_partial_start_date"
        )

        if not partial_start_date:
            frappe.throw(
                "Partial Start Date is required"
            )

        partial_start_date = getdate(
            partial_start_date
        )

        # ---------------------------------------------------------
        # GET START DAY
        # ---------------------------------------------------------

        start_day = partial_start_date.day

        # ---------------------------------------------------------
        # CALCULATE PARTIAL INVOICE
        # ---------------------------------------------------------

        if 1 <= start_day <= 9:

            billing_divisor = 1
            billing_period = "Full"
            invoice_amount = monthly_rate

        elif 10 <= start_day <= 20:

            billing_divisor = 2
            billing_period = "Half"
            invoice_amount = monthly_rate / 2

        elif 21 <= start_day <= 25:

            billing_divisor = 3
            billing_period = "One Third"
            invoice_amount = monthly_rate / 3

        else:

            frappe.throw(
                "Partial Start Date from 26th to 31st "
                "is not currently supported."
            )

        invoice_amount = round(
            invoice_amount,
            2
        )

        # ---------------------------------------------------------
        # GET GREAT GRANDPARENT
        # ---------------------------------------------------------

        greatgrandparent_name = customer.get(
            "custom_greatgrandparent_name"
        )

        # ---------------------------------------------------------
        # INCOME ACCOUNT
        # ---------------------------------------------------------

        income_account_map = {

            "Downtown":
                "Sales-Downtown - GG",
                
	     "Golden Miles":
		"Sales-Golden Miles - GG",

	      "Shoreline Apartments":
		"Sales-Shoreline Apartments - GG",


            "Dubai Hills":
                "Sales-Dubai Hills - GG",

            "JLT":
                "Sales-JLT - GG",
                
            "Dubai Marina":
                 "Sales-Dubai Marina - GG",
                        
             "The Greens&Views":
                   "Sales-Greens Car Wash - GG",

            "Palm Jumeirah":
                "Sales-Palm Jumeirah - GG",

            "Creek Harbour":
                "Sales-Creek Harbour - GG"
        }

        income_account = income_account_map.get(
            greatgrandparent_name,
            "Temporary Opening - GG"
        )

        # ---------------------------------------------------------
        # PREVENT DUPLICATE INVOICE
        # ---------------------------------------------------------

        existing_invoice = frappe.db.exists(
            "Sales Invoice",
            {
                "customer": customer.name,
                "posting_date": partial_start_date,
                "custom_partial_start_date":
                    partial_start_date
            }
        )

        if existing_invoice:

            frappe.throw(
                f"Sales Invoice {existing_invoice} already exists "
                f"for this customer and start date."
            )

        # ---------------------------------------------------------
        # CREATE SALES INVOICE
        # ---------------------------------------------------------

        invoice = frappe.new_doc(
            "Sales Invoice"
        )

        invoice.customer = customer.name
        invoice.disable_rounded_total=1

        invoice.posting_date = (
            partial_start_date
        )

        invoice.due_date = (
            partial_start_date
        )

        # ---------------------------------------------------------
        # CUSTOM PARTIAL START DATE
        # ---------------------------------------------------------

        if invoice.meta.has_field(
            "custom_partial_start_date"
        ):

            invoice.custom_partial_start_date = (
                partial_start_date
            )

        # ---------------------------------------------------------
        # ITEM
        # ---------------------------------------------------------

        invoice.append(
            "items",
            {
                "item_code":
                    "Go Green service",

                "qty":
                    1,

                "rate":
                    invoice_amount,

                "income_account":
                    income_account
            }
        )

        # ---------------------------------------------------------
        # VAT 5% INCLUDED
        # ---------------------------------------------------------

        invoice.append(
            "taxes",
            {
                "charge_type":
                    "On Net Total",

                "account_head":
                    "VAT 5% - GG",

                "description":
                    "VAT 5% Included",

                "rate":
                    5,

                "included_in_print_rate":
                    1
            }
        )

        # ---------------------------------------------------------
        # INSERT INVOICE
        # ---------------------------------------------------------

        invoice.insert(
            ignore_permissions=True
        )

        # ---------------------------------------------------------
        # SUBMIT INVOICE
        # ---------------------------------------------------------

        invoice.flags.ignore_permissions = True

        invoice.submit()

        print(
            "Sales Invoice Submitted:",
            invoice.name
        )

        # ---------------------------------------------------------
        # CREATE PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry = frappe.new_doc(
            "Payment Entry"
        )

        payment_entry.payment_type = "Receive"

        payment_entry.party_type = "Customer"

        payment_entry.party = customer.name
        payment_entry.mode_of_payment = "Stripe"

        payment_entry.posting_date = (
            partial_start_date
        )

        # ---------------------------------------------------------
        # FULL MONTHLY PAYMENT
        # ---------------------------------------------------------

        payment_entry.paid_amount = (
            monthly_rate
        )

        payment_entry.received_amount = (
            monthly_rate
        )

        # ---------------------------------------------------------
        # BANK ACCOUNT
        # ---------------------------------------------------------

        payment_entry.paid_to = (
            "Bank of Baroda- Go Green - GG"
        )

        # ---------------------------------------------------------
        # PAYMENT REFERENCE
        # ---------------------------------------------------------

        if payment_entry.meta.has_field(
            "reference_no"
        ):

            payment_entry.reference_no = (
                f"PARTIAL-{invoice.name}"
            )

        if payment_entry.meta.has_field(
            "reference_date"
        ):

            payment_entry.reference_date = (
                partial_start_date
            )

        # ---------------------------------------------------------
        # ALLOCATED AMOUNT
        # ---------------------------------------------------------

        allocated_amount = min(
            monthly_rate,
            invoice.outstanding_amount
        )

        allocated_amount = round(
            allocated_amount,
            2
        )

        # ---------------------------------------------------------
        # PAYMENT ENTRY REFERENCE
        # ---------------------------------------------------------

        payment_entry.append(
            "references",
            {
                "reference_doctype":
                    "Sales Invoice",

                "reference_name":
                    invoice.name,

                "total_amount":
                    invoice.grand_total,

                "outstanding_amount":
                    invoice.outstanding_amount,

                "allocated_amount":
                    allocated_amount
            }
        )

        # ---------------------------------------------------------
        # INSERT PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry.insert(
            ignore_permissions=True
        )

        # ---------------------------------------------------------
        # SUBMIT PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry.flags.ignore_permissions = True

        payment_entry.save()

        print(
            "Payment Entry Submitted:",
            payment_entry.name
        )

        # ---------------------------------------------------------
        # UNALLOCATED AMOUNT
        # ---------------------------------------------------------

        expected_unallocated = round(
            monthly_rate - allocated_amount,
            2
        )

        # ---------------------------------------------------------
        # COMMIT
        # ---------------------------------------------------------

        frappe.db.commit()

        # ---------------------------------------------------------
        # RETURN RESULT
        # ---------------------------------------------------------

        return {

            "success":
                True,

            "customer":
                customer.name,

            "partial_start_date":
                str(partial_start_date),

            "partial_start_day":
                start_day,

            "billing_period":
                billing_period,

            "billing_divisor":
                billing_divisor,

            "monthly_rate":
                monthly_rate,

            "vat_inclusive":
                True,

            "vat_rate":
                5,

            "invoice_gross_amount":
                invoice_amount,

            "invoice_net_amount":
                invoice.net_total,

            "invoice_vat_amount":
                invoice.total_taxes_and_charges,

            "sales_invoice_grand_total":
                invoice.grand_total,

            "payment_entry_amount":
                monthly_rate,

            "allocated_amount":
                allocated_amount,

            "unallocated_amount":
                expected_unallocated,

            "sales_invoice":
                invoice.name,

            "payment_entry":
                payment_entry.name
        }

    except Exception:

        frappe.db.rollback()

        frappe.log_error(
            frappe.get_traceback(),
            "Partial Invoice and Payment Creation"
        )

        raise

    finally:

        # ---------------------------------------------------------
        # RESTORE ORIGINAL USER
        # ---------------------------------------------------------

        frappe.set_user(
            original_user
        )
        

import frappe
from frappe.utils import getdate, today


@frappe.whitelist()
def old_create_payment_collections_from_sales_invoices(
    from_date,
    to_date=None
):
    """
    Start background process to create Payment Collection
    documents from Sales Invoices.

    Process:

    1. Fetch Sales Invoices between from_date and to_date.
    2. Fetch customer mobile number from Customer master.
    3. Group invoices by unique custom_new_mobile_no.
    4. Create one Payment Collection per mobile number.
    5. Add all related Sales Invoices into child table.

    Example:

        Jyoti 123 -> +971111111
        Jyoti 234 -> +971111111
        Jyoti 456 -> +971111111

    Creates ONE Payment Collection:

        Mobile No = +971111111

    With 3 child rows.
    """

    # ---------------------------------------------------------
    # VALIDATION
    # ---------------------------------------------------------

    if not from_date:
        frappe.throw("From Date is required.")

    from_date = getdate(from_date)

    if to_date:
        to_date = getdate(to_date)
    else:
        to_date = getdate(today())

    if from_date > to_date:
        frappe.throw("From Date cannot be greater than To Date.")

    # ---------------------------------------------------------
    # START BACKGROUND JOB
    # ---------------------------------------------------------

    frappe.enqueue(
        "gogreen.api.create_payment_collections_background",
        queue="long",
        timeout=3600,
        from_date=from_date,
        to_date=to_date
    )

    return {
        "success": True,
        "message": (
            f"Payment Collection creation started "
            f"from {from_date} to {to_date}."
        )
    }


def old_create_payment_collections_background(
    from_date,
    to_date
):
    """
    Create / update Payment Collection documents grouped by
    unique custom_new_mobile_no.

    Monthly logic:

    1. One Payment Collection per:
           mobile_number + from_date

    2. If the Payment Collection already exists:
           - Do NOT create another Payment Collection.
           - Check existing child invoices.
           - Add only new invoices.

    3. If a Sales Invoice already exists in ANY
       Payment Collection:
           - Do NOT add it again.

    4. If a new Sales Invoice is found during a rerun:
           - Add it to the existing Payment Collection.

    Child table:
        sales_invoice_collection

    Child fields:
        customer_name
        sales_invoice
        amount

    Master fields:
        mobile_number
        from_date
        to_date
        total_amount

    Amount:
        outstanding_amount
    """

    frappe.set_user("Administrator")

    # ---------------------------------------------------------
    # LOG
    # ---------------------------------------------------------

    frappe.logger("payment_collection").info(
        f"Payment Collection process started: "
        f"{from_date} to {to_date}"
    )

    # ---------------------------------------------------------
    # FETCH SALES INVOICES
    # ---------------------------------------------------------

    sales_invoices = frappe.get_all(
        "Sales Invoice",
        filters={
            "posting_date": ["between", [from_date, to_date]],
            "docstatus": 1,
            "outstanding_amount": [">", 0]
        },
        fields=[
            "name",
            "customer",
            "customer_name",
            "posting_date",
            "grand_total",
            "outstanding_amount"
        ],
        order_by="posting_date asc, name asc"
    )

    total_invoices = len(sales_invoices)

    frappe.logger("payment_collection").info(
        f"Total Sales Invoices found: {total_invoices}"
    )

    if not sales_invoices:

        frappe.logger("payment_collection").info(
            "No Sales Invoices found."
        )

        return

    # ---------------------------------------------------------
    # GET ALL SALES INVOICES ALREADY USED
    # ---------------------------------------------------------
    #
    # This checks the child table of ALL Payment Collections.
    #
    # If SI-00001 is already present in any Payment Collection,
    # it will not be added again.
    #
    # ---------------------------------------------------------

    existing_invoice_rows = frappe.get_all(
        "Sales Invoice Collection",
        filters={
            "sales_invoice": ["is", "set"]
        },
        fields=[
            "sales_invoice"
        ]
    )

    already_processed_invoices = set()

    for row in existing_invoice_rows:

        if row.sales_invoice:

            already_processed_invoices.add(
                row.sales_invoice
            )

    frappe.logger(
        "payment_collection"
    ).info(
        f"Already processed Sales Invoices: "
        f"{len(already_processed_invoices)}"
    )

    # ---------------------------------------------------------
    # GET UNIQUE CUSTOMER NAMES
    # ---------------------------------------------------------

    customer_names = list(
        set(
            invoice.customer
            for invoice in sales_invoices
            if invoice.customer
        )
    )

    # ---------------------------------------------------------
    # CUSTOMER → MOBILE MAP
    # ---------------------------------------------------------

    customer_mobile_map = {}

    batch_size = 500

    for start in range(
        0,
        len(customer_names),
        batch_size
    ):

        batch = customer_names[
            start:start + batch_size
        ]

        customers = frappe.get_all(
            "Customer",
            filters={
                "name": ["in", batch]
            },
            fields=[
                "name",
                "custom_new_mobile_no"
            ]
        )

        for customer in customers:

            mobile_no = customer.custom_new_mobile_no

            if mobile_no:
                mobile_no = str(
                    mobile_no
                ).strip()

            customer_mobile_map[
                customer.name
            ] = mobile_no

    # ---------------------------------------------------------
    # GROUP INVOICES BY MOBILE NUMBER
    # ---------------------------------------------------------

    invoices_by_mobile = {}

    skipped_no_mobile = 0
    skipped_already_processed = 0

    for invoice in sales_invoices:

        # -----------------------------------------------------
        # CHECK GLOBAL DUPLICATE
        # -----------------------------------------------------
        #
        # If this invoice is already in ANY Payment Collection,
        # don't process it again.
        #
        # -----------------------------------------------------

        if invoice.name in already_processed_invoices:

            skipped_already_processed += 1

            frappe.logger(
                "payment_collection"
            ).info(
                f"Skipping already processed invoice: "
                f"{invoice.name}"
            )

            continue

        # -----------------------------------------------------
        # GET CUSTOMER
        # -----------------------------------------------------

        customer = invoice.customer

        mobile_no = customer_mobile_map.get(
            customer
        )

        # -----------------------------------------------------
        # NO MOBILE NUMBER
        # -----------------------------------------------------

        if not mobile_no:

            skipped_no_mobile += 1

            frappe.logger(
                "payment_collection"
            ).warning(
                f"Skipping {invoice.name}. "
                f"Customer {customer} has no "
                f"custom_new_mobile_no."
            )

            continue

        # -----------------------------------------------------
        # CREATE MOBILE GROUP
        # -----------------------------------------------------

        if mobile_no not in invoices_by_mobile:

            invoices_by_mobile[
                mobile_no
            ] = []

        # -----------------------------------------------------
        # ADD INVOICE TO MOBILE GROUP
        # -----------------------------------------------------

        invoices_by_mobile[
            mobile_no
        ].append(invoice)

    # ---------------------------------------------------------
    # CREATE / UPDATE PAYMENT COLLECTIONS
    # ---------------------------------------------------------

    created_count = 0
    updated_count = 0
    skipped_collection_count = 0
    added_invoice_count = 0

    for mobile_no, invoices in invoices_by_mobile.items():

        try:

            # =================================================
            # CHECK EXISTING PAYMENT COLLECTION
            # =================================================
            #
            # IMPORTANT:
            #
            # Use mobile_number, NOT mobile_no.
            #
            # Both mobile_number AND from_date must match.
            #
            # Example:
            #
            # PAY-2026-09-00001
            # mobile_number = +971111111
            # from_date = 2026-09-01
            #
            # Running September again:
            # -> existing collection found
            #
            # Running October:
            # -> no collection found
            # -> create new collection
            #
            # =================================================

            existing_payment_collection = (
                frappe.db.get_value(
                    "Payment Collection",
                    {
                        "mobile_number": mobile_no,
                        "from_date": from_date
                    },
                    "name",
                    order_by="creation desc"
                )
            )

            # =================================================
            # EXISTING PAYMENT COLLECTION
            # =================================================

            if existing_payment_collection:

                payment_collection = frappe.get_doc(
                    "Payment Collection",
                    existing_payment_collection
                )

                frappe.logger(
                    "payment_collection"
                ).info(
                    f"Existing Payment Collection found: "
                    f"{payment_collection.name} "
                    f"for mobile {mobile_no} "
                    f"and from_date {from_date}"
                )

                # -------------------------------------------------
                # GET INVOICES ALREADY INSIDE THIS COLLECTION
                # -------------------------------------------------

                existing_child_invoices = set()

                for row in (
                    payment_collection
                    .sales_invoice_collection
                ):

                    if row.sales_invoice:

                        existing_child_invoices.add(
                            row.sales_invoice
                        )

                # -------------------------------------------------
                # CALCULATE EXISTING TOTAL
                # -------------------------------------------------

                total_amount = 0

                for row in (
                    payment_collection
                    .sales_invoice_collection
                ):

                    total_amount += (
                        row.amount or 0
                    )

                new_invoice_added = False

                # -------------------------------------------------
                # ADD ONLY NEW INVOICES
                # -------------------------------------------------

                for invoice in invoices:

                    # ---------------------------------------------
                    # ALREADY IN THIS PAYMENT COLLECTION
                    # ---------------------------------------------

                    if invoice.name in existing_child_invoices:

                        frappe.logger(
                            "payment_collection"
                        ).info(
                            f"Invoice {invoice.name} "
                            f"already exists in "
                            f"{payment_collection.name}. "
                            f"Skipping."
                        )

                        continue

                    # ---------------------------------------------
                    # GLOBAL DUPLICATE CHECK
                    # ---------------------------------------------
                    #
                    # This protects against an invoice already
                    # being present in another Payment Collection.
                    #
                    # ---------------------------------------------

                    if invoice.name in already_processed_invoices:

                        frappe.logger(
                            "payment_collection"
                        ).info(
                            f"Invoice {invoice.name} "
                            f"already exists in another "
                            f"Payment Collection. "
                            f"Skipping."
                        )

                        continue

                    # ---------------------------------------------
                    # APPEND NEW CHILD ROW
                    # ---------------------------------------------

                    row = payment_collection.append(
                        "sales_invoice_collection",
                        {}
                    )

                    # ---------------------------------------------
                    # CUSTOMER NAME
                    # ---------------------------------------------

                    row.customer_name = (
                        invoice.customer_name
                        or invoice.customer
                    )

                    # ---------------------------------------------
                    # SALES INVOICE
                    # ---------------------------------------------

                    row.sales_invoice = (
                        invoice.name
                    )

                    # ---------------------------------------------
                    # AMOUNT
                    # ---------------------------------------------
                    #
                    # Using outstanding amount.
                    #
                    # ---------------------------------------------

                    amount = (
                        invoice.outstanding_amount
                        or 0
                    )

                    row.amount = amount

                    # ---------------------------------------------
                    # UPDATE TOTAL
                    # ---------------------------------------------

                    total_amount += amount

                    # ---------------------------------------------
                    # UPDATE DUPLICATE SETS
                    # ---------------------------------------------

                    existing_child_invoices.add(
                        invoice.name
                    )

                    already_processed_invoices.add(
                        invoice.name
                    )

                    new_invoice_added = True

                    added_invoice_count += 1

                    frappe.logger(
                        "payment_collection"
                    ).info(
                        f"Added new invoice "
                        f"{invoice.name} "
                        f"to {payment_collection.name}. "
                        f"Amount: {amount}"
                    )

                # -------------------------------------------------
                # SAVE ONLY IF NEW INVOICE WAS ADDED
                # -------------------------------------------------

                if new_invoice_added:

                    payment_collection.total_amount = (
                        total_amount
                    )

                    payment_collection.save(
                        ignore_permissions=True
                    )

                    updated_count += 1

                    frappe.logger(
                        "payment_collection"
                    ).info(
                        f"Updated Payment Collection "
                        f"{payment_collection.name}. "
                        f"New Total Amount: "
                        f"{total_amount}"
                    )

                else:

                    skipped_collection_count += 1

                    frappe.logger(
                        "payment_collection"
                    ).info(
                        f"No new invoices found for "
                        f"{payment_collection.name}. "
                        f"No changes made."
                    )

            # =================================================
            # NO EXISTING PAYMENT COLLECTION
            # =================================================

            else:

                # -------------------------------------------------
                # CREATE NEW PAYMENT COLLECTION
                # -------------------------------------------------

                payment_collection = frappe.new_doc(
                    "Payment Collection"
                )

                # -------------------------------------------------
                # MOBILE NUMBER
                # -------------------------------------------------

                payment_collection.mobile_number = (
                    mobile_no
                )

                # -------------------------------------------------
                # DATE RANGE
                # -------------------------------------------------

                payment_collection.from_date = (
                    from_date
                )

                if hasattr(
                    payment_collection,
                    "to_date"
                ):

                    payment_collection.to_date = (
                        to_date
                    )

                # -------------------------------------------------
                # TOTAL AMOUNT
                # -------------------------------------------------

                total_amount = 0

                # -------------------------------------------------
                # ADD CHILD ROWS
                # -------------------------------------------------

                new_invoice_count = 0

                for invoice in invoices:

                    # ---------------------------------------------
                    # GLOBAL DUPLICATE CHECK
                    # ---------------------------------------------

                    if invoice.name in already_processed_invoices:

                        frappe.logger(
                            "payment_collection"
                        ).info(
                            f"Invoice {invoice.name} "
                            f"already exists in another "
                            f"Payment Collection. "
                            f"Skipping."
                        )

                        continue

                    # ---------------------------------------------
                    # ADD CHILD ROW
                    # ---------------------------------------------

                    row = payment_collection.append(
                        "sales_invoice_collection",
                        {}
                    )

                    # Customer
                    row.customer_name = (
                        invoice.customer_name
                        or invoice.customer
                    )

                    # Sales Invoice
                    row.sales_invoice = (
                        invoice.name
                    )

                    # Amount
                    amount = (
                        invoice.outstanding_amount
                        or 0
                    )

                    row.amount = amount

                    # Update total
                    total_amount += amount

                    # Update duplicate set
                    already_processed_invoices.add(
                        invoice.name
                    )

                    new_invoice_count += 1
                    added_invoice_count += 1

                # -------------------------------------------------
                # ONLY CREATE IF THERE ARE NEW INVOICES
                # -------------------------------------------------

                if new_invoice_count > 0:

                    payment_collection.total_amount = (
                        total_amount
                    )

                    # -------------------------------------------------
                    # INSERT
                    # -------------------------------------------------

                    payment_collection.insert(
                        ignore_permissions=True
                    )

                    created_count += 1

                    frappe.logger(
                        "payment_collection"
                    ).info(
                        f"Created Payment Collection "
                        f"{payment_collection.name} "
                        f"for mobile {mobile_no}. "
                        f"From Date: {from_date}. "
                        f"Invoices: {new_invoice_count}. "
                        f"Total Amount: {total_amount}"
                    )

                else:

                    frappe.logger(
                        "payment_collection"
                    ).info(
                        f"No new invoices available "
                        f"for mobile {mobile_no}. "
                        f"Payment Collection not created."
                    )

        except Exception:

            frappe.log_error(
                frappe.get_traceback(),
                f"Payment Collection Error - {mobile_no}"
            )

    # ---------------------------------------------------------
    # FINAL LOG
    # ---------------------------------------------------------

    frappe.logger(
        "payment_collection"
    ).info(
        f"""
        Payment Collection process completed.

        Date Range:
            {from_date} to {to_date}

        Total Sales Invoices:
            {total_invoices}

        Unique Mobile Numbers:
            {len(invoices_by_mobile)}

        Payment Collections Created:
            {created_count}

        Payment Collections Updated:
            {updated_count}

        Payment Collections With No New Invoices:
            {skipped_collection_count}

        New Invoice Rows Added:
            {added_invoice_count}

        Already Processed Invoices:
            {skipped_already_processed}

        Invoices without Mobile:
            {skipped_no_mobile}
        """
    )

    # ---------------------------------------------------------
    # COMMIT
    # ---------------------------------------------------------

    frappe.db.commit()
    
@frappe.whitelist()
def old_create_stripe_payment_links_for_payment_collections(
    from_date,
    to_date=None
):
    """
    Create Stripe Payment Links for Payment Collections
    between from_date and to_date.

    One Stripe Payment Link is created per Payment Collection.

    Example:

        Payment Collection:
            PAY-2026-09-00001

        Total Amount:
            450 AED

        Stripe Metadata:
            payment_collection = PAY-2026-09-00001
    """

    import concurrent.futures
    import time

    # -------------------------------------------------------------
    # VALIDATE DATES
    # -------------------------------------------------------------

    if not from_date:
        frappe.throw("From Date is required.")

    from_date = frappe.utils.getdate(from_date)

    if to_date:
        to_date = frappe.utils.getdate(to_date)
    else:
        to_date = from_date

    if from_date > to_date:
        frappe.throw(
            "From Date cannot be greater than To Date."
        )

    # -------------------------------------------------------------
    # START LOG
    # -------------------------------------------------------------

    print("\n" + "=" * 100)
    print("STARTING STRIPE PAYMENT COLLECTION LINK CREATION")
    print("=" * 100)

    print(
        f"From Date : {from_date}"
    )

    print(
        f"To Date   : {to_date}"
    )

    # -------------------------------------------------------------
    # STRIPE SECRET KEY
    # -------------------------------------------------------------

    print("\n[1] Checking Stripe Secret Key...")

    stripe_secret_key = frappe.conf.get(
        "stripe_secret_key"
    )

    if not stripe_secret_key:

        print(
            "[ERROR] Stripe Secret Key is NOT configured!"
        )

        frappe.throw(
            "Stripe Secret Key is not configured."
        )

    print(
        "[2] Stripe Secret Key found."
    )

    # -------------------------------------------------------------
    # STRIPE PAYMENT LINKS API
    # -------------------------------------------------------------

    stripe_url = (
        "https://api.stripe.com/v1/payment_links"
    )

    # -------------------------------------------------------------
    # COUNTERS
    # -------------------------------------------------------------

    created = 0
    failed = 0
    skipped = 0
    batch_number = 0

    # -------------------------------------------------------------
    # BATCH SETTINGS
    # -------------------------------------------------------------

    BATCH_SIZE = 50
    MAX_WORKERS = 10

    print("\n" + "-" * 100)
    print("STARTING BATCH PROCESSING")
    print(f"Batch Size    : {BATCH_SIZE}")
    print(f"Workers       : {MAX_WORKERS}")
    print(f"Stripe API    : {stripe_url}")
    print("-" * 100)

    # =============================================================
    # PROCESS UNTIL NO PAYMENT COLLECTIONS ARE LEFT
    # =============================================================

    while True:

        batch_number += 1

        print("\n")
        print("#" * 100)

        print(
            f"BATCH {batch_number} STARTED"
        )

        print("#" * 100)

        # ---------------------------------------------------------
        # GET NEXT 50 PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Fetching next {BATCH_SIZE} Payment Collections..."
        )

        payment_collections = frappe.get_all(
            "Payment Collection",

            filters={
                "from_date": [
                    "between",
                    [from_date, to_date]
                ],

                # Only collections which do not
                # already have Stripe Payment Link
                "stripe_payment_link": [
                    "is",
                    "not set"
                ]
            },

            fields=[
                "name",
                "mobile_number",
                "from_date",
                "to_date",
                "total_amount",
                "stripe_payment_link"
            ],

            order_by="creation asc",

            limit_page_length=BATCH_SIZE
        )

        print(
            f"[Batch {batch_number}] "
            f"Payment Collections fetched: "
            f"{len(payment_collections)}"
        )

        # ---------------------------------------------------------
        # NO MORE PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        if not payment_collections:

            print("\n" + "=" * 100)
            print("NO MORE PAYMENT COLLECTIONS FOUND")
            print("=" * 100)

            break

        # ---------------------------------------------------------
        # PROCESSING
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Processing "
            f"{len(payment_collections)} Payment Collections..."
        )

        print(
            f"[Batch {batch_number}] "
            f"First Payment Collection : "
            f"{payment_collections[0].name}"
        )

        print(
            f"[Batch {batch_number}] "
            f"Last Payment Collection  : "
            f"{payment_collections[-1].name}"
        )

        batch_created = 0
        batch_failed = 0

        # =========================================================
        # PREPARE STRIPE TASKS
        #
        # IMPORTANT:
        #
        # Only plain data is passed to worker threads.
        #
        # No frappe.db / frappe.get_doc inside workers.
        # =========================================================

        payment_collection_tasks = []

        for index, payment_collection in enumerate(
            payment_collections,
            start=1
        ):

            try:

                payment_collection_tasks.append({

                    "payment_collection_name":
                        payment_collection.name,

                    "total_amount":
                        payment_collection.total_amount or 0,

                    "index":
                        index
                })

            except Exception:

                batch_failed += 1
                failed += 1

                error_message = (
                    frappe.get_traceback()
                )

                print(
                    f"[{payment_collection.name}] "
                    f"Failed to prepare Stripe task"
                )

                print(
                    error_message
                )

                frappe.log_error(
                    error_message,
                    (
                        "Payment Collection "
                        "Task Preparation Error - "
                        f"{payment_collection.name}"
                    )
                )

        # =========================================================
        # START CONCURRENT STRIPE WORKERS
        # =========================================================

        print("\n")

        print(
            f"[Batch {batch_number}] "
            f"Starting {MAX_WORKERS} concurrent workers..."
        )

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            future_to_payment_collection = {}

            # -----------------------------------------------------
            # SUBMIT STRIPE REQUESTS
            # -----------------------------------------------------

            for task in payment_collection_tasks:

                payment_collection_name = (
                    task[
                        "payment_collection_name"
                    ]
                )

                total_amount = (
                    task[
                        "total_amount"
                    ]
                )

                index = task[
                    "index"
                ]

                print(
                    f"[Batch {batch_number}] "
                    f"Submitting "
                    f"Payment Collection "
                    f"{index}/{len(payment_collection_tasks)}: "
                    f"{payment_collection_name}"
                )

                future = executor.submit(

                    create_single_payment_collection_link,

                    payment_collection_name,

                    total_amount,

                    stripe_secret_key,

                    stripe_url,

                    batch_number,

                    index,

                    len(payment_collection_tasks)
                )

                future_to_payment_collection[
                    future
                ] = payment_collection_name

                # -------------------------------------------------
                # SMALL RATE LIMITING DELAY
                # -------------------------------------------------

                time.sleep(
                    0.05
                )

            # -----------------------------------------------------
            # PROCESS COMPLETED STRIPE REQUESTS
            # -----------------------------------------------------

            for future in concurrent.futures.as_completed(
                future_to_payment_collection
            ):

                payment_collection_name = (
                    future_to_payment_collection[
                        future
                    ]
                )

                try:

                    result = future.result()

                    # =================================================
                    # SUCCESS
                    # =================================================

                    if result.get("success"):

                        payment_link = (
                            result.get(
                                "payment_link"
                            )
                        )

                        payment_link_id = (
                            result.get(
                                "payment_link_id"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"SUCCESS"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link ID: "
                            f"{payment_link_id}"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link: "
                            f"{payment_link}"
                        )

                        # -------------------------------------------------
                        # MAIN THREAD - SAFE Frappe DB UPDATE
                        # -------------------------------------------------

                        frappe.db.set_value(

                            "Payment Collection",

                            payment_collection_name,

                            {
                                "stripe_payment_link":
                                    payment_link,

                                "stripe_payment_link_id":
                                    payment_link_id,

                                "stripe_payment_status":
                                    "Created"
                            },

                            update_modified=False
                        )

                        batch_created += 1
                        created += 1

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Collection updated."
                        )

                        print(
                            f"Total Created : "
                            f"{created}"
                        )

                    # =================================================
                    # FAILED
                    # =================================================

                    else:

                        batch_failed += 1
                        failed += 1

                        error_message = (
                            result.get(
                                "error",
                                "Unknown error"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"FAILED"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Error: "
                            f"{error_message}"
                        )

                        frappe.log_error(
                            error_message,
                            (
                                "Payment Collection "
                                "Payment Link Error - "
                                f"{payment_collection_name}"
                            )
                        )

                except Exception:

                    batch_failed += 1
                    failed += 1

                    error_message = (
                        frappe.get_traceback()
                    )

                    print("\n")
                    print("!" * 100)

                    print(
                        f"EXCEPTION FOR PAYMENT COLLECTION: "
                        f"{payment_collection_name}"
                    )

                    print("!" * 100)

                    print(
                        error_message
                    )

                    frappe.log_error(
                        error_message,
                        (
                            "Payment Collection "
                            "Payment Link Exception - "
                            f"{payment_collection_name}"
                        )
                    )

        # =========================================================
        # COMMIT AFTER EACH BATCH
        # =========================================================

        print("\n")
        print("-" * 100)

        print(
            f"BATCH {batch_number} COMPLETED"
        )

        print(
            f"Batch Size       : "
            f"{len(payment_collections)}"
        )

        print(
            f"Batch Created    : "
            f"{batch_created}"
        )

        print(
            f"Batch Failed     : "
            f"{batch_failed}"
        )

        print(
            f"Total Created    : "
            f"{created}"
        )

        print(
            f"Total Failed     : "
            f"{failed}"
        )

        print(
            f"Committing Batch {batch_number}..."
        )

        frappe.db.commit()

        print(
            f"Batch {batch_number} "
            f"COMMITTED SUCCESSFULLY"
        )

        print("-" * 100)

    # =============================================================
    # FINAL COMMIT
    # =============================================================

    print("\n")
    print("=" * 100)

    print(
        "PAYMENT COLLECTION STRIPE LINK CREATION COMPLETED"
    )

    print("=" * 100)

    frappe.db.commit()

    print(
        f"From Date    : {from_date}"
    )

    print(
        f"To Date      : {to_date}"
    )

    print(
        f"Total Created : {created}"
    )

    print(
        f"Total Failed  : {failed}"
    )

    print(
        f"Total Batches : {batch_number}"
    )

    print("=" * 100)

    return {

        "from_date":
            from_date,

        "to_date":
            to_date,

        "created":
            created,

        "failed":
            failed,

        "batches":
            batch_number
    }
    
def old_create_single_payment_collection_link(
    payment_collection_name,
    total_amount,
    stripe_secret_key,
    stripe_url,
    batch_number,
    index,
    total_count
):
    """
    Create one Stripe Payment Link for one
    Payment Collection.

    IMPORTANT:

    This function only talks to Stripe.

    It does NOT use frappe.db or frappe.get_doc.
    """

    import requests

    try:

        # ---------------------------------------------------------
        # VALIDATE AMOUNT
        # ---------------------------------------------------------

        total_amount = (
            total_amount or 0
        )

        if float(total_amount) <= 0:

            return {
                "success": False,
                "error": (
                    "Payment Collection total amount "
                    "must be greater than 0."
                )
            }

        # ---------------------------------------------------------
        # AMOUNT IN FILS
        # ---------------------------------------------------------

        amount_in_fils = int(
            round(
                float(total_amount) * 100
            )
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount: {total_amount} AED"
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount in fils: {amount_in_fils}"
        )

        # ---------------------------------------------------------
        # STRIPE HEADERS
        # ---------------------------------------------------------

        headers = {

            "Authorization":
                f"Bearer {stripe_secret_key}",

            "Content-Type":
                "application/x-www-form-urlencoded"
        }

        # ---------------------------------------------------------
        # STRIPE PAYMENT LINK DATA
        # ---------------------------------------------------------

        data = {

            # -----------------------------------------------------
            # CURRENCY
            # -----------------------------------------------------

            "line_items[0][price_data][currency]":
                "aed",

            # -----------------------------------------------------
            # PRODUCT NAME
            # -----------------------------------------------------

            "line_items[0][price_data][product_data][name]":
                "Go Green Service",

            # -----------------------------------------------------
            # AMOUNT
            # -----------------------------------------------------

            "line_items[0][price_data][unit_amount]":
                str(amount_in_fils),

            # -----------------------------------------------------
            # QUANTITY
            # -----------------------------------------------------

            "line_items[0][quantity]":
                "1",

            # -----------------------------------------------------
            # AFTER PAYMENT
            # -----------------------------------------------------

            "after_completion[type]":
                "hosted_confirmation",

            # -----------------------------------------------------
            # PAYMENT LINK METADATA
            # -----------------------------------------------------

            "metadata[payment_collection]":
                payment_collection_name,

            # -----------------------------------------------------
            # PAYMENT INTENT METADATA
            # -----------------------------------------------------

            "payment_intent_data[metadata][payment_collection]":
                payment_collection_name
        }

        # ---------------------------------------------------------
        # CREATE PAYMENT LINK
        # ---------------------------------------------------------

        response = requests.post(

            stripe_url,

            headers=headers,

            data=data,

            timeout=60
        )

        # ---------------------------------------------------------
        # STRIPE ERROR
        # ---------------------------------------------------------

        if response.status_code != 200:

            print(
                f"[{payment_collection_name}] "
                f"Stripe HTTP Error: "
                f"{response.status_code}"
            )

            print(
                f"[{payment_collection_name}] "
                f"Stripe Response: "
                f"{response.text}"
            )

            return {

                "success":
                    False,

                "error":
                    (
                        f"HTTP {response.status_code}: "
                        f"{response.text}"
                    )
            }

        # ---------------------------------------------------------
        # RESPONSE
        # ---------------------------------------------------------

        stripe_data = (
            response.json()
        )

        payment_link = (
            stripe_data.get(
                "url"
            )
        )

        payment_link_id = (
            stripe_data.get(
                "id"
            )
        )

        # ---------------------------------------------------------
        # VALIDATE URL
        # ---------------------------------------------------------

        if not payment_link:

            return {

                "success":
                    False,

                "error":
                    (
                        "Stripe did not return "
                        "Payment Link URL."
                    )
            }

        # ---------------------------------------------------------
        # SUCCESS
        # ---------------------------------------------------------

        return {

            "success":
                True,

            "payment_collection":
                payment_collection_name,

            "payment_link":
                payment_link,

            "payment_link_id":
                payment_link_id,

            "amount":
                total_amount
        }

    except Exception:

        return {

            "success":
                False,

            "error":
                (
                    "Exception while creating Stripe "
                    "Payment Link:\n"
                    f"{__import__('traceback').format_exc()}"
                )
        }
        
@frappe.whitelist(allow_guest=True)
def new_without_payment_stripe_webhook():

    original_user = frappe.session.user

    try:

        # -----------------------------------------
        # Get Stripe Payload
        # -----------------------------------------

        payload = frappe.request.get_json()

        if not payload:
            frappe.throw("Empty Stripe payload")

        event_type = payload.get("type")

        data = payload.get("data") or {}
        stripe_data = data.get("object") or {}

        # -----------------------------------------
        # Only Process Successful Payment Intent
        # -----------------------------------------

        if event_type != "payment_intent.succeeded":

            return {
                "success": True,
                "message": f"Event {event_type} ignored"
            }

        # -----------------------------------------
        # Stripe Payment Intent ID
        # -----------------------------------------

        stripe_payment_id = stripe_data.get("id")

        if not stripe_payment_id:
            frappe.throw(
                "Stripe Payment Intent ID not found"
            )

        # -----------------------------------------
        # Check Payment Status
        # -----------------------------------------

        if stripe_data.get("status") != "succeeded":

            frappe.throw(
                "Stripe payment is not successful"
            )

        # -----------------------------------------
        # Get Payment Collection ID
        #
        # Stripe metadata:
        #
        # payment_collection_id
        # = PAY-2026-09-00002
        # -----------------------------------------

        metadata = stripe_data.get("metadata") or {}

        payment_collection_id = metadata.get(
            "payment_collection"
        )

        if not payment_collection_id:

            frappe.throw(
                "Payment Collection ID not found in Stripe metadata"
            )

        # -----------------------------------------
        # Get Payment Collection
        # -----------------------------------------

        if not frappe.db.exists(
            "Payment Collection",
            payment_collection_id
        ):

            frappe.throw(
                f"Payment Collection "
                f"{payment_collection_id} does not exist"
            )

        payment_collection = frappe.get_doc(
            "Payment Collection",
            payment_collection_id
        )

        # -----------------------------------------
        # Stripe Amount
        #
        # Example:
        # 15800 = AED 158
        # -----------------------------------------

        stripe_amount = (
            stripe_data.get("amount_received")
            or stripe_data.get("amount")
            or 0
        )

        stripe_payment_amount = (
            float(stripe_amount) / 100
        )

        if stripe_payment_amount <= 0:

            frappe.throw(
                "Stripe payment amount is zero"
            )

        # -----------------------------------------
        # Stripe Currency
        # -----------------------------------------

        stripe_currency = (
            stripe_data.get("currency") or ""
        ).upper()

        # -----------------------------------------
        # Switch to Administrator
        # -----------------------------------------

        frappe.set_user("Administrator")

        # -----------------------------------------
        # Find Child Table Automatically
        #
        # We look for a Table field in
        # Payment Collection whose child DocType
        # contains:
        #
        # sales_invoice
        # amount
        # -----------------------------------------

        meta = frappe.get_meta("Payment Collection")

        child_table_field = None
        child_doctype = None

        for field in meta.fields:

            if field.fieldtype != "Table":
                continue

            if not field.options:
                continue

            child_meta = frappe.get_meta(
                field.options
            )

            has_sales_invoice = False
            has_amount = False

            for child_field in child_meta.fields:

                if child_field.fieldname == "sales_invoice":
                    has_sales_invoice = True

                if child_field.fieldname == "amount":
                    has_amount = True

            if has_sales_invoice and has_amount:

                child_table_field = field.fieldname
                child_doctype = field.options

                break

        if not child_table_field:

            frappe.throw(
                "Could not find Payment Collection child table "
                "containing sales_invoice and amount fields"
            )

        # -----------------------------------------
        # Get Invoice Rows
        # -----------------------------------------

        invoice_rows = getattr(
            payment_collection,
            child_table_field
        ) or []

        if not invoice_rows:

            frappe.throw(
                f"No Sales Invoices found in "
                f"Payment Collection "
                f"{payment_collection_id}"
            )

        # -----------------------------------------
        # Calculate Total Collection Amount
        # -----------------------------------------

        total_collection_amount = 0

        for row in invoice_rows:

            row_amount = float(
                row.amount or 0
            )

            if row_amount > 0:

                total_collection_amount += row_amount

        # -----------------------------------------
        # Validate Stripe Amount
        #
        # Stripe amount must match the total
        # amount in Payment Collection.
        # -----------------------------------------

        if round(
            stripe_payment_amount,
            2
        ) != round(
            total_collection_amount,
            2
        ):

            frappe.throw(
                f"Payment amount mismatch. "
                f"Stripe: {stripe_payment_amount}, "
                f"Payment Collection: "
                f"{total_collection_amount}"
            )

        # -----------------------------------------
        # Results
        # -----------------------------------------

        created_payment_entries = []

        skipped_payment_entries = []

        # -----------------------------------------
        # Process Each Invoice
        # -----------------------------------------

        for row in invoice_rows:

            invoice_name = row.sales_invoice

            row_amount = float(
                row.amount or 0
            )

            if not invoice_name:
                continue

            if row_amount <= 0:
                continue

            # -------------------------------------
            # Sales Invoice Exists
            # -------------------------------------

            if not frappe.db.exists(
                "Sales Invoice",
                invoice_name
            ):

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} does not exist"
                )

            invoice = frappe.get_doc(
                "Sales Invoice",
                invoice_name
            )

            # -------------------------------------
            # Invoice Submitted
            # -------------------------------------

            if invoice.docstatus != 1:

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} is not submitted"
                )

            # -------------------------------------
            # Currency Check
            # -------------------------------------

            invoice_currency = (
                invoice.currency or ""
            ).upper()

            if stripe_currency != invoice_currency:

                frappe.throw(
                    f"Currency mismatch for "
                    f"{invoice.name}. "
                    f"Stripe: {stripe_currency}, "
                    f"Invoice: {invoice_currency}"
                )

            # -------------------------------------
            # Outstanding Amount
            # -------------------------------------

            outstanding_amount = float(
                invoice.outstanding_amount or 0
            )

            # -------------------------------------
            # Already Paid
            # -------------------------------------

            if outstanding_amount <= 0:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "reason":
                        "Invoice is already fully paid",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Do Not Allocate More Than Outstanding
            # -------------------------------------

            if row_amount > outstanding_amount:

                frappe.throw(
                    f"Payment Collection amount "
                    f"{row_amount} is greater than "
                    f"outstanding amount "
                    f"{outstanding_amount} for "
                    f"{invoice.name}"
                )

            # -------------------------------------
            # Check Duplicate
            #
            # Same Stripe Payment Intent can create
            # multiple Payment Entries.
            #
            # Therefore check:
            #
            # Stripe Payment ID
            # +
            # Sales Invoice
            # -------------------------------------

            existing_payment = frappe.db.sql(
                """
                SELECT
                    pe.name
                FROM `tabPayment Entry` pe
                INNER JOIN `tabPayment Entry Reference` per
                    ON per.parent = pe.name
                WHERE
                    pe.reference_no = %s
                    AND per.reference_doctype =
                        'Sales Invoice'
                    AND per.reference_name = %s
                    AND pe.docstatus = 1
                LIMIT 1
                """,
                (
                    stripe_payment_id,
                    invoice.name
                ),
                as_dict=True
            )

            if existing_payment:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "payment_entry":
                        existing_payment[0].name,

                    "reason":
                        "Payment Entry already exists",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Customer
            # -------------------------------------

            customer = invoice.customer

            company = invoice.company
            greatgrandparent_name=invoice.greatgrandparent_name
            grandparent_name=invoice.grandparent_name
            parent_name=invoice.parent_name
            cluster=invoice.cluster
            tower=invoice.tower
            

            # -------------------------------------
            # Create Payment Entry
            # -------------------------------------

            payment = frappe.get_doc({

                "doctype":
                    "Payment Entry",

                "payment_type":
                    "Receive",

                "company":
                    company,
                    
                    "greatgrandparent_name":
                    greatgrandparent_name,
                    
                    "grandparent_name":
                    grandparent_name,
                    
                    "parent_name":
                    parent_name,
                    
                    "cluster":
                    cluster,
                    
                    "tower":
                    tower,

                "party_type":
                    "Customer",

                "party":
                    customer,

                "mode_of_payment":
                    "Stripe",

                "paid_amount":
                    row_amount,

                "received_amount":
                    row_amount,

                "reference_no":
                    stripe_payment_id,

                "reference_date":
                    today(),

                "references": [
                    {
                        "reference_doctype":
                            "Sales Invoice",

                        "reference_name":
                            invoice.name,

                        "allocated_amount":
                            row_amount
                    }
                ]

            })

            # -------------------------------------
            # Exchange Rate
            # -------------------------------------

            payment.target_exchange_rate = 1

            payment.source_exchange_rate = 1

            # -------------------------------------
            # Paid To
            # -------------------------------------

            payment.paid_to = (
                "Bank of Baroda- Go Green - GG"
            )

            # -------------------------------------
            # Paid From
            # -------------------------------------

            payment.paid_from = invoice.debit_to

            # -------------------------------------
            # Insert
            # -------------------------------------

            payment.insert(
                ignore_permissions=True
            )

            # -------------------------------------
            # Submit
            # -------------------------------------

            payment.submit()

            # -------------------------------------
            # Add Result
            # -------------------------------------

            created_payment_entries.append({

                "payment_entry":
                    payment.name,

                "sales_invoice":
                    invoice.name,

                "customer":
                    customer,

                "amount":
                    row_amount,

                "currency":
                    stripe_currency

            })

        # -----------------------------------------
        # Commit
        # -----------------------------------------

        frappe.db.commit()

        # -----------------------------------------
        # Response
        # -----------------------------------------

        return {

            "success":
                True,

            "message":
                "Payment Entries created successfully",

            "payment_collection":
                payment_collection_id,

            "stripe_payment_id":
                stripe_payment_id,

            "stripe_amount":
                stripe_payment_amount,

            "currency":
                stripe_currency,

            "total_collection_amount":
                total_collection_amount,

            "payment_entries":
                created_payment_entries,

            "skipped":
                skipped_payment_entries

        }

    except Exception as e:

        # -----------------------------------------
        # Rollback
        # -----------------------------------------

        frappe.db.rollback()

        # -----------------------------------------
        # Log Error
        # -----------------------------------------

        error = frappe.get_traceback()

        frappe.log_error(
            error,
            "Stripe Payment Collection Error"
        )

        # -----------------------------------------
        # Return Error
        # -----------------------------------------

        return {

            "success":
                False,

            "error":
                str(e),

            "traceback":
                error

        }

    finally:

        # -----------------------------------------
        # Restore Original User
        # -----------------------------------------

        frappe.set_user(original_user)
        
@frappe.whitelist()
def create_partial_sales_invoice(
    customer,
    new_status,
    partial_start_date=None,
    custom_rate=None
):
    """
    Create Partial Sales Invoice when Customer status changes:

        Active -> Partial

    Partial billing logic:

        1-9   = Full
        10-20 = Half
        21-25 = One Third
        26-31 = Not Supported

    Income Account is selected based on:
        Customer -> custom_greatgrandparent_name

    Duplicate validation:
        Only one Partial Sales Invoice is allowed
        for the same Customer + Item + Calendar Month.
    """

    # ---------------------------------------------------------
    # VALIDATE CUSTOMER
    # ---------------------------------------------------------

    if not customer:
        frappe.throw("Customer is required.")

    print("==========================================")
    print("CREATE PARTIAL SALES INVOICE")
    print("Customer:", customer)
    print("New Status:", new_status)
    print("Partial Start Date:", partial_start_date)
    print("Custom Rate:", custom_rate)
    print("==========================================")

    # ---------------------------------------------------------
    # GET CURRENT SAVED CUSTOMER
    # ---------------------------------------------------------

    customer_data = frappe.db.get_value(
        "Customer",
        customer,
        [
            "custom_status",
            "custom_partial_start_date",
            "custom_rate",
            "custom_greatgrandparent_name"
        ],
        as_dict=True
    )

    if not customer_data:
        frappe.throw(
            "Customer {0} was not found.".format(customer)
        )

    print("------------------------------------------")
    print("CUSTOMER DATA")
    print("------------------------------------------")

    print(
        "Saved Customer Status:",
        customer_data.custom_status
    )

    print(
        "Saved Partial Start Date:",
        customer_data.custom_partial_start_date
    )

    print(
        "Saved Custom Rate:",
        customer_data.custom_rate
    )

    print(
        "Great Grandparent:",
        customer_data.custom_greatgrandparent_name
    )

    # ---------------------------------------------------------
    # CHECK STATUS
    # ---------------------------------------------------------

    old_status = customer_data.custom_status

    if old_status != "Active":

        return {
            "success": False,
            "created": False,
            "message": (
                "Invoice not created because existing Customer "
                "status is '{0}', not 'Active'."
            ).format(old_status)
        }

    if new_status != "Partial":

        return {
            "success": False,
            "created": False,
            "message": "New status is not Partial."
        }

    print("------------------------------------------")
    print("STATUS VALIDATION PASSED")
    print("------------------------------------------")

    print(
        "Old Status:",
        old_status
    )

    print(
        "New Status:",
        new_status
    )

    # ---------------------------------------------------------
    # GET PARTIAL START DATE
    # ---------------------------------------------------------

    if not partial_start_date:

        partial_start_date = (
            customer_data.custom_partial_start_date
        )

    if not partial_start_date:

        frappe.throw(
            "Please enter Partial Start Date."
        )

    partial_start_date = getdate(
        partial_start_date
    )

    print("------------------------------------------")
    print("PARTIAL START DATE")
    print("------------------------------------------")

    print(
        "Partial Start Date:",
        partial_start_date
    )

    # ---------------------------------------------------------
    # GET MONTHLY RATE
    # ---------------------------------------------------------

    if custom_rate is None:

        custom_rate = customer_data.custom_rate

    if not custom_rate:

        frappe.throw(
            "Please enter Custom Rate."
        )

    monthly_rate = float(custom_rate)

    print("------------------------------------------")
    print("MONTHLY RATE")
    print("------------------------------------------")

    print(
        "Monthly Rate:",
        monthly_rate
    )

    # ---------------------------------------------------------
    # GET START DAY
    # ---------------------------------------------------------

    start_day = partial_start_date.day

    print("------------------------------------------")
    print("START DAY")
    print("------------------------------------------")

    print(
        "Start Day:",
        start_day
    )

    # ---------------------------------------------------------
    # CALCULATE PARTIAL INVOICE
    # ---------------------------------------------------------

    if 1 <= start_day <= 9:

        billing_divisor = 1
        billing_period = "Full"
        invoice_amount = monthly_rate

    elif 10 <= start_day <= 20:

        billing_divisor = 2
        billing_period = "Half"
        invoice_amount = monthly_rate / 2

    elif 21 <= start_day <= 25:

        billing_divisor = 3
        billing_period = "One Third"
        invoice_amount = monthly_rate / 3

    else:

        frappe.throw(
            "Partial Start Date from 26th to 31st "
            "is not currently supported."
        )

    # ---------------------------------------------------------
    # ROUND AMOUNT
    # ---------------------------------------------------------

    invoice_amount = round(
        invoice_amount,
        2
    )

    print("------------------------------------------")
    print("PARTIAL CALCULATION")
    print("------------------------------------------")

    print(
        "Billing Period:",
        billing_period
    )

    print(
        "Billing Divisor:",
        billing_divisor
    )

    print(
        "Monthly Rate:",
        monthly_rate
    )

    print(
        "Invoice Amount:",
        invoice_amount
    )

    # ---------------------------------------------------------
    # GET CUSTOMER GREAT GRANDPARENT
    # ---------------------------------------------------------

    greatgrandparent_name = (
        customer_data.custom_greatgrandparent_name
    )

    print("------------------------------------------")
    print("GREAT GRANDPARENT")
    print("------------------------------------------")

    print(
        "Great Grandparent:",
        greatgrandparent_name
    )

    # ---------------------------------------------------------
    # INCOME ACCOUNT
    # ---------------------------------------------------------

    income_account_map = {

        "Downtown":
            "Sales-Downtown - GG",
            
        "Golden Miles":
	     "Sales-Golden Miles - GG",
		        
         "Shoreline Apartments":
	      "Sales-Shoreline Apartments - GG",

        "Dubai Hills":
            "Sales-Dubai Hills - GG",

        "JLT":
            "Sales-JLT - GG",
            
       "Dubai Marina":
             "Sales-Dubai Marina - GG",
                        
        "The Greens&Views":
               "Sales-Greens Car Wash - GG",

        "Palm Jumeirah":
            "Sales-Palm Jumeirah - GG",

        "Creek Harbour":
            "Sales-Creek Harbour - GG"
    }

    income_account = income_account_map.get(
        greatgrandparent_name,
        "Temporary Opening - GG"
    )

    print("------------------------------------------")
    print("INCOME ACCOUNT")
    print("------------------------------------------")

    print(
        "Great Grandparent:",
        greatgrandparent_name
    )

    print(
        "Income Account:",
        income_account
    )

    # ---------------------------------------------------------
    # ITEM
    # ---------------------------------------------------------

    item_code = "Go Green service"

    print("------------------------------------------")
    print("ITEM")
    print("------------------------------------------")

    print(
        "Item Code:",
        item_code
    )

    # ---------------------------------------------------------
    # CHECK EXISTING PARTIAL INVOICE
    #
    # Prevent duplicate invoice for:
    #
    # SAME CUSTOMER
    # SAME ITEM
    # SAME CALENDAR MONTH
    # ---------------------------------------------------------

    month_start = frappe.utils.get_first_day(
        partial_start_date
    )

    month_end = frappe.utils.get_last_day(
        partial_start_date
    )

    print("------------------------------------------")
    print("MONTH DUPLICATE VALIDATION")
    print("------------------------------------------")

    print(
        "Partial Start Date:",
        partial_start_date
    )

    print(
        "Month Start:",
        month_start
    )

    print(
        "Month End:",
        month_end
    )

    existing_invoice = frappe.db.sql(
        """
        SELECT DISTINCT si.name
        FROM `tabSales Invoice` si
        INNER JOIN `tabSales Invoice Item` sii
            ON sii.parent = si.name
        WHERE si.customer = %s
          AND si.posting_date >= %s
          AND si.posting_date <= %s
          AND sii.item_code = %s
          AND si.docstatus IN (0, 1)
        LIMIT 1
        """,
        (
            customer,
            month_start,
            month_end,
            item_code
        ),
        as_dict=True
    )

    # ---------------------------------------------------------
    # DUPLICATE FOUND
    # ---------------------------------------------------------

    if existing_invoice:

        print("------------------------------------------")
        print("DUPLICATE INVOICE FOUND")
        print("------------------------------------------")

        print(
            "Existing Invoice:",
            existing_invoice[0].name
        )

        print(
            "Customer:",
            customer
        )

        print(
            "Month Start:",
            month_start
        )

        print(
            "Month End:",
            month_end
        )

        frappe.throw(
            "Already a Sales Invoice is created for this "
            "particular month for this customer.<br><br>"
            "Existing Invoice: <b>{0}</b><br><br>"
            "Invoice Month: <b>{1}</b> to <b>{2}</b>"
            .format(
                existing_invoice[0].name,
                month_start,
                month_end
            )
        )

    print(
        "No existing invoice found for this customer "
        "in this month."
    )

    # ---------------------------------------------------------
    # CREATE SALES INVOICE
    # ---------------------------------------------------------

    print("------------------------------------------")
    print("CREATING SALES INVOICE")
    print("------------------------------------------")

    invoice = frappe.new_doc(
        "Sales Invoice"
    )

    # ---------------------------------------------------------
    # CUSTOMER
    # ---------------------------------------------------------

    invoice.customer = customer

    invoice.set_posting_time = 1

    # ---------------------------------------------------------
    # POSTING DATE
    # ---------------------------------------------------------

    invoice.posting_date = partial_start_date

    # ---------------------------------------------------------
    # DUE DATE
    # ---------------------------------------------------------

    invoice.due_date = partial_start_date

    # ---------------------------------------------------------
    # ADD ITEM
    # ---------------------------------------------------------

    invoice.append(
        "items",
        {
            "item_code": item_code,
            "qty": 1,
            "rate": invoice_amount,
            "income_account": income_account
        }
    )

    # ---------------------------------------------------------
    # VAT / SALES TAX TEMPLATE
    # ---------------------------------------------------------

    print("------------------------------------------")
    print("ADDING VAT")
    print("------------------------------------------")

    invoice.taxes_and_charges = "UAE VAT 5% - GG"

    invoice.append(
        "taxes",
        {
            "charge_type": "On Net Total",
            "account_head": "VAT 5% - GG",
            "description": "VAT 5%",
            "rate": 5.0,
            "included_in_print_rate": 0
        }
    )

    print(
        "Taxes and Charges:",
        invoice.taxes_and_charges
    )

    print(
        "VAT Account:",
        "VAT 5% - GG"
    )

    print(
        "VAT Rate:",
        5.0
    )

    # ---------------------------------------------------------
    # SALES INVOICE DATA
    # ---------------------------------------------------------

    print("------------------------------------------")
    print("SALES INVOICE DATA")
    print("------------------------------------------")

    print(
        "Customer:",
        invoice.customer
    )

    print(
        "Posting Date:",
        invoice.posting_date
    )

    print(
        "Due Date:",
        invoice.due_date
    )

    print(
        "Item:",
        item_code
    )

    print(
        "Qty:",
        1
    )

    print(
        "Rate:",
        invoice_amount
    )

    print(
        "Income Account:",
        income_account
    )

    print(
        "Taxes and Charges:",
        invoice.taxes_and_charges
    )

    # ---------------------------------------------------------
    # OPTIONAL CUSTOM FIELDS
    #
    # Uncomment these if you have these fields
    # on Sales Invoice.
    # ---------------------------------------------------------

    # invoice.custom_billing_period = billing_period
    # invoice.custom_partial_start_date = partial_start_date

    # ---------------------------------------------------------
    # INSERT
    # ---------------------------------------------------------

    print("------------------------------------------")
    print("INSERTING SALES INVOICE")
    print("------------------------------------------")

    invoice.insert(
        ignore_permissions=True
    )

    print(
        "Sales Invoice Created:",
        invoice.name
    )

    # ---------------------------------------------------------
    # SUBMIT
    # ---------------------------------------------------------
    #
    # Currently keeping invoice as DRAFT.
    #
    # If you want to automatically submit it,
    # use:
    #
    # invoice.submit()
    #
    # ---------------------------------------------------------

    print("------------------------------------------")
    print("SALES INVOICE CREATED AS DRAFT")
    print("------------------------------------------")

    # ---------------------------------------------------------
    # RETURN RESULT
    # ---------------------------------------------------------

    print("==========================================")
    print("PARTIAL SALES INVOICE COMPLETED")
    print("Invoice:", invoice.name)
    print("Amount:", invoice_amount)
    print("Income Account:", income_account)
    print("VAT:", "5%")
    print("==========================================")

    return {
        "success": True,
        "created": True,
        "invoice": invoice.name,
        "billing_period": billing_period,
        "billing_divisor": billing_divisor,
        "monthly_rate": monthly_rate,
        "invoice_amount": invoice_amount,
        "posting_date": str(partial_start_date),
        "income_account": income_account,
        "greatgrandparent_name": greatgrandparent_name,
        "message": (
            "Partial Sales Invoice {0} created successfully."
        ).format(
            invoice.name
        )
    }
    
@frappe.whitelist(allow_guest=True)
def new_payment_stripe_webhook():

    original_user = frappe.session.user

    try:

        # -----------------------------------------
        # Get Stripe Payload
        # -----------------------------------------

        payload = frappe.request.get_json()

        if not payload:
            frappe.throw("Empty Stripe payload")

        event_type = payload.get("type")

        data = payload.get("data") or {}
        stripe_data = data.get("object") or {}

        # -----------------------------------------
        # Only Process Successful Payment Intent
        # -----------------------------------------

        if event_type != "payment_intent.succeeded":

            return {
                "success": True,
                "message": f"Event {event_type} ignored"
            }

        # -----------------------------------------
        # Stripe Payment Intent ID
        # -----------------------------------------

        stripe_payment_id = stripe_data.get("id")

        if not stripe_payment_id:
            frappe.throw(
                "Stripe Payment Intent ID not found"
            )

        # -----------------------------------------
        # Check Payment Status
        # -----------------------------------------

        if stripe_data.get("status") != "succeeded":

            frappe.throw(
                "Stripe payment is not successful"
            )

        # -----------------------------------------
        # Get Payment Collection ID
        # -----------------------------------------

        metadata = stripe_data.get("metadata") or {}

        payment_collection_id = metadata.get(
            "payment_collection"
        )

        if not payment_collection_id:

            frappe.throw(
                "Payment Collection ID not found in Stripe metadata"
            )

        # -----------------------------------------
        # Switch to Administrator
        # -----------------------------------------

        frappe.set_user("Administrator")

        # -----------------------------------------
        # Get Payment Collection
        # -----------------------------------------

        if not frappe.db.exists(
            "Payment Collection",
            payment_collection_id
        ):

            frappe.throw(
                f"Payment Collection "
                f"{payment_collection_id} does not exist"
            )

        payment_collection = frappe.get_doc(
            "Payment Collection",
            payment_collection_id
        )

        # -----------------------------------------
        # Get Stripe Payment Link ID
        # -----------------------------------------

        stripe_payment_link_id = (
            payment_collection.stripe_payment_link_id
        )

        # -----------------------------------------
        # Stripe Amount
        # -----------------------------------------

        stripe_amount = (
            stripe_data.get("amount_received")
            or stripe_data.get("amount")
            or 0
        )

        stripe_payment_amount = (
            float(stripe_amount) / 100
        )

        if stripe_payment_amount <= 0:

            frappe.throw(
                "Stripe payment amount is zero"
            )

        # -----------------------------------------
        # Stripe Currency
        # -----------------------------------------

        stripe_currency = (
            stripe_data.get("currency") or ""
        ).upper()

        # -----------------------------------------
        # Find Child Table Automatically
        # -----------------------------------------

        meta = frappe.get_meta("Payment Collection")

        child_table_field = None
        child_doctype = None

        for field in meta.fields:

            if field.fieldtype != "Table":
                continue

            if not field.options:
                continue

            child_meta = frappe.get_meta(
                field.options
            )

            has_sales_invoice = False
            has_amount = False

            for child_field in child_meta.fields:

                if child_field.fieldname == "sales_invoice":
                    has_sales_invoice = True

                if child_field.fieldname == "amount":
                    has_amount = True

            if has_sales_invoice and has_amount:

                child_table_field = field.fieldname
                child_doctype = field.options

                break

        if not child_table_field:

            frappe.throw(
                "Could not find Payment Collection child table "
                "containing sales_invoice and amount fields"
            )

        # -----------------------------------------
        # Get Invoice Rows
        # -----------------------------------------

        invoice_rows = getattr(
            payment_collection,
            child_table_field
        ) or []

        if not invoice_rows:

            frappe.throw(
                f"No Sales Invoices found in "
                f"Payment Collection "
                f"{payment_collection_id}"
            )

        # -----------------------------------------
        # Calculate Total Collection Amount
        # -----------------------------------------

        total_collection_amount = 0

        for row in invoice_rows:

            row_amount = float(
                row.amount or 0
            )

            if row_amount > 0:

                total_collection_amount += row_amount

        # -----------------------------------------
        # Validate Stripe Amount
        # -----------------------------------------

        if round(
            stripe_payment_amount,
            2
        ) != round(
            total_collection_amount,
            2
        ):

            frappe.throw(
                f"Payment amount mismatch. "
                f"Stripe: {stripe_payment_amount}, "
                f"Payment Collection: "
                f"{total_collection_amount}"
            )

        # -----------------------------------------
        # Results
        # -----------------------------------------

        created_payment_entries = []

        skipped_payment_entries = []

        # -----------------------------------------
        # Process Each Invoice
        # -----------------------------------------

        for row in invoice_rows:

            invoice_name = row.sales_invoice

            row_amount = float(
                row.amount or 0
            )

            if not invoice_name:
                continue

            if row_amount <= 0:
                continue

            # -------------------------------------
            # Sales Invoice Exists
            # -------------------------------------

            if not frappe.db.exists(
                "Sales Invoice",
                invoice_name
            ):

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} does not exist"
                )

            invoice = frappe.get_doc(
                "Sales Invoice",
                invoice_name
            )

            # -------------------------------------
            # Invoice Submitted
            # -------------------------------------

            if invoice.docstatus != 1:

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} is not submitted"
                )

            # -------------------------------------
            # Currency Check
            # -------------------------------------

            invoice_currency = (
                invoice.currency or ""
            ).upper()

            if stripe_currency != invoice_currency:

                frappe.throw(
                    f"Currency mismatch for "
                    f"{invoice.name}. "
                    f"Stripe: {stripe_currency}, "
                    f"Invoice: {invoice_currency}"
                )

            # -------------------------------------
            # Outstanding Amount
            # -------------------------------------

            outstanding_amount = float(
                invoice.outstanding_amount or 0
            )

            # -------------------------------------
            # Already Paid
            # -------------------------------------

            if outstanding_amount <= 0:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "reason":
                        "Invoice is already fully paid",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Do Not Allocate More Than Outstanding
            # -------------------------------------

            if row_amount > outstanding_amount:

                frappe.throw(
                    f"Payment Collection amount "
                    f"{row_amount} is greater than "
                    f"outstanding amount "
                    f"{outstanding_amount} for "
                    f"{invoice.name}"
                )

            # -------------------------------------
            # Check Duplicate
            # -------------------------------------

            existing_payment = frappe.db.sql(
                """
                SELECT
                    pe.name
                FROM `tabPayment Entry` pe
                INNER JOIN `tabPayment Entry Reference` per
                    ON per.parent = pe.name
                WHERE
                    pe.reference_no = %s
                    AND per.reference_doctype =
                        'Sales Invoice'
                    AND per.reference_name = %s
                    AND pe.docstatus = 1
                LIMIT 1
                """,
                (
                    stripe_payment_id,
                    invoice.name
                ),
                as_dict=True
            )

            if existing_payment:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "payment_entry":
                        existing_payment[0].name,

                    "reason":
                        "Payment Entry already exists",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Customer / Company
            # -------------------------------------

            customer = invoice.customer

            company = invoice.company

            # -------------------------------------
            # Invoice Custom Fields
            # -------------------------------------

            greatgrandparent_name = (
                invoice.greatgrandparent_name
            )

            grandparent_name = (
                invoice.grandparent_name
            )

            parent_name = (
                invoice.parent_name
            )

            cluster = (
                invoice.cluster
            )

            tower = (
                invoice.tower
            )

            # -------------------------------------
            # Create Payment Entry
            # -------------------------------------

            payment = frappe.get_doc({

                "doctype":
                    "Payment Entry",

                "payment_type":
                    "Receive",

                "company":
                    company,

                "greatgrandparent_name":
                    greatgrandparent_name,

                "grandparent_name":
                    grandparent_name,

                "parent_name":
                    parent_name,

                "cluster":
                    cluster,

                "tower":
                    tower,

                "party_type":
                    "Customer",

                "party":
                    customer,

                "mode_of_payment":
                    "Stripe",

                "paid_amount":
                    row_amount,

                "received_amount":
                    row_amount,

                "reference_no":
                    stripe_payment_id,

                "reference_date":
                    today(),

                "references": [
                    {
                        "reference_doctype":
                            "Sales Invoice",

                        "reference_name":
                            invoice.name,

                        "allocated_amount":
                            row_amount
                    }
                ]

            })

            # -------------------------------------
            # Exchange Rate
            # -------------------------------------

            payment.target_exchange_rate = 1

            payment.source_exchange_rate = 1

            # -------------------------------------
            # Paid To
            # -------------------------------------

            payment.paid_to = (
                "Bank of Baroda- Go Green - GG"
            )

            # -------------------------------------
            # Paid From
            # -------------------------------------

            payment.paid_from = invoice.debit_to

            # -------------------------------------
            # Insert
            # -------------------------------------

            payment.insert(
                ignore_permissions=True
            )

            # -------------------------------------
            # Submit
            # -------------------------------------

            payment.submit()

            # -------------------------------------
            # Add Result
            # -------------------------------------

            created_payment_entries.append({

                "payment_entry":
                    payment.name,

                "sales_invoice":
                    invoice.name,

                "customer":
                    customer,

                "amount":
                    row_amount,

                "currency":
                    stripe_currency

            })

        # =================================================
        # COMMIT PAYMENT ENTRIES FIRST
        # =================================================

        frappe.db.commit()

        # =================================================
        # DEACTIVATE STRIPE PAYMENT LINK
        # =================================================

        stripe_payment_link_deactivated = False

        if stripe_payment_link_id:

            try:

                # -----------------------------------------
                # Get Stripe Secret Key
                # -----------------------------------------

                stripe_secret_key = frappe.conf.get(
                    "stripe_secret_key"
                )

                if not stripe_secret_key:

                    frappe.throw(
                        "Stripe secret key is not configured"
                    )

                # -----------------------------------------
                # Deactivate Stripe Payment Link
                # -----------------------------------------

                response = requests.post(

                    f"https://api.stripe.com/v1/payment_links/"
                    f"{stripe_payment_link_id}",

                    headers={
                        "Authorization":
                            f"Bearer {stripe_secret_key}"
                    },

                    data={
                        "active": "false"
                    },

                    timeout=30

                )

                # -----------------------------------------
                # Check Stripe Response
                # -----------------------------------------

                if response.status_code != 200:

                    frappe.log_error(
                        response.text,
                        "Stripe Payment Link Deactivation Failed"
                    )

                else:

                    stripe_result = response.json()

                    if stripe_result.get("active") is False:

                        stripe_payment_link_deactivated = True

                    else:

                        frappe.log_error(
                            str(stripe_result),
                            "Stripe Payment Link "
                            "Deactivation Unexpected Response"
                        )

            except Exception:

                frappe.log_error(
                    frappe.get_traceback(),
                    "Stripe Payment Link Deactivation Error"
                )

        # =================================================
        # UPDATE PAYMENT COLLECTION
        # =================================================

        if stripe_payment_link_deactivated:

            # -----------------------------------------
            # Optional: Mark Link Inactive
            # -----------------------------------------

            if frappe.get_meta(
                "Payment Collection"
            ).has_field(
                "stripe_payment_link_active"
            ):

                payment_collection.db_set(
                    "stripe_payment_link_active",
                    0
                )

            # -----------------------------------------
            # Optional: Mark Payment Status Paid
            # -----------------------------------------

            if frappe.get_meta(
                "Payment Collection"
            ).has_field(
                "payment_status"
            ):

                payment_collection.db_set(
                    "payment_status",
                    "Paid"
                )

        # =================================================
        # FINAL RESPONSE
        # =================================================

        return {

            "success":
                True,

            "message":
                "Payment Entries created successfully",

            "payment_collection":
                payment_collection_id,

            "stripe_payment_id":
                stripe_payment_id,

            "stripe_payment_link_id":
                stripe_payment_link_id,

            "stripe_payment_link_deactivated":
                stripe_payment_link_deactivated,

            "stripe_amount":
                stripe_payment_amount,

            "currency":
                stripe_currency,

            "total_collection_amount":
                total_collection_amount,

            "payment_entries":
                created_payment_entries,

            "skipped":
                skipped_payment_entries

        }

    except Exception as e:

        # -----------------------------------------
        # Rollback
        # -----------------------------------------

        frappe.db.rollback()

        # -----------------------------------------
        # Log Error
        # -----------------------------------------

        error = frappe.get_traceback()

        frappe.log_error(
            error,
            "Stripe Payment Collection Error"
        )

        # -----------------------------------------
        # Return Error
        # -----------------------------------------

        return {

            "success":
                False,

            "error":
                str(e),

            "traceback":
                error

        }

    finally:

        # -----------------------------------------
        # Restore Original User
        # -----------------------------------------

        frappe.set_user(original_user)
        



import frappe
import requests

from frappe.utils import flt


@frappe.whitelist()
def create_single_payment_link_for_requested_customer(customer_name, payment_collection):

    # --------------------------------------------------
    # 1. Validate the Payment Collection document
    # --------------------------------------------------

    if not frappe.has_permission(
        "Payment Collection",
        "write",
        payment_collection
    ):
        frappe.throw("You do not have permission to update this Payment Collection.")

    doc = frappe.get_doc("Payment Collection", payment_collection)

    # --------------------------------------------------
    # 2. Prevent duplicate payment links
    # --------------------------------------------------

    if doc.stripe_payment_link:
        return {
            "payment_link": doc.stripe_payment_link,
            "payment_link_id": doc.stripe_payment_link_id,
            "message": "Payment Link already exists."
        }

    # --------------------------------------------------
    # 3. Find the Sales Invoice Collection child table
    # --------------------------------------------------

    child_table_field = None

    for field in doc.meta.fields:
        if (
            field.fieldtype == "Table"
            and field.options == "Sales Invoice Collection"
        ):
            child_table_field = field.fieldname
            break

    if not child_table_field:
        frappe.throw(
            "Sales Invoice Collection child table was not found."
        )

    rows = doc.get(child_table_field) or []

    if not rows:
        frappe.throw(
            "Please add at least one row to Sales Invoice Collection."
        )

    # --------------------------------------------------
    # 4. Get Customer Name from the first child row
    # --------------------------------------------------

    first_row = rows[0]

    first_customer = (
        first_row.get("customer_name")
        or first_row.get("customer")
    )

    if not first_customer:
        frappe.throw(
            "Customer Name is missing in the first child row."
        )

    if first_customer != customer_name:
        frappe.throw(
            "The supplied customer does not match the first child row."
        )

    # --------------------------------------------------
    # 5. Validate amount
    # --------------------------------------------------

    amount = flt(doc.total_amount)

    if amount <= 0:
        frappe.throw("Total Amount must be greater than zero.")

    # AED uses two decimal places.
    amount_in_fils = int(round(amount * 100))

    # --------------------------------------------------
    # 6. Read Stripe secret key
    # --------------------------------------------------

    stripe_secret_key = frappe.conf.get("stripe_secret_key")

    if not stripe_secret_key:
        frappe.throw(
            "Stripe secret key is missing from site configuration."
        )

    headers = {
        "Authorization": f"Bearer {stripe_secret_key}"
    }

    timeout = 30

    # --------------------------------------------------
    # 7. Create a Stripe Product
    # --------------------------------------------------

    product_response = requests.post(
        "https://api.stripe.com/v1/products",
        headers=headers,
        data={
        "name": f"Go Green Service - {customer_name}",
        "description": (
            f"Customer: {customer_name} | "
            f"Payment Collection: {payment_collection}"
        ),
        "metadata[payment_collection]": payment_collection,
        "metadata[customer_name]": customer_name
    },
        timeout=timeout
    )

    if not product_response.ok:
        frappe.log_error(
            product_response.text,
            "Stripe Product Creation Failed"
        )
        frappe.throw("Unable to create the Stripe Product.")

    product = product_response.json()

    # --------------------------------------------------
    # 8. Create a Stripe Price
    # --------------------------------------------------

    price_response = requests.post(
        "https://api.stripe.com/v1/prices",
        headers=headers,
        data={
            "currency": "aed",
            "unit_amount": amount_in_fils,
            "product": product["id"]
        },
        timeout=timeout
    )

    if not price_response.ok:
        frappe.log_error(
            price_response.text,
            "Stripe Price Creation Failed"
        )
        frappe.throw("Unable to create the Stripe Price.")

    price = price_response.json()

    # --------------------------------------------------
    # 9. Create a Stripe Payment Link
    # --------------------------------------------------

    link_response = requests.post(
        "https://api.stripe.com/v1/payment_links",
        headers=headers,
        data={
            "line_items[0][price]": price["id"],
            "line_items[0][quantity]": 1,

            "metadata[payment_collection]": payment_collection,
            "metadata[customer_name]": customer_name,

            "payment_intent_data[metadata][payment_collection]":
                payment_collection,

            "payment_intent_data[metadata][customer_name]":
                customer_name
        },
        timeout=timeout
    )

    if not link_response.ok:
        frappe.log_error(
            link_response.text,
            "Stripe Payment Link Creation Failed"
        )
        frappe.throw("Unable to create the Stripe Payment Link.")

    payment_link = link_response.json()

    # --------------------------------------------------
    # 10. Save Payment Link details in ERPNext
    # --------------------------------------------------

    doc.stripe_payment_link = payment_link["url"]
    doc.stripe_payment_link_id = payment_link["id"]
    doc.stripe_payment_status="Modified"

    doc.save(ignore_permissions=True)

    frappe.db.commit()

    return {
        "payment_link": payment_link["url"],
        "payment_link_id": payment_link["id"],
        "customer_name": customer_name,
        "payment_collection": payment_collection,
        "amount": amount
    }
    
    
@frappe.whitelist()
def latest_old_create_stripe_payment_links_for_payment_collections(
    from_date,
    to_date=None
):
    """
    Create Stripe Payment Links for Payment Collections
    between from_date and to_date.

    One Stripe Payment Link is created per Payment Collection.

    Example:

        Payment Collection:
            PAY-2026-09-00001

        Total Amount:
            450 AED

        Stripe Metadata:
            payment_collection = PAY-2026-09-00001
    """

    import concurrent.futures
    import time

    # -------------------------------------------------------------
    # VALIDATE DATES
    # -------------------------------------------------------------

    if not from_date:
        frappe.throw("From Date is required.")

    from_date = frappe.utils.getdate(from_date)

    if to_date:
        to_date = frappe.utils.getdate(to_date)
    else:
        to_date = from_date

    if from_date > to_date:
        frappe.throw(
            "From Date cannot be greater than To Date."
        )

    # -------------------------------------------------------------
    # START LOG
    # -------------------------------------------------------------

    print("\n" + "=" * 100)
    print("STARTING STRIPE PAYMENT COLLECTION LINK CREATION")
    print("=" * 100)

    print(
        f"From Date : {from_date}"
    )

    print(
        f"To Date   : {to_date}"
    )

    # -------------------------------------------------------------
    # STRIPE SECRET KEY
    # -------------------------------------------------------------

    print("\n[1] Checking Stripe Secret Key...")

    stripe_secret_key = frappe.conf.get(
        "stripe_secret_key"
    )

    if not stripe_secret_key:

        print(
            "[ERROR] Stripe Secret Key is NOT configured!"
        )

        frappe.throw(
            "Stripe Secret Key is not configured."
        )

    print(
        "[2] Stripe Secret Key found."
    )

    # -------------------------------------------------------------
    # STRIPE PAYMENT LINKS API
    # -------------------------------------------------------------

    stripe_url = (
        "https://api.stripe.com/v1/payment_links"
    )

    # -------------------------------------------------------------
    # COUNTERS
    # -------------------------------------------------------------

    created = 0
    failed = 0
    skipped = 0
    batch_number = 0

    # -------------------------------------------------------------
    # BATCH SETTINGS
    # -------------------------------------------------------------

    BATCH_SIZE = 50
    MAX_WORKERS = 10

    print("\n" + "-" * 100)
    print("STARTING BATCH PROCESSING")
    print(f"Batch Size    : {BATCH_SIZE}")
    print(f"Workers       : {MAX_WORKERS}")
    print(f"Stripe API    : {stripe_url}")
    print("-" * 100)

    # =============================================================
    # PROCESS UNTIL NO PAYMENT COLLECTIONS ARE LEFT
    # =============================================================

    while True:

        batch_number += 1

        print("\n")
        print("#" * 100)

        print(
            f"BATCH {batch_number} STARTED"
        )

        print("#" * 100)

        # ---------------------------------------------------------
        # GET NEXT 50 PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Fetching next {BATCH_SIZE} Payment Collections..."
        )

        payment_collections = frappe.get_all(
            "Payment Collection",

            filters={
                "from_date": [
                    "between",
                    [from_date, to_date]
                ],

                # Only collections which do not
                # already have Stripe Payment Link
                "stripe_payment_link": [
                    "is",
                    "not set"
                ]
            },

            fields=[
                "name",
                "mobile_number",
                "from_date",
                "to_date",
                "total_amount",
                "stripe_payment_link"
            ],

            order_by="creation asc",

            limit_page_length=BATCH_SIZE
        )

        print(
            f"[Batch {batch_number}] "
            f"Payment Collections fetched: "
            f"{len(payment_collections)}"
        )

        # ---------------------------------------------------------
        # NO MORE PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        if not payment_collections:

            print("\n" + "=" * 100)
            print("NO MORE PAYMENT COLLECTIONS FOUND")
            print("=" * 100)

            break

        # ---------------------------------------------------------
        # PROCESSING
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Processing "
            f"{len(payment_collections)} Payment Collections..."
        )

        print(
            f"[Batch {batch_number}] "
            f"First Payment Collection : "
            f"{payment_collections[0].name}"
        )

        print(
            f"[Batch {batch_number}] "
            f"Last Payment Collection  : "
            f"{payment_collections[-1].name}"
        )

        batch_created = 0
        batch_failed = 0

        # =========================================================
        # PREPARE STRIPE TASKS
        #
        # IMPORTANT:
        #
        # Only plain data is passed to worker threads.
        #
        # No frappe.db / frappe.get_doc inside workers.
        # =========================================================

        payment_collection_tasks = []

        for index, payment_collection in enumerate(
            payment_collections,
            start=1
        ):

            try:

                # ---------------------------------------------------------
                # FETCH CUSTOMER NAME FROM FIRST CHILD-TABLE ROW
                # ---------------------------------------------------------

                print(
                    f"[{payment_collection.name}] "
                    "Fetching first Sales Invoice..."
                )

                first_invoice_row = frappe.get_all(
                    "Sales Invoice Collection",
                    filters={
                        "parent": payment_collection.name,
                        "parenttype": "Payment Collection"
                    },
                    fields=["sales_invoice"],
                    order_by="idx asc",
                    limit_page_length=1
                )

                customer_name = ""

                if first_invoice_row:

                    sales_invoice = (
                        first_invoice_row[0].get("sales_invoice")
                    )

                    print(
                        f"[{payment_collection.name}] "
                        f"First Sales Invoice: {sales_invoice}"
                    )

                    if sales_invoice:

                        customer = frappe.db.get_value(
                            "Sales Invoice",
                            sales_invoice,
                            "customer"
                        )

                        if customer:
                            customer_name = frappe.db.get_value(
                                "Customer",
                                customer,
                                "customer_name"
                            ) or ""

                print(
                    f"[{payment_collection.name}] "
                    f"Customer Name: {customer_name}"
                )

                payment_collection_tasks.append({

                    "payment_collection_name":
                        payment_collection.name,

                    "total_amount":
                        payment_collection.total_amount or 0,

                    "customer_name":
                        customer_name,

                    "index":
                        index
                })

            except Exception:

                batch_failed += 1
                failed += 1

                error_message = (
                    frappe.get_traceback()
                )

                print(
                    f"[{payment_collection.name}] "
                    f"Failed to prepare Stripe task"
                )

                print(
                    error_message
                )

                frappe.log_error(
                    error_message,
                    (
                        "Payment Collection "
                        "Task Preparation Error - "
                        f"{payment_collection.name}"
                    )
                )

        # =========================================================
        # START CONCURRENT STRIPE WORKERS
        # =========================================================

        print("\n")

        print(
            f"[Batch {batch_number}] "
            f"Starting {MAX_WORKERS} concurrent workers..."
        )

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            future_to_payment_collection = {}

            # -----------------------------------------------------
            # SUBMIT STRIPE REQUESTS
            # -----------------------------------------------------

            for task in payment_collection_tasks:

                payment_collection_name = (
                    task[
                        "payment_collection_name"
                    ]
                )

                total_amount = (
                    task[
                        "total_amount"
                    ]
                )

                customer_name = (
                    task.get("customer_name") or ""
                )

                index = task[
                    "index"
                ]

                print(
                    f"[Batch {batch_number}] "
                    f"Submitting "
                    f"Payment Collection "
                    f"{index}/{len(payment_collection_tasks)}: "
                    f"{payment_collection_name}"
                )

                future = executor.submit(

                    create_single_payment_collection_link,

                    payment_collection_name,

                    total_amount,

                    customer_name,

                    stripe_secret_key,

                    stripe_url,

                    batch_number,

                    index,

                    len(payment_collection_tasks)
                )

                future_to_payment_collection[
                    future
                ] = payment_collection_name

                # -------------------------------------------------
                # SMALL RATE LIMITING DELAY
                # -------------------------------------------------

                time.sleep(
                    0.05
                )

            # -----------------------------------------------------
            # PROCESS COMPLETED STRIPE REQUESTS
            # -----------------------------------------------------

            for future in concurrent.futures.as_completed(
                future_to_payment_collection
            ):

                payment_collection_name = (
                    future_to_payment_collection[
                        future
                    ]
                )

                try:

                    result = future.result()

                    # =================================================
                    # SUCCESS
                    # =================================================

                    if result.get("success"):

                        payment_link = (
                            result.get(
                                "payment_link"
                            )
                        )

                        payment_link_id = (
                            result.get(
                                "payment_link_id"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"SUCCESS"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link ID: "
                            f"{payment_link_id}"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link: "
                            f"{payment_link}"
                        )

                        # -------------------------------------------------
                        # MAIN THREAD - SAFE Frappe DB UPDATE
                        # -------------------------------------------------

                        frappe.db.set_value(

                            "Payment Collection",

                            payment_collection_name,

                            {
                                "stripe_payment_link":
                                    payment_link,

                                "stripe_payment_link_id":
                                    payment_link_id,

                                "stripe_payment_status":
                                    "Created"
                            },

                            update_modified=False
                        )

                        batch_created += 1
                        created += 1

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Collection updated."
                        )

                        print(
                            f"Total Created : "
                            f"{created}"
                        )

                    # =================================================
                    # FAILED
                    # =================================================

                    else:

                        batch_failed += 1
                        failed += 1

                        error_message = (
                            result.get(
                                "error",
                                "Unknown error"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"FAILED"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Error: "
                            f"{error_message}"
                        )

                        frappe.log_error(
                            error_message,
                            (
                                "Payment Collection "
                                "Payment Link Error - "
                                f"{payment_collection_name}"
                            )
                        )

                except Exception:

                    batch_failed += 1
                    failed += 1

                    error_message = (
                        frappe.get_traceback()
                    )

                    print("\n")
                    print("!" * 100)

                    print(
                        f"EXCEPTION FOR PAYMENT COLLECTION: "
                        f"{payment_collection_name}"
                    )

                    print("!" * 100)

                    print(
                        error_message
                    )

                    frappe.log_error(
                        error_message,
                        (
                            "Payment Collection "
                            "Payment Link Exception - "
                            f"{payment_collection_name}"
                        )
                    )

        # =========================================================
        # COMMIT AFTER EACH BATCH
        # =========================================================

        print("\n")
        print("-" * 100)

        print(
            f"BATCH {batch_number} COMPLETED"
        )

        print(
            f"Batch Size       : "
            f"{len(payment_collections)}"
        )

        print(
            f"Batch Created    : "
            f"{batch_created}"
        )

        print(
            f"Batch Failed     : "
            f"{batch_failed}"
        )

        print(
            f"Total Created    : "
            f"{created}"
        )

        print(
            f"Total Failed     : "
            f"{failed}"
        )

        print(
            f"Committing Batch {batch_number}..."
        )

        frappe.db.commit()

        print(
            f"Batch {batch_number} "
            f"COMMITTED SUCCESSFULLY"
        )

        print("-" * 100)

    # =============================================================
    # FINAL COMMIT
    # =============================================================

    print("\n")
    print("=" * 100)

    print(
        "PAYMENT COLLECTION STRIPE LINK CREATION COMPLETED"
    )

    print("=" * 100)

    frappe.db.commit()

    print(
        f"From Date    : {from_date}"
    )

    print(
        f"To Date      : {to_date}"
    )

    print(
        f"Total Created : {created}"
    )

    print(
        f"Total Failed  : {failed}"
    )

    print(
        f"Total Batches : {batch_number}"
    )

    print("=" * 100)

    return {

        "from_date":
            from_date,

        "to_date":
            to_date,

        "created":
            created,

        "failed":
            failed,

        "batches":
            batch_number
    }
    
def old_create_single_payment_collection_link(
    payment_collection_name,
    total_amount,
    customer_name,
    stripe_secret_key,
    stripe_url,
    batch_number,
    index,
    total_count
):
    """
    Create one Stripe Payment Link for one
    Payment Collection.

    IMPORTANT:

    This function only talks to Stripe.

    It does NOT use frappe.db or frappe.get_doc.
    """

    import requests

    try:

        # ---------------------------------------------------------
        # VALIDATE AMOUNT
        # ---------------------------------------------------------

        total_amount = (
            total_amount or 0
        )

        if float(total_amount) <= 0:

            return {
                "success": False,
                "error": (
                    "Payment Collection total amount "
                    "must be greater than 0."
                )
            }

        # ---------------------------------------------------------
        # AMOUNT IN FILS
        # ---------------------------------------------------------

        amount_in_fils = int(
            round(
                float(total_amount) * 100
            )
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount: {total_amount} AED"
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount in fils: {amount_in_fils}"
        )

        # ---------------------------------------------------------
        # STRIPE HEADERS
        # ---------------------------------------------------------

        headers = {

            "Authorization":
                f"Bearer {stripe_secret_key}",

            "Content-Type":
                "application/x-www-form-urlencoded"
        }

        # ---------------------------------------------------------
        # STRIPE PAYMENT LINK DATA
        # ---------------------------------------------------------

        data = {

	    # -----------------------------------------------------
	    # CURRENCY
	    # -----------------------------------------------------

	    "line_items[0][price_data][currency]": "aed",

	    # -----------------------------------------------------
	    # PRODUCT NAME
	    # Displayed on Stripe Checkout
	    # -----------------------------------------------------

	    "line_items[0][price_data][product_data][name]":
		f"Go Green Service - {customer_name}",

	    # -----------------------------------------------------
	    # PRODUCT DESCRIPTION
	    # Display customer and payment collection details
	    # -----------------------------------------------------

	    "line_items[0][price_data][product_data][description]":
		f"Customer: {customer_name} | Payment Collection: {payment_collection_name}",

	    # -----------------------------------------------------
	    # AMOUNT
	    # -----------------------------------------------------

	    "line_items[0][price_data][unit_amount]":
		str(amount_in_fils),

	    # -----------------------------------------------------
	    # QUANTITY
	    # -----------------------------------------------------

	    "line_items[0][quantity]": "1",

	    # -----------------------------------------------------
	    # AFTER PAYMENT
	    # -----------------------------------------------------

	    "after_completion[type]": "hosted_confirmation",

	    # -----------------------------------------------------
	    # PAYMENT LINK METADATA
	    # -----------------------------------------------------

	    "metadata[payment_collection]":
		payment_collection_name,

	    "metadata[customer_name]":
		customer_name,

	    # -----------------------------------------------------
	    # PAYMENT INTENT METADATA
	    # -----------------------------------------------------

	    "payment_intent_data[metadata][payment_collection]":
		payment_collection_name,

	    "payment_intent_data[metadata][customer_name]":
		customer_name
	}
        # ---------------------------------------------------------
        # CREATE PAYMENT LINK
        # ---------------------------------------------------------

        response = requests.post(

            stripe_url,

            headers=headers,

            data=data,

            timeout=60
        )

        # ---------------------------------------------------------
        # STRIPE ERROR
        # ---------------------------------------------------------

        if response.status_code != 200:

            print(
                f"[{payment_collection_name}] "
                f"Stripe HTTP Error: "
                f"{response.status_code}"
            )

            print(
                f"[{payment_collection_name}] "
                f"Stripe Response: "
                f"{response.text}"
            )

            return {

                "success":
                    False,

                "error":
                    (
                        f"HTTP {response.status_code}: "
                        f"{response.text}"
                    )
            }

        # ---------------------------------------------------------
        # RESPONSE
        # ---------------------------------------------------------

        stripe_data = (
            response.json()
        )

        payment_link = (
            stripe_data.get(
                "url"
            )
        )

        payment_link_id = (
            stripe_data.get(
                "id"
            )
        )

        # ---------------------------------------------------------
        # VALIDATE URL
        # ---------------------------------------------------------

        if not payment_link:

            return {

                "success":
                    False,

                "error":
                    (
                        "Stripe did not return "
                        "Payment Link URL."
                    )
            }

        # ---------------------------------------------------------
        # SUCCESS
        # ---------------------------------------------------------

        return {

            "success":
                True,

            "payment_collection":
                payment_collection_name,

            "payment_link":
                payment_link,

            "payment_link_id":
                payment_link_id,

            "amount":
                total_amount
        }

    except Exception:

        return {

            "success":
                False,

            "error":
                (
                    "Exception while creating Stripe "
                    "Payment Link:\n"
                    f"{__import__('traceback').format_exc()}"
                )
        }
        
 
@frappe.whitelist()
def old_deactivate_payment_collection_links(from_date, to_date):

    if not from_date or not to_date:
        frappe.throw("Please select From Date and To Date.")

    from_date = getdate(from_date)
    to_date = getdate(to_date)

    if from_date > to_date:
        frappe.throw("From Date cannot be greater than To Date.")

    secret_key = frappe.conf.get("stripe_secret_key")

    if not secret_key:
        frappe.throw("Stripe secret key is not configured.")

    # Fetch Payment Collections within the selected date range.
    records = frappe.get_all(
        "Payment Collection",
        filters={
            "from_date": [
                ">=",
                str(from_date)
            ],
            "to_date": [
                "<=",
                str(to_date)
            ]
        },
        fields=[
            "name",
            "from_date",
            "to_date",
            "stripe_payment_link",
            "stripe_payment_link_id"
        ],
        order_by="from_date asc"
    )

    results = []

    for record in records:

        payment_link_id = record.get(
            "stripe_payment_link_id"
        )

        payment_link_url = record.get(
            "stripe_payment_link"
        )

        # Skip records without a Stripe Payment Link ID.
        if not payment_link_id:
            results.append({
                "payment_collection": record.name,
                "status": "Skipped",
                "message": "Stripe Payment Link ID is missing."
            })
            continue

        try:

            stripe_url = (
                "https://api.stripe.com/v1/payment_links/"
                + payment_link_id
            )

            # Step 1: Check the actual Stripe status.
            response = requests.get(
                stripe_url,
                auth=(secret_key, ""),
                timeout=30
            )

            response.raise_for_status()

            stripe_data = response.json()

            # Step 2: Deactivate only if still active.
            if stripe_data.get("active"):

                deactivate_response = requests.post(
                    stripe_url,
                    auth=(secret_key, ""),
                    data={
                        "active": "false"
                    },
                    timeout=30
                )

                deactivate_response.raise_for_status()

                updated_data = deactivate_response.json()

                if updated_data.get("active") is False:

                    results.append({
                        "payment_collection": record.name,
                        "payment_link": payment_link_url,
                        "status": "Deactivated",
                        "message": (
                            "Stripe Payment Link deactivated successfully."
                        )
                    })

                else:
                    results.append({
                        "payment_collection": record.name,
                        "status": "Failed",
                        "message": (
                            "Stripe did not confirm deactivation."
                        )
                    })

            else:

                results.append({
                    "payment_collection": record.name,
                    "payment_link": payment_link_url,
                    "status": "Already Inactive",
                    "message": (
                        "Payment Link was already inactive on Stripe."
                    )
                })

        except Exception:
            frappe.log_error(
                title=(
                    "Stripe Payment Link Deactivation Failed: "
                    + record.name
                ),
                message=frappe.get_traceback()
            )

            results.append({
                "payment_collection": record.name,
                "status": "Failed",
                "message": (
                    "Check Error Log for the Stripe API error."
                )
            })

    return {
        "total_records": len(records),
        "results": results
    }
    
import frappe


@frappe.whitelist(allow_guest=True)
def get_tower_details(tower):
    if not tower:
        return {}

    tower_details = frappe.db.get_value(
        "Tower",
        tower,
        [
            "parent_name",
            "cluster_name",
            "grandparent_name"
        ],
        as_dict=True
    )

    if not tower_details:
        return {}

    return tower_details
    
@frappe.whitelist(allow_guest=True)
def create_partial_invoice_and_payment(customer_name):

    """
    Create partial Sales Invoice and Payment Entry.

    Customer fields:
    - custom_rate
    - custom_amount
    - custom_partial_start_date
    - six_month_customer

    Billing rules:
    1-9: Full custom_rate
    10-20: Half custom_rate
    21-24: One-third custom_rate
    25-31: One-fourth custom_rate

    VAT: 5% exclusive of tax.

    Six-month customer:
    - Sales Invoice uses custom_rate for partial calculation.
    - Sales Invoice item receives a 100% discount.
    - Payment Entry uses custom_amount.
    - Payment Entry has no Sales Invoice references.

    Normal customer:
    - Sales Invoice uses custom_rate for partial calculation.
    - VAT 5% is added to the invoice.
    - Payment Entry uses custom_rate.
    - Payment Entry is allocated against the Sales Invoice.
    """

    # ---------------------------------------------------------
    # SAVE CURRENT USER
    # ---------------------------------------------------------

    original_user = frappe.session.user

    try:

        # ---------------------------------------------------------
        # SWITCH TO ADMINISTRATOR
        # ---------------------------------------------------------

        frappe.set_user("Administrator")

        print("Original User:", original_user)
        print("Current User:", frappe.session.user)

        # ---------------------------------------------------------
        # GET CUSTOMER
        # ---------------------------------------------------------

        if not customer_name:
            frappe.throw("Customer name is required")

        customer = frappe.get_doc(
            "Customer",
            customer_name
        )

        # ---------------------------------------------------------
        # GET CUSTOMER RATE
        # ---------------------------------------------------------

        custom_rate = float(
            customer.get("custom_rate") or 0
        )

        if custom_rate <= 0:
            frappe.throw(
                "Customer Rate must be greater than 0"
            )

        custom_rate = round(custom_rate, 2)

        # ---------------------------------------------------------
        # GET CUSTOMER AMOUNT
        # Used for Payment Entry only for six-month customers.
        # ---------------------------------------------------------

        custom_amount = float(
            customer.get("custom_amount") or 0
        )

        custom_amount = round(custom_amount, 2)

        # ---------------------------------------------------------
        # CHECK SIX-MONTH CUSTOMER
        # ---------------------------------------------------------

        six_month_customer = (
            1 if customer.get("custom_six_month_customer") else 0
        )

        print(
            "Six Month Customer:",
            six_month_customer
        )

        print(
            "Customer Rate:",
            custom_rate
        )

        print(
            "Customer Amount:",
            custom_amount
        )

        if six_month_customer and custom_amount <= 0:

            frappe.throw(
                "Customer Amount must be greater than 0 "
                "for six-month customers"
            )

        # ---------------------------------------------------------
        # GET PARTIAL START DATE
        # ---------------------------------------------------------

        partial_start_date = customer.get(
            "custom_partial_start_date"
        )

        if not partial_start_date:

            frappe.throw(
                "Partial Start Date is required"
            )

        partial_start_date = getdate(
            partial_start_date
        )

        # ---------------------------------------------------------
        # GET START DAY
        # ---------------------------------------------------------

        start_day = partial_start_date.day

        # ---------------------------------------------------------
        # CALCULATE PARTIAL INVOICE USING CUSTOM RATE
        # ---------------------------------------------------------

        if 1 <= start_day <= 9:

            billing_divisor = 1
            billing_period = "Full"

            invoice_amount = custom_rate

        elif 10 <= start_day <= 20:

            billing_divisor = 2
            billing_period = "Half"

            invoice_amount = custom_rate / 2

        elif 21 <= start_day <= 24:

            billing_divisor = 3
            billing_period = "One Third"

            invoice_amount = custom_rate / 3

        elif 25 <= start_day <= 31:

            billing_divisor = 4
            billing_period = "One Fourth"

            invoice_amount = custom_rate / 4

        else:

            frappe.throw(
                "Invalid Partial Start Date"
            )

        invoice_amount = round(
            invoice_amount,
            2
        )

        print(
            "Billing Period:",
            billing_period
        )

        print(
            "Invoice Item Amount:",
            invoice_amount
        )

        # ---------------------------------------------------------
        # GET GREAT GRANDPARENT
        # ---------------------------------------------------------

        greatgrandparent_name = customer.get(
            "custom_greatgrandparent_name"
        )

        # ---------------------------------------------------------
        # INCOME ACCOUNT MAPPING
        # ---------------------------------------------------------

        income_account_map = {

            "Downtown":
                "Sales-Downtown - GG",

            "Golden Miles":
                "Sales-Golden Miles - GG",

            "Shoreline Apartments":
                "Sales-Shoreline Apartments - GG",

            "Dubai Hills":
                "Sales-Dubai Hills - GG",

            "JLT":
                "Sales-JLT - GG",
                
            "Dubai Marina":
                  "Sales-Dubai Marina - GG",
                        
             "The Greens&Views":
                   "Sales-Greens Car Wash - GG",

            "Palm Jumeirah":
                "Sales-Palm Jumeirah - GG",

            "Creek Harbour":
                "Sales-Creek Harbour - GG"

        }

        income_account = income_account_map.get(
            greatgrandparent_name,
            "Temporary Opening - GG"
        )

        print(
            "Income Account:",
            income_account
        )

        # ---------------------------------------------------------
        # PREVENT DUPLICATE INVOICE
        # ---------------------------------------------------------

        existing_invoice = frappe.db.exists(
            "Sales Invoice",
            {
                "customer": customer.name,
                "posting_date": partial_start_date,
                "custom_partial_start_date":
                    partial_start_date
            }
        )

        if existing_invoice:

            frappe.throw(
                f"Sales Invoice {existing_invoice} already exists "
                f"for this customer and start date."
            )

        # ---------------------------------------------------------
        # CREATE SALES INVOICE
        # ---------------------------------------------------------

        invoice = frappe.new_doc(
            "Sales Invoice"
        )

        invoice.customer = customer.name
        invoice.set_posting_time=1
        invoice.posting_date=partial_start_date

        invoice.disable_rounded_total = 1

        invoice.posting_date = (
            partial_start_date
        )

        invoice.due_date = (
            partial_start_date
        )

        # ---------------------------------------------------------
        # CUSTOM PARTIAL START DATE
        # ---------------------------------------------------------

        if invoice.meta.has_field(
            "custom_partial_start_date"
        ):

            invoice.custom_partial_start_date = (
                partial_start_date
            )

        # ---------------------------------------------------------
        # ITEM
        # ---------------------------------------------------------

        item_row = {

            "item_code":
                "Go Green service",

            "qty":
                1,

            "rate":
                invoice_amount,

            "income_account":
                income_account

        }

        # ---------------------------------------------------------
        # APPLY 100% DISCOUNT FOR SIX-MONTH CUSTOMERS
        # ---------------------------------------------------------


        invoice.append(
            "items",
            item_row
        )
        invoice.taxes_and_charges = "UAE VAT 5% - GG"

        # ---------------------------------------------------------
        # VAT 5% - SALES TAXES AND CHARGES
        # VAT IS EXCLUSIVE OF TAX
        # ---------------------------------------------------------

        invoice.append(
            "taxes",
            {
                "charge_type":
                    "On Net Total",

                "account_head":
                    "VAT 5% - GG",

                "description":
                    "VAT 5%",

                "rate":
                    5,

                "included_in_print_rate":
                    0
            }
        )
        if six_month_customer:

            invoice.additional_discount_percentage= 100

            print(
                "Applying 100% discount "
                "for six-month customer"
            )

        # ---------------------------------------------------------
        # INSERT SALES INVOICE
        # ---------------------------------------------------------

        invoice.insert(
            ignore_permissions=True
        )

        # ---------------------------------------------------------
        # SUBMIT SALES INVOICE
        # ---------------------------------------------------------

        invoice.flags.ignore_permissions = True

        invoice.submit()

        print(
            "Sales Invoice Submitted:",
            invoice.name
        )

        print(
            "Invoice Net Total:",
            invoice.net_total
        )

        print(
            "Invoice VAT Amount:",
            invoice.total_taxes_and_charges
        )

        print(
            "Invoice Grand Total:",
            invoice.grand_total
        )

        # ---------------------------------------------------------
        # SELECT PAYMENT AMOUNT
        # ---------------------------------------------------------

        if six_month_customer:

            # Six-month customers use custom_amount.
            payment_amount = custom_amount

        else:

            # Normal customers use custom_rate.
            payment_amount = custom_amount

        payment_amount = round(
            payment_amount,
            2
        )

        print(
            "Payment Entry Amount:",
            payment_amount
        )

        # ---------------------------------------------------------
        # CREATE PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry = frappe.new_doc(
            "Payment Entry"
        )

        payment_entry.payment_type = "Receive"

        payment_entry.party_type = "Customer"

        payment_entry.party = customer.name
        payment_entry.greatgrandparent_name = customer.get("custom_greatgrandparent_name")
        payment_entry.grandparent_name = customer.get("custom_grandparent_name")
        payment_entry.parent_name = customer.get("custom_parent_name")
        payment_entry.cluster = customer.get("custom_cluster")
        payment_entry.tower = customer.get("custom_tower")
        
        

        payment_entry.mode_of_payment = "Stripe"

        payment_entry.posting_date = (
            partial_start_date
        )

        # ---------------------------------------------------------
        # PAYMENT AMOUNT
        # ---------------------------------------------------------

        payment_entry.paid_amount = (
            payment_amount
        )

        payment_entry.received_amount = (
            payment_amount
        )

        # ---------------------------------------------------------
        # BANK ACCOUNT
        # ---------------------------------------------------------

        payment_entry.paid_to = (
             "Bank of Baroda- Go Green - GG"
        )

        # ---------------------------------------------------------
        # PAYMENT REFERENCE
        # ---------------------------------------------------------

        if payment_entry.meta.has_field(
            "reference_no"
        ):

            payment_entry.reference_no = (
                f"PARTIAL-{invoice.name}"
            )

        if payment_entry.meta.has_field(
            "reference_date"
        ):

            payment_entry.reference_date = (
                partial_start_date
            )

        # ---------------------------------------------------------
        # PAYMENT ENTRY REFERENCES
        # ---------------------------------------------------------

        allocated_amount = 0

        if not six_month_customer:

            # -----------------------------------------------------
            # NORMAL CUSTOMER
            # ATTACH SALES INVOICE
            # -----------------------------------------------------

            allocated_amount = min(
                payment_amount,
                invoice.outstanding_amount
            )

            allocated_amount = round(
                allocated_amount,
                2
            )

            payment_entry.append(
                "references",
                {
                    "reference_doctype":
                        "Sales Invoice",

                    "reference_name":
                        invoice.name,

                    "total_amount":
                        invoice.grand_total,

                    "outstanding_amount":
                        invoice.outstanding_amount,

                    "allocated_amount":
                        allocated_amount
                }
            )

            print(
                "Sales Invoice attached to Payment Entry:",
                invoice.name
            )

        else:

            # -----------------------------------------------------
            # SIX-MONTH CUSTOMER
            # DO NOT ATTACH ANY SALES INVOICE
            # -----------------------------------------------------

            print(
                "Six-month customer: Payment Entry will use "
                "custom_amount without Sales Invoice references."
            )

        # ---------------------------------------------------------
        # INSERT PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry.insert(
            ignore_permissions=True
        )

        # ---------------------------------------------------------
        # SUBMIT PAYMENT ENTRY
        # ---------------------------------------------------------

        payment_entry.flags.ignore_permissions = True

        payment_entry.save()

        print(
            "Payment Entry Submitted:",
            payment_entry.name
        )

        print(
            "Payment Entry Amount:",
            payment_entry.paid_amount
        )

        print(
            "Allocated Amount:",
            allocated_amount
        )

        # ---------------------------------------------------------
        # CALCULATE UNALLOCATED AMOUNT
        # ---------------------------------------------------------

        expected_unallocated = round(
            payment_amount - allocated_amount,
            2
        )

        # ---------------------------------------------------------
        # COMMIT
        # ---------------------------------------------------------

        frappe.db.commit()

        # ---------------------------------------------------------
        # RETURN RESULT
        # ---------------------------------------------------------

        return {

            "success":
                True,

            "customer":
                customer.name,

            "partial_start_date":
                str(partial_start_date),

            "partial_start_day":
                start_day,

            "billing_period":
                billing_period,

            "billing_divisor":
                billing_divisor,

            "custom_rate":
                custom_rate,

            "custom_amount":
                custom_amount,

            "invoice_item_amount":
                invoice_amount,

            "six_month_customer":
                bool(six_month_customer),

            "vat_inclusive":
                False,

            "vat_rate":
                5,

            "discount_percentage":
                100 if six_month_customer else 0,

            "invoice_net_amount":
                invoice.net_total,

            "invoice_vat_amount":
                invoice.total_taxes_and_charges,

            "sales_invoice_grand_total":
                invoice.grand_total,

            "payment_entry_amount":
                payment_entry.paid_amount,

            "allocated_amount":
                allocated_amount,

            "unallocated_amount":
                expected_unallocated,

            "sales_invoice":
                invoice.name,

            "payment_entry":
                payment_entry.name,

            "payment_entry_has_invoice_reference":
                bool(payment_entry.references)

        }

    except Exception:

        frappe.db.rollback()

        frappe.log_error(
            frappe.get_traceback(),
            "Partial Invoice and Payment Creation"
        )

        raise

    finally:

        # ---------------------------------------------------------
        # RESTORE ORIGINAL USER
        # ---------------------------------------------------------

        frappe.set_user(
            original_user
        )
        
@frappe.whitelist(allow_guest=True)
def latest_payment_stripe_webhook():

    original_user = frappe.session.user

    try:

        # -----------------------------------------
        # Get Stripe Payload
        # -----------------------------------------

        payload = frappe.request.get_json()

        if not payload:
            frappe.throw("Empty Stripe payload")

        event_type = payload.get("type")

        data = payload.get("data") or {}
        stripe_data = data.get("object") or {}

        # -----------------------------------------
        # Only Process Successful Payment Intent
        # -----------------------------------------

        if event_type != "payment_intent.succeeded":

            return {
                "success": True,
                "message": f"Event {event_type} ignored"
            }

        # -----------------------------------------
        # Stripe Payment Intent ID
        # -----------------------------------------

        stripe_payment_id = stripe_data.get("id")

        if not stripe_payment_id:
            frappe.throw(
                "Stripe Payment Intent ID not found"
            )

        # -----------------------------------------
        # Check Payment Status
        # -----------------------------------------

        if stripe_data.get("status") != "succeeded":

            frappe.throw(
                "Stripe payment is not successful"
            )

        # -----------------------------------------
        # Get Payment Collection ID
        # -----------------------------------------

        metadata = stripe_data.get("metadata") or {}

        payment_collection_id = metadata.get(
            "payment_collection"
        )

        # =================================================
        # FLOW 1: PAYMENT COLLECTION ID IS NOT PRESENT
        # =================================================

        if not payment_collection_id:

            # -----------------------------------------
            # Switch to Administrator
            # -----------------------------------------

            frappe.set_user("Administrator")

            # -----------------------------------------
            # Get Stripe Secret Key
            # -----------------------------------------

            stripe_secret_key = frappe.conf.get(
                "stripe_secret_key"
            )

            if not stripe_secret_key:

                frappe.throw(
                    "Stripe secret key is not configured"
                )

            stripe_headers = {
                "Authorization": f"Bearer {stripe_secret_key}"
            }

            # -----------------------------------------
            # Fetch PaymentIntent From Stripe
            # -----------------------------------------

            payment_intent_response = requests.get(
                f"https://api.stripe.com/v1/payment_intents/"
                f"{stripe_payment_id}",
                headers=stripe_headers,
                timeout=30
            )

            if payment_intent_response.status_code != 200:

                frappe.throw(
                    "Unable to fetch Stripe PaymentIntent: "
                    + payment_intent_response.text
                )

            payment_intent_data = (
                payment_intent_response.json()
            )

            # -----------------------------------------
            # Verify PaymentIntent Status
            # -----------------------------------------

            if payment_intent_data.get("status") != "succeeded":

                frappe.throw(
                    "Stripe PaymentIntent is not successful"
                )

            # -----------------------------------------
            # Get Checkout Session ID
            # From payment_details.order_reference
            # -----------------------------------------

            payment_details = (
                payment_intent_data.get("payment_details")
                or {}
            )

            checkout_session_id = (
                payment_details.get("order_reference")
            )

            print(
                "Stripe PaymentIntent:",
                stripe_payment_id
            )

            print(
                "Checkout Session ID:",
                checkout_session_id
            )

            if not checkout_session_id:

                frappe.throw(
                    "Checkout Session ID not found in "
                    "PaymentIntent payment_details.order_reference. "
                    "Verify the Stripe account, API mode, and "
                    "PaymentIntent response."
                )

            # -----------------------------------------
            # Fetch Checkout Session Directly
            # -----------------------------------------

            session_response = requests.get(
                "https://api.stripe.com/v1/checkout/sessions/"
                + checkout_session_id,
                headers=stripe_headers,
                timeout=30
            )

            if session_response.status_code != 200:

                frappe.throw(
                    "Unable to fetch Stripe Checkout Session: "
                    + session_response.text
                )

            session = session_response.json()

            # -----------------------------------------
            # Verify Session Belongs To PaymentIntent
            # -----------------------------------------

            if session.get("payment_intent") != stripe_payment_id:

                frappe.throw(
                    "Checkout Session PaymentIntent does not "
                    "match the webhook PaymentIntent ID"
                )

            # -----------------------------------------
            # Verify Checkout Session Status
            # -----------------------------------------

            if session.get("status") != "complete":

                frappe.throw(
                    "Stripe Checkout Session is not complete"
                )

            if session.get("payment_status") != "paid":

                frappe.throw(
                    "Stripe Checkout Session payment is not paid"
                )

            # -----------------------------------------
            # Get Phone Number From customer_details.phone
            # -----------------------------------------

            customer_details = (
                session.get("customer_details") or {}
            )

            mobile_no = customer_details.get("phone")

            print(
                "Stripe Payment Intent:",
                stripe_payment_id
            )

            print(
                "Stripe Customer Phone:",
                mobile_no
            )

            if not mobile_no:

                frappe.throw(
                    "Phone number not found in Stripe "
                    "customer_details.phone"
                )

            # -----------------------------------------
            # Normalize Mobile Number
            # -----------------------------------------

            normalized_mobile_no = (
                str(mobile_no)
                .strip()
                .replace(" ", "")
                .replace("-", "")
                .replace("+", "")
                .replace("(", "")
                .replace(")", "")
            )

            # -----------------------------------------
            # Find Customer Using custom_new_mobile_no
            # -----------------------------------------

            customer_matches = frappe.db.sql(
                """
                SELECT name
                FROM `tabCustomer`
                WHERE
                    REPLACE(
                        REPLACE(
                            REPLACE(
                                REPLACE(
                                    REPLACE(
                                        IFNULL(custom_new_mobile_no, ''),
                                        ' ',
                                        ''
                                    ),
                                    '-',
                                    ''
                                ),
                                '+',
                                ''
                            ),
                            '(',
                            ''
                        ),
                        ')',
                        ''
                    ) = %s
                LIMIT 1
                """,
                (normalized_mobile_no,),
                as_dict=True
            )

            if not customer_matches:

                frappe.throw(
                    "No Customer found for mobile number "
                    + str(mobile_no)
                    + " in custom_new_mobile_no"
                )

            # -----------------------------------------
            # Get Customer Name
            # -----------------------------------------

            customer_name = customer_matches[0].name

            print(
                "Matched Customer:",
                customer_name
            )

            # -----------------------------------------
            # Find Payment Entry By Party OR Title
            # -----------------------------------------

            payment_entries = frappe.get_all(
                "Payment Entry",
                filters={
                    "docstatus": ["in", [0, 1]]
                },
                or_filters=[
                    {
                        "party": customer_name
                    },
                    {
                        "title": customer_name
                    }
                ],
                fields=[
                    "name",
                    "party",
                    "title",
                    "reference_no",
                    "docstatus",
                    "creation"
                ],
                order_by="creation desc",
                limit_page_length=100
            )

            matched_payment_entry = None

            # -----------------------------------------
            # Prefer An Entry Already Linked To This
            # Stripe Payment Intent, If One Exists
            # -----------------------------------------

            for entry in payment_entries:

                if entry.reference_no == stripe_payment_id:

                    matched_payment_entry = entry
                    break

            # -----------------------------------------
            # Otherwise Find Latest Entry For Customer
            # -----------------------------------------

            if not matched_payment_entry:

                for entry in payment_entries:

                    if (
                        entry.party == customer_name
                        or entry.title == customer_name
                    ):

                        matched_payment_entry = entry
                        break

            # -----------------------------------------
            # Payment Entry Not Found
            # -----------------------------------------

            if not matched_payment_entry:

                frappe.throw(
                    "No matching Payment Entry found for Customer "
                    + customer_name
                )

            # -----------------------------------------
            # Get Payment Entry
            # -----------------------------------------

            payment_entry = frappe.get_doc(
                "Payment Entry",
                matched_payment_entry.name
            )

            # -----------------------------------------
            # Update Reference Number
            # -----------------------------------------

            if payment_entry.reference_no != stripe_payment_id:

                if payment_entry.docstatus == 0:

                    payment_entry.reference_no = (
                        stripe_payment_id
                    )

                    payment_entry.save(
                        ignore_permissions=True
                    )

                elif payment_entry.docstatus == 1:

                    # Submitted Payment Entries cannot normally
                    # be saved again. Update the field directly.
                    payment_entry.db_set(
                        "reference_no",
                        stripe_payment_id,
                        update_modified=True
                    )

                frappe.db.commit()

            # -----------------------------------------
            # Return Success
            # -----------------------------------------

            return {

                "success": True,

                "message":
                    "Payment Entry reference number updated successfully",

                "customer":
                    customer_name,

                "mobile_no":
                    mobile_no,

                "payment_entry":
                    payment_entry.name,

                "stripe_payment_id":
                    stripe_payment_id,

                "reference_no":
                    stripe_payment_id

            }

        # =================================================
        # FLOW 2: PAYMENT COLLECTION ID IS PRESENT
        # EXISTING PAYMENT COLLECTION PROCESSING
        # =================================================

        # -----------------------------------------
        # Switch to Administrator
        # -----------------------------------------

        frappe.set_user("Administrator")

        # -----------------------------------------
        # Get Payment Collection
        # -----------------------------------------

        if not frappe.db.exists(
            "Payment Collection",
            payment_collection_id
        ):

            frappe.throw(
                f"Payment Collection "
                f"{payment_collection_id} does not exist"
            )

        payment_collection = frappe.get_doc(
            "Payment Collection",
            payment_collection_id
        )

        # -----------------------------------------
        # Get Stripe Payment Link ID
        # -----------------------------------------

        stripe_payment_link_id = (
            payment_collection.stripe_payment_link_id
        )

        # -----------------------------------------
        # Stripe Amount
        # -----------------------------------------

        stripe_amount = (
            stripe_data.get("amount_received")
            or stripe_data.get("amount")
            or 0
        )

        stripe_payment_amount = (
            float(stripe_amount) / 100
        )

        if stripe_payment_amount <= 0:

            frappe.throw(
                "Stripe payment amount is zero"
            )

        # -----------------------------------------
        # Stripe Currency
        # -----------------------------------------

        stripe_currency = (
            stripe_data.get("currency") or ""
        ).upper()

        # -----------------------------------------
        # Find Child Table Automatically
        # -----------------------------------------

        meta = frappe.get_meta("Payment Collection")

        child_table_field = None
        child_doctype = None

        for field in meta.fields:

            if field.fieldtype != "Table":
                continue

            if not field.options:
                continue

            child_meta = frappe.get_meta(
                field.options
            )

            has_sales_invoice = False
            has_amount = False

            for child_field in child_meta.fields:

                if child_field.fieldname == "sales_invoice":
                    has_sales_invoice = True

                if child_field.fieldname == "amount":
                    has_amount = True

            if has_sales_invoice and has_amount:

                child_table_field = field.fieldname
                child_doctype = field.options

                break

        if not child_table_field:

            frappe.throw(
                "Could not find Payment Collection child table "
                "containing sales_invoice and amount fields"
            )

        # -----------------------------------------
        # Get Invoice Rows
        # -----------------------------------------

        invoice_rows = getattr(
            payment_collection,
            child_table_field
        ) or []

        if not invoice_rows:

            frappe.throw(
                f"No Sales Invoices found in "
                f"Payment Collection "
                f"{payment_collection_id}"
            )

        # -----------------------------------------
        # Calculate Total Collection Amount
        # -----------------------------------------

        total_collection_amount = 0

        for row in invoice_rows:

            row_amount = float(
                row.amount or 0
            )

            if row_amount > 0:

                total_collection_amount += row_amount

        # -----------------------------------------
        # Validate Stripe Amount
        # -----------------------------------------

        if round(
            stripe_payment_amount,
            2
        ) != round(
            total_collection_amount,
            2
        ):

            frappe.throw(
                f"Payment amount mismatch. "
                f"Stripe: {stripe_payment_amount}, "
                f"Payment Collection: "
                f"{total_collection_amount}"
            )

        # -----------------------------------------
        # Results
        # -----------------------------------------

        created_payment_entries = []

        skipped_payment_entries = []

        # -----------------------------------------
        # Process Each Invoice
        # -----------------------------------------

        for row in invoice_rows:

            invoice_name = row.sales_invoice

            row_amount = float(
                row.amount or 0
            )

            if not invoice_name:
                continue

            if row_amount <= 0:
                continue

            # -------------------------------------
            # Sales Invoice Exists
            # -------------------------------------

            if not frappe.db.exists(
                "Sales Invoice",
                invoice_name
            ):

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} does not exist"
                )

            invoice = frappe.get_doc(
                "Sales Invoice",
                invoice_name
            )

            # -------------------------------------
            # Invoice Submitted
            # -------------------------------------

            if invoice.docstatus != 1:

                frappe.throw(
                    f"Sales Invoice "
                    f"{invoice_name} is not submitted"
                )

            # -------------------------------------
            # Currency Check
            # -------------------------------------

            invoice_currency = (
                invoice.currency or ""
            ).upper()

            if stripe_currency != invoice_currency:

                frappe.throw(
                    f"Currency mismatch for "
                    f"{invoice.name}. "
                    f"Stripe: {stripe_currency}, "
                    f"Invoice: {invoice_currency}"
                )

            # -------------------------------------
            # Outstanding Amount
            # -------------------------------------

            outstanding_amount = float(
                invoice.outstanding_amount or 0
            )

            # -------------------------------------
            # Already Paid
            # -------------------------------------

            if outstanding_amount <= 0:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "reason":
                        "Invoice is already fully paid",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Do Not Allocate More Than Outstanding
            # -------------------------------------

            if row_amount > outstanding_amount:

                frappe.throw(
                    f"Payment Collection amount "
                    f"{row_amount} is greater than "
                    f"outstanding amount "
                    f"{outstanding_amount} for "
                    f"{invoice.name}"
                )

            # -------------------------------------
            # Check Duplicate
            # -------------------------------------

            existing_payment = frappe.db.sql(
                """
                SELECT
                    pe.name
                FROM `tabPayment Entry` pe
                INNER JOIN `tabPayment Entry Reference` per
                    ON per.parent = pe.name
                WHERE
                    pe.reference_no = %s
                    AND per.reference_doctype =
                        'Sales Invoice'
                    AND per.reference_name = %s
                    AND pe.docstatus = 1
                LIMIT 1
                """,
                (
                    stripe_payment_id,
                    invoice.name
                ),
                as_dict=True
            )

            if existing_payment:

                skipped_payment_entries.append({

                    "sales_invoice":
                        invoice.name,

                    "payment_entry":
                        existing_payment[0].name,

                    "reason":
                        "Payment Entry already exists",

                    "amount":
                        row_amount

                })

                continue

            # -------------------------------------
            # Customer / Company
            # -------------------------------------

            customer = invoice.customer

            company = invoice.company

            # -------------------------------------
            # Invoice Custom Fields
            # -------------------------------------

            greatgrandparent_name = (
                invoice.greatgrandparent_name
            )

            grandparent_name = (
                invoice.grandparent_name
            )

            parent_name = (
                invoice.parent_name
            )

            cluster = (
                invoice.cluster
            )

            tower = (
                invoice.tower
            )

            # -------------------------------------
            # Create Payment Entry
            # -------------------------------------

            payment = frappe.get_doc({

                "doctype":
                    "Payment Entry",

                "payment_type":
                    "Receive",

                "company":
                    company,

                "greatgrandparent_name":
                    greatgrandparent_name,

                "grandparent_name":
                    grandparent_name,

                "parent_name":
                    parent_name,

                "cluster":
                    cluster,

                "tower":
                    tower,

                "party_type":
                    "Customer",

                "party":
                    customer,

                "mode_of_payment":
                    "Stripe",

                "paid_amount":
                    row_amount,

                "received_amount":
                    row_amount,

                "reference_no":
                    stripe_payment_id,

                "reference_date":
                    today(),

                "references": [
                    {
                        "reference_doctype":
                            "Sales Invoice",

                        "reference_name":
                            invoice.name,

                        "allocated_amount":
                            row_amount
                    }
                ]

            })

            # -------------------------------------
            # Exchange Rate
            # -------------------------------------

            payment.target_exchange_rate = 1

            payment.source_exchange_rate = 1

            # -------------------------------------
            # Paid To
            # -------------------------------------

            payment.paid_to = (
                "Bank of Baroda- Go Green - GG"
            )

            # -------------------------------------
            # Paid From
            # -------------------------------------

            payment.paid_from = invoice.debit_to

            # -------------------------------------
            # Insert
            # -------------------------------------

            payment.insert(
                ignore_permissions=True
            )

            # -------------------------------------
            # Submit
            # -------------------------------------

            payment.submit()

            # -------------------------------------
            # Add Result
            # -------------------------------------

            created_payment_entries.append({

                "payment_entry":
                    payment.name,

                "sales_invoice":
                    invoice.name,

                "customer":
                    customer,

                "amount":
                    row_amount,

                "currency":
                    stripe_currency

            })

        # =================================================
        # COMMIT PAYMENT ENTRIES FIRST
        # =================================================

        frappe.db.commit()

        # =================================================
        # DEACTIVATE STRIPE PAYMENT LINK
        # =================================================

        stripe_payment_link_deactivated = False

        if stripe_payment_link_id:

            try:

                # -----------------------------------------
                # Get Stripe Secret Key
                # -----------------------------------------

                stripe_secret_key = frappe.conf.get(
                    "stripe_secret_key"
                )

                if not stripe_secret_key:

                    frappe.throw(
                        "Stripe secret key is not configured"
                    )

                # -----------------------------------------
                # Deactivate Stripe Payment Link
                # -----------------------------------------

                response = requests.post(

                    f"https://api.stripe.com/v1/payment_links/"
                    f"{stripe_payment_link_id}",

                    headers={
                        "Authorization":
                            f"Bearer {stripe_secret_key}"
                    },

                    data={
                        "active": "false"
                    },

                    timeout=30

                )

                # -----------------------------------------
                # Check Stripe Response
                # -----------------------------------------

                if response.status_code != 200:

                    frappe.log_error(
                        response.text,
                        "Stripe Payment Link Deactivation Failed"
                    )

                else:

                    stripe_result = response.json()

                    if stripe_result.get("active") is False:

                        stripe_payment_link_deactivated = True

                    else:

                        frappe.log_error(
                            str(stripe_result),
                            "Stripe Payment Link "
                            "Deactivation Unexpected Response"
                        )

            except Exception:

                frappe.log_error(
                    frappe.get_traceback(),
                    "Stripe Payment Link Deactivation Error"
                )

        # =================================================
        # UPDATE PAYMENT COLLECTION
        # =================================================

        if stripe_payment_link_deactivated:

            # -----------------------------------------
            # Optional: Mark Link Inactive
            # -----------------------------------------

            if frappe.get_meta(
                "Payment Collection"
            ).has_field(
                "stripe_payment_link_active"
            ):

                payment_collection.db_set(
                    "stripe_payment_link_active",
                    0
                )

            # -----------------------------------------
            # Optional: Mark Payment Status Paid
            # -----------------------------------------

            if frappe.get_meta(
                "Payment Collection"
            ).has_field(
                "payment_status"
            ):

                payment_collection.db_set(
                    "payment_status",
                    "Paid"
                )

        # =================================================
        # FINAL RESPONSE
        # =================================================

        return {

            "success":
                True,

            "message":
                "Payment Entries created successfully",

            "payment_collection":
                payment_collection_id,

            "stripe_payment_id":
                stripe_payment_id,

            "stripe_payment_link_id":
                stripe_payment_link_id,

            "stripe_payment_link_deactivated":
                stripe_payment_link_deactivated,

            "stripe_amount":
                stripe_payment_amount,

            "currency":
                stripe_currency,

            "total_collection_amount":
                total_collection_amount,

            "payment_entries":
                created_payment_entries,

            "skipped":
                skipped_payment_entries

        }

    except Exception as e:

        # -----------------------------------------
        # Rollback
        # -----------------------------------------

        frappe.db.rollback()

        # -----------------------------------------
        # Log Error
        # -----------------------------------------

        error = frappe.get_traceback()

        frappe.log_error(
            error,
            "Stripe Payment Collection Error"
        )

        # -----------------------------------------
        # Return Error
        # -----------------------------------------

        return {

            "success":
                False,

            "error":
                str(e),

            "traceback":
                error

        }

    finally:

        # -----------------------------------------
        # Restore Original User
        # -----------------------------------------

        frappe.set_user(original_user)
        

import frappe
from frappe.utils import getdate, today

@frappe.whitelist()
def create_payment_collections_from_sales_invoices(to_date=None):

    """
    Create new Payment Collections from all outstanding Sales Invoices.

    Logic:
    1. to_date defaults to today.
    2. Fetch all submitted Sales Invoices up to to_date.
    3. Only fetch invoices with outstanding_amount > 0.
    4. Group invoices by Customer.custom_new_mobile_no.
    5. Skip invoices already present in DRAFT Payment Collections.
    6. Ignore invoices in SUBMITTED Payment Collections.
    7. Always create NEW Payment Collections.
    8. Never update existing Payment Collections.
    """

    # ---------------------------------------------------------
    # DATE
    # ---------------------------------------------------------

    if not to_date:
        to_date = getdate(today())
    else:
        to_date = getdate(to_date)

    # ---------------------------------------------------------
    # START BACKGROUND JOB
    # ---------------------------------------------------------

    frappe.enqueue(
        "gogreen.api.create_payment_collections_background",
        queue="long",
        timeout=3600,
        to_date=to_date
    )

    return {
        "success": True,
        "message": (
            f"Payment Collection creation started "
            f"up to {to_date}."
        )
    }

def create_payment_collections_background(to_date):

    frappe.set_user("Administrator")

    to_date = getdate(to_date)

    logger = frappe.logger("payment_collection")

    logger.info(
        f"Payment Collection process started up to {to_date}"
    )

    # ---------------------------------------------------------
    # FETCH ALL OUTSTANDING SUBMITTED SALES INVOICES
    # ---------------------------------------------------------

    sales_invoices = frappe.get_all(
        "Sales Invoice",
        filters={
            "posting_date": ["<=", to_date],
            "docstatus": 1,
            "outstanding_amount": [">", 0]
        },
        fields=[
            "name",
            "customer",
            "customer_name",
            "posting_date",
            "grand_total",
            "outstanding_amount"
        ],
        order_by="posting_date asc, name asc"
    )

    total_invoices = len(sales_invoices)

    logger.info(
        f"Total outstanding Sales Invoices found: {total_invoices}"
    )

    if not sales_invoices:
        logger.info("No outstanding Sales Invoices found.")
        return

    # ---------------------------------------------------------
    # FETCH ONLY DRAFT PAYMENT COLLECTIONS
    # ---------------------------------------------------------

    draft_payment_collections = frappe.get_all(
        "Payment Collection",
        filters={
            "docstatus": 0
        },
        pluck="name"
    )

    logger.info(
        f"Draft Payment Collections found: "
        f"{len(draft_payment_collections)}"
    )

    # ---------------------------------------------------------
    # GET INVOICES ALREADY PRESENT IN DRAFT COLLECTIONS
    # ---------------------------------------------------------

    already_processed_invoices = set()

    if draft_payment_collections:

        existing_invoice_rows = frappe.get_all(
            "Sales Invoice Collection",
            filters={
                "parent": [
                    "in",
                    draft_payment_collections
                ],
                "parenttype": "Payment Collection",
                "sales_invoice": ["is", "set"]
            },
            fields=[
                "sales_invoice",
                "parent"
            ]
        )

        for row in existing_invoice_rows:

            if row.sales_invoice:

                already_processed_invoices.add(
                    row.sales_invoice
                )

    logger.info(
        f"Already processed invoices in Draft Payment Collections: "
        f"{len(already_processed_invoices)}"
    )

    # ---------------------------------------------------------
    # GET UNIQUE CUSTOMER NAMES
    # ---------------------------------------------------------

    customer_names = list(
        set(
            invoice.customer
            for invoice in sales_invoices
            if invoice.customer
        )
    )

    # ---------------------------------------------------------
    # CUSTOMER → MOBILE MAP
    # ---------------------------------------------------------

    customer_mobile_map = {}

    batch_size = 500

    for start in range(
        0,
        len(customer_names),
        batch_size
    ):

        batch = customer_names[
            start:start + batch_size
        ]

        customers = frappe.get_all(
            "Customer",
            filters={
                "name": ["in", batch]
            },
            fields=[
                "name",
                "custom_new_mobile_no"
            ]
        )

        for customer in customers:

            mobile_no = customer.custom_new_mobile_no

            if mobile_no:
                mobile_no = str(
                    mobile_no
                ).strip()

            customer_mobile_map[
                customer.name
            ] = mobile_no

    # ---------------------------------------------------------
    # GROUP INVOICES BY MOBILE NUMBER
    # ---------------------------------------------------------

    invoices_by_mobile = {}

    skipped_no_mobile = 0
    skipped_draft_invoice = 0

    for invoice in sales_invoices:

        # -----------------------------------------------------
        # SKIP IF INVOICE EXISTS IN DRAFT COLLECTION
        # -----------------------------------------------------

        if invoice.name in already_processed_invoices:

            skipped_draft_invoice += 1

            logger.info(
                f"Skipping invoice {invoice.name}. "
                f"Already exists in Draft Payment Collection."
            )

            continue

        # -----------------------------------------------------
        # GET CUSTOMER MOBILE NUMBER
        # -----------------------------------------------------

        customer = invoice.customer

        mobile_no = customer_mobile_map.get(customer)

        # -----------------------------------------------------
        # SKIP IF MOBILE NUMBER IS EMPTY
        # -----------------------------------------------------

        if not mobile_no:

            skipped_no_mobile += 1

            logger.warning(
                f"Skipping {invoice.name}. "
                f"Customer {customer} has no "
                f"custom_new_mobile_no."
            )

            continue

        # -----------------------------------------------------
        # GROUP BY MOBILE NUMBER
        # -----------------------------------------------------

        if mobile_no not in invoices_by_mobile:

            invoices_by_mobile[mobile_no] = []

        invoices_by_mobile[mobile_no].append(invoice)

    # ---------------------------------------------------------
    # CREATE NEW PAYMENT COLLECTIONS
    # ---------------------------------------------------------

    created_count = 0
    added_invoice_count = 0
    skipped_collection_count = 0

    for mobile_no, invoices in invoices_by_mobile.items():

        try:

            # -------------------------------------------------
            # CREATE NEW PAYMENT COLLECTION
            # -------------------------------------------------

            payment_collection = frappe.new_doc(
                "Payment Collection"
            )

            # -------------------------------------------------
            # MOBILE NUMBER
            # -------------------------------------------------

            payment_collection.mobile_number = mobile_no

            # -------------------------------------------------
            # TO DATE
            # -------------------------------------------------

            if hasattr(payment_collection, "to_date"):

                payment_collection.to_date = to_date

            # -------------------------------------------------
            # TOTAL AMOUNT
            # -------------------------------------------------

            total_amount = 0
            new_invoice_count = 0

            # -------------------------------------------------
            # ADD SALES INVOICE CHILD ROWS
            # -------------------------------------------------

            for invoice in invoices:

                # ---------------------------------------------
                # CHECK DRAFT DUPLICATE
                # ---------------------------------------------

                if invoice.name in already_processed_invoices:
                    continue

                # ---------------------------------------------
                # GET OUTSTANDING AMOUNT
                # ---------------------------------------------

                outstanding_amount = (
                    invoice.outstanding_amount or 0
                )

                if outstanding_amount <= 0:
                    continue

                # ---------------------------------------------
                # APPEND CHILD ROW
                # ---------------------------------------------

                row = payment_collection.append(
                    "sales_invoice_collection",
                    {}
                )

                # Customer Name
                row.customer_name = (
                    invoice.customer_name
                    or invoice.customer
                )

                # Sales Invoice
                row.sales_invoice = invoice.name
                row.posting_date=invoice.posting_date

                # Outstanding Amount
                row.amount = outstanding_amount

                # Update Total
                total_amount += outstanding_amount

                new_invoice_count += 1
                added_invoice_count += 1

                # Update duplicate set
                already_processed_invoices.add(
                    invoice.name
                )

                logger.info(
                    f"Added invoice {invoice.name} "
                    f"to Payment Collection. "
                    f"Outstanding: {outstanding_amount}"
                )

            # -------------------------------------------------
            # INSERT ONLY IF INVOICES ARE AVAILABLE
            # -------------------------------------------------

            if new_invoice_count > 0:

                payment_collection.total_amount = total_amount

                payment_collection.insert(
                    ignore_permissions=True
                )

                created_count += 1

                logger.info(
                    f"Created Payment Collection "
                    f"{payment_collection.name}. "
                    f"Mobile: {mobile_no}. "
                    f"Invoices: {new_invoice_count}. "
                    f"Total Amount: {total_amount}"
                )

            else:

                skipped_collection_count += 1

                logger.info(
                    f"No eligible invoices for mobile "
                    f"{mobile_no}. Payment Collection not created."
                )

        except Exception:

            frappe.log_error(
                frappe.get_traceback(),
                f"Payment Collection Error - {mobile_no}"
            )

    # ---------------------------------------------------------
    # FINAL LOG
    # ---------------------------------------------------------

    logger.info(
        f"""
        Payment Collection process completed.

        To Date:
            {to_date}

        Total Outstanding Sales Invoices:
            {total_invoices}

        Unique Mobile Numbers:
            {len(invoices_by_mobile)}

        Payment Collections Created:
            {created_count}

        New Invoice Rows Added:
            {added_invoice_count}

        Invoices Skipped (Already in Draft):
            {skipped_draft_invoice}

        Invoices without Mobile:
            {skipped_no_mobile}

        Mobile Groups Without Eligible Invoices:
            {skipped_collection_count}
        """
    )

    # ---------------------------------------------------------
    # COMMIT
    # ---------------------------------------------------------

    frappe.db.commit()
    
@frappe.whitelist()
def create_stripe_payment_links_for_payment_collections():
    """
    Create Stripe Payment Links for all Draft Payment Collections
    which do not already have a Stripe Payment Link.

    One Stripe Payment Link is created per Payment Collection.

    Example:

        Payment Collection:
            PAY-2026-09-00001

        Total Amount:
            450 AED

        Stripe Metadata:
            payment_collection = PAY-2026-09-00001
    """

    import concurrent.futures
    import time

    # -------------------------------------------------------------
    # START LOG
    # -------------------------------------------------------------

    print("\n" + "=" * 100)
    print("STARTING STRIPE PAYMENT COLLECTION LINK CREATION")
    print("=" * 100)

    # -------------------------------------------------------------
    # STRIPE SECRET KEY
    # -------------------------------------------------------------

    print("\n[1] Checking Stripe Secret Key...")

    stripe_secret_key = frappe.conf.get(
        "stripe_secret_key"
    )

    if not stripe_secret_key:

        print(
            "[ERROR] Stripe Secret Key is NOT configured!"
        )

        frappe.throw(
            "Stripe Secret Key is not configured."
        )

    print(
        "[2] Stripe Secret Key found."
    )

    # -------------------------------------------------------------
    # STRIPE PAYMENT LINKS API
    # -------------------------------------------------------------

    stripe_url = (
        "https://api.stripe.com/v1/payment_links"
    )

    # -------------------------------------------------------------
    # COUNTERS
    # -------------------------------------------------------------

    created = 0
    failed = 0
    skipped = 0
    batch_number = 0

    # Keep track of every collection attempted in this run.
    # This prevents failed Stripe requests from being fetched
    # repeatedly in an endless loop.
    processed_payment_collections = set()

    # -------------------------------------------------------------
    # BATCH SETTINGS
    # -------------------------------------------------------------

    BATCH_SIZE = 50
    MAX_WORKERS = 10

    print("\n" + "-" * 100)
    print("STARTING BATCH PROCESSING")
    print(f"Batch Size    : {BATCH_SIZE}")
    print(f"Workers       : {MAX_WORKERS}")
    print(f"Stripe API    : {stripe_url}")
    print("-" * 100)

    # =============================================================
    # PROCESS UNTIL NO PAYMENT COLLECTIONS ARE LEFT
    # =============================================================

    while True:

        batch_number += 1

        print("\n")
        print("#" * 100)

        print(
            f"BATCH {batch_number} STARTED"
        )

        print("#" * 100)

        # ---------------------------------------------------------
        # GET NEXT 50 PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Fetching next {BATCH_SIZE} Payment Collections..."
        )

        collection_filters = {
            # Only Draft Payment Collections
            "docstatus": 0
        }

        # Exclude collections already attempted in this run.
        # This also prevents failed Stripe requests from causing
        # the same records to be fetched forever.
        if processed_payment_collections:
            collection_filters["name"] = [
                "not in",
                list(processed_payment_collections)
            ]

        payment_collections = frappe.get_all(
            "Payment Collection",

            filters=collection_filters,

            # Include both NULL and empty-string Stripe links.
            or_filters=[
                {
                    "stripe_payment_link": ["is", "not set"]
                },
                {
                    "stripe_payment_link": ["=", ""]
                }
            ],

            fields=[
                "name",
                "mobile_number",
                "total_amount",
                "stripe_payment_link"
            ],

            order_by="creation asc",

            limit_page_length=BATCH_SIZE
        )

        # Mark this batch as attempted before processing it.
        for payment_collection in payment_collections:
            processed_payment_collections.add(
                payment_collection.name
            )

        print(
            f"[Batch {batch_number}] "
            f"Payment Collections fetched: "
            f"{len(payment_collections)}"
        )

        # ---------------------------------------------------------
        # NO MORE PAYMENT COLLECTIONS
        # ---------------------------------------------------------

        if not payment_collections:

            print("\n" + "=" * 100)
            print("NO MORE PAYMENT COLLECTIONS FOUND")
            print("=" * 100)

            break

        # ---------------------------------------------------------
        # PROCESSING
        # ---------------------------------------------------------

        print(
            f"[Batch {batch_number}] "
            f"Processing "
            f"{len(payment_collections)} Payment Collections..."
        )

        print(
            f"[Batch {batch_number}] "
            f"First Payment Collection : "
            f"{payment_collections[0].name}"
        )

        print(
            f"[Batch {batch_number}] "
            f"Last Payment Collection  : "
            f"{payment_collections[-1].name}"
        )

        batch_created = 0
        batch_failed = 0

        # =========================================================
        # PREPARE STRIPE TASKS
        #
        # IMPORTANT:
        #
        # Only plain data is passed to worker threads.
        #
        # No frappe.db / frappe.get_doc inside workers.
        # =========================================================

        payment_collection_tasks = []

        for index, payment_collection in enumerate(
            payment_collections,
            start=1
        ):

            try:

                # ---------------------------------------------------------
                # FETCH CUSTOMER NAME FROM FIRST CHILD-TABLE ROW
                # ---------------------------------------------------------

                print(
                    f"[{payment_collection.name}] "
                    "Fetching first Sales Invoice..."
                )

                first_invoice_row = frappe.get_all(
                    "Sales Invoice Collection",
                    filters={
                        "parent": payment_collection.name,
                        "parenttype": "Payment Collection"
                    },
                    fields=["sales_invoice"],
                    order_by="idx asc",
                    limit_page_length=1
                )

                customer_name = ""

                if first_invoice_row:

                    sales_invoice = (
                        first_invoice_row[0].get("sales_invoice")
                    )

                    print(
                        f"[{payment_collection.name}] "
                        f"First Sales Invoice: {sales_invoice}"
                    )

                    if sales_invoice:

                        customer = frappe.db.get_value(
                            "Sales Invoice",
                            sales_invoice,
                            "customer"
                        )

                        if customer:
                            customer_name = frappe.db.get_value(
                                "Customer",
                                customer,
                                "customer_name"
                            ) or ""

                print(
                    f"[{payment_collection.name}] "
                    f"Customer Name: {customer_name}"
                )

                payment_collection_tasks.append({

                    "payment_collection_name":
                        payment_collection.name,

                    "total_amount":
                        payment_collection.total_amount or 0,

                    "customer_name":
                        customer_name,

                    "index":
                        index
                })

            except Exception:

                batch_failed += 1
                failed += 1

                error_message = (
                    frappe.get_traceback()
                )

                print(
                    f"[{payment_collection.name}] "
                    f"Failed to prepare Stripe task"
                )

                print(
                    error_message
                )

                frappe.log_error(
                    error_message,
                    (
                        "Payment Collection "
                        "Task Preparation Error - "
                        f"{payment_collection.name}"
                    )
                )

        # =========================================================
        # START CONCURRENT STRIPE WORKERS
        # =========================================================

        print("\n")

        print(
            f"[Batch {batch_number}] "
            f"Starting {MAX_WORKERS} concurrent workers..."
        )

        with concurrent.futures.ThreadPoolExecutor(
            max_workers=MAX_WORKERS
        ) as executor:

            future_to_payment_collection = {}

            # -----------------------------------------------------
            # SUBMIT STRIPE REQUESTS
            # -----------------------------------------------------

            for task in payment_collection_tasks:

                payment_collection_name = (
                    task[
                        "payment_collection_name"
                    ]
                )

                total_amount = (
                    task[
                        "total_amount"
                    ]
                )

                customer_name = (
                    task.get("customer_name") or ""
                )

                index = task[
                    "index"
                ]

                print(
                    f"[Batch {batch_number}] "
                    f"Submitting "
                    f"Payment Collection "
                    f"{index}/{len(payment_collection_tasks)}: "
                    f"{payment_collection_name}"
                )

                future = executor.submit(

                    create_single_payment_collection_link,

                    payment_collection_name,

                    total_amount,

                    customer_name,

                    stripe_secret_key,

                    stripe_url,

                    batch_number,

                    index,

                    len(payment_collection_tasks)
                )

                future_to_payment_collection[
                    future
                ] = payment_collection_name

                # -------------------------------------------------
                # SMALL RATE LIMITING DELAY
                # -------------------------------------------------

                time.sleep(
                    0.05
                )

            # -----------------------------------------------------
            # PROCESS COMPLETED STRIPE REQUESTS
            # -----------------------------------------------------

            for future in concurrent.futures.as_completed(
                future_to_payment_collection
            ):

                payment_collection_name = (
                    future_to_payment_collection[
                        future
                    ]
                )

                try:

                    result = future.result()

                    # =================================================
                    # SUCCESS
                    # =================================================

                    if result.get("success"):

                        payment_link = (
                            result.get(
                                "payment_link"
                            )
                        )

                        payment_link_id = (
                            result.get(
                                "payment_link_id"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"SUCCESS"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link ID: "
                            f"{payment_link_id}"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Link: "
                            f"{payment_link}"
                        )

                        # -------------------------------------------------
                        # MAIN THREAD - SAFE Frappe DB UPDATE
                        # -------------------------------------------------

                        frappe.db.set_value(

                            "Payment Collection",

                            payment_collection_name,

                            {
                                "stripe_payment_link":
                                    payment_link,

                                "stripe_payment_link_id":
                                    payment_link_id,

                                "stripe_payment_status":
                                    "Created"
                            },

                            update_modified=False
                        )

                        batch_created += 1
                        created += 1

                        print(
                            f"[{payment_collection_name}] "
                            f"Payment Collection updated."
                        )

                        print(
                            f"Total Created : "
                            f"{created}"
                        )

                    # =================================================
                    # FAILED
                    # =================================================

                    else:

                        batch_failed += 1
                        failed += 1

                        error_message = (
                            result.get(
                                "error",
                                "Unknown error"
                            )
                        )

                        print("\n")

                        print(
                            f"[{payment_collection_name}] "
                            f"FAILED"
                        )

                        print(
                            f"[{payment_collection_name}] "
                            f"Error: "
                            f"{error_message}"
                        )

                        frappe.log_error(
                            error_message,
                            (
                                "Payment Collection "
                                "Payment Link Error - "
                                f"{payment_collection_name}"
                            )
                        )

                except Exception:

                    batch_failed += 1
                    failed += 1

                    error_message = (
                        frappe.get_traceback()
                    )

                    print("\n")
                    print("!" * 100)

                    print(
                        f"EXCEPTION FOR PAYMENT COLLECTION: "
                        f"{payment_collection_name}"
                    )

                    print("!" * 100)

                    print(
                        error_message
                    )

                    frappe.log_error(
                        error_message,
                        (
                            "Payment Collection "
                            "Payment Link Exception - "
                            f"{payment_collection_name}"
                        )
                    )

        # =========================================================
        # COMMIT AFTER EACH BATCH
        # =========================================================

        print("\n")
        print("-" * 100)

        print(
            f"BATCH {batch_number} COMPLETED"
        )

        print(
            f"Batch Size       : "
            f"{len(payment_collections)}"
        )

        print(
            f"Batch Created    : "
            f"{batch_created}"
        )

        print(
            f"Batch Failed     : "
            f"{batch_failed}"
        )

        print(
            f"Total Created    : "
            f"{created}"
        )

        print(
            f"Total Failed     : "
            f"{failed}"
        )

        print(
            f"Committing Batch {batch_number}..."
        )

        frappe.db.commit()

        print(
            f"Batch {batch_number} "
            f"COMMITTED SUCCESSFULLY"
        )

        print("-" * 100)

    # =============================================================
    # FINAL COMMIT
    # =============================================================

    print("\n")
    print("=" * 100)

    print(
        "PAYMENT COLLECTION STRIPE LINK CREATION COMPLETED"
    )

    print("=" * 100)

    frappe.db.commit()

    print(
        f"Total Created : {created}"
    )

    print(
        f"Total Failed  : {failed}"
    )

    print(
        f"Total Batches : {batch_number}"
    )

    print("=" * 100)

    return {

        "created":
            created,

        "failed":
            failed,

        "batches":
            batch_number
    }
    
def create_single_payment_collection_link(
    payment_collection_name,
    total_amount,
    customer_name,
    stripe_secret_key,
    stripe_url,
    batch_number,
    index,
    total_count
):
    """
    Create one Stripe Payment Link for one
    Payment Collection.

    IMPORTANT:

    This function only talks to Stripe.

    It does NOT use frappe.db or frappe.get_doc.
    """

    import requests

    try:

        # ---------------------------------------------------------
        # VALIDATE AMOUNT
        # ---------------------------------------------------------

        total_amount = (
            total_amount or 0
        )

        if float(total_amount) <= 0:

            return {
                "success": False,
                "error": (
                    "Payment Collection total amount "
                    "must be greater than 0."
                )
            }

        # ---------------------------------------------------------
        # AMOUNT IN FILS
        # ---------------------------------------------------------

        amount_in_fils = int(
            round(
                float(total_amount) * 100
            )
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount: {total_amount} AED"
        )

        print(
            f"[Batch {batch_number}] "
            f"[{payment_collection_name}] "
            f"Amount in fils: {amount_in_fils}"
        )

        # ---------------------------------------------------------
        # STRIPE HEADERS
        # ---------------------------------------------------------

        headers = {

            "Authorization":
                f"Bearer {stripe_secret_key}",

            "Content-Type":
                "application/x-www-form-urlencoded"
        }

        # ---------------------------------------------------------
        # STRIPE PAYMENT LINK DATA
        # ---------------------------------------------------------

        data = {

	    # -----------------------------------------------------
	    # CURRENCY
	    # -----------------------------------------------------

	    "line_items[0][price_data][currency]": "aed",

	    # -----------------------------------------------------
	    # PRODUCT NAME
	    # Displayed on Stripe Checkout
	    # -----------------------------------------------------

	    "line_items[0][price_data][product_data][name]":
		f"Go Green Service - {customer_name}",

	    # -----------------------------------------------------
	    # PRODUCT DESCRIPTION
	    # Display customer and payment collection details
	    # -----------------------------------------------------

	    "line_items[0][price_data][product_data][description]":
		f"Customer: {customer_name} | Payment Collection: {payment_collection_name}",

	    # -----------------------------------------------------
	    # AMOUNT
	    # -----------------------------------------------------

	    "line_items[0][price_data][unit_amount]":
		str(amount_in_fils),

	    # -----------------------------------------------------
	    # QUANTITY
	    # -----------------------------------------------------

	    "line_items[0][quantity]": "1",

	    # -----------------------------------------------------
	    # AFTER PAYMENT
	    # -----------------------------------------------------

	    "after_completion[type]": "hosted_confirmation",

	    # -----------------------------------------------------
	    # PAYMENT LINK METADATA
	    # -----------------------------------------------------

	    "metadata[payment_collection]":
		payment_collection_name,

	    "metadata[customer_name]":
		customer_name,

	    # -----------------------------------------------------
	    # PAYMENT INTENT METADATA
	    # -----------------------------------------------------

	    "payment_intent_data[metadata][payment_collection]":
		payment_collection_name,

	    "payment_intent_data[metadata][customer_name]":
		customer_name
	}
        # ---------------------------------------------------------
        # CREATE PAYMENT LINK
        # ---------------------------------------------------------

        response = requests.post(

            stripe_url,

            headers=headers,

            data=data,

            timeout=60
        )

        # ---------------------------------------------------------
        # STRIPE ERROR
        # ---------------------------------------------------------

        if response.status_code != 200:

            print(
                f"[{payment_collection_name}] "
                f"Stripe HTTP Error: "
                f"{response.status_code}"
            )

            print(
                f"[{payment_collection_name}] "
                f"Stripe Response: "
                f"{response.text}"
            )

            return {

                "success":
                    False,

                "error":
                    (
                        f"HTTP {response.status_code}: "
                        f"{response.text}"
                    )
            }

        # ---------------------------------------------------------
        # RESPONSE
        # ---------------------------------------------------------

        stripe_data = (
            response.json()
        )

        payment_link = (
            stripe_data.get(
                "url"
            )
        )

        payment_link_id = (
            stripe_data.get(
                "id"
            )
        )

        # ---------------------------------------------------------
        # VALIDATE URL
        # ---------------------------------------------------------

        if not payment_link:

            return {

                "success":
                    False,

                "error":
                    (
                        "Stripe did not return "
                        "Payment Link URL."
                    )
            }

        # ---------------------------------------------------------
        # SUCCESS
        # ---------------------------------------------------------

        return {

            "success":
                True,

            "payment_collection":
                payment_collection_name,

            "payment_link":
                payment_link,

            "payment_link_id":
                payment_link_id,

            "amount":
                total_amount
        }

    except Exception:

        return {

            "success":
                False,

            "error":
                (
                    "Exception while creating Stripe "
                    "Payment Link:\n"
                    f"{__import__('traceback').format_exc()}"
                )
        }

@frappe.whitelist()
def get_cleaner_clusters():

    cleaner_email = frappe.session.user

    clusters = frappe.db.sql("""
        SELECT DISTINCT parent
        FROM `tabCleaner Assign`
        WHERE cleaner_email_id = %s
          AND parenttype = 'Cluster'
        ORDER BY parent
    """, (cleaner_email,), as_dict=True)

    return [d.parent for d in clusters]
    
import time

import frappe
import requests


STRIPE_PAYMENT_LINKS_URL = "https://api.stripe.com/v1/payment_links"

BATCH_SIZE = 50              # links processed per batch
PAUSE_BETWEEN_BATCHES = 1    # seconds; keeps us well under Stripe rate limits
MAX_RETRIES = 4              # retries on 429 / 5xx / network errors
JOB_ID = "deactivate_stripe_payment_collection_links"


# ---------------------------------------------------------------------------
# Stripe helpers
# ---------------------------------------------------------------------------

def _stripe_request(session, method, url, **kwargs):
    """Call Stripe with retry + backoff on rate limits and temporary errors."""

    for attempt in range(MAX_RETRIES + 1):
        try:
            response = session.request(method, url, timeout=30, **kwargs)
        except requests.RequestException:
            if attempt == MAX_RETRIES:
                raise
            time.sleep(2 ** attempt)
            continue

        if response.status_code == 429 or response.status_code >= 500:
            if attempt == MAX_RETRIES:
                response.raise_for_status()
            retry_after = response.headers.get("Retry-After")
            time.sleep(float(retry_after) if retry_after else 2 ** attempt)
            continue

        response.raise_for_status()
        return response.json()


def _get_active_stripe_payment_links(session):
    """Fetch ALL active Payment Links from Stripe (100 per page)."""

    links = []
    params = {"active": "true", "limit": 100}

    while True:
        payload = _stripe_request(
            session, "GET", STRIPE_PAYMENT_LINKS_URL, params=params
        )
        page = payload.get("data", [])
        links.extend(page)

        if not payload.get("has_more") or not page:
            break

        params["starting_after"] = page[-1]["id"]

    return links


METADATA_KEY = "payment_collection"

DOCSTATUS_LABEL = {
    0: "Draft",
    1: "Submitted",
    2: "Cancelled",
}


def _publish(event, user, data):
    frappe.publish_realtime(event, data, user=user, after_commit=False)


# ---------------------------------------------------------------------------
# Button API: only queues the job, returns immediately (no timeout)
# ---------------------------------------------------------------------------

@frappe.whitelist()
def deactivate_payment_collection_links():

    if not frappe.conf.get("stripe_secret_key"):
        frappe.throw("Stripe secret key is not configured.")

    from frappe.utils.background_jobs import is_job_enqueued

    if is_job_enqueued(JOB_ID):
        return {
            "queued": False,
            "message": "Deactivation is already running. Please wait for it to finish."
        }

    frappe.enqueue(
        "gogreen.api.run_payment_link_deactivation",
        queue="long",
        timeout=7200,
        job_id=JOB_ID,
        user=frappe.session.user,
    )

    return {
        "queued": True,
        "message": "Deactivation started in the background."
    }


# ---------------------------------------------------------------------------
# Background job: does the actual work in batches
# ---------------------------------------------------------------------------

def run_payment_link_deactivation(user):

    event_progress = "stripe_deactivation_progress"
    event_done = "stripe_deactivation_done"

    try:
        secret_key = frappe.conf.get("stripe_secret_key")

        session = requests.Session()
        session.auth = (secret_key, "")

        _publish(event_progress, user, {
            "current": 0, "total": 1,
            "message": "Fetching active Payment Links from Stripe..."
        })

        # 1. All active Stripe links
        active_links = _get_active_stripe_payment_links(session)

        # 2. Status of every Payment Collection in the system
        #    (deleted ones simply won't be in this map)
        pc_status = {
            pc.name: pc.docstatus
            for pc in frappe.get_all(
                "Payment Collection",
                fields=["name", "docstatus"],
            )
        }

        # 3. Decide what to do with each active link
        results = []
        work = []
        no_metadata = 0

        for link in active_links:
            metadata = link.get("metadata") or {}
            pc_name = (metadata.get(METADATA_KEY) or "").strip()

            # Links without payment_collection metadata are left alone
            if not pc_name:
                no_metadata += 1
                continue

            docstatus = pc_status.get(pc_name)

            # Draft Payment Collection -> keep link active
            if docstatus == 0:
                results.append({
                    "payment_collection": pc_name,
                    "payment_link_id": link.get("id"),
                    "pc_status": "Draft",
                    "status": "Skipped (Draft)",
                    "message": "Payment Collection is in Draft, link kept active."
                })
                continue

            pc_state = DOCSTATUS_LABEL.get(docstatus, "Deleted / Not Found")
            work.append((pc_name, pc_state, link))

        total = len(work)

        # 4. Deactivate in batches
        for start in range(0, total, BATCH_SIZE):

            batch = work[start:start + BATCH_SIZE]

            for pc_name, pc_state, link in batch:
                link_id = link.get("id")

                try:
                    updated = _stripe_request(
                        session,
                        "POST",
                        STRIPE_PAYMENT_LINKS_URL + "/" + link_id,
                        data={"active": "false"},
                    )

                    if updated.get("active") is False:
                        status, message = "Deactivated", "Stripe Payment Link deactivated successfully."
                    else:
                        status, message = "Failed", "Stripe did not confirm deactivation."

                except Exception:
                    frappe.log_error(
                        title="Stripe Payment Link Deactivation Failed: " + pc_name,
                        message=frappe.get_traceback(),
                    )
                    status, message = "Failed", "Check Error Log for the Stripe API error."

                results.append({
                    "payment_collection": pc_name,
                    "payment_link_id": link_id,
                    "payment_link": link.get("url"),
                    "pc_status": pc_state,
                    "status": status,
                    "message": message,
                })

            done = min(start + BATCH_SIZE, total)

            _publish(event_progress, user, {
                "current": done,
                "total": total,
                "message": f"{done} of {total} links processed"
            })

            # Commit error logs per batch so nothing is lost if the job dies.
            frappe.db.commit()

            if done < total:
                time.sleep(PAUSE_BETWEEN_BATCHES)

        deactivated_rows = [r for r in results if r["status"] == "Deactivated"]

        summary = {
            "total_active_links_checked": len(active_links),
            "links_without_metadata": no_metadata,
            "skipped_draft": sum(1 for r in results if r["status"] == "Skipped (Draft)"),
            "deactivated": len(deactivated_rows),
            "deactivated_submitted": sum(1 for r in deactivated_rows if r["pc_status"] == "Submitted"),
            "deactivated_cancelled": sum(1 for r in deactivated_rows if r["pc_status"] == "Cancelled"),
            "deactivated_deleted": sum(1 for r in deactivated_rows if r["pc_status"] == "Deleted / Not Found"),
            "failed": sum(1 for r in results if r["status"] == "Failed"),
        }

        # Send counts + only failed rows, so the message stays small.
        _publish(event_done, user, {
            "success": True,
            "summary": summary,
            "failed_rows": [r for r in results if r["status"] == "Failed"],
        })

    except Exception:
        frappe.log_error(
            title="Stripe Payment Link Deactivation Job Failed",
            message=frappe.get_traceback(),
        )
        frappe.db.commit()

        _publish(event_done, user, {
            "success": False,
            "message": "The background job failed. Check the Error Log. "
                       "You can click the button again; it will continue with links that are still active."
        })
