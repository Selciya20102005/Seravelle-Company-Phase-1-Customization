import frappe
from frappe.utils import flt

def validate_quality(doc,method=None):
    inspected=flt(doc.custom_inspected_qty)
    rejected=flt(doc.custom_rejected_qty)
    if inspected <=0:
        frappe.throw("The Inspected Qty cannot be less than or equal to Zero")
    if rejected>inspected:
        frappe.throw("The rejected qty cannot be greater than the Inspected Qty")
    if inspected==0 and rejected==0:
        doc.custom_product_wastage_=0
    doc.custom_product_wastage_=(flt(rejected/inspected)*100,2)
def before_submit_inspection(doc, method=None):
    if flt(doc.get("custom_inspected_qty")) <= 0:
        frappe.throw("Inspected Qty must be greater than zero before submitting.")



    
