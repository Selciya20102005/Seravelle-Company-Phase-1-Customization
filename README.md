# Seravelle – Phase 1 Customization

A custom **Frappe / ERPNext (version 16)** app, `seravelle_app`, built for **Seravelle**, a Chennai-based business that makes handmade soaps and candles and sells gift hampers.

Standard ERPNext covers most of Seravelle's daily work (items, BOMs, batches, work orders, quality inspection, quotations, sales orders and purchasing). While mapping the business to ERPNext, I identified five gaps that standard ERPNext does not cover. Phase 1 closes these gaps with five customizations (SC-01 to SC-05), built manually without AI assistance, using Frappe framework concepts. No core file is modified.

---

## SC-01: Margin Guard

**Gap:** ERPNext has no way to set a minimum margin by customer group at Sales Order row level. A wrong price list, a manual rate change or a discount can push the selling rate below the planned margin without any warning.

**Customization:** A margin table in Seravelle Settings (customer group and minimum margin %). When a Sales Order is saved, the system works out the minimum rate from the BOM cost (`BOM cost per unit ÷ (1 − minimum margin)`) and blocks any row priced below it. A Sales Manager can override.

**Frappe concepts:** Single DocType, child table, `doc_events`, server-side validation, role check.

---

## SC-02: Curing Control

**Gap:** Soap needs weeks to cure before packing, but ERPNext has no wait gate. Nothing stops an uncured batch from being packed.

**Customization:** Each unpacked item stores its curing days. The batch's ready-to-pack date is calculated as the made-on date plus the curing days. Packing before that date is blocked, with a Manufacturing Manager override. A daily job emails when a batch is ready, and a Curing Status report shows the days left.

**Frappe concepts:** Custom Fields, `doc_events`, Scheduler Event, Script Report.

---

## SC-03: Batch Quality and Wastage

**Gap:** Standard Quality Inspection records readings, but not the rejected quantity, the reject reason, a batch-level roll-up, a wastage alert or a wastage view.

**Customization:** Quality Inspection gets inspected quantity, rejected quantity. The totals are recalculated on the Batch from all submitted inspections, and an alert is raised when wastage goes above the threshold.

**Frappe concepts:** Custom Fields, `doc_events`, client script, Notification.

---

## SC-04: Corporate Hamper Builder

**Gap:** Corporate hamper details and the card message are typed again and again, once on the quotation and once more for the printer, which risks errors.

**Customization:** A Hamper Request stores the customer, fragrance, quantity, delivery date and card message once. Buttons create a draft Quotation from the Product Bundle and a draft Purchase Order for the printer, both carrying the same message. Drafts are left for review.

**Frappe concepts:** Custom DocType, child table, whitelisted methods, client script buttons, Workflow.

---

## SC-05: Branded Label Request

**Gap:** Restaurants and hotels may want soap with their own name and logo, but ERPNext has no control over artwork, proof evidence, internal approval and label material from request to production.

**Customization:** A Branded Label Request holds the label text, artwork and customer confirmation. It moves through an approval workflow, and only the Artwork Approver can approve. On approval, a label Item is created for the restaurant, and a Sales Order cannot be submitted until the linked request is approved.

**Frappe concepts:** Custom DocType, Workflow, custom role, `doc_events`, Item creation from a hook.

---

## Frappe concepts used

Custom Fields, Custom DocTypes, Single DocType, child tables, Document Events (`doc_events`),hooks, server-side validation, Scheduler Events, client scripts, whitelisted methods, Workflow, roles and permissions, Notifications and Script Reports.

---

## Design principles

- Standard ERPNext documents stay the system of record. Custom code fills gaps only.
- Server-side checks are authoritative.
- Documents that need a human decision are created as drafts.
- Overrides are limited to named roles.

---

## Customization Done on files:


