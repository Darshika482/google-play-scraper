# Items and inventory: features reviewers talk about that Vistaaro does not have

Source: the 3,572 reviews with real content in this category, from ten competitor apps on Google Play, read in full.

Compared against Vistaaro as documented in `docs/modules/inventory.md`, `docs/workflows/inventory.md`, the Sales docs and `StockScreen.tsx`.

**How to read the numbers.** *Asked for* = reviews requesting the feature or saying it is missing. *Complaints* = reviews saying the competitor's version is broken, limited or paywalled. *Praised* = reviews that like it. Counts come from reading, not exact matching, so treat them as approximate; the order is reliable, the last digit is not.

## 1. Not in Vistaaro

| # | Feature | Asked for | Complaints | Praised | What reviewers say |
|---|---|---:|---:|---:|---|
| 1 | Scan a barcode to add an item while billing (camera or scanner; several barcodes per item) | 84 | 40 | 18 | Many ask for barcode/QR scanning in sale and purchase, add-item by scanning, offline use, POS quick sell; complaints of slow/failed scanning, repeat scans, flashlight, EAN-13, discount missing on scanned items; some praise fast billing by barcode. |
| 2 | Generate and print barcode labels (custom label size, print from purchase bill) | 101 | 17 | 6 | Very frequent ask for barcode generator on mobile, auto barcode number, barcode label/price tag printing incl. thermal and jewellery 65x15 size; complaints of one barcode per item regardless of price and size not shown on barcode. |
| 3 | MRP and several selling prices per item (wholesale / retail), MRP on the bill | 88 | 21 | 1 | Want MRP, sale, purchase price and wholesale/retail prices set once on the item, MRP printed on bill and thermal slip, wholesale price by qty; complaints that MRP and different sale price for same product do not work or round off. |
| 4 | Expiry date tracking and expiry alerts | 93 | 8 | 0 | Very frequent request for expiry date on items, near-expiry alerts on dashboard, manufacturing date, expiry in bills; complaint that expired items can still be billed. |
| 5 | Batch tracking | 62 | 31 | 1 | Pharmacy/distributors need batch no with own purchase/sale price and MRP per batch, batch in bills and thermal print, batch search/scroll on mobile, same item in multiple batches; complaints about batch bugs and missing batch detail in item list. |
| 6 | Online catalogue / store built from the item list, with a shareable link | 54 | 30 | 24 | Want an online catalogue or store made from the item list, shared by link, where customers can see prices and place orders; complaints that the link does not update after items change. |
| 7 | Two or more units per item with conversion (box and piece, kg and gram); custom units | 50 | 21 | 2 | Need multiple/alternate units per item and reliable conversion (box-pcs, kg-pcs, kg-metre); conversion shows wrong values and is complicated; Zoho UOM paywalled. |
| 8 | Item description, notes, custom fields, second name | 62 | 9 | 0 | Wants searchable description, company/manufacturer field, size/weight/length fields; complaints that item description vanished or shows N.A. on invoices. |
| 9 | Manufacturing / assembly / bill of materials | 54 | 12 | 7 | Manufacturers need BOM, production and finished goods; BOM default quantity not editable, no godown in manufacturing, stock cannot be maintained for manufacturers. |
| 10 | Discount per item line | 43 | 21 | 1 | Set default/fixed discount at item master (percentage, two discount columns, discount on purchase side, single-item discount on bill), auto-applied when item or barcode is chosen. |
| 11 | Bulk import items from Excel | 41 | 22 | 3 | Wants bulk item and stock import with sample format incl. units; complaints that import fails, shows success but nothing imported, or zero prices in online store. |
| 12 | Serial number / IMEI tracking and warranty | 41 | 19 | 3 | Serial/IMEI missing in Swipe/BUSY/Khatabook, not shown in reports, thermal print or while billing, clumsy purchase flow needing IMEI scan, serial on purchase bill, multiple serials per model. |
| 13 | Costing method (FIFO / average), landed cost with freight, automatic purchase-price update | 36 | 20 | 1 | When purchase rate changes, old profit distorts, app keeps old sale price or wrong cost; wants prompt/option to update selling price at purchase entry. |
| 14 | Bulk edit prices and items; bulk delete | 36 | 4 | 1 | Bulk update of prices, min stock, current stock, HSN, multiple delete of items, re-import excel to update existing items. |
| 15 | Quantity-slab pricing, offers and free quantity (schemes) | 29 | 7 | 3 | Free items (10+1, 8+2 scheme), tax on free items, show free qty in message and statements; complaint about auto free qty and scheme change after order. |
| 16 | Item-wise profit report; top-selling items | 29 | 7 | 5 | Item-wise profit/loss (also in manufacturing, category-wise, percentage margin); one report said it is not working; another praises most profitable items. |
| 17 | Service items (no stock) and free-text items on a bill | 28 | 7 | 0 | Want to bill a service or a one-off item by typing name, price and quantity, without first creating a stock item. |
| 18 | Share the item list / price list (PDF, WhatsApp) | 31 | 2 | 3 | Generate/export/share price list by category as PDF; complaint that sharing rate list includes stock quantity. |
| 19 | Raw material consumption | 24 | 7 | 0 | Auto-reduce raw material on production, separate raw-material stock from finished stock; purchases of materials wrongly show as saleable stock. |
| 20 | Stock valuation (value of stock in hand) | 20 | 11 | 1 | Stock value should be on purchase price and excluding tax; reports show it on sale price/MRP+GST or inclusive of tax; want total stock value/capital in inventory and accurate current value. |
| 21 | Export the item list / stock to Excel or PDF | 23 | 3 | 3 | Want excel for stock detail report, export items with all fields, godown-wise export, item-wise sales excel; cannot print item list/stock summary. |
| 22 | Item-wise party history (who bought this item, at what rate) | 23 | 2 | 0 | Item-wise party balance, party report by item discount, customer-wise yearly inventory, item totals per party. |
| 23 | Special prices per party or customer group; remembered discount | 14 | 9 | 1 | Party-wise item rate not working (also above wholesale quantity); want agent/party price lists. |
| 24 | Rate history / last sale price shown while billing | 19 | 4 | 0 | Wants last 4-5 sale or purchase rates of an item for a party shown while billing; party-wise last price not saved. |
| 25 | Available stock shown while billing; hide out-of-stock items | 16 | 7 | 4 | Stock quantity not displayed after update or on Zoho mobile, Marg order stock not syncing; others praise seeing stock left on the go. |
| 26 | Loose and packed selling (open a box, repack) | 14 | 7 | 0 | Pharmacy loose tablets and carton-piece stock shown in decimals or primary unit only; want carton plus loose pieces displayed. |
| 27 | Stock kept by weight and by count together | 18 | 2 | 0 | Track weight (kg/bags/inches/grams/jewellery weight+labour) alongside piece count; weight-embedded barcodes for loose goods; one report that shows bags for cement. |
| 28 | Batch-wise MRP and purchase / sale price | 9 | 7 | 0 | Same item bought at different rates needs separate purchase price, MRP and sale price per batch; users are forced to create duplicate items; batch pricing compared unfavourably to MyBillBook. |
| 29 | HSN search / lookup and HSN-wise reports | 11 | 5 | 0 | Want automatic HSN creation/suggestion and validation; automobile HSN codes missing from search. |
| 30 | Duplicate item warning; copy an item | 10 | 4 | 0 | Want warning on duplicate items in inventory/bill; complaints that bulk import creates duplicates and same item in different sizes/descriptions cannot be added. |
| 31 | Combo / kit / bundle items | 10 | 0 | 0 | Combo product made from existing items. |
| 32 | Slow-moving / stock ageing report | 8 | 0 | 23 | Inventory ageing, stuck/dead stock warnings; dead stock visibility praised in Khatabook. |
| 33 | Reserved vs available stock for orders and challans | 5 | 1 | 0 | Gate pass for stock issue, returnable items challan, reduce stock on quotation; delivery challan does not reduce stock. |
| 34 | Item-wise loyalty points | 6 | 0 | 0 | Reward or loyalty points per item with redemption, points reports per item. |
| 35 | Rack / bin location of an item | 4 | 0 | 0 | Want the rack or bin where an item is kept shown on the item, and a pick list. |
| 36 | Purchase order raised from the low-stock list; send the list to the supplier | 3 | 0 | 0 | Want the supplier recorded on each item and the low-stock list sent to the supplier or turned into a purchase order. |

### In reviewers' words

**1. Scan a barcode to add an item while billing (camera or scanner; several barcodes per item)**

- "can't add stocks using barcode is a bunoer. each and everytime you have to manually seach the product and add. Lot of time is wasted .Pls add this update thanks" — Vyapar, 5★
- "I am very happy to use this application Thanks for application ( I am requesting you to add items multiple barcode support ) like same article having 3 barcode" — Vyapar, 5★

**2. Generate and print barcode labels (custom label size, print from purchase bill)**

- "How to create barcode for add item in inventory.. please provide an app for generating barcode or Qr Code for product so that everyone work Easley in Vayapar..." — Vyapar, 3★
- "features that made vyapaar useful, are moving to platinum subscribe, like barcode printing. time to switch to other platform at this finalcial year end." — Vyapar, 1★

**3. MRP and several selling prices per item (wholesale / retail), MRP on the bill**

- "Same items ke 2 price ek wholesalers ke liye aur ek retailers ke liye ho skta h but isme ek hi price fill krne ko aa rhi h jbki tally me dono price ka ho jata h.." — Vyapar, 3★
- "After writing MRP and selling price invoice does not automatically generates discount amount and discount percentage. Kindly make it happen." — Vyapar, 3★

**4. Expiry date tracking and expiry alerts**

