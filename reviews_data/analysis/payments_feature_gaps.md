# Payments and dues: features reviewers talk about that Vistaaro does not have

Source: the 4,204 reviews with real content in this category, from ten competitor apps on Google Play, read in full.

Compared against Vistaaro as documented in `docs/modules/payments.md`, `docs/workflows/payments.md`, `src/modules/payments/PaymentsScreen.tsx` and the Udhaar tab in Sales.

**How to read the numbers.** *Asked for* = reviews requesting the feature or saying it is missing. *Complaints* = reviews saying the competitor's version is broken, limited or paywalled. *Praised* = reviews that like it. Counts come from reading, not exact matching, so treat them as approximate; the order is reliable, the last digit is not.

## 1. Not in Vistaaro

| # | Feature | Asked for | Complaints | Praised | What reviewers say |
|---|---|---:|---:|---:|---|
| 1 | Online collections settled to the bank (delays, held or failed money) | 15 | 225 | 18 | Almost all complaints: money collected through the app's QR or link reaches the bank late, is held, or fails, with no clear status. A warning for anyone building in-app collection. |
| 2 | Automatic / scheduled reminders | 66 | 12 | 28 | Want reminders sent automatically on the due date or on a schedule (daily, weekly), without tapping for each customer; complaints when automatic reminders go out unasked. |
| 3 | Bank accounts and bank book, cash-bank transfer, reconciliation | 54 | 13 | 9 | Want several bank accounts with their own balances and a bank book, cash-to-bank transfers, and statement import or reconciliation. |
| 4 | Collect by card; payment gateway | 36 | 29 | 8 | Want to accept debit / credit cards and other gateways, not only UPI. |
| 5 | Interest / late fee on overdue | 61 | 1 | 0 | Want interest or a late fee worked out on overdue balances, simple or monthly, per customer rate. |
| 6 | Edit / delete a payment entry | 38 | 20 | 1 | Want to correct or delete a wrong payment entry, with a trail of what changed; complaints when edits are blocked or customers are notified of deletions. |
| 7 | Collect by UPI / QR inside the app | 28 | 19 | 47 | Want to take UPI payments inside the app with a QR or UPI ID per business, and have them appear against the customer; complaints when the QR stops working. |
| 8 | Payment link sent to the customer | 18 | 26 | 24 | Want a payment link sent with the reminder or bill so the customer pays in one tap; complaints about links that fail or cannot be switched off. |
| 9 | EMI / instalment schedule per customer | 27 | 16 | 3 | Want an instalment plan per customer: EMI amount, dates, what is paid and pending, and a reminder for each instalment. |
| 10 | Previous balance shown on the bill or receipt | 30 | 7 | 0 | Want previous balance and total dues auto-added or shown on new bills; complaint that amount in words ignores previous due and shown previous balance is inexact. |
| 11 | Message to the customer on every payment entry | 16 | 20 | 43 | Want the customer told by SMS or WhatsApp each time a payment or credit is entered, with the new balance; complaints when SMS stops or is paywalled. |
| 12 | Reminder to the owner on the due date | 29 | 6 | 12 | Want the app to remind the owner on the day a payment is due to collect or to pay. |
| 13 | Settlement discount; write off a small balance | 32 | 2 | 1 | Want cash discount at payment, automatic early-payment discount slabs, discount report in statement, round off; telecaller suggestion of discount to adjust TDS seen as inappropriate. |
| 14 | Payment date / back-dated payment | 23 | 10 | 2 | Want to enter a payment with an earlier date, and to keep the entry time. |
| 15 | Charges on online collections | 5 | 26 | 2 | 2-2.5% fee on payment-link/UPI/card collections (plus extra for instant settlement) is called too high versus 1-2% merchant margins. |
| 16 | Auto-debit / recurring collection from the customer | 26 | 1 | 3 | Rent, gym and subscription businesses want monthly recurring billing and collection; rent billing praised. |
| 17 | Several modes on one receipt | 25 | 1 | 1 | Customers pay part cash, part UPI/cheque/card on one bill but the app needs separate transactions; split payments are also inaccurate in reports. |
| 18 | Customer sees dues and pays from their own app or link | 16 | 8 | 2 | Want the customer to see their dues in their own app or on a link, and pay from there. |
| 19 | Attach a photo / proof to a payment | 19 | 5 | 13 | Want a photo or screenshot (payment proof, cheque, slip) attached to a payment entry. |
| 20 | Payment entered automatically when money arrives online | 10 | 13 | 0 | QR/link payments do not appear in app history or ledger, no transaction history for QR receipts, pending section empty; wish payment received automatically marks entry. |
| 21 | UPI ID / QR printed on the bill | 20 | 3 | 2 | Print UPI QR/bank details on invoice, thermal slip and party statement; UPI QR not generating on invoice; one praises QR for payment. |
| 22 | Reminder by phone call / IVR | 15 | 7 | 3 | Call reminder removed then restored, limit of 20 bulk calls, blocked calls, DND customers, paid recharge failed; users want call frequency and festival/welcome calls. |
| 23 | Keep a book of loans given and taken (lending tracking) | 20 | 0 | 0 | Want loan ledgers, bank loans/OD, borrowings with interest and EMI, lending money, gold loan (girvi) with monthly interest. |
| 24 | Pay suppliers from the app (bank transfer) | 8 | 11 | 11 | Money sent to suppliers/friends via app is debited but not received and stuck pending; one reviewer praises paying suppliers in-app, another says app does not allow paying others. |
| 25 | Defaulter list / customer credit score | 15 | 3 | 6 | Shopkeepers value the shared defaulter check before giving credit; ask for cross-app defaulters, PAN/Aadhaar based score, CIBIL-like score; complaints about retaliatory listing and broken credit-score link. |
| 26 | Transfer / adjust a balance from one party to another | 14 | 3 | 1 | Transfer/adjust amount between parties without payment-in then payment-out; new party-to-party transfer liked but shows double amount and needs numbering. |
| 27 | Collection agent / field collection tracking | 17 | 0 | 0 | Salesman/beat-wise collection logins, staff collecting payments for admin approval, restricted staff views. |
| 28 | TDS deducted on a payment received | 15 | 1 | 0 | No TDS field in payment-in so balances stay outstanding and ledger does not tally; TDS receivable/payable wanted. |
| 29 | Journal / adjustment vouchers | 14 | 1 | 0 | No journal or adjustment entry to set off balances, discounts, commission or expenses against parties. |
| 30 | Multi-currency payments | 8 | 1 | 0 | No multi-currency, party-wise currency or international payment support. |
| 31 | Collection calendar / today's collections | 3 | 2 | 0 | View of today's, pending and upcoming collections on one screen was removed or missing; users want it back. |
| 32 | Payment adjusted automatically against the oldest bills | 4 | 1 | 0 | Want payments to auto-link to oldest invoices so overdue tags clear correctly. |
| 33 | Customer acknowledgement of dues (signature) | 3 | 0 | 0 | Want customer digital signature or fingerprint on invoice and receipt when money is due. |

