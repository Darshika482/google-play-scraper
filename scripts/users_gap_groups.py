"""Feature groups for the Users & roles gap analysis.

(key, title, status, Vistaaro today, regex on the raw feature label). First match wins.
status: N = not in Vistaaro, P = partly, H = has it, X = not a users feature / covered elsewhere.
"""
TITLE = "Users and roles"
DOCS = "`docs/modules/users.md`, `docs/workflows/users.md`, `docs/architecture.md`, `docs/roadmap.md` and `src/modules/users/UsersScreen.tsx`"
CLOUD = "By design: a web app on one cloud database. Today only sign-in, organisation and Salary data are stored there; the other modules still run on sample data (architecture doc, \"Current limit\")."
OVR = {
    'firms': "Want several businesses or firms under one login, each with its own data and dashboard, and to switch between them.",
    'remote': "Want to see which devices are logged in, log out unwanted ones, and remove a user so they lose access at once.",

    'offline': "Want to keep billing when the internet is down and have entries sync later; complaints that the app stops without a connection.",
    'share': "Want to share one customer's ledger or one book with another person (a partner, the customer, a family member) without giving the whole account.",
    'otp': "Complaints about OTP login failing or not arriving, and wishes for an email or password login as a fallback.",
    'applock': "Want a PIN or fingerprint lock on the app, and a password before sensitive actions such as delete.",
    'salesman': "Want each salesman on their own login, restricted to their customers or route, with their sales and collections reported per person.",
    'approve': "Want staff entries, edits and deletes to need the owner's approval, or at least alert the owner.",
    'phone': "Want to move the account to a new phone number or a new owner without losing data.",
    'ios': "Want the same account on iPhone and Mac as on Android and Windows.",
    'syncstatus': "Want to see whether data has synced and when, per device.",
    'switch': "Want a quick switch between users on one shared device, and a visible logout.",
    'firmreports': "Want reports and stock per firm, and combined across firms.",
    'custlogin': "Want customers to log in and see their own ledger.",
}
OTHER = "Gets its own report in another category."
G = [
('x_backup', 'Backup, restore and data loss', 'X', 'A storage-quality topic, not a feature of this module.', r'\(other area\) data backup'),
('x_sales', 'Sales and billing', 'X', 'See the Sales and billing report.', r'\(other area\) sales'),
('x_party', 'Party ledger and reminders', 'X', 'See the Parties report.', r'\(other area\) party'),
('x_stock', 'Purchase and stock', 'X', 'See the Purchase and Items reports.', r'\(other area\) purchase'),
('x_wa', 'WhatsApp / SMS', 'X', OTHER, r'\(other area\) whatsapp'),
('x_gst', 'GST / print / export', 'X', OTHER, r'\(other area\) gst'),
('x_pay', 'Payments', 'X', 'See the Payments and dues report.', r'\(other area\) payments'),
('x_salary', 'Salary and attendance', 'X', 'See the Salary report.', r'\(other area\) salary|hide staff salary'),
('x_exp', 'Expenses', 'X', 'See the Expenses report.', r'\(other area\) expenses'),
('x_cap', 'User and firm limits, per-user pricing', 'X', 'Plan limits are a pricing decision (Vistaaro also has a `maxUsers` plan limit).', r'user limit|firm limit'),
('offline', 'Offline use with later sync', 'N', 'A web app; no offline mode is documented.', r'offline'),
('syncfail', 'Sync that is slow, fails, or duplicates / loses entries (complaints about competitors)', 'H', CLOUD, r'slow or failing|sync conflicts'),
('syncstatus', 'Sync status indicator', 'N', 'Not needed in the same way with one live database.', r'sync status'),
('multidevice', 'Same account on several phones', 'H', CLOUD, r'multi-device'),
('desktop', 'Same account on mobile, desktop and web', 'H', CLOUD, r'mobile and desktop|web/browser|multiple windows'),
('ios', 'iPhone / Mac app for the same account', 'P', 'Usable in any browser as an installable web app; no App Store app.', r'ios|mac desktop'),
('realtime', 'Live sync between users; several people working at once', 'H', CLOUD, r'real-time|simultaneous|settings sync'),
('share', 'Share a single ledger or book with another person', 'N', 'Access is by role and data scope, not per ledger.', r'share single ledger'),
('custlogin', 'Customer login to see their own ledger', 'N', 'Also listed in the Parties report.', r'customer-facing'),
('salesman', 'Salesman-wise login, assigned parties / routes, per-user reports', 'P', '"Own" and "team" data scopes exist; assigned routes and per-user sales reports are not documented.', r'salesman|assigned parties|per-user reports'),
('own', 'Staff see only their own entries / customers', 'H', 'Data scope "own".', r'only own|restrict what sync users'),
('branchaccess', 'Branch / godown-wise user access', 'H', 'Data scope "branch"; branch on each member.', r'branch/godown'),
('hide', 'Hide profit, purchase price, reports and balances from staff', 'H', 'Hidden sensitive fields per role; cost-view permission.', r'hide|sensitive accounts'),
('blockedit', 'Block edit / delete by staff; view-only and add-only users', 'H', 'Permission Matrix: view, create, edit and delete are separate permissions.', r'block edit|view-only|add-only'),
('custom', 'Custom roles and permission per module', 'H', 'Permission Matrix built from each enabled module.', r'custom roles|permission per module|additional role types|secondary admin'),
('partner', 'Partner / accountant / CA access', 'H', 'Invite with any role (Admin and Accountant roles are seeded).', r'partner access|accountant'),
('approve', 'Owner approval of staff entries; alert to owner on staff entry, edit or delete', 'P', 'Approvals Inbox for discounts and payouts over a threshold; no general approval or alert for staff entries.', r'approval of staff|notification to owner'),
('audit', 'Activity log; each entry shows who made it', 'H', 'Shared audit log (creator and time cannot be changed).', r'activity log|which user made'),
('fraud', 'Protection against misuse of a shared login by staff', 'H', 'Each person has their own login, role and audit trail.', r'misuse'),
('remote', 'Remove a user; log out or block a device remotely', 'P', 'A member can be Suspended; remote logout of a device and session timeouts are on the roadmap.', r'remote logout|remove/deactivate|time/location'),
('switch', 'Quick user switch on one device; logout button', 'N', '', r'quick user switch|logout button'),
('applock', 'App lock (PIN / fingerprint); password or 2FA for sensitive actions', 'N', 'Enforced 2FA is on the roadmap.', r'app lock|password/2fa'),
('otp', 'Login by phone OTP; login by email and password', 'P', 'Sign-in is by email link or Google; no phone OTP or password.', r'login by'),
('phone', 'Change the registered phone number / transfer ownership', 'N', 'No owner transfer is documented.', r'change registered'),
('invite', 'Invite a user by link or phone', 'H', 'Invite by phone or email.', r'invites'),
('stafflogin', 'Separate staff login / staff app', 'H', 'Each member signs in to the same app with their role.', r'separate admin|staff app'),
('firmreports', 'Firm-wise and combined reports across firms; default firm per device', 'N', 'Not documented.', r'firm-wise|default firm'),
('firms', 'Several businesses / firms under one login', 'P', 'Several legal companies inside one organisation on the Enterprise plan; switching between separate organisations is not documented.', r'multiple businesses|switch between'),
('branches', 'Several branches / locations', 'H', 'Branches, with stock per location.', r'multiple branches'),
('roles', 'Role-based permissions', 'H', 'Roles with a Permission Matrix and six data scopes.', r'role-based'),
('basic', 'More than one user at all (add staff or a partner)', 'H', 'Team Directory and invites.', r'multi-user access'),
]
