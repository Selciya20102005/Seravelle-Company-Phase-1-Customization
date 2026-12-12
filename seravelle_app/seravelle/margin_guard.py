import frappe
from frappe.utils import flt
from frappe import _

OVERRIDE_ROLES={"Sales Manager"}

def get_margin(customer_group):
    settings = frappe.get_cached_doc("Seravelle Settings")
    for rule in settings.minimum_margin_rules:
        if rule.customer_group == customer_group:
            return flt(rule.minimum_margin_)
    return None

def validate_margin(doc, method=None):
    if OVERRIDE_ROLES & set(frappe.get_roles()):
        return
    margin = get_margin(doc.customer_group)
    if margin is None or margin >= 100:
        return  
    failing = []
    for row in doc.items:
        if row.get("is_free_item"):
            continue
        bom = frappe.db.get_value("BOM",{"item": row.item_code, "is_default": 1, "is_active": 1, "docstatus": 1},["name", "total_cost", "quantity"],as_dict=True)
        if not bom or not flt(bom.quantity):
            continue  
        cost_per_unit = flt(bom.total_cost) / flt(bom.quantity)
        min_price = cost_per_unit / (1 - margin / 100)

        rate = flt(row.net_rate or row.rate) / (flt(row.conversion_factor) or 1)
        if rate <= 0 or rate < min_price - 0.005:
            message = f"Row {row.idx}: {row.item_code} selling price is too low."
            failing.append(message)
    if failing:
        frappe.throw("<br>".join(failing), title=_("Margin Guard"))