- "Apke vyapar software me expire item ka bhi bill ban jata hai, jabki marg me expiry date ke 3 mahine pahle se alert deta hai aur expiry item ka bill nahin Banta." — Vyapar, 2★
- "Two Update Is Very important 1, item Expiry Add And Near Expiry Item Notification 2, Night Mode Very Important Please Read This Review And Action Next Update" — Khatabook, 5★

**5. Batch tracking**

- "Need options for feed batch no , expiry date &mrp too for complete invoice.. Below invoice we need mention some term's & conditions for buyers.  Otherwise nice app" — Vyapar, 4★
- "I paid for this app. For pharma there is no options for batch number and expiry. So no use for pharma. If you provide will give you 5 stars. Hope you can" — Vyapar, 3★

**6. Online catalogue / store built from the item list, with a shareable link**

- "very nice apps it is very helpfull for small and medium catergory business Hi team any Digital catalogue app also in which cudtomer veiw oriduct diretly via whatapp link" — Vyapar, 5★
- "I think catalogue me issu hy...! Jb next ko send krte hyn to wo just ek br send krne pe show hoti hyn PRODUCTS...! Dubara koi new product ya category add kren to usey show nai hoti" — Vyapar, 4★

**7. Two or more units per item with conversion (box and piece, kg and gram); custom units**

- "Lack of basic accounting features No alternate unit option for items in zoho books every software giving No same ledger account for a similar vendor and customer" — Zoho Books, 1★
- "On creation of item master asking for secondary quantity and also for conversion... But of no use... Both units can't be reflected in invoicing..." — Vyapar, 1★

**8. Item description, notes, custom fields, second name**

- "App is very useful. I am not finding description field to add for item in window's desktop application. No scanner option to read item code in android application." — Vyapar, 5★
- "Hi..Sumit, ..You did a great work by making this simple and ease-of-use app. It's really very good app. Please add narration in every item of sales and purchase . Thanks" — Vyapar, 5★

**9. Manufacturing / assembly / bill of materials**

- "Great app If it could do product assembly so we can track every item used to make a finished product that requires many components to build but so far it's great" — Vyapar, 5★
- "I like this app, however I am a manufacturer and cannot automatically reduce my inputs basis output. Hence, it resulting in incorrect stock position and Balance sheet" — Vyapar, 4★

**10. Discount per item line**

- "I want to import items from xlsx , but its giving discount error . I contact to customer support but they didn't solve the issue , please do something on your end" — Vyapar, 2★
- "Best app i love it ..but plz add discount option at the time of add new items so when we scan barcode it shows mrp with discount automatically in bill ..." — Vyapar, 5★

**11. Bulk import items from Excel**

- "I want to import items from xlsx , but its giving discount error . I contact to customer support but they didn't solve the issue , please do something on your end" — Vyapar, 2★
- "Batch no.& expiry date import feature not available via import items in bulk. Vyapar team pls upgrade the software & respond after proper check ." — Vyapar, 1★

**12. Serial number / IMEI tracking and warranty**

- "IN REPORT SALE AND PURCHASE NOT SHOW SERIAL NUMBER IN APP plz update and show serial number in purchase and sale report in pdf in mobile app till date no update" — Vyapar, 1★
- "Dear Team I am already requested for some issues.. I am just waiting multiple bar code entry when purchase entry(IMEI )..... It will be helping mobile shop retailers..." — Vyapar, 5★

**13. Costing method (FIFO / average), landed cost with freight, automatic purchase-price update**

- "Please add an option to include transportation cost in item purchase price, so stock value shows the actual landed cost instead of only supplier price."" — Vyapar, 5★
- "Excellent some features need update like voice item search and item rate updated when entering new rate as well wholesale rate option should be there.." — Vyapar, 4★

**14. Bulk edit prices and items; bulk delete**

- "Very good 👍 app, I am very happy but the items rates modification is deficult to change every items price please give options to change price at a time" — Vyapar, 5★
- "Good app but doesn't support creating invoice or updating products atributes in bulk through excel. Will give 5 star when we can do bulk updates and imports through excel" — Vyapar, 3★

**15. Quantity-slab pricing, offers and free quantity (schemes)**

- "Wonderful software I can now send bill on whats app and create invoice in my mobile. Only problems is 5hat there is no option to show free item eg. 12+1. Otherwise software is good" — Vyapar, 5★
- "It requires autocalculation of taxable rates when sale or purchase is done  with free item Suppose 1item is free with 5 item but the app does not  calculates the actual rate with offer" — Vyapar, 3★

**16. Item-wise profit report; top-selling items**

- "Best app for small business. I need some report like top seles products report, top seles clients report, Delivery to report, manual setup option for payment." — Vyapar, 5★
- "Some limitations like item wise profit, party wiSe profit, capital entry etc are not available and one thing more can this app download in computer also.will it be work" — Vyapar, 5★

**17. Service items (no stock) and free-text items on a bill**

- "Please add renewal field on product and service section. Be'coz sometimes some products & services need renewal also. And please add discount on renewal also." — Vyapar, 5★
- "Hi, overall great app. In items inventory, Services section also taken into account and always show stock not available in inventory. Plz correct it. Otherwise great." — Vyapar, 4★

**18. Share the item list / price list (PDF, WhatsApp)**

- "App is working now. It was stuck at login screen. After multiple reinstalls it was fine after a week. Need support to display sale price when selecting item in app" — Vyapar, 4★
- "Very nice app but there is no stock price list option, if we want to make price list of all items in hard copy form there is no option please enabel this function. Thank you." — Vyapar, 5★

**19. Raw material consumption**

- "Can we have an option for Raw Material stock Issuance for production transaction entry. Because at present we cannot issue raw materials for production. Pls revert" — Vyapar, 4★
- "Sir I loves this app but I request you to please add manufacturing features so that we can add finished goods by using raw material and maintaining our stock properly" — Vyapar, 5★

