import json,glob,re,collections,sys
S='/tmp/claude-0/s/790802925134/scratchpad/parties'
# (key, title, status N/P/H/X, vistaaro note, regex on raw feature name) -- first match wins
G=[
('msgctl','Control over messages sent to a party: edit the wording, language and sender name; switch off per party or per entry','N','No party message settings.',r'opt-?out|opt out|optional/stop|disable.*(sms|notif)|toggle|consent|control.*(message|sms)|custom\w*.*(sms|message|reminder|sender)|(sms|message|reminder).*(template|language|content|wording|custom\w*|locali)|sender id|sender identity|hide business number|party name in messages|show party name|terminology for party messages|confirm before sms'),
('msgfail','Messages to the party reliably delivered (delivery status)','N','No delivery tracking.',r'delivery fail'),
('txnsms','Automatic message to the party on every entry (SMS or WhatsApp) with the amount and new balance','N','Only a manual WhatsApp statement text from the party page.',r'transaction sms|item/details in transaction sms'),
('autorem','Automatic / scheduled payment reminders (set once, sent on the due date or every few days)','N','Reminders are sent by hand from Payments & Dues.',r'automatic/scheduled|due/collection date|reminder text and timing|set payment due/reminder date|overdue/reminder date|owner alert|reminder to owner'),
('callrem','Reminder by phone call (automatic voice call)','N','',r'reminder (call|via call)|call reminder|app-initiated calls'),
('smsrem','Reminder by SMS (for customers without WhatsApp)','N','Reminders go by WhatsApp only.',r'reminder via sms'),
('emailmsg','Statement / reminder by email','N','',r'email'),
('warem','Reminder via WhatsApp','H','WhatsApp Reminder Sender in Payments & Dues.',r'reminder via whatsapp'),
('manrem','Manual payment reminder','H','WhatsApp Reminder Sender in Payments & Dues.',r'payment reminders \(manual\)'),
('collect','Collect payment from the party through a payment link / UPI / QR, with the entry marked paid automatically','N','Payments are recorded by hand.',r'collect payment'),
('privacy','Works without access to the phone\'s contacts / SMS; party data kept private','X','Design point, not a feature: Vistaaro does not read phone contacts.',r'privacy|contact data shared|auto-?sav|auto-syncs to phonebook|numbers auto-saved'),
('sync','Party data safe across devices (backup, sync, no loss on phone change)','H','Cloud database; nothing is stored only on the phone.',r'sync/loss'),
('twoway','Customer sees their own account: self-view link / customer app, both sides see the same ledger','N','',r'self-view|shared/joint|two-?(way|sided)|mutual ledger|shared two-way|customer can add transactions'),
('confirm','Customer confirms the balance or each entry (OTP / approval / signature)','N','',r'balance confirmation|party consent|signature|thumb|entry approval|authentication before'),
('nophone','Add a party without a phone number','H','Phone is optional.',r'without (phone|mobile)|not in phone contacts|name only'),
('multiphone','More than one phone number / contact per party','N','One phone and one contact person.',r'multiple (phone|mobile|contact)|phone numbers per party|edit/multiple phone'),
('editphone','Change a party\'s phone number','H','parties.update.',r'(edit|change) party mobile'),
('dup','Duplicate handling: warn on duplicates, allow two parties with the same name, merge duplicates','N','No duplicate check or merge.',r'duplicate|same[- ]name|merge duplicate|distinguish parties|same contact/name'),
('addedit','Add / edit / delete a party','H','Create, update, archive.',r'^add/edit/delete party$|faster party entry|mandatory party fields|long party name|party details view|create party inline|party selection while billing'),
('offline','Add parties and entries offline','N','Needs a connection.',r'offline'),
('ledger','Party ledger / statement with running balance and date range','H','Party page with period picker, opening and closing balance.',r'^party ledger/statement view$|running balance|statement.*(date range|period)|date range|statement (entry order|sort)|ledger sort|search within|calendar view|balance wrong|zero/nil'),
('labels','Plain wording and colours for "you gave / you got" (debit / credit)','P','Labels are configurable; ledger shows Dr / Cr.',r'label|terminolog|colou?r'),
('itemdetail','Item / bill details shown on each ledger line and in the statement','P','Ledger lines show the bill reference, not the items.',r'item|bill/item|statement/pdf layout|bank details|party name in statement|payment mode in party ledger|description'),
('pdf','Share the statement as a PDF','P','Ledger exports as CSV and shares as WhatsApp text; no PDF statement.',r'share ledger/statement as pdf'),
('xls','Export ledger / reports to Excel','H','CSV export.',r'export (statement|ledger|reports|party list/ledger)|^export party list$'),
('search','Search, sort and filter the party list (by balance, last activity, overdue, area)','P','Search and type filter only; no sort or balance filters.',r'search/sort/filter|overdue tracking|last payment date|party (count|address display)|customer count'),
('outrep','Party-wise outstanding report','H','Outstanding Parties, ageing buckets.',r'party-wise outstanding'),
('salesrep','Party-wise sales / purchase / profit and item history','N','Only ledger and outstanding reports per party.',r'party-wise sales|item-level history|firm-wise|inactive|insights|analytics|ranking|last rate'),
('attach','Party photo, documents and bill photos attached to a party or entry','N','',r'photo|attachment|document'),
('interest','Interest on overdue balances','N','',r'interest'),
('impcontacts','Import parties from phone contacts','N','',r'import parties from phone'),
('impxls','Bulk import parties (and opening balances) from Excel','N','',r'bulk import|bulk transaction entry'),
('restore','Recycle bin: restore a deleted party or entry','N','Archive only; no restore screen.',r'recycle|restore|recover'),
('billwise','Bill-wise settlement of payments','H','payments.record against one or more bills.',r'bill-wise|paid/unpaid status'),
('writeoff','Close a party that still has a balance: settle, write off as bad debt, or discount on settlement','N','Archive is allowed only at zero balance.',r'delete/archive party with balance|bad debt|write[- ]?off|settle|square-off|discount (on|when)'),
('hide','Hide / archive settled or inactive parties; bulk delete','P','Archive exists, one at a time.',r'^hide|archive|bulk delete|hide or archive|hide/archive'),
('groups','Party groups / categories / tags (area, type of customer)','N','Only the four fixed types.',r'groups/categories|custom party types|party type|b2b'),
('pricelist','Party-wise price list / discount','N','',r'price list'),
('audit','History of edits and deletions (who changed what)','H','Audit log.',r'history edit|staff (name|attribution)|who made'),
('terms','Payment terms / due date per party','P','Stored per party but set from the organization default; no field on the form.',r'payment terms'),
('broadcast','Bulk message / broadcast to all or selected parties (offers, holiday notice, reminders to all)','N','',r'bulk message|greeting|birthday|thank-you'),
('supplier','Suppliers alongside customers; one party as both','H','Multi-type parties.',r'supplier|vendor|creditor|same party as customer|convert/switch|classification|payable'),
('salesman','Salesman / agent / route / area assigned to a party','N','',r'salesman|route'),
('notes','Notes on a party','H','',r'party notes'),
('custom','Custom fields on a party (PAN, Aadhaar, code)','H','Custom fields.',r'custom fields|pan|party code|uid|contact details fields|contact person|address/profile|rename customer|terms and conditions'),
('loyalty','Loyalty points','N','',r'loyalty'),
('opening','Opening balance','H','',r'opening balance'),
('address','Multiple / shipping addresses','P','Documented, but the form has one address.',r'address'),
('gstin','GSTIN lookup that fills the party details, and validation','P','GSTIN is stored; no lookup or check.',r'gstin'),
('fx','Foreign-currency parties','N','',r'currency'),
('call','Call / WhatsApp the party from the app','H','',r'call/whatsapp'),
('cap','No cap on number of parties','X','Plan limits are a pricing decision.',r'limit on number|free plan limit'),
('climit','Credit limit per party','H','',r'credit limit'),
('transfer','Party-to-party transfer / journal entry','N','',r'party[- ]to[- ]party|inter-party|transfer/settle between|move/copy entry|party expense|multiple parties|same amount entry'),
('defaulter','Defaulter list, customer rating / credit score, block a customer','N','Credit limit warning only.',r'defaulter|blacklist|credit score|rating|block'),
('lock','PIN / password before deleting a party; staff access limits','H','Permissions (parties.party.delete) and roles.',r'password|pin|passcode|app lock|staff|multi-user|restrict|permission'),
('emi','Instalment / EMI schedule for a party\'s dues','N','',r'emi|instal'),
('advance','Advance / deposit from a party','H','Payments can be recorded as an advance.',r'advance'),
('recurring','Recurring / repeating entries for a party','N','',r'recurring'),
('subacct','Several accounts under one party (projects, sub-ledgers, weight and cash)','N','',r'sub-?account|multiple (ledgers|accounts|companies)|dual balance|projects'),
('location','Party location / map pin','N','',r'location|gps|geo'),
('savephone','Save the party to the phone\'s contacts','N','',r'save party to phone'),
('walkin','Cash sale without creating a party','H','Walk-in Cash Sale in Quick sale.',r'walk-in|without (creating|adding) (a )?party|without party|transaction without'),
('books','Several books / businesses and moving parties between them','P','Multi-company on Enterprise; no move between them.',r'book|khata|between accounts'),
('cashbook','Party entries linked to the cash book','X','Belongs to Payments / Expenses.',r'cash ?book'),
('qr','Party QR / ID code for quick lookup','N','',r'qr/id'),
('crm','Follow-ups / CRM (visit and call schedule)','N','',r'crm|follow-up|orders received|online store'),
('challan','Merge several challans into one invoice per party','X','Sales module.',r'challan'),
('prevbal','Previous balance printed on the bill','X','Sales / print module.',r'previous|old balance|balance on invoice|pending bills'),
('personal','Personal (non-business) ledgers','X','Out of scope.',r'personal'),
]
agg=collections.OrderedDict((g[0],dict(title=g[1],status=g[2],note=g[3],req=0,comp=0,praise=0,ex=[],details=[],raw=set())) for g in G)
un=[]
for p in sorted(glob.glob(S+'/out/*.json')):
    for f in json.load(open(p))['features']:
        name=f['feature'].strip().lower()
        for g in G:
            if re.search(g[4],name):
                a=agg[g[0]];break
        else:
            un.append((f.get('requested',0)+f.get('complaint',0),name)); continue
        a['req']+=f.get('requested',0);a['comp']+=f.get('complaint',0);a['praise']+=f.get('praised',0)
        a['ex']+= [int(x) for x in f.get('examples',[]) if str(x).isdigit()]
        a['details'].append((f.get('requested',0)+f.get('complaint',0),f.get('detail','')))
        a['raw'].add(name)
json.dump({k:{**v,'raw':sorted(v['raw'])} for k,v in agg.items()},open(S+'/agg.json','w'),ensure_ascii=False)
if len(sys.argv)>1:
    for k,v in agg.items(): print(f"{v['status']} {v['req']:4d} {v['comp']:4d} {v['praise']:4d}  {k}: {len(v['raw'])}")
    print('UNMATCHED',sorted(un,reverse=True))