### In reviewers' words

**1. Online collections settled to the bank (delays, held or failed money)**

- "Aapki aur 4 apps he financial advisor ; wealth management ; investment management ; financial consultant wo app fake ho gai he okkk 10 din se payment pending me he .." — Vyapar, 1
- "Cheater company the payment taken by them not settle to merchant account. Don't by this product this is not trustworthy." — Marg eRetail, 1

**2. Automatic / scheduled reminders**

- "Great App, Thank you Developers & Team If this app support auto remainders for Receivable costumer using with Sender ID , i would love it more & i will buy more SMS on the provided link." — Vyapar, 5
- "We can't change reminder date, It is fixed to 5th of every month, please do the needful, Please add a small notebook feature also in the app. The purpose of it should be only not something . like a rough." — Khatabook, 5

**3. Bank accounts and bank book, cash-bank transfer, reconciliation**

- "On purchase entry with upi payment then bank balance not decrease why Updating required 1 on purchase deduct from bank/cash 2 cash in hand field 3profit loss 4 expenses" — Swipe, 3
- "very Good app But one option Remaining . payment & Recept. cash in hand to Bank transfers & Bank to cash in hand transfer etc.kindly add this option" — Vyapar, 4

**4. Collect by card; payment gateway**

- "why we can't connect paytm payment swiping machines to this software for direct payments.. other software have option to connect paytm swiping machines for direct payments" — Vyapar, 3
- "Grey or Black theme in the settings? Dark mode?🥺🙏🏾 More importantly please add more payment gateway systems that are supported in Africa (South Africa) Ozow, PayFast etc 🥺🙏🏾" — Zoho Books, 5