**20. Stock valuation (value of stock in hand)**

- "very usefull app...for billing. but pls correct some option sale stock detail show ( closing stock) but closing stock wise value does not show pls mention it. thank you..." — Vyapar, 5★
- "It's Very wonderful app. But we need some more facilities for downloading report, that is partys sales report by category wise report. Next total Stock value Report in one report." — Vyapar, 4★

**21. Export the item list / stock to Excel or PDF**

- "Excel export is required...I will purchase 100 quantity in future...need tax rate item wise...as different items, taxes are different...ex. gold tax is 1.2, while oil tax is 6.0 and so on.." — Vyapar, 5★
- "This is awsome. I just got what i need. Thank you team. Only the barcode cmera scanner is not as expected. can you please make the excel option available for stock detail report along side pdf." — Vyapar, 5★

**22. Item-wise party history (who bought this item, at what rate)**

- "Easy way to Manage all retail and wholesale invoice and billing option. Thus we want a customer wise yearly inventory got it is very helpful for me." — Vyapar, 5★
- "very good app, 5 stars for you.. could it be possible in near future to add total item for every parties and overall total for that day.." — Vyapar, 5★

**23. Special prices per party or customer group; remembered discount**

- "Need to add in mobile app 1) stock / inventory numbers like desktop version does. 2) party wise rates are not working if quantity is above wholesale quantity criteria" — Vyapar, 4★
- "This is a good app.... And also make an update like.... Each item group should have a price and I have many questions regarding ur app..... How can I contact u... In WhatsApp..." — Vyapar, 5★

**24. Rate history / last sale price shown while billing**

- "Hi frnds all over is ok update one more thing in the app, as when price of some items changed. The previous sale does nt effected. Can you do some thing about it" — Vyapar, 5★
- "I am the user ...I am facing some problems using this app 1 item price not get last price 2 only showing last balance of parties ,not showing balance between single balance" — Vyapar, 2★

**25. Available stock shown while billing; hide out-of-stock items**

- "All the app's features are good, but the product stock—which currently appears only after clicking on the product—should be visible right next to the product itself." — BUSY, 1★
- "Overall good app,. Only one thing you need to change in search option, it should show only products which has stocks. Thats my suggestion,. It would be easy to order for all." — Marg eRetail, 4★

**26. Loose and packed selling (open a box, repack)**

- "This app almost completely useful. But item stock doesn't take a box and its contain a quantity Pls developed and items stock is contained box & quantity." — Vyapar, 5★
- "How I can manage inventory when I purchase in kg and sale in mtr with different catagory ? Ex - purchase yarn in kg and sale gray in mtr." — Vyapar, 4★

**27. Stock kept by weight and by count together**

- "I want to bill gold and silver jewellery In item i want stock pc wise and weight wise and in item sale calculation will be Wt x rate + labour + gst = total price" — Vyapar, 3★
- "better billing app in india,but will be best if it will provide weight multiply field in sale billing,like 30 x 40 kgs/pckts (product name) and also send bill texts with product full description.." — Vyapar, 4★

**28. Batch-wise MRP and purchase / sale price**

- "Different batch ka difference purchase price and difference sale price dal Nehi shakta yahni purchase korne ki waqt batch ki anushar sale price jodne ka subida Nehi hey. ye ak problem hey, update kijiye please" — Vyapar, 3★
- "There is no option of different batches with different sale rate & purchase rate . Need to improve app more" — Vyapar, 2★

**29. HSN search / lookup and HSN-wise reports**

- "GST rates need to be automatically taken by SAC/HSN number wise, more payment method needed, otherwise I am currently enjoying the software. good work keep it up 🙏" — Vyapar, 5★
- "First Problem with app is, we are not able to search HSN codes. Second is when we add parties we are not able to add location. I am not able to add Online E-commerce Sale." — Vyapar, 4★

