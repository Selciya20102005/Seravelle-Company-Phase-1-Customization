app_name = "seravelle_app"
app_title = "seravelle"
app_publisher = "Selciya K"
app_description = "Seravelle handmade soaps and candles"
app_email = "selciya.k2005@gmail.com"
app_license = "mit"


fixtures = [
    {"dt": "Role", "filters": [["name", "in", ["Artwork Approver", "Packaging Staff"]]]},
    {"dt": "Workflow State"},
    {"dt": "Workflow Action Master"},
    {"dt": "Workflow", "filters": [["name", "in", ["Branded Label Approval"]]]},
    {"dt": "Print Format", "filters": [["name", "in", ["Batch Inspection Sheet"]]]},
    {"dt": "Custom DocPerm", "filters": [["role", "in", ["Artwork Approver", "Packaging Staff"]]]},
    {"dt": "Notification", "filters": [["subject", "in", ["Inspection Wastage Alert {{doc.name}}"]]]},


]
doc_events={
    "Branded Label Request":{
            "on_update":"seravelle_app.seravelle.branded_label_request.create_label_item"
        },
    "Sales Order":{
    "validate":"seravelle_app.seravelle.margin_guard.validate_margin",
    "before_submit":"seravelle_app.seravelle.sales_order.validate_branded_label"
    },
    "Stock Entry":{
        "before_submit":"seravelle_app.seravelle.curing.check_curing"
    },
    "Batch":{
        "validate":"seravelle_app.seravelle.curing.set_ready_date"
    },
    "Work Order":{
        "validate":"seravelle_app.seravelle.work_order.replace_branded_label"

    },
     "Quality Inspection": {
        "validate": "seravelle_app.seravelle.quality.validate_quality",
        "before_submit": "seravelle_app.seravelle.quality.before_submit_inspection",
   }
   

    
}
scheduler_events={
    "daily":["seravelle_app.seravelle.curing.notify_ready_batches"]
    
    }

doctype_list_js = {
    "Batch": "public/js/batch_list.js"
}

doctype_js={
    "Quality Inspection":"public/js/quality_inspection.js"
}

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "seravelle_app",
# 		"logo": "/assets/seravelle_app/logo.png",
# 		"title": "seravelle",
# 		"route": "/seravelle_app",
# 		"has_permission": "seravelle_app.api.permission.has_app_permission",
# 	}
# ]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `seravelle_app/dock/seravelle_app/seravelle_app.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/seravelle_app/css/seravelle_app.css"
# app_include_js = "/assets/seravelle_app/js/seravelle_app.js"

# include js, css files in header of web template
# web_include_css = "/assets/seravelle_app/css/seravelle_app.css"
# web_include_js = "/assets/seravelle_app/js/seravelle_app.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "seravelle_app/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "seravelle_app/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "seravelle_app.utils.jinja_methods",
# 	"filters": "seravelle_app.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "seravelle_app.install.before_install"
# after_install = "seravelle_app.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "seravelle_app.uninstall.before_uninstall"
# after_uninstall = "seravelle_app.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "seravelle_app.utils.before_app_install"
# after_app_install = "seravelle_app.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "seravelle_app.utils.before_app_uninstall"
# after_app_uninstall = "seravelle_app.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "seravelle_app.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "seravelle_app.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "seravelle_app.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["seravelle_app.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"seravelle_app.tasks.all"
# 	],
# 	"daily": [
# 		"seravelle_app.tasks.daily"
# 	],
# 	"hourly": [
# 		"seravelle_app.tasks.hourly"
# 	],
# 	"weekly": [
# 		"seravelle_app.tasks.weekly"
# 	],
# 	"monthly": [
# 		"seravelle_app.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "seravelle_app.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "seravelle_app.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "seravelle_app.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "seravelle_app.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["seravelle_app.utils.before_request"]
# after_request = ["seravelle_app.utils.after_request"]

# Job Events
# ----------
# before_job = ["seravelle_app.utils.before_job"]
# after_job = ["seravelle_app.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"seravelle_app.auth.validate"
# ]

# on_social_login = "seravelle_app.auth.on_social_login"

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []

