app_name = "nezmaro_assistant"
app_title = "Nezmaro Assistant"
app_publisher = "ASMY Co."
app_description = "Ask Nezmaro: how-to help, error help and data questions inside the ERP"
app_email = "support@nezmaro.com"
app_license = "MIT"
required_apps = ["frappe/erpnext"]

# 0.2.7 (m119): sign-in lands on the edition's own desk, with the Apps home screen
# open. After a one-time login link (the control panel's "Open my ERP") and after
# a password sign-in by anyone without a default workspace, Frappe sends a desk
# user to its "default path" (frappe/apps.py, get_default_path). With ERPNext as
# the only app on its apps screen that is ERPNext's route, /app/home -- and the
# edition presets hide Home, so Frappe falls back to the first ERPNext workspace
# the user may see: /app/accounting, for every edition (measured on the demo
# company, 2026-10-16). A second app whose route is the bare /app makes Frappe
# answer /app for two desk apps (is_desk_apps), and the desk then opens the
# user's default workspace (Overview, Counter, Shop...) with the launcher on top.
# ERPNext's own permission rule, so the entry is listed exactly where ERPNext's
# is: never for a website user, whose sign-in must keep landing on the shop.
add_to_apps_screen = [
    {
        "name": "nezmaro_assistant",
        "logo": "/assets/nezmaro_assistant/icons/apps/home.svg",
        "title": "Nezmaro",
        "route": "/app",
        "has_permission": "erpnext.check_app_permission",
    }
]

# On every desk page: the assistant, and (0.2.0) the Apps home screen -- a
# nine-dot navbar button and a grid of big app icons, opened at login.
app_include_js = ["assistant.bundle.js", "launcher.bundle.js"]
app_include_css = ["assistant.bundle.css", "launcher.bundle.css"]

# M30: the shop half. One script on the WEBSITE pages, which adds the
# cash-on-delivery Buy-now button the webshop has no notion of. The checkout
# page itself (/order) carries its own styling and skips this script.
web_include_js = ["shop.bundle.js"]

# 0.1.7: the plan's user cap, enforced on the site too. The control plane writes
# `max_users` into site_config; until this hook nothing read it, so users created
# from the desk were never counted. See seats.py.
doc_events = {
    "User": {
        "validate": "nezmaro_assistant.seats.enforce_seat_cap",
    },
}

# 0.1.8: the storefront's browser-drawn words in the shop's own language (a
# message dictionary merged UNDER the page's own), shops only. See storefront.py.
update_website_context = ["nezmaro_assistant.storefront.add_message_dictionary"]

# 0.1.8 (#81): a "Send statement" button on the Customer page -- the month's
# statement of account by email and on WhatsApp. See statement.py.
# 0.2.6: the User form lists every language, not only the shop's. See languages.py.
doctype_js = {
    "Customer": "public/js/customer_statement.js",
    "User": "public/js/user_language.js",
}