seravelle_app/__init__.py
seravelle_app/config/__init__.py
seravelle_app/fixtures/custom_docperm.json
seravelle_app/fixtures/notification.json
seravelle_app/fixtures/print_format.json
seravelle_app/fixtures/role.json
seravelle_app/fixtures/workflow.json
seravelle_app/fixtures/workflow_action_master.json
seravelle_app/fixtures/workflow_state.json
seravelle_app/hooks.py
seravelle_app/modules.txt
seravelle_app/patches.txt
seravelle_app/patches/__init__.py
seravelle_app/public/.gitkeep
seravelle_app/public/js/batch_list.js
seravelle_app/public/js/quality_inspection.js
seravelle_app/seravelle/.frappe
seravelle_app/seravelle/__init__.py
seravelle_app/seravelle/branded_label_request.py
seravelle_app/seravelle/curing.py
seravelle_app/seravelle/custom/batch.json
seravelle_app/seravelle/custom/item.json
seravelle_app/seravelle/custom/quality_inspection.json
seravelle_app/seravelle/custom/quotation.json
seravelle_app/seravelle/custom/sales_order.json
seravelle_app/seravelle/custom/work_order.json
seravelle_app/seravelle/doctype/__init__.py
seravelle_app/seravelle/doctype/branded_label_request/__init__.py
seravelle_app/seravelle/doctype/branded_label_request/branded_label_request.js
seravelle_app/seravelle/doctype/branded_label_request/branded_label_request.json
seravelle_app/seravelle/doctype/branded_label_request/branded_label_request.py
seravelle_app/seravelle/doctype/branded_label_request/test_branded_label_request.py
seravelle_app/seravelle/doctype/hamper_request/__init__.py
seravelle_app/seravelle/doctype/hamper_request/hamper_request.js
seravelle_app/seravelle/doctype/hamper_request/hamper_request.json
seravelle_app/seravelle/doctype/hamper_request/hamper_request.py
seravelle_app/seravelle/doctype/hamper_request/test_hamper_request.py
seravelle_app/seravelle/doctype/hamper_request_line/__init__.py
seravelle_app/seravelle/doctype/hamper_request_line/hamper_request_line.json
seravelle_app/seravelle/doctype/hamper_request_line/hamper_request_line.py
seravelle_app/seravelle/doctype/margin_rule/__init__.py
seravelle_app/seravelle/doctype/margin_rule/margin_rule.json
seravelle_app/seravelle/doctype/margin_rule/margin_rule.py
seravelle_app/seravelle/doctype/seravelle_settings/__init__.py
seravelle_app/seravelle/doctype/seravelle_settings/seravelle_settings.js
seravelle_app/seravelle/doctype/seravelle_settings/seravelle_settings.json
seravelle_app/seravelle/doctype/seravelle_settings/seravelle_settings.py
seravelle_app/seravelle/doctype/seravelle_settings/test_seravelle_settings.py
seravelle_app/seravelle/margin_guard.py
seravelle_app/seravelle/notification/__init__.py
seravelle_app/seravelle/notification/high_wastage_alert/__init__.py
seravelle_app/seravelle/notification/high_wastage_alert/high_wastage_alert.json
seravelle_app/seravelle/notification/high_wastage_alert/high_wastage_alert.md
seravelle_app/seravelle/notification/high_wastage_alert/high_wastage_alert.py
seravelle_app/seravelle/notification/high_wastage_alert{{doc.name}}/__init__.py
seravelle_app/seravelle/notification/high_wastage_alert{{doc.name}}/high_wastage_alert{{doc.name}}.json
seravelle_app/seravelle/notification/high_wastage_alert{{doc.name}}/high_wastage_alert{{doc.name}}.md
seravelle_app/seravelle/notification/high_wastage_alert{{doc.name}}/high_wastage_alert{{doc.name}}.py
seravelle_app/seravelle/quality.py
seravelle_app/seravelle/report/__init__.py
seravelle_app/seravelle/report/curing_report/__init__.py
seravelle_app/seravelle/report/curing_report/curing_report.js
seravelle_app/seravelle/report/curing_report/curing_report.json
seravelle_app/seravelle/report/curing_report/curing_report.py
seravelle_app/seravelle/sales_order.py
seravelle_app/seravelle/web_form/__init__.py
seravelle_app/seravelle/web_form/hamper_enquiry_form/__init__.py
seravelle_app/seravelle/web_form/hamper_enquiry_form/hamper_enquiry_form.js
seravelle_app/seravelle/web_form/hamper_enquiry_form/hamper_enquiry_form.json
seravelle_app/seravelle/web_form/hamper_enquiry_form/hamper_enquiry_form.py
seravelle_app/seravelle/work_order.py
seravelle_app/templates/__init__.py
seravelle_app/templates/pages/__init__.py