**30. Duplicate item warning; copy an item**

- "I am a retail medicine (dawa) trader. I have to enter products every day. So that the same product isn't entered again and again, if a duplicate entry is happening, it should be detected." — Vyapar, 5★
- "UI looks good, smooth, hazzle free, Impressed😍 Better than all apps available... Keep Up, Item duplication should be notified like Party Name duplication is done. Plz tell how to delete duplicate items" — Vyapar, 5★

**31. Combo / kit / bundle items**

- "Working fine on my Shop Desktop, can i use the same on my home computer ? Does it supports composite or bundle items ???" — Vyapar, 3★
- "App is okay but the overall features in the app is missing. Tender is a common feature so that cash can be tracked but this is missing. Another feature is barcode for combo product and that is missing too." — Vyapar, 2★

**32. Slow-moving / stock ageing report**

- "You will get inactive customers and dead stocks on your fingertips, opportunate with this smart khatabook app due to its amazing features of payment reminders." — Khatabook, 5★
- "You willget inactive customers and dead stocks on your fingertips, I can maintain my account digitally with the help of khatabook very easily and conveniently." — Khatabook, 5★

**33. Reserved vs available stock for orders and challans**

- "hello sir , i need one more option . when i give the quatation to our coustomer, the stock value want to reduce." — Vyapar, 4★
- "Delivery challan is not decresing stock value and why not showing challan number after converting it into sales" — Vyapar, 3★

**34. Item-wise loyalty points**

- "its good ,i want to add one more thing for each item that is for each item there should be loyalty points based on percentage on selling price .so if possible do it for me." — Vyapar, 5★
- "Pls add more invoice themes and points calculation reports also per item" — Vyapar, 4★

**35. Rack / bin location of an item**

- "The good app Plese add 1.journal entry 2. Roll based accounting 3. Account catagaraisation(capital,expense,loan etc) 4. Order managment (packing,deliverd etc) 5. Rack wise inventory 6. Pick list" — Vyapar, 3★
- "Every thing if fine , but the item location must be visible on item list ," — Vyapar, 4★

**36. Purchase order raised from the low-stock list; send the list to the supplier**

- "Please add a feature in the app by which the low stock item list can be sent directly to the supplier. This is very necessary to stop the waste of time in making the list manually." — Khatabook, 5★
- "Hi Sir. I am using your app its working good but i am not able to add item name and quantity ,purchasing and buying price of that item and from whom i took that item i mean from which seller i have took item. Could you please help me or can you please give…" — Khatabook, 5★

## 2. Partly in Vistaaro

