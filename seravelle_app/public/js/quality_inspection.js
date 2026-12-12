
  function calc(frm){
     const i=flt(frm.doc.custom_inspected_qty)
     const r=flt(frm.doc.custom_rejected_qty)
    const w=i>0 ? flt((r/i)*100,2):0
   if(frm.doc.docstatus===0 && flt(frm.doc.custom_product_wastage_,2)!== w){
         frm.set_value("custom_product_wastage_",w)
     }
     frm.dashboard.set_headline_alert(`wastage ${w}%`,w > 20?"red":"green")
 }
 frappe.ui.form.on("Quality Inspection",{
     refresh:calc,
     custom_inspected_qty:calc,
     custom_rejected_qty:calc
 })