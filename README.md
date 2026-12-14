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