**5. Interest / late fee on overdue**

- "every features in ur app is awesome but u lack a feature u should add interest calculation feature in udhar section this will be helpfull to many app users" — Vyapar, 4
- "Please Add automatically interest calculation and adding on outstanding amount. Review - I found Vyapar one of the best Accounting apps after evaluating almost 30 Apps. 👍" — Vyapar, 5

**6. Edit / delete a payment entry**

- "Great app but require to option as add and edit payment details.... Devloper pls notice this requirement.." — Vyapar, 4
- "App crashes again and again.... I am using the staff module after moving from pagarkhata app. The app does not show a clear details of the payments and attendence. If I update the payment or delete an entry the app crashes" — Khatabook, 1

**7. Collect by UPI / QR inside the app**

- "Very easy to use i m premium member from last 4 months.stock maintain feature is awesome.plz add separate merchant qr code option for take payment for parties." — Vyapar, 5
- "Best Invoice app as i own small music business and it does it work like giving bank details and direct QR which can be sent for payment, full packed app." — Swipe, 5

**8. Payment link sent to the customer**

- "whatsapp mar masssage jata he thik he but payment link bhi add kijiye or mssage compny k naam se jana chahiye bhaiya mujhe whatsapp se problem he pyment lene me ." — Vyapar, 5
- "Convenient Invoicing. Everything is in place. There is no confusion. It's a really good feature to have payment links in the invoices! Overall Awesome👍" — Swipe, 5

**9. EMI / instalment schedule per customer**

- "Greate app but i need some changes. I want handle remaining balance in installment on different choseable date. Is it possible? I will be very thankfull" — Vyapar, 5
- "Nice app. But there is one issue. In loan section, there should be an EMI pattern of repayment. EMI should be automatically calculated and repayment should be made as per EMI" — Vyapar, 4

**10. Previous balance shown on the bill or receipt**

- "mobile app mai 2 inch print ke sath coustomer ka last balance & purchase add & shop logo Hona chaihye ..tabhi ye kam ka hai..🙏" — BUSY, 3
- "Awesome application.. In new invoice there are no option of previous balance. And also total balance due.. In new invoices show only that bill.. There will must be pervious balance and total dues also" — Vyapar, 3

**11. Message to the customer on every payment entry**

- "I think the developer can some more feature in this app. please add sms notification enable Or disable for some customers. Also add option so that we can allocate credit against particular transaction." — OkCredit, 4
- "Very bad app.... App without my knowledge sent the details of balance payment to my client. ..,i had to bag for apology... Never go for an app like this... It may hamper your relationship with your client" — Khatabook, 1

**12. Reminder to the owner on the due date**

- "Hi, your app is excellent but i requesting you to add daily reminder feature, so we can write down daily calculation without missing it. Its my humble request sir..." — Vyapar, 5
- "I could have given 5 stars but there are too many notification at any time for collection of money from parties. It should be only one time not always....." — Vyapar, 4

**13. Settlement discount; write off a small balance**

- "PLEASE ADD DISCOUNT REPORT OF ALL PARTY STATEMENT AND PERSONAL PARTY STATEMENT NOW SHOW FULL PAID AMOUNT IN STATEMENT DISCOUNT VALUE NOT SHOW SEPRETLY Add asap No any reply received" — Vyapar, 5
- "Its complete accounting app i love it 😙😙😙 Please add 1.party settlement option 2.transfer transaction option 3.credit trans. In expense" — Vyapar, 5

**14. Payment date / back-dated payment**

