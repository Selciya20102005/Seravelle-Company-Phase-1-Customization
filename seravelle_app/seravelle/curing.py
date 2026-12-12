import frappe
from frappe.utils import getdate,add_days,nowdate,cint
from frappe.utils.user import get_users_with_role

def check_curing(doc,method=None):
    if doc.purpose!="Material Transfer for Manufacture":
        return
    for row in doc.items:
        if not row.s_warehouse:
            continue
        days=frappe.db.get_value("Item",row.item_code,"custom_curing_days")
        if days is None or cint(days)<=0:
            continue
        batches=[]
        bundle=row.get("serial_and_batch_bundle")
        if bundle:
            batches+=frappe.get_all("Serial and Batch Entry",filters={"parent":bundle},pluck="batch_no")
        batches=list(set(filter(None,batches)))
        for batch in batches:
            ready=frappe.db.get_value("Batch","custom_ready_to_pack_date")
            if not ready:
                frappe.throw("Ready to pack date is missing")
            if getdate(ready) > getdate(nowdate()):
                frappe.throw(f"Batch {batch} is still under Curing, it will be ready on {ready}")


def set_ready_date(doc,method=None):
    days=frappe.db.get_value("Item",doc.item,"custom_curing_days")
    if days is None or cint(days)<=0:
        return
    if not doc.manufacturing_date:
        frappe.throw("Manufacturing Date is missing")
    ready=add_days(doc.manufacturing_date,cint(days))
    old=doc.get_doc_before_save()
    if not old or old.custom_ready_to_pack_date!=ready:
        doc.custom_ready_notified=0
    doc.custom_ready_to_pack_date=ready

def notify_ready_batches():
    batches=frappe.get_all("Batch",{"custom_ready_to_pack_date":["<=",nowdate()],"custom_ready_notified":0},pluck="name")
    users=frappe.get_users_with_role("Packaging Staff")
    frappe.sendmail(recipients=users,subject="Batch Ready for packing",message="The following Batches are ready for packing:"+",".join(batches))

    for batch in batches:
        frappe.db.set_value("Batch",batch,"custom_ready_notified",1)





        
    