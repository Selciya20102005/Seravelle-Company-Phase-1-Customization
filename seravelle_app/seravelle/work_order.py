import frappe
def replace_branded_label(doc,method=None):
    if not doc.sales_order or doc.docstatus!=0:
        return
    so=frappe.db.get_value("Sales Order",doc.sales_order,["custom_branded_label_request","customer"],as_dict=True)
    if not so or not so.custom_branded_label_request:
        return
    req=frappe.db.get_value("Branded Label Request",so.custom_branded_label_request,["workflow_state","customer","generic_label_item","label_item"],as_dict=True)
    if not req or req.workflow_state!="Approved":
        frappe.throw("The Branded label request is not approved")
    if req.customer!=so.customer:
        frappe.throw("Customer is Mismatched")
    if not req.generic_label_item:
        frappe.throw("Generic Label Item is missing")
    if not req.label_item:
        frappe.throw("Label Item is missing")
    if any(r.item_code==req.label_item for r in doc.required_items):
        return
    row=next((r for r in doc.required_items if r.item_code==req.generic_label_item),None)
    if not row:
        frappe.throw("The generic label item is missing")
    item=frappe.db.get_value("Item",req.label_item,["item_code","item_name","stock_uom"],as_dict=True)
    row.item_code=item.item_code
    row.stock_uom=item.stock_uom
    row.item_name=item.item_name