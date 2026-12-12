import re
import frappe

def create_label_item(doc, method=None):
    if doc.workflow_state != "Approved":
        return
    if doc.label_item:
        return
    if not doc.generic_label_item:
        frappe.throw("Please select a Generic Label Item.")
    if not doc.label_text:
        frappe.throw("Please enter the Label Text.")
    generic = frappe.get_doc("Item", doc.generic_label_item)
    clean_text = re.sub(r"[^A-Z0-9]+","-",doc.label_text.upper()).strip("-")
    item_code = f"{generic.item_code}-{clean_text}"

    if frappe.db.exists("Item", item_code):
        doc.db_set("label_item", item_code)
        return

    new_item = frappe.copy_doc(generic)
    new_item.item_code = item_code
    new_item.allow_negative_stock=1
    new_item.valuation_rate=10
    new_item.item_name = f"{generic.item_name} - {doc.label_text}"
    new_item.description = f"Printed label for {doc.label_text}"
    new_item.insert(ignore_permissions=True)
    doc.db_set("label_item", new_item.name)



    