- "there should be an option for date of payment option for sale created.I have to edit sale then add payment but it means payment made on date of sale.Please look into this issue" — Vyapar, 5
- "It's dnt have proper options and most problem s with journals and date of payment done should include in invoice only after payment done" — Zoho Books, 2

**15. Charges on online collections**

- "App is very good, but payment that we are made by link is to bad its deducting 1% of money for statement in bank, its like grabing the valuable money. I will recommending to make payment with the link😓" — Khatabook, 2
- "when i installed this app it showing receive credit card or wallet payment at 0% charge but it actually receive payment on 1.84% charge which is tatally wrong so please reduce credit card or wallet charge to 0%" — OkCredit, 1

**16. Auto-debit / recurring collection from the customer**

- "It's good but I wish I could turn on ACH payments through the app, I have to do it on desktop and my business requires me to be in the field." — Zoho Books, 5
- "It's reall good application, Can we get "recurring payment reminder" as we have monthly subscription based services for our customers." — Vyapar, 5

**17. Several modes on one receipt**

- "Get but some basic updates needed 1. Active Multiple payments receive options on single transaction 2. Add Sales person/ service person name drop down list" — Vyapar, 3
- "It is wonderful, but there should be a facility to enter some entries as debt or cash. It should have (Cash/card/credit). If it's debt, you have to enter it twice. Thank you." — Vyapar, 5

**18. Customer sees dues and pays from their own app or link**

- "I am not able to see any pending amounts which someone entered in his app agais2 my mobile numbers, I received SMS but no entry is visible in app, should be automatically reflected in Receiver accounts." — OkCredit, 2
- "This app does not show how much money the shopkeeper has added in my name, like OK Credit does. Otherwise it's fine. As soon as you log in, it should show who added how much balance on my number, and when." — Khatabook, 1

**19. Attach a photo / proof to a payment**

- "One of the easiest Invoice and Billing Manager app out there. I hope you can integrate Paypal payment system and multiple image pasting for your Sales Invoice and Payment Receipt function" — Vyapar, 5
- "Superb it make sure my work easy and no chances for get dues and balance. Very nice I am suggesting you when I am give me even credit my customer when at 2 picture option added in your application please." — Khatabook, 5

**20. Payment entered automatically when money arrives online**

- "i just paid for the subscription and the app is not going past the load screen. also no way to mark that payment for order was received via UPI, without having bank details of customer." — Swipe, 1
- "Great BUT NEEDED QR CODE PAYMENT SHOULD BE REFELCT IMMEDIATELY IN BILLING LIKE RAINTECH SOFTWARE PLZ DO THIS" — Vyapar, 5

**21. UPI ID / QR printed on the bill**

- "Bhim upi id QR code not generate on print bill. please fix this issue. provide bhim upi id option in profile. Brilient Accounting app." — Vyapar, 4
- "I have been using this application a lot ... I have a suspicion, is there any way to show the QR code in it when we get the print ..." — Vyapar, 4

**22. Reminder by phone call / IVR**

- "Khatabook ne sms limit Kam karke thik nahi kiya hai....isse khatabook ke use karne vale Kam honge... khatabook ne ek baar call reminder chalu Kiya tha fir band kar diya..use dubara chalu Kiya Jaye.. thanks" — Khatabook, 5
- "Khata Book nice App with bulk Remained,But the bulk reminder call is not going, the call is blocked, the company does not want the call, then how to do it, if the customer call is blocked, the bulk reminder call should be called request" — Khatabook, 4

**23. Keep a book of loans given and taken (lending tracking)**

- "Loan entry principal amount + interest amount = emi from bank /cash in one transaction , or wanted journal entry dr cr one place . kab ayega this feature ?" — Swipe, 3
- "we are unable to add feature how to add cash credit overdraft ac , investment option entry should be also added for better understanding, there are no option for investment account" — Vyapar, 3

**24. Pay suppliers from the app (bank transfer)**

- "Link your Expense and Payment out section with payment app like Bhim or Google pay etc. as mobile recharge app provide so that we can pay expense at the time we record it in your app." — Vyapar, 3
- "Wow great OT hour not calculated by in and out time OT rate = monthly rate / (month days * hour format) Plz add online payment also" — SalaryBox, 5

