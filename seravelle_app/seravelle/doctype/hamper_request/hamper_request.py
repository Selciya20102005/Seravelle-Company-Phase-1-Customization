# Copyright (c) 2026, Selciya K and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

price_list="Corporate Hamper Price"
card_item="SER-GIFT-CARD"
service_item="SER-GIFT-PRINT-SVC"
printer="Meraki Card Printer"


class HamperRequest(Document):
    def validate(self):
        if not(self.customer or self.company_name):
            frappe.throw("Enter the customer or company name")
        if self.fragrance and not self.hamper_lines:
            for i in frappe.get_doc("Product Bundle",self.fragrance).items:
                self.append("hamper_lines",{"item_code":i.item_code,"qty":i.qty})

    def get_customer(self):
        if self.customer:
            return self.get_customer
        name=frappe.db.exists("Customer",{"customer_name":self.company_name})
        if not name:
            name=frappe.get_doc({"doctype":"Customer","customer_name":self.company_name,"customer_group":"Corporate"}).insert(ignore_permissions=True).name
        self.db_set("Customer",name)
        return name
    @frappe.whitelist()
    def create_quotation(self):
        if self.quotation:
             frappe.throw("Quotation already created")
        rate = frappe.db.get_value("Item Price",
             {"item_code": self.fragrance, "price_list": price_list}, "price_list_rate")
        if not rate:
            frappe.throw(f"No {price_list} price for {self.fragrance}")
        q = frappe.get_doc({
             "doctype": "Quotation", "quotation_to": "Customer",
             "party_name": self.get_customer(),
             "selling_price_list": price_list,
             "custom_card_message": self.card_message,
             "items": [{"item_code": self.fragrance, "qty": self.quantity,"price_list_rate": rate, "rate": rate}]}).insert()
        self.db_set({"quotation": q.name, "status": "Quoted"})
        return q.name

    @frappe.whitelist()
    def send_card_to_printer(self):
        if self.purchase_order:
            frappe.throw("Card was already sent for printing ")
        if not frappe.db.get_value("Sales Order Item",{"prevdoc_docname": self.quotation, "docstatus": 1}, "parent"):
            frappe.throw("Create and submit the Sales Order first")
        po = frappe.get_doc({
            "doctype": "Purchase Order", "supplier": printer,
            "is_subcontracted": 1,
            "set_warehouse":"Raw Materials - S",
            "schedule_date": self.delivery_date,
            "custom_card_message": self.card_message,
            "items": [{"item_code": service_item, "qty": self.quantity,
                       "schedule_date": self.delivery_date,
                       "fg_item": card_item, "fg_item_qty": self.quantity}],
        }).insert()
        self.db_set({"purchase_order": po.name, "status": "Card Ordered"})
        return po.name





        

    

    
            
	
