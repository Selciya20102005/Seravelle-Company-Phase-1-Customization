
 frappe.listview_settings['Batch'] = {
     onload(listview) {
         listview.page.add_inner_button(
             __('Curing Status'),
             function() {
                 frappe.set_route(
                     'query-report',
                     'Curing Report'
                 );
             }
         );
     }
 };