**25. Defaulter list / customer credit score**

- "Es time ye mere mobail me fir installation download nahi ho pa raha hai kyu Kya isme entar udhar ke ditel data ka upyog kanuni karywaie ke liye use kar sakte hai ki nahi Ligal notice Cort se paisa wasulike liye" — OkCredit, 5
- "It's good, but there is no option in it to block a customer. If a customer does not settle accounts, then block them so that other shopkeepers can avoid giving them credit, like there is an option in the "OK Credit" app." — Khatabook, 4

**26. Transfer / adjust a balance from one party to another**

- "Plzzz add party to party settlement Still waiting for this more than 4 5 month review on 2017 now in 2019 now its more than 2 year but still spend" — Vyapar, 5
- "Its complete accounting app i love it 😙😙😙 Please add 1.party settlement option 2.transfer transaction option 3.credit trans. In expense" — Vyapar, 5

**27. Collection agent / field collection tracking**

- "I have a distribution set up of confectionery items. 2 bookers get orders from market. I want to see their order summary & payment collection separate. Is it possible?" — Vyapar, 5
- "Very Good Software. Please build the sales person software also and Sync with master software for order collection and payments. Thank you." — Vyapar, 5

**28. TDS deducted on a payment received**

- "Need to work on TDS deduction option for payment out and payment in. Then it will be superb app for acounting purpose. Request you to kindly work on it if it's possible." — Vyapar, 5
- "No option availablefor TDS entry at Payment IN. Very complicated procedure for Payment IN entry of Multiple Invoices using Link Payment in which TDS deduction is applicable." — Vyapar, 2

**29. Journal / adjustment vouchers**

- "This is awesome app. But 1 thing should be add by developers which is Journal Entry. Like my customers deduct TDS and pay net amount so when journal entry voucher will available I can set off the balance" — Vyapar, 4
- "My problem is how to transact Journal Entries. If I have to credit a party for some expenses a/c the only option left is first make a Expenses entry than Credit the party with Cash in, which is a very lengthy process." — Vyapar, 5

**30. Multi-currency payments**

- "Need lot of update . In expense gst needs to be there for input tax credit For import purchase auto calculation from dollar to inr required" — Vyapar, 5
- "App looks nice. Please add multiple currencies There must be option to add the opening balances" — Vyapar, 4

**31. Collection calendar / today's collections**

- "Hi your app is very useful thanx alot but after new update v 6.56.0 feature after set collection date you can see set customers today and pending and upcoming collection that feature has been removed it was useful plz add again" — Khatabook, 4
- "very good app, is se achi app koi aur nahi ho skti,, ek kami hai jese kisi date ko reminder lga diya to customer ka khata open krke dekhna pdta hai , ke kis date ko paise lene hai, hona je chayi e ke jis ka vi reminder lga di jese date pass ati hai screen…" — Khatabook, 5

**32. Payment adjusted automatically against the oldest bills**

- "Sale transaction SMS not working. Payments should automatically adjusted in invoices. It shows unused for payments and unpaid for invoices even after full pay in." — Vyapar, 3
- "Why the payment received is not automatically adjusted against the pending bills, do I have to manually calculate how many bills are cleared and much balance is due in each bill?" — Vyapar, 3

**33. Customer acknowledgement of dues (signature)**

- "Its a good app, but there is no option for getting digital signature of customer in sale & Receipt Transactions" — Vyapar, 4
- "Respected app developer, pranam. It is often seen that the person who takes credit does not accept the goods taken on credit after a long period. Still, if you could arrange for the buyer's signature on the Credit Bill, it would be useful. Thank you!" — Vyapar, 4

## 2. Partly in Vistaaro

| Feature | Asked for | Complaints | Praised | What Vistaaro has today | What reviewers say |
|---|---:|---:|---:|---|---|
| Daily collection report / cash book, cash in hand | 71 | 12 | 30 | Cash/Bank Collection Summary report; no cash-in-hand balance or day book is documented. | Want a daily cash book: opening balance, cash in, cash out, closing balance, with daily and monthly totals. |
| Due date / promised collection date per entry | 43 | 9 | 8 | Ageing runs from the bill date; a per-bill due date comes only from the default terms. | Want a due date or promised collection date on each entry or customer, and a list sorted by it. |
| Payment receipt / voucher for the customer | 40 | 10 | 22 | A voucher number on each payment; no receipt print or share is documented. | Want a payment receipt or voucher (PDF or image, with a number) to give or send to the customer for each payment. |
| Total receivable / payable summary | 32 | 1 | 21 | Receivables by customer; a combined to-collect / to-pay summary is not documented. | Want one view of total to collect and total to pay, by period, with filters. |
| Notes / reference on a payment | 26 | 4 | 5 | One reference field (UTR / cheque number); no free note. | Want a note or reference on every payment (what it was for, UTR, who collected). |
| Cheque tracking (pending, cleared, bounced); cheque printing | 19 | 3 | 0 | Pending / Cleared / Bounced status; no post-dated date or cheque printing. | Want received/paid cheque entry, deposit and clearing status, bounced cheque charge to customer, PDC reminders and a cheques-by-date report. |
| Running balance after each entry; balance on a past date | 18 | 0 | 0 | Party running balance is kept; a per-entry or as-of-date balance view is not documented here. | Very frequent ask for a balance column after every transaction in app and PDF, and outstanding as of a past date. |

## 3. Already in Vistaaro (mentioned in reviews, no gap)

| Feature | Asked for | Complaints | Praised | In Vistaaro as |
|---|---:|---:|---:|---|
| Payment modes (cash, UPI, bank, cheque) | 66 | 12 | 9 | Cash, UPI, Bank Transfer, Cheque; no card mode. |
| Record a payment received / paid | 39 | 34 | 130 | `payments.record`. |
| Outstanding / dues list | 58 | 12 | 89 | Ageing tab and Udhaar tab. |
| Payment reminder to the customer (manual) | 29 | 31 | 214 | WhatsApp Remind button on the ageing list. |
| Link a payment to specific bills | 39 | 10 | 4 | Link to Bill; Udhaar tab. |
| Advance payment / customer credit balance | 29 | 13 | 7 | "Advance / On Account". |
| Part payment | 23 | 6 | 0 | Bills go Paid / Partial. |
| Party-wise payment history | 19 | 4 | 11 | Party ledger. |
| Payment approval | 13 | 6 | 0 | Approval Inbox for payouts over a threshold. |
| Ageing buckets (30 / 60 / 90 days) | 15 | 3 | 1 | Outstanding Ageing. |
| Credit limit | 9 | 1 | 0 | Credit limit on the party (see Parties report). |

## 4. Mentioned, but not a feature of this module

| Topic | Asked for | Complaints | Praised | Note |
|---|---:|---:|---:|---|
| Party ledger basics | 144 | 68 | 71 | See the Parties report. |
| Loans / credit offered by the app, EMI auto-debit, credit score | 2 | 107 | 45 | A lending product, not business-software functionality. |
| WhatsApp / SMS delivery and wording | 46 | 39 | 0 | Gets its own report in another category. |
| Sales and billing | 61 | 13 | 11 | See the Sales and billing report. |
| Several users and devices, sync | 38 | 27 | 8 | Gets its own report in another category. |
| Wrong balance after an entry (quality, not a feature) | 0 | 51 | 0 |  |
| Security and fraud around in-app payments | 14 | 31 | 7 | Only matters if in-app collection is built. |
| Expenses | 42 | 2 | 7 | Gets its own report in another category. |
| Loan recovery harassment by the app company | 0 | 41 | 0 | A lending product, not business-software functionality. |
| Salary and staff | 14 | 12 | 40 | Gets its own report in another category. |
| Print and export | 21 | 5 | 0 | Gets its own report in another category. |
| Stock and items | 15 | 3 | 1 | See the Items and inventory report. |
| Cashback / rewards, bill payments and recharge in the app | 9 | 9 | 8 | Consumer-payment extras. |
| Purchase | 13 | 2 | 0 | See the Purchase report. |
| GST | 9 | 4 | 1 | Gets its own report in another category. |
