// Copyright (c) 2026, Selciya K and contributors
// For license information, please see license.txt

frappe.ui.form.on("Branded Label Request",{
    refresh(frm){
        if (frm.is_new() || frm.doc.workflow_state!="Approved")
            return
        frm.add_custom_button(("Create Sales Order"),()=>{
                    frappe.new_doc("Sales Order",{"customer":frm.doc.customer,"custom_branded_label_request":frm.doc.name})
 })
}
})
