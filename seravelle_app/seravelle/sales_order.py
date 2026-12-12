import frappe
def validate_branded_label(doc, method=None):
    request_name = doc.custom_branded_label_request
    if not request_name:
        return
    request = frappe.db.get_value("Branded Label Request",request_name,["workflow_state", "label_item", "customer"],as_dict=True)
    if not request:
        frappe.throw("The selected Branded Label Request does not exist.")
    if request.workflow_state != "Approved":
        frappe.throw(
            "This Sales Order cannot be submitted because the restaurant label is not approved.")
    if not request.label_item:
        frappe.throw(
            "The approved Branded Label Request does not have a Label Item.")
    if request.customer != doc.customer:
        frappe.throw(
            "The Branded Label Request belongs to a different customer."
        )