| Feature | Asked for | Complaints | Praised | What Vistaaro has today | What reviewers say |
|---|---:|---:|---:|---|---|
| Add / edit / delete an item | 42 | 41 | 17 | Create and update; no delete or archive action for items. | Item master add/edit/delete: paywall popups when adding or deleting items, crashes, cannot edit items later (Zoho), no restore of deleted items, wants to edit an item from inside the bill, saved item list with price to auto-fill; praised as easy item entry. |
| Search, sort and filter the item list (partial words, by category, stock level) | 44 | 35 | 4 | Search and All / Low stock only. | Search is exact-prefix, space/dot sensitive, slow, lacks partial/fuzzy match, no search in item list or by item code; want columns and sort. |
| Purchase price and margin per item, with a warning when selling below cost | 47 | 18 | 4 | Purchase price is stored and hidden from staff; no margin or below-cost warning. | Show purchase price/cost and profit while selling, purchase price field in item master, auto sale price from purchase+profit+tax; one reviewer wants purchase price hidden; profit computed on list price ignoring discount. |
| Item variants (size, colour, design) | 37 | 6 | 2 | In the data model; not on the Stock screen. | Same product in several sizes/colours/weights with own prices and images; users currently create separate items; custom columns for size/colour requested. |
| Sub-categories and category-wise reports / billing filter | 36 | 4 | 0 | One category level; categories in the quick-sale picker. | Hierarchy under a main item or category (e.g. Samsung > TV/Fridge, LG TV sizes), so details are not re-entered per colour/size. |
| Item-wise sales and purchase history / report | 31 | 3 | 5 | Stock log per item; no item-wise sales report. | Item-wise sales and purchase value, sku-wise reports, order summary item-wise, sort by quantity/value. |
| Fast item picking while billing (+/- buttons, pick several at once, reorder lines) | 16 | 11 | 1 | Quick-sale picker with search, "Often sold" and categories. | List/catalogue of items with plus-minus quantity instead of adding one by one; search by price; next item after add. |
| Negative stock control (block or warn when selling more than is in stock) | 6 | 19 | 0 | Moves cannot exceed stock; no stated rule for sales. | Stock goes negative from typo-created items, zero-qty bills or sales before purchase; one wants out-of-stock indicator at sale and another complains bill will not save with negative stock. |
| Sale return / exchange putting stock back | 15 | 2 | 0 | A `return` stock entry type exists; no return screen in Stock. | Want return of items to add back to inventory and purchase return on same bill; bug allows return qty above purchased qty. |
| Godown-wise stock report and godown-wise staff access | 11 | 0 | 0 | Quantity per location is shown; no separate report or per-location access. | Stock report by godown, location or firm, including on mobile. |
| Add stock by scanning / importing the purchase bill | 8 | 2 | 0 | The assistant reads a bill photo; no bill import into stock. | Wants to photo/PDF-upload or scan purchase bills to auto-create items and stock instead of entering one by one. |
| Damaged / wastage stock | 8 | 0 | 0 | "Correct the count" with a reason. | Damaged goods entry deducting stock, periodic write-off percentage, mark good/damaged items. |

## 3. Already in Vistaaro (mentioned in reviews, no gap)

| Feature | Asked for | Complaints | Praised | In Vistaaro as |
|---|---:|---:|---:|---|
| A stock module at all (asked of ledger apps such as Khatabook, OkCredit, Zoho mobile) | 138 | 28 | 0 | Items & Inventory module. |
| Item photo | 65 | 25 | 8 | Photo on the item; shown in the stock list. |
| Stock summary report | 66 | 22 | 19 | Stock Summary, Stock Ledger. |
| GST rate and HSN per item | 36 | 43 | 1 |  |
| Several godowns / warehouses / branches | 58 | 12 | 3 | Branches and godowns as locations. |
| Item categories / groups | 41 | 16 | 1 |  |
| Stock in sync across devices and users | 30 | 19 | 9 | Cloud database. |
| Staff permissions on items and stock | 27 | 7 | 1 | Item, stock-adjust and cost-view permissions. |
| Stock transfer between godowns | 25 | 3 | 2 | Move stock. |
| Item code / SKU with quick entry by code | 20 | 8 | 1 | SKU field. |
| Stock reduced automatically on sale | 10 | 17 | 2 |  |
| Stock figures stay correct (no mismatches after edits or sync) | 0 | 26 | 0 | Append-only stock ledger. |
| Stock adjustment / correction | 14 | 11 | 3 |  |
| Low stock alert / reorder level | 11 | 6 | 9 |  |
| Stock added automatically on purchase | 6 | 7 | 1 |  |
| Opening stock | 6 | 6 | 0 | Per location. |
| Decimal / fractional quantities | 6 | 4 | 0 | Quantities accept decimals (cloth by the metre). |
| Physical stock count / audit | 6 | 0 | 0 | "Correct the count". |

## 4. Mentioned, but not a feature of this module

| Topic | Asked for | Complaints | Praised | Note |
|---|---:|---:|---:|---|
| Item names and quantities on party ledger entries and statements | 69 | 4 | 1 | Covered in the Parties report (item details on ledger lines). |
| Other single mentions | 4 | 6 | 0 |  |
| No cap on the number of items | 1 | 5 | 0 | Plan limits are a pricing decision. |
