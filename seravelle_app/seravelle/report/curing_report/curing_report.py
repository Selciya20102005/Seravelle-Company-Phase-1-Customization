import frappe
from frappe.utils import date_diff,today,getdate

def execute(filters=None):
    columns=[
        {"label":"Batch","fieldname":"batch","fieldtype":"link","options":"Batch"},
        {"label":"Item","fieldname":"item","fieldtype":"link","options":"Item"},
        {"label":"Qty","fieldname":"qty","fieldtype":"float"},
        {"label":"Made On","fieldname":"made_on","fieldtype":"date"},

        {"label":"Ready On","fieldname":"ready_on","fieldtype":"date"},
        {"label":"Days Left","fieldname":"days_left","fieldtype":"date"},

        {"label":"Curing Status","fieldname":"curing_status","fieldtype":"data"},
]
    result=[]
    data=frappe.get_all("Batch",fields=["name","item","manufacturing_date","custom_ready_to_pack_date","batch_qty"])
    for b in data:
        days_left=None
        if b.custom_ready_to_pack_date:
            days_left=max(0,date_diff(b.custom_ready_to_pack_date,today()))
            status=("Still Curing" if days_left > 0 else "Ready to Pack")
        else:
            status="Date Missing"
        curing_days=frappe.db.get_value("Batch","custom_curing_days")
        # if not curing_days or curing_days <= 0:
        #     continue
        result.append({"batch":b.batch,"item":b.item,"qty":b.batch_qty,"made_on":b.manufacturing_date,
                       "ready_on":b.custom_ready_to_pack_date,"days_left":days_left,"curing_status":status})
    return columns,result