// Copyright (c) 2026, Selciya K and contributors
// For license information, please see license.txt

frappe.ui.form.on("Hamper Request", {
    refresh(frm) {
        if (frm.is_new()) return;
        if (!frm.doc.quotation)
            frm.add_custom_button("Create Quotation", () => run(frm, "create_quotation"));
        else if (!frm.doc.purchase_order)
            frm.add_custom_button("Send Card to Printer", () => run(frm, "send_card_to_printer"));
    }}
)
