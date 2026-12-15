# Textes khmers à relire par un locuteur natif

Fichier généré par `python3 scripts/relecture_km.py`. Ne pas modifier à la main :
corriger le texte khmer à l'endroit indiqué au début de chaque partie, puis
noter le texte comme relu dans `docs/relecture-km-statut.json`
(ex. `{ "km": { "វិក្កយបត្រអាករ": "ok" } }`) et relancer le script.

Tous les textes ci-dessous ont été traduits par Claude depuis l'anglais.
Sur les devis et factures, le khmer est imprimé au-dessus et l'anglais juste en dessous.
Les noms de pays ne sont pas listés : ils viennent du référentiel Unicode CLDR
(`addons/chantrea_portail/i18n_clients/km_pays.po`).

Ordre conseillé : parties 1 et 2 d'abord (ce que chaque client voit sur ses documents
et sur l'accueil), puis la partie 3 ; pour les pharmacies, la partie 4 (écrans du personnel).

**0 / 7918 textes relus.**

## 1. Documents imprimés et pages Chantrea

Libellés des devis, factures, rapports d'intervention, tickets de caisse et pages du parc matériel ; mois et format des dates écrites en khmer. À corriger dans le gabarit XML du module indiqué (les mois : `chantrea_kh/outils_km.py` ; « Free » du ticket de caisse : `chantrea_caisse/static/src/js/caisse.js`).

0 / 111 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | បង្កាន់ដៃ | Receipt | account, chantrea_caisse |
| ⏳ à relire | អ្នកលក់ | Served by: | chantrea_caisse |
| ⏳ à relire | បញ្ចុះតម្លៃ | Discount | account, chantrea_caisse |
| ⏳ à relire | សរុប | Sub-total | chantrea_caisse, chantrea_kh_facture |
| ⏳ à relire | អាករ | (valeur variable : chantreaGroupeTaxe(tax_group)) | chantrea_caisse |
| ⏳ à relire | សរុបរួម | Total | chantrea_caisse |
| ⏳ à relire | ការបង្គត់ | Rounding | account, chantrea_caisse, home |
| ⏳ à relire | ត្រូវបង់ | To pay | account, chantrea_caisse, home |
| ⏳ à relire | ប្រាក់អាប់ | Change | chantrea_caisse |
| ⏳ à relire | បញ្ចុះតម្លៃ | Discounts | chantrea_caisse |
| ⏳ à relire | ត្រូវការវិក្កយបត្រ? | Need an invoice? | chantrea_caisse |
| ⏳ à relire | លេខកូដ | Code: | chantrea_caisse |
| ⏳ à relire | ថ្ងៃដឹកជញ្ជូន | Expected delivery: | chantrea_caisse |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប | VATTIN: | chantrea_caisse |
| ⏳ à relire | ទូរស័ព្ទលេខ | Tel.: | chantrea_caisse |
| ⏳ à relire | សរុបរួមជាប្រាក់រៀល | Total in riels | chantrea_caisse |
| ⏳ à relire | អត្រាប្តូរប្រាក់ | Exchange rate | chantrea_caisse, chantrea_kh_facture, home |
| ⏳ à relire | ប្រាក់ទទួល | Received | chantrea_caisse |
| ⏳ à relire | ប្រាក់អាប់ | Change given | chantrea_caisse |
| ⏳ à relire | វិក្កយបត្រអេឡិចត្រូនិក CamInv — ស្កេនដើម្បីផ្ទៀងផ្ទាត់ | CamInv e-invoice — scan to verify | chantrea_kh_caminv |
| ⏳ à relire | វិក្កយបត្របណ្ដោះអាសន្ន | PRO-FORMA INVOICE | chantrea_kh_facture |
| ⏳ à relire | ប័ណ្ណបញ្ជាទិញ | SALES ORDER | chantrea_kh_facture |
| ⏳ à relire | សម្រង់តម្លៃ | QUOTATION | chantrea_kh_facture |
| ⏳ à relire | បានលុបចោល | CANCELLED | chantrea_kh_facture, point_of_sale |
| ⏳ à relire | លេខប័ណ្ណបញ្ជាទិញ | Order No. | chantrea_kh_facture |
| ⏳ à relire | លេខសម្រង់តម្លៃ | Quotation No. | chantrea_kh_facture |
| ⏳ à relire | កាលបរិច្ឆេទ | Date | account, chantrea_kh_facture, contract, helpdesk_mgmt_timesheet, home, point_of_sale |
| ⏳ à relire | មានសុពលភាពរហូតដល់ | Valid until | chantrea_kh_facture, home |
| ⏳ à relire | ឯកសារយោង | Reference | account, account_payment, chantrea_kh_facture, contract, home |
| ⏳ à relire | ល.រ | No. | chantrea_kh_facture |
| ⏳ à relire | បរិយាយមុខទំនិញ | Description | chantrea_kh_facture |
| ⏳ à relire | បរិមាណ | Quantity | account, chantrea_kh_facture, contract, home, sale |
| ⏳ à relire | ថ្លៃឯកតា | Unit price | chantrea_kh_facture |
| ⏳ à relire | បញ្ចុះតម្លៃ % | Discount % | account, chantrea_kh_facture |
| ⏳ à relire | ថ្លៃទំនិញ | Amount | chantrea_kh_facture |
| ⏳ à relire | ហត្ថលេខា ឈ្មោះ និងកាលបរិច្ឆេទ អ្នកទិញ (យល់ព្រម) | Customer's signature, name and date (accepted) | chantrea_kh_facture |
| ⏳ à relire | ហត្ថលេខា និងឈ្មោះអ្នកលក់ | Seller's signature and name | chantrea_kh_facture |
| ⏳ à relire | លិខិតឥណទាន | CREDIT NOTE | chantrea_kh_facture |
| ⏳ à relire | វិក្កយបត្រអាករ | TAX INVOICE | chantrea_kh_facture |
| ⏳ à relire | វិក្កយបត្រពាណិជ្ជកម្ម | COMMERCIAL INVOICE | chantrea_kh_facture |
| ⏳ à relire | សេចក្តីព្រាង | DRAFT | chantrea_kh_facture |
| ⏳ à relire | លេខលិខិតឥណទាន | Credit note No. | chantrea_kh_facture |
| ⏳ à relire | លេខរៀងវិក្កយបត្រ | Invoice No. | chantrea_kh_facture |
| ⏳ à relire | ថ្ងៃផុតកំណត់ទូទាត់ | Due date | chantrea_kh_facture |
| ⏳ à relire | វិក្កយបត្រដើម | Original invoice | chantrea_kh_facture |
| ⏳ à relire | សេចក្តីយោងការទូទាត់ | Payment reference | chantrea_kh_facture |
| ⏳ à relire | គណនីធនាគារ | Bank account | chantrea_kh_facture |
| ⏳ à relire | ស្កេនដើម្បីទូទាត់ជាមួយ KHQR | Scan to pay with KHQR | chantrea_kh_facture |
| ⏳ à relire | ហត្ថលេខា និងឈ្មោះអ្នកទិញ | Customer's signature and name | chantrea_kh_facture |
| ⏳ à relire | ចំណាំ៖ ច្បាប់ដើមសម្រាប់អ្នកទិញ ច្បាប់ចម្លងសម្រាប់អ្នកលក់ | Note: original for the customer, copy for the seller | chantrea_kh_facture |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប | VATTIN | chantrea_kh_facture |
| ⏳ à relire | ទំព័រ | Page | chantrea_kh_facture |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន ឬ អតិថិជន | Company or customer name | chantrea_kh_facture |
| ⏳ à relire | អាសយដ្ឋាន | Address | account, base, chantrea_kh_facture, home |
| ⏳ à relire | ទូរស័ព្ទលេខ | Telephone No. | chantrea_kh_facture |
| ⏳ à relire | អាករ | (valeur variable : tr.nom(doc.env['account.tax.group'].browse(groupe['id'])) or groupe['group_name']) | chantrea_kh_facture |
| ⏳ à relire | សរុបរួម | Grand total | chantrea_kh_facture |
| ⏳ à relire | សរុបមិនរួមអាករ ជាប្រាក់រៀល | Sub-total in riels | chantrea_kh_facture |
| ⏳ à relire | អាករ ជាប្រាក់រៀល | Tax in riels | chantrea_kh_facture |
| ⏳ à relire | សរុបរួមជាប្រាក់រៀល | Grand total in riels | chantrea_kh_facture |
| ⏳ à relire | សរុបរួមជាប្រាក់ដុល្លារអាមេរិក | Grand total in US dollars | chantrea_kh_facture |
| ⏳ à relire | អគ្គនាយកដ្ឋានពន្ធដារ | GDT | chantrea_kh_facture, home |
| ⏳ à relire | ធនាគារជាតិនៃកម្ពុជា | NBC | chantrea_kh_facture |
| ⏳ à relire | បញ្ចូលដោយដៃ | manual entry | chantrea_kh_facture |
| ⏳ à relire | អត្រាបណ្ដោះអាសន្ន សម្រាប់ជាព័ត៌មានប៉ុណ្ណោះ | Provisional rate, for information only | chantrea_kh_facture |
| ⏳ à relire | មិនទាន់មានអត្រាប្តូរប្រាក់ផ្លូវការ | Official exchange rate not yet available | chantrea_kh_facture |
| ⏳ à relire | របាយការណ៍សេវាកម្មនៅទីតាំង | ON-SITE SERVICE REPORT | chantrea_parc |
| ⏳ à relire | មិនទាន់បញ្ចប់ | NOT COMPLETED | chantrea_parc |
| ⏳ à relire | លេខរបាយការណ៍ | Report No. | chantrea_parc |
| ⏳ à relire | ទីតាំង | Site | chantrea_parc, home |
| ⏳ à relire | មកដល់ | Arrival | chantrea_parc |
| ⏳ à relire | បញ្ចប់ | End | chantrea_parc, home |
| ⏳ à relire | អ្នកបច្ចេកទេស | Technician | chantrea_parc |
| ⏳ à relire | សំណើជំនួយ | Ticket | chantrea_parc, fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | ឧបករណ៍ពាក់ព័ន្ធ | Equipment concerned | chantrea_parc, home |
| ⏳ à relire | ឧបករណ៍ | Equipment | chantrea_parc, home |
| ⏳ à relire | ម៉ាក និងម៉ូដែល | Brand and model | chantrea_parc, home |
| ⏳ à relire | លេខស៊េរី | Serial number | chantrea_parc, home |
| ⏳ à relire | ការងារដែលបានស្នើ | Work requested | chantrea_parc |
| ⏳ à relire | ការងារដែលបានធ្វើ | Work done | chantrea_parc, home |
| ⏳ à relire | ហត្ថលេខាអតិថិជន | Customer's signature | chantrea_parc |
| ⏳ à relire | មិនទាន់ចុះហត្ថលេខា | Not signed yet | chantrea_parc |
| ⏳ à relire | ការទូទាត់បំណុល | (valeur variable : chantreaTr('Debt payment')) | chantrea_pharmacie_clients |
| ⏳ à relire | បានបង់ | (valeur variable : chantreaTr('paid')) | chantrea_pharmacie_clients |
| ⏳ à relire | នៅសល់ | (valeur variable : chantreaTr('still due')) | chantrea_pharmacie_clients |
| ⏳ à relire | នៅជំពាក់សរុប | (valeur variable : chantreaTr('Still owed in total')) | chantrea_pharmacie_clients |
| ⏳ à relire | ជិតផុតកំណត់ | · SHORT EXPIRY | chantrea_pharmacie_destockage |
| ⏳ à relire | ផុតកំណត់ | Exp. | chantrea_pharmacie_destockage |
| ⏳ à relire | ជិតផុតកំណត់ | Short expiry − | chantrea_pharmacie_destockage |
| ⏳ à relire | លេខអាជ្ញាប័ណ្ណ | Licence No. | chantrea_pharmacie_pos, home |
| ⏳ à relire | ការលើកលែង | Dispensed without prescription | chantrea_pharmacie_pos |
| ⏳ à relire | វេជ្ជបញ្ជា | Prescription | chantrea_pharmacie_pos, home |
| ⏳ à relire | វេជ្ជបណ្ឌិត | Prescriber | chantrea_pharmacie_pos |
| ⏳ à relire | ឱសថការី | Pharmacist | chantrea_pharmacie_pos, home |
| ⏳ à relire | កញ្ចប់ថែទាំព័ត៌មានវិទ្យាប្រចាំខែ (#START# – #END#) | Monthly IT maintenance plan | chantrea_portail |
| ⏳ à relire | អាសយដ្ឋាននេះទទួលតែអ៊ីមែលពីអ្នកទំនាក់ទំនងដែលបានចុះឈ្មោះជាមួយ Chantrea Systems ប៉ុណ្ណោះ ដូច្នេះសាររបស់លោកអ្នកមិនត្រូវបានបញ្ជូនទៅដល់យើងទេ។ ប្រសិនបើលោកអ្នកជាអតិថិជន សូមសរសេរពីអាសយដ្ឋានអ៊ីមែលដែលលោកអ្នកបានផ្តល់ឱ្យយើង ឬផ្ញើសំណើរបស់លោកអ្នកពីតំបន់អតិថិជនរបស់លោកអ្នក។ | This address only accepts emails from contacts registered with Chantrea Systems, so your message was not delivered. If you are a customer, please write from the email address you gave us, or send your request from your customer area. | chantrea_portail |
| ⏳ à relire | ឥតគិតថ្លៃ | Free | chantrea_caisse, point_of_sale |
| ⏳ à relire | ខែមករា | (month of) January | chantrea_kh |
| ⏳ à relire | ខែកុម្ភៈ | (month of) February | chantrea_kh |
| ⏳ à relire | ខែមីនា | (month of) March | chantrea_kh |
| ⏳ à relire | ខែមេសា | (month of) April | chantrea_kh |
| ⏳ à relire | ខែឧសភា | (month of) May | chantrea_kh |
| ⏳ à relire | ខែមិថុនា | (month of) June | chantrea_kh |
| ⏳ à relire | ខែកក្កដា | (month of) July | chantrea_kh |
| ⏳ à relire | ខែសីហា | (month of) August | chantrea_kh |
| ⏳ à relire | ខែកញ្ញា | (month of) September | chantrea_kh |
| ⏳ à relire | ខែតុលា | (month of) October | chantrea_kh |
| ⏳ à relire | ខែវិច្ឆិកា | (month of) November | chantrea_kh |
| ⏳ à relire | ខែធ្នូ | (month of) December | chantrea_kh |
| ⏳ à relire | ថ្ងៃទី២៦ ខែវិច្ឆិកា ឆ្នាំ២០២៦ | 26 November 2026 (date format) | chantrea_kh |
| ⏳ à relire | ម៉ោង ១៤:៣០ | at 14:30 (time format) | chantrea_kh |

## 2. Modules Chantrea

Catégories de tickets, courriels, accueil de l'espace client… À corriger dans `addons/<module>/i18n/km.po`.

0 / 3083 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | កូដ KHQR ត្រូវបានបញ្ជាក់តែម្តងប៉ុណ្ណោះ។ | A KHQR code is confirmed once. | home |
| ⏳ à relire | រកឃើញការទូទាត់មួយ ប៉ុន្តែវាមិនត្រូវនឹងកូដ QR នេះទេ (%(amount)s %(currency)s ទៅ %(account)s)។ | A payment was found but does not match this QR code (%(amount)s %(currency)s to %(account)s). | home |
| ⏳ à relire | គម្លាតដាច់ខាត | Absolute difference | home |
| ⏳ à relire | ទាំងអស់ជាដុល្លារ | All in dollars | home |
| ⏳ à relire | ទាំងអស់ជារៀល | All in riels | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ | Amount | account, account_payment, home, sale |
| ⏳ à relire | នៅពេលបិទ គម្លាតលើសពីតម្លៃនេះ (ដុល្លារ និងរៀលរួមគ្នា គិតជាដុល្លារ) ត្រូវការមូលហេតុក្នុងកំណត់ចំណាំពេលបិទ ហើយត្រូវរាយការណ៍។ 0៖ មិនដែល។ | At closing, a difference above this value (dollars and riels together, in dollars) needs a reason in the closing note and is reported. 0: never. | home |
| ⏳ à relire | អាសយដ្ឋាន API របស់ Bakong | Bakong API address | home |
| ⏳ à relire | Token API របស់ Bakong | Bakong API token | home |
| ⏳ à relire | គណនី Bakong របស់អតិថិជន តាមការរាយការណ៍របស់ Bakong។ | Bakong account of the customer, as reported by Bakong. | home |
| ⏳ à relire | លេខយោង Bakong | Bakong reference | home |
| ⏳ à relire | Bakong បដិសេធ token (ផុតកំណត់?)៖ សូមបន្តវានៅក្នុងការកំណត់នៃចំណុចលក់។ | Bakong refuses the token (expired?): renew it in the Point of Sale settings. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ | Cash difference | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ %(value)s៖ %(usd)s ជាដុល្លារ %(khr)s រៀល។ មូលហេតុ៖ %(reason)s | Cash difference of %(value)s: %(usd)s in dollars, %(khr)s riels. Reason: %(reason)s | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ដែលត្រូវពន្យល់ | Cash difference to explain | home |
| ⏳ à relire | សាច់ប្រាក់ជាដុល្លារ និងរៀល | Cash in dollars and riels | home |
| ⏳ à relire | សាច់ប្រាក់៖ ក្រដាសប្រាក់ដុល្លារដែលអតិថិជនប្រគល់ឱ្យ។ | Cash: dollar notes handed over by the customer. | home |
| ⏳ à relire | សាច់ប្រាក់៖ ក្រដាសប្រាក់រៀលដែលអតិថិជនប្រគល់ឱ្យ។ KHQR ជារៀល៖ ចំនួនទឹកប្រាក់នៃកូដ QR។ | Cash: riel notes handed over by the customer. KHQR in riels: amount of the QR code. | home |
| ⏳ à relire | ប្រាក់អាប់ជា | Change given in | home |
| ⏳ à relire | ប្រាក់អាប់ជាដុល្លារ | Change in dollars | home |
| ⏳ à relire | ប្រាក់អាប់ជារៀល | Change in riels | home |
| ⏳ à relire | បានពិនិត្យជាមួយ Bakong នៅ | Checked at Bakong on | home |
| ⏳ à relire | បានពិនិត្យដោយ Bakong | Checked by Bakong | home |
| ⏳ à relire | សម្អាត | Clear | home, stock |
| ⏳ à relire | កំណត់ចំណាំពេលបិទ | Closing note | home, point_of_sale |
| ⏳ à relire | របាយការណ៍បិទម៉ាស៊ីនគិតលុយ | Closing report | home |
| ⏳ à relire | របាយការណ៍បិទជាភាសាខ្មែរ និងអង់គ្លេស | Closing report in Khmer and English | home |
| ⏳ à relire | ការកំណត់ | Config Settings | home |
| ⏳ à relire | បញ្ជាក់ | Confirm | home, hr_attendance, portal |
| ⏳ à relire | បានបញ្ជាក់ដោយអ្នកគិតលុយ | Confirmed by the cashier | home |
| ⏳ à relire | ការតភ្ជាប់ទៅម៉ាស៊ីនមេបានដាច់។ សូមពិនិត្យការតភ្ជាប់អ៊ីនធឺណិត។ | Connection to the server has been lost. Please check your internet connection. | home, point_of_sale |
| ⏳ à relire | បានរាប់ជាដុល្លារ និងរៀល | Counted in dollars and riels | home |
| ⏳ à relire | បង្កើតដោយ | Created by | home |
| ⏳ à relire | បង្កើតនៅ | Created on | auth_passkey, home |
| ⏳ à relire | រូបិយប័ណ្ណ | Currency | home, loyalty |
| ⏳ à relire | គម្លាតជាដុល្លារ | Difference in dollars | home |
| ⏳ à relire | គម្លាតជារៀល | Difference in riels | home |
| ⏳ à relire | គម្លាតដែលត្រូវពន្យល់ | Difference to explain | home |
| ⏳ à relire | គម្លាត៖ | Difference: | home |
| ⏳ à relire | បោះបង់ | Discard | account, auth_passkey_portal, auth_totp, home, portal |
| ⏳ à relire | ឈ្មោះបង្ហាញ | Display Name | home, loyalty |
| ⏳ à relire | មិនត្រូវនឹងកូដ QR | Does not match the QR code | home |
| ⏳ à relire | ដុល្លារ | Dollars | home |
| ⏳ à relire | ដុល្លារ + រៀល | Dollars + riels | home |
| ⏳ à relire | ដុល្លារ + រៀល៖ ដុល្លារគត់ជាក្រដាសប្រាក់ សេនជារៀល (កាក់ដុល្លារមិនចរាចរទេ)។ | Dollars + riels: whole dollars in notes, the cents in riels (US coins do not circulate). | home |
| ⏳ à relire | ដុល្លារ និងរៀល | Dollars and riels | home |
| ⏳ à relire | ដុល្លារ និងរៀលដែលរាប់បាន ដក ចំនួនរំពឹងទុក គិតជាដុល្លារ។ អវិជ្ជមាន៖ បាត់ប្រាក់។ | Dollars and riels counted minus expected, valued in dollars. Negative: money is missing. | home |
| ⏳ à relire | ដុល្លាររាប់បាន | Dollars counted | home |
| ⏳ à relire | ដុល្លាររំពឹងទុក | Dollars expected | home |
| ⏳ à relire | ដុល្លាររំពឹងទុក (រួមទាំងប្រាក់ដើមគ្រា) | Dollars expected (with the opening float) | home |
| ⏳ à relire | ដុល្លារបានទទួល | Dollars received | home |
| ⏳ à relire | ទទេ៖ https://api-bakong.nbc.gov.kh។ បរិស្ថានសាកល្បង៖ https://sit-api-bakong.nbc.gov.kh។ | Empty: https://api-bakong.nbc.gov.kh. Test environment: https://sit-api-bakong.nbc.gov.kh. | home |
| ⏳ à relire | ឈ្មោះជាភាសាអង់គ្លេស | English name | home |
| ⏳ à relire | មិនអាចបង្កើតកូដ QR សម្រាប់ទូទាត់បានទេ | Failure to generate Payment QR Code | home, point_of_sale |
| ⏳ à relire | អត្រាថេររបស់ម៉ាស៊ីនគិតលុយ | Fixed till rate | home |
| ⏳ à relire | ត្រូវអាប់ | Give back | home |
| ⏳ à relire | ស្នាមម្រាមដៃនៃកូដ QR មិនត្រឹមត្រូវ។ | Invalid QR code fingerprint. | home |
| ⏳ à relire | ការពិនិត្យ KHQR | KHQR check | home |
| ⏳ à relire | ស្នាមម្រាមដៃ KHQR | KHQR fingerprint | home |
| ⏳ à relire | ការទូទាត់ KHQR ដែលបានបញ្ជាក់ដោយ Bakong | KHQR payment confirmed by Bakong | home |
| ⏳ à relire | ការទូទាត់ KHQR ចំនួន %(amount)s បានបញ្ជាក់ដោយអ្នកគិតលុយ៖ %(state)s។ សូមពិនិត្យក្នុងកម្មវិធីធនាគារ។ | KHQR payment of %(amount)s confirmed by the cashier: %(state)s. Check it in the banking app. | home |
| ⏳ à relire | ការទូទាត់ KHQR | KHQR payments | home |
| ⏳ à relire | ការទូទាត់ KHQR ដែលបានពិនិត្យជាមួយ Bakong | KHQR payments checked with Bakong | home |
| ⏳ à relire | ការទូទាត់ KHQR ដែលបានបញ្ជាក់ដោយអ្នកគិតលុយ ត្រូវបានពិនិត្យម្តងទៀតជាមួយ Bakong រៀងរាល់យប់ (ដោយមាន token Bakong)។ ការទូទាត់ដែលរកមិនឃើញ ឬមិនត្រូវនឹងកូដ QR ត្រូវពិនិត្យក្នុងកម្មវិធីធនាគារ។ | KHQR payments confirmed by the cashier are checked again with Bakong every night (with a Bakong token). Those not found, or that do not match the QR code, need checking in the banking app. | home |
| ⏳ à relire | កែប្រែចុងក្រោយដោយ | Last Updated by | home |
| ⏳ à relire | កែប្រែចុងក្រោយនៅ | Last Updated on | auth_passkey, home |
| ⏳ à relire | ស្នាមម្រាមដៃ MD5 នៃកូដ KHQR ដែលបង្ហាញដល់អតិថិជន ដើម្បីរកការទូទាត់នៅ Bakong។ | MD5 fingerprint of the KHQR code shown to the customer, to find the payment at Bakong. | home |
| ⏳ à relire | មិនអាចបង្កើតកូដ KHQR សម្រាប់គណនីធនាគាររបស់ %s បានទេ។ | No KHQR code can be generated for the bank account of %s. | home |
| ⏳ à relire | គ្មានការទូទាត់ KHQR ត្រូវពិនិត្យទេ | No KHQR payment to check | home |
| ⏳ à relire | គ្មានការតភ្ជាប់ទៅម៉ាស៊ីនមេ៖ សូមពិនិត្យការទូទាត់ក្នុងកម្មវិធីធនាគារ។ | No connection to the server: check the payment in the banking app. | home |
| ⏳ à relire | គ្មានអត្រារៀលទេ៖ ម៉ាស៊ីនគិតលុយមិនអាចទទួលរៀលបានទេ។ | No riel rate available: the till cannot take riels. | home |
| ⏳ à relire | គ្មានអត្រារៀលសម្រាប់ម៉ាស៊ីនគិតលុយទេ៖ កូដ QR មិនអាចស្នើរៀលបានទេ។ | No riel rate is available for the till: the QR code cannot ask for riels. | home |
| ⏳ à relire | រកមិនឃើញនៅ Bakong | Not found at Bakong | home |
| ⏳ à relire | អត្រាផ្លូវការប្រចាំថ្ងៃ | Official rate of the day | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានផ្សព្វផ្សាយ ដូចនៅលើវិក្កយបត្រ។ អត្រាថេរ៖ អត្រាដែលបិទនៅក្នុងហាង ឧទាហរណ៍ ៤ ០០០ រៀលក្នុងមួយដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC), as on invoices. Fixed rate: the rate posted in the shop, for example 4,000 riels per dollar. | home |
| ⏳ à relire | មានតែវិធីទូទាត់ដោយកូដ QR (EMV / KHQR) ប៉ុណ្ណោះ ដែលអាចស្នើរៀលបាន៖ %s។ | Only a QR code payment method (EMV / KHQR) can ask for riels: %s. | home |
| ⏳ à relire | ប្រាក់ដើមគ្រាជាដុល្លារ | Opening float in dollars | home |
| ⏳ à relire | ប្រាក់ដើមគ្រាជារៀល | Opening float in riels | home |
| ⏳ à relire | បានបង់ពី | Paid from | home |
| ⏳ à relire | ការទូទាត់ | Payment | account, home |
| ⏳ à relire | វិធីទូទាត់ | Payment method | home, payment |
| ⏳ à relire | បានទទួលការទូទាត់ | Payment received | home |
| ⏳ à relire | ការកំណត់ចំណុចលក់ | Point of Sale Configuration | home, point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ | Point of Sale Orders | home, point_of_sale |
| ⏳ à relire | វិធីទូទាត់នៅចំណុចលក់ | Point of Sale Payment Methods | home |
| ⏳ à relire | ការទូទាត់នៅចំណុចលក់ | Point of Sale Payments | home |
| ⏳ à relire | វគ្គចំណុចលក់ | Point of Sale Session | home, point_of_sale |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍បិទ | Print the closing report | home |
| ⏳ à relire | ផលិតផល | Product | home |
| ⏳ à relire | ឯកតារង្វាស់ផលិតផល | Product Unit of Measure | home |
| ⏳ à relire | កូដ QR ជារៀល | QR code in riels | home |
| ⏳ à relire | អត្រានៃប្រាក់ដើមគ្រា | Rate of the opening float | home |
| ⏳ à relire | អត្រាដែលម៉ាស៊ីនគិតលុយប្រើថ្ងៃនេះ។ អានឡើងវិញរាល់ពេលបើកម៉ាស៊ីនគិតលុយ។ | Rate the till uses today. Read again each time the till is opened. | home |
| ⏳ à relire | ស្លាកបង្កាន់ដៃ | Receipt labels | home |
| ⏳ à relire | ឈ្មោះលើបង្កាន់ដៃ | Receipt names | home |
| ⏳ à relire | បានទទួល | Received | home, mail, sale_stock |
| ⏳ à relire | នៅសល់ត្រូវបង់ | Remaining | home, point_of_sale |
| ⏳ à relire | នៅសល់ជារៀល | Remaining in riels | home |
| ⏳ à relire | អត្រារៀល | Riel rate | home |
| ⏳ à relire | ការបង្គត់រៀល | Riel rounding | home |
| ⏳ à relire | រៀល | Riels | home |
| ⏳ à relire | រៀលនៅម៉ាស៊ីនគិតលុយ | Riels at the till | home |
| ⏳ à relire | រៀលរាប់បាន | Riels counted | home |
| ⏳ à relire | រៀលរំពឹងទុក | Riels expected | home |
| ⏳ à relire | រៀលរំពឹងទុក (រួមទាំងប្រាក់ដើមគ្រា) | Riels expected (with the opening float) | home |
| ⏳ à relire | ចំនួនរៀលក្នុង ១ ដុល្លារ ដែលម៉ាស៊ីនគិតលុយប្រើសម្រាប់ការបញ្ជាទិញនេះ។ | Riels for 1 US dollar, used by the till for this order. | home |
| ⏳ à relire | ចំនួនរៀលក្នុង ១ ដុល្លារ ប្រើនៅពេលអត្រាម៉ាស៊ីនគិតលុយថេរ។ | Riels for 1 US dollar, used when the till rate is fixed. | home |
| ⏳ à relire | វគ្គ | Session | base, home |
| ⏳ à relire | ទំហំនៃគម្លាត ខ្វះ ឬលើស៖ ពេលបូកបញ្ចូលគ្នា ការខ្វះ និងការលើសមិនទូទាត់គ្នាទេ។ | Size of the difference, missing or extra: added up, shortages and surpluses do not cancel out. | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ។ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើងតាមនេះ ប្រាក់អាប់ជារៀលត្រូវបង្គត់ទៅជិតបំផុត។ | Smallest riel note given back. Amounts to pay in riels are rounded up to it, change in riels to the nearest. | home |
| ⏳ à relire | ក្រុមពន្ធ | Tax Group | account, home |
| ⏳ à relire | មិនអាចទាក់ទងសេវា Bakong បានទេ៖ សូមពិនិត្យការទូទាត់ក្នុងកម្មវិធីធនាគារ។ | The Bakong service cannot be reached: check the payment in the banking app. | home |
| ⏳ à relire | កូដ KHQR ស្នើចំនួនទឹកប្រាក់ជារៀល ប្តូរតាមអត្រាម៉ាស៊ីនគិតលុយ ហើយបង្គត់ឡើងតាមការបង្គត់រៀល។ បើមិនដូច្នោះទេ វាស្នើជាដុល្លារ។ | The KHQR code asks for the amount in riels, converted at the till rate and rounded up to the riel rounding. Otherwise it asks for dollars. | home |
| ⏳ à relire | ការរាប់សាច់ប្រាក់នៃវគ្គមួយ ត្រូវបានកត់ត្រាដោយម៉ាស៊ីនគិតលុយ។ | The cash count of a session is recorded by the till. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់គឺ %(value)s (%(usd)s និង %(khr)s)។ សូមសរសេរមូលហេតុក្នុងកំណត់ចំណាំពេលបិទ។ | The cash difference is %(value)s (%(usd)s and %(khr)s). Write the reason in the closing note. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់លើសកម្រិតរបស់ម៉ាស៊ីនគិតលុយ៖ កំណត់ចំណាំពេលបិទពន្យល់វា។ | The cash difference is above the threshold of the till: the closing note explains it. | home |
| ⏳ à relire | ការរាប់ជាដុល្លារ និងរៀល មិនត្រូវនឹងសរុបដែលបានរាប់ទេ (គម្លាត %s)។ | The count in dollars and riels does not match the total counted (difference %s). | home |
| ⏳ à relire | អត្រាថេររបស់ម៉ាស៊ីនគិតលុយត្រូវតែធំជាងសូន្យ។ | The fixed till rate must be greater than zero. | home |
| ⏳ à relire | ការបង្គត់រៀលត្រូវតែធំជាងសូន្យ។ | The riel rounding must be greater than zero. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយលក់ជាដុល្លារ ហើយទទួលរៀលផងដែរ។ ប្រាក់អាប់៖ ដុល្លារគត់ជាក្រដាសប្រាក់ សេនជារៀល។ | The till sells in dollars and also accepts riels. Change: whole dollars in notes, the cents in riels. | home |
| ⏳ à relire | វិធីទូទាត់នេះមិនត្រូវបានកំណត់ឱ្យបង្កើតកូដ QR ទេ។ | This payment method is not configured to generate QR codes. | home |
| ⏳ à relire | វគ្គនេះបានបិទរួចហើយ។ | This session is already closed. | home |
| ⏳ à relire | វគ្គនេះបានបើករួចហើយ។ | This session is already open. | home |
| ⏳ à relire | អត្រាម៉ាស៊ីនគិតលុយ | Till rate | home |
| ⏳ à relire | អត្រាម៉ាស៊ីនគិតលុយ (រៀលក្នុងមួយដុល្លារ) | Till rate (riels per dollar) | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយ៖ ពិនិត្យការទូទាត់ KHQR ដែលបានបញ្ជាក់ដោយដៃ | Till: check KHQR payments confirmed by hand | home |
| ⏳ à relire | ត្រូវពិនិត្យ | To check | home |
| ⏳ à relire | Token នៃ API Bakong របស់ធនាគារជាតិនៃកម្ពុជា (មានសុពលភាព ៩០ ថ្ងៃ)។ ជាមួយវា ម៉ាស៊ីនគិតលុយដឹងដោយខ្លួនឯងថាកូដ KHQR ត្រូវបានបង់។ | Token of the Bakong API of the National Bank of Cambodia (valid 90 days). With it, the till sees by itself that a KHQR code has been paid. | home |
| ⏳ à relire | សរុប | Total | account, home, sale |
| ⏳ à relire | ការបកប្រែស្លាកបង្កាន់ដៃ (បារាំង រុស្ស៊ី ចិន) តាមភាសារបស់អតិថិជន។ | Translations of the receipt labels (French, Russian, Chinese), chosen by the customer's language. | home |
| ⏳ à relire | ចម្លើយមិនរំពឹងទុកពី Bakong៖ សូមពិនិត្យការទូទាត់ក្នុងកម្មវិធីធនាគារ។ | Unexpected answer from Bakong: check the payment in the banking app. | home |
| ⏳ à relire | កំពុងរង់ចាំការទូទាត់ ពិនិត្យជាមួយ Bakong… | Waiting for the payment, checked with Bakong… | home |
| ⏳ à relire | ដោយមាន token API Bakong ម៉ាស៊ីនគិតលុយបញ្ជាក់ការទូទាត់ KHQR ភ្លាមៗពេលវាមកដល់។ បើគ្មាន អ្នកគិតលុយជាអ្នកបញ្ជាក់។ | With a Bakong API token, the till confirms a KHQR payment as soon as it arrives. Without it, the cashier confirms it. | home |
| ⏳ à relire | និង | and | base, home |
| ⏳ à relire | គំរូតារាងគណនី | Account Chart Template | home |
| ⏳ à relire | គណនីធនាគារ | Bank Accounts | home, hr |
| ⏳ à relire | Chantrea៖ ការបកប្រែអត្ថបទ Odoo/OCA ដែលខ្វះក្នុងម៉ូឌុលរបស់វា | Chantrea: translations of Odoo/OCA texts missing in their modules | home |
| ⏳ à relire | អាសយដ្ឋានអ្នកផ្ញើលំនាំដើម | Default From Alias | home |
| ⏳ à relire | អ្នកផ្ញើលំនាំដើម នៅពេលមិនត្រូវនឹងតម្រងនៃម៉ាស៊ីនមេផ្ញើអ៊ីមែល។ អាចជាផ្នែកមុខ ឧ. 'notifications' ឬជាអាសយដ្ឋានអ៊ីមែលពេញ ឧ. 'notifications@example.com' ដើម្បីជំនួសអ្នកផ្ញើនៃអ៊ីមែលចេញទាំងអស់។ | Default from when it does not match outgoing server filters. Can be either a local-part e.g. 'notifications' either a complete email address e.g. 'notifications@example.com' to override all outgoing emails. | home |
| ⏳ à relire | ដែនអ៊ីមែល | Email Domain | home |
| ⏳ à relire | លេខសម្គាល់ | ID | account_add_gln, home |
| ⏳ à relire | ម៉ូឌុល | Module | base, home |
| ⏳ à relire | សកម្មភាពរបាយការណ៍ | Report Action | home |
| ⏳ à relire | វិក្កយបត្រអេឡិចត្រូនិក CamInv — ស្កេនដើម្បីផ្ទៀងផ្ទាត់ CamInv e-invoice — scan to verify | វិក្កយបត្រអេឡិចត្រូនិក CamInv — ស្កេនដើម្បីផ្ទៀងផ្ទាត់ CamInv e-invoice — scan to verify | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ CamInv៖ | Refused by CamInv: | home |
| ⏳ à relire | វិក្កយបត្រដែលបានផ្ញើទៅ CamInv មិនអាចកែប្រែ ឬលុបបានទេ៖ សូមចេញវិក្កយបត្រឥណទាន។ | An invoice sent to CamInv cannot be changed or deleted: issue a credit note. | home |
| ⏳ à relire | សូមសួរ CamInv យ៉ាងច្រើន %s វិក្កយបត្រក្នុងមួយលើក។ | Ask CamInv for at most %s invoices at once. | home |
| ⏳ à relire | CamInv (វិក្កយបត្រអេឡិចត្រូនិកកម្ពុជា) | CamInv (Cambodian e-invoicing) | home |
| ⏳ à relire | អាសយដ្ឋាន API របស់ CamInv | CamInv API address | home |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ CamInv | CamInv TIN | home |
| ⏳ à relire | សញ្ញាសម្គាល់ចូលប្រើ CamInv | CamInv access token | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅ CamInv បានទេ៖ %s | CamInv cannot be reached: %s | home |
| ⏳ à relire | លេខសម្គាល់អតិថិជន CamInv | CamInv client ID | home |
| ⏳ à relire | លេខសម្ងាត់អតិថិជន CamInv | CamInv client secret | home |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុននៅលើ CamInv | CamInv company name | home |
| ⏳ à relire | CamInv មិនបានផ្តល់សញ្ញាសម្គាល់ចូលប្រើទេ។ | CamInv did not return an access token. | home |
| ⏳ à relire | CamInv មិនបានផ្តល់ការអនុញ្ញាតទេ។ | CamInv did not return an authorisation. | home |
| ⏳ à relire | CamInv មិនបានផ្តល់សញ្ញាសម្គាល់ការភ្ជាប់ទេ។ | CamInv did not return the connection tokens. | home |
| ⏳ à relire | ឯកសារ CamInv | CamInv document | home |
| ⏳ à relire | បរិស្ថាន CamInv | CamInv environment | home |
| ⏳ à relire | ការធ្វើបច្ចុប្បន្នភាពចុងក្រោយ CamInv | CamInv last update | home |
| ⏳ à relire | លេខសម្គាល់សមាជិក CamInv | CamInv member ID | home |
| ⏳ à relire | សារពី CamInv | CamInv message | home |
| ⏳ à relire | សញ្ញាសម្គាល់បន្ត CamInv | CamInv refresh token | home |
| ⏳ à relire | CamInv បានបដិសេធ %(what)s (%(status)s)៖ %(message)s | CamInv refused %(what)s (%(status)s): %(message)s | home |
| ⏳ à relire | ស្ថានភាពការភ្ជាប់ CamInv | CamInv state | home |
| ⏳ à relire | ការផុតកំណត់ស្ថានភាព CamInv | CamInv state expiry | home |
| ⏳ à relire | ស្ថានភាព CamInv | CamInv status | home |
| ⏳ à relire | ការផុតកំណត់សញ្ញាសម្គាល់ CamInv | CamInv token expiry | home |
| ⏳ à relire | តំណផ្ទៀងផ្ទាត់ CamInv | CamInv verification link | home |
| ⏳ à relire | CamInv៖ ផ្ញើវិក្កយបត្រ និងអានស្ថានភាព | CamInv: send invoices and read statuses | home |
| ⏳ à relire | CamInv៖ ត្រូវផ្ញើ ឬបានបដិសេធ | CamInv: to send or refused | home |
| ⏳ à relire | ក្រុមហ៊ុន | Companies | home, spreadsheet_dashboard |
| ⏳ à relire | សូមភ្ជាប់ក្រុមហ៊ុនទៅ CamInv ជាមុនសិន (ការកំណត់ › CamInv)។ | Connect the company to CamInv first (Settings › CamInv). | home |
| ⏳ à relire | ភ្ជាប់ទៅ CamInv | Connect to CamInv | home |
| ⏳ à relire | បានភ្ជាប់ទៅ CamInv | Connected to CamInv | home |
| ⏳ à relire | ការភ្ជាប់ | Connection | home |
| ⏳ à relire | ទំនាក់ទំនង | Contact | account, contract, home, hr, portal |
| ⏳ à relire | ព័ត៌មានសម្គាល់ | Credentials | home, payment |
| ⏳ à relire | នៅពេលភ្ជាប់រួច វិក្កយបត្រ និងវិក្កយបត្រឥណទានរបស់អតិថិជនដែលមានលេខ អតប ត្រូវបានផ្ញើទៅ CamInv រៀងរាល់ 15 នាទី កូដ QR ផ្ទៀងផ្ទាត់ត្រូវបានបោះពុម្ពលើវិក្កយបត្រ។ | Customer invoices and credit notes of customers with a VAT number are sent to CamInv every 15 minutes once connected; the verification QR code is printed on the invoice. | home |
| ⏳ à relire | ផ្តាច់ | Disconnect | home |
| ⏳ à relire | ឈ្មោះសំរាប់បង្ហាញ | Display Name | home |
| ⏳ à relire | សូមបញ្ចូលលេខសម្គាល់ និងលេខសម្ងាត់អតិថិជន CamInv ក្នុងការកំណត់ជាមុនសិន។ | Enter the CamInv client ID and secret in the settings first. | home |
| ⏳ à relire | បំភ្លេចការភ្ជាប់ CamInv? វិក្កយបត្រនឹងលែងត្រូវបានផ្ញើ។ | Forget the CamInv connection? Invoices are no longer sent. | home |
| ⏳ à relire | ផ្តល់ដោយអគ្គនាយកដ្ឋានសេដ្ឋកិច្ចឌីជីថល នៅពេលក្រុមហ៊ុនចុះឈ្មោះលើ CamInv។ បើគ្មាន គ្មានអ្វីត្រូវបានផ្ញើទេ។ | Given by the GDDE (General Department of Digital Economy) once the company is registered on CamInv. Without them, nothing is sent. | home |
| ⏳ à relire | ផ្តល់ដោយអគ្គនាយកដ្ឋានសេដ្ឋកិច្ចឌីជីថល ជាមួយព័ត៌មានសម្គាល់។ | Given by the GDDE with the credentials. | home |
| ⏳ à relire | លេខសម្គាល់អតិថិជននៅលើ CamInv (KHUID…) ប្រសិនបើដឹង៖ វិក្កយបត្រត្រូវបានបញ្ជូនទៅប្រអប់សំបុត្រ CamInv របស់គេ។ | Identifier of the customer on CamInv (KHUID…), if known: invoices are delivered to its CamInv inbox. | home |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិ | Journal Entry | home |
| ⏳ à relire | គ្មានចម្លើយពី CamInv សម្រាប់ឯកសារនេះទេ។ | No answer from CamInv for this document. | home |
| ⏳ à relire | គ្មានអ្វីត្រូវផ្ញើទៅ CamInv ទេ៖ មានតែវិក្កយបត្រ និងវិក្កយបត្រឥណទានដែលបានប្រកាស របស់អតិថិជនដែលមានលេខ អតប ដែលមិនទាន់ផ្ញើ។ | Nothing to send to CamInv: only posted customer invoices and credit notes of customers with a VAT number, not sent yet. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងប្រព័ន្ធប៉ុណ្ណោះ ដែលអាចភ្ជាប់ក្រុមហ៊ុនទៅ CamInv។ | Only an administrator can connect the company to CamInv. | home |
| ⏳ à relire | ផលិតកម្ម | Production | home, stock |
| ⏳ à relire | តម្លៃចៃដន្យនៃការភ្ជាប់កំពុងដំណើរការ (ប្រឆាំងការក្លែង)។ | Random value of the connection under way (anti-forgery). | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ CamInv | Refused by CamInv | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ CamInv៖ %s | Refused by CamInv: %s | home |
| ⏳ à relire | ផ្ញើទៅ CamInv | Send to CamInv | home |
| ⏳ à relire | បានផ្ញើ | Sent | account, home |
| ⏳ à relire | បានផ្ញើទៅ CamInv នៅ | Sent to CamInv on | home |
| ⏳ à relire | ស្ថានភាពនៅលើ CamInv៖ VALID, DELIVERED, ACCEPTED, REJECTED, PAID… | Status on CamInv: VALID, DELIVERED, ACCEPTED, REJECTED, PAID… | home |
| ⏳ à relire | សាកល្បង (sandbox) | Test (sandbox) | home |
| ⏳ à relire | អាសយដ្ឋាន API របស់ CamInv ត្រូវចាប់ផ្ដើមដោយ https://។ | The CamInv API address must start with https://. | home |
| ⏳ à relire | វាល CamInv ត្រូវបានសរសេរដោយការផ្ញើទៅ CamInv តែប៉ុណ្ណោះ។ | The CamInv fields are written by the sending to CamInv only. | home |
| ⏳ à relire | មិនអាចបម្លែងវិក្កយបត្រសម្រាប់ CamInv បានទេ៖ %s | The invoice could not be converted for CamInv: %s | home |
| ⏳ à relire | ការភ្ជាប់ CamInv នេះមិនមែនជាការភ្ជាប់កំពុងដំណើរការទេ ឬវាបានផុតកំណត់៖ សូមចាប់ផ្តើមម្តងទៀតពីការកំណត់។ | This CamInv connection is not the one under way, or it has expired: start it again from the settings. | home |
| ⏳ à relire | ត្រូវផ្ញើ | To send | home |
| ⏳ à relire | %(name)s គ្របដណ្ដប់លើក្រុមហ៊ុនដែលអ្នកមិនមានសិទ្ធិចូលប្រើ៖ %(companies)s។ | %(name)s covers companies you do not have access to: %(companies)s. | home |
| ⏳ à relire | %s អាចផ្ទៀងផ្ទាត់បានតែនៅពេលខែបានបញ្ចប់ប៉ុណ្ណោះ។ | %s can only be validated once the month is over. | home |
| ⏳ à relire | លិខិតប្រកាសដែលបានបញ្ជាក់ មិនអាចកែប្រែបានទេ។ សូមដាក់វាជាសេចក្ដីព្រាងវិញជាមុនសិន។ | A validated return cannot be changed. Reset it to draft first. | home |
| ⏳ à relire | លិខិតប្រកាសដែលបានបញ្ជាក់ មិនអាចគណនាម្តងទៀតបានទេ។ | A validated return cannot be computed again. | home |
| ⏳ à relire | លិខិតប្រកាសដែលបានបញ្ជាក់ មិនអាចលុបបានទេ។ | A validated return cannot be deleted. | home |
| ⏳ à relire | ត្រូវការសកម្មភាព | Action Needed | home |
| ⏳ à relire | បន្ទាប់ពីកែប្រអប់ទាំងនេះ សូមចុច «គណនាម្តងទៀត»។ | After changing these boxes, click « Compute again ». | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ (រៀល) | Amount (KHR) | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ (ដុល្លារ) | Amount (USD) | home |
| ⏳ à relire | ថ្ងៃណាមួយនៃខែដែលប្រកាស។ | Any day of the month declared. | home |
| ⏳ à relire | ចំនួនឯកសារភ្ជាប់ | Attachment Count | home |
| ⏳ à relire | ប្រអប់ | Box | home |
| ⏳ à relire | ប្រអប់ | Boxes | home |
| ⏳ à relire | សាខា | Branch | home |
| ⏳ à relire | សាខា | Branches | base, home |
| ⏳ à relire | លិខិតប្រកាសពន្ធកម្ពុជា | Cambodian tax return | home |
| ⏳ à relire | លិខិតប្រកាសពន្ធកម្ពុជា | Cambodian tax returns | home |
| ⏳ à relire | កូដ | Code | home, payment |
| ⏳ à relire | ក្រុមហ៊ុន | Company | home, hr_skills |
| ⏳ à relire | គណនា | Compute | base, home |
| ⏳ à relire | គណនាម្តងទៀត | Compute again | home |
| ⏳ à relire | គណនានៅ | Computed on | home |
| ⏳ à relire | សេចក្តីព្រាង | Draft | account, home |
| ⏳ à relire | ទទេ៖ ក្រុមហ៊ុនទាំងមូល។ | Empty: the whole company. | home |
| ⏳ à relire | ប្រអប់ដែលបញ្ចូល (រៀល) | Entered boxes (KHR) | home |
| ⏳ à relire | ការកត់ត្រា | Entries | account, home |
| ⏳ à relire | លេខយោងការដាក់ ការបង់ប្រាក់ កំណត់សម្គាល់… | Filing reference, payment, remarks… | home |
| ⏳ à relire | អ្នកតាមដាន | Followers | home |
| ⏳ à relire | អ្នកតាមដាន (ដៃគូ) | Followers (Partners) | home |
| ⏳ à relire | ទម្រង់ | Form | base, home |
| ⏳ à relire | ជួរនៃទម្រង់ | Form line | home |
| ⏳ à relire | ពី | From | account, home |
| ⏳ à relire | មានសារ | Has Message | home |
| ⏳ à relire | មានពន្ធ | Has a tax | home |
| ⏳ à relire | មានចំនួនទឹកប្រាក់ | Has an amount | home |
| ⏳ à relire | បើធីក សារថ្មីត្រូវការការយកចិត្តទុកដាក់ពីអ្នក។ | If checked, new messages require your attention. | home |
| ⏳ à relire | បើធីក សារខ្លះមានបញ្ហាក្នុងការផ្ញើ។ | If checked, some messages have a delivery error. | home |
| ⏳ à relire | ជាអ្នកតាមដាន | Is Follower | home |
| ⏳ à relire | កម្រិត | Level | home |
| ⏳ à relire | បញ្ហាក្នុងការផ្ញើសារ | Message Delivery error | home |
| ⏳ à relire | សារ | Messages | home |
| ⏳ à relire | ខែ | Month | home |
| ⏳ à relire | ឈ្មោះ | Name | account, auth_passkey_portal, auth_signup, base, contract, fieldservice_portal, home |
| ⏳ à relire | គ្មានអត្រា USD/KHR នៅ ឬមុនថ្ងៃ %s ទេ៖ សូមបញ្ចូលវាមុនលិខិតប្រកាសពន្ធ។ | No USD/KHR rate on or before %s: enter it before the tax return. | home |
| ⏳ à relire | កំណត់សម្គាល់ | Notes | home |
| ⏳ à relire | ចំនួនសកម្មភាព | Number of Actions | home |
| ⏳ à relire | ចំនួនកំហុស | Number of errors | home |
| ⏳ à relire | ចំនួនសារដែលត្រូវការសកម្មភាព | Number of messages requiring action | home |
| ⏳ à relire | ចំនួនសារដែលមានបញ្ហាក្នុងការផ្ញើ | Number of messages with delivery error | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងគណនេយ្យប៉ុណ្ណោះ ដែលអាចរៀបចំលិខិតប្រកាសពន្ធ។ | Only an accounting administrator can prepare a tax return. | home |
| ⏳ à relire | ពន្ធ-អាករផ្សេងទៀត (រៀល) | Other taxes (KHR) | home |
| ⏳ à relire | រៀបចំលិខិតប្រកាសពន្ធប្រចាំខែ | Prepare the tax return of a month | home |
| ⏳ à relire | ឥណទានប្រាក់រំដោះដែលយោងមកពីលិខិតប្រកាសខែមុន។ | Prepayment credit carried forward by the return of the previous month. | home |
| ⏳ à relire | ឥណទានប្រាក់រំដោះខែមុន (រៀល) | Prepayment credit of last month (KHR) | home |
| ⏳ à relire | ប្រាក់រំដោះពន្ធលើប្រាក់ចំណូល (%) | Prepayment of tax on income (%) | home |
| ⏳ à relire | ប្រាក់រំដោះពន្ធលើប្រាក់ចំណូលដែលស្នើលើ T7001៖ ភាគនេះនៃផលរបរប្រចាំខែ (សូមបញ្ជាក់ជាមួយគណនេយ្យកររបស់អ្នក)។ | Prepayment of tax on income proposed on the T7001: this share of the turnover of the month (confirm it with your accountant). | home |
| ⏳ à relire | ប្រាក់រំដោះពន្ធលើប្រាក់ចំណូល៖ ភាគនៃផលរបរប្រចាំខែ (ការកំណត់)។ | Prepayment of tax on income: share of the turnover of the month (settings). | home |
| ⏳ à relire | ប្រាក់រំដោះប្រចាំខែ (រៀល) | Prepayment of the month (KHR) | home |
| ⏳ à relire | អត្រាប្រាក់រំដោះ (%) | Prepayment rate (%) | home |
| ⏳ à relire | បោះពុម្ព | Print | account, home |
| ⏳ à relire | ស្នើ៖ អត្រា × ផលរបរ។ អាចកែបានមុនការបញ្ជាក់។ | Proposed: rate × turnover. Can be changed before validation. | home |
| ⏳ à relire | សៀវភៅទិញ និងលក់ | Purchase and sales books | home |
| ⏳ à relire | អត្រាចុងខែ | Rate at month end | home |
| ⏳ à relire | ដាក់លិខិតប្រកាសនេះជាសេចក្ដីព្រាងវិញ? កាលបរិច្ឆេទចាក់សោពន្ធនៅដដែល៖ សូមថយវាក្នុងការកំណត់ ប្រសិនបើត្រូវកែការកត់ត្រា។ | Reset this return to draft? The tax lock date stays: move it back in the settings if entries must be corrected. | home |
| ⏳ à relire | ដាក់ជាសេចក្ដីព្រាងវិញ | Reset to draft | home |
| ⏳ à relire | លិខិតប្រកាស | Return | home |
| ⏳ à relire | លិខិតប្រកាសត្រូវបានដាក់ជាសេចក្ដីព្រាងវិញ។ | Return reset to draft. | home |
| ⏳ à relire | លិខិតប្រកាសត្រូវបានដាក់ជាសេចក្ដីព្រាងវិញ; ពន្ធត្រូវបានដោះសោចាប់ពីថ្ងៃ %s។ | Return reset to draft; taxes unlocked from %s. | home |
| ⏳ à relire | លិខិតប្រកាសត្រូវបានបញ្ជាក់ ពន្ធត្រូវបានចាក់សោរហូតដល់ %s។ | Return validated; taxes locked until %s. | home |
| ⏳ à relire | បញ្ហាក្នុងការផ្ញើ SMS | SMS Delivery error | home |
| ⏳ à relire | ការលក់ប្រចាំខែមិនរួមអាករ (គណនីចំណូល) គ្រប់សាខា។ | Sales of the month without VAT (income accounts), all branches. | home |
| ⏳ à relire | លំដាប់ | Sequence | home, loyalty |
| ⏳ à relire | ភាគនៃផលរបរប្រចាំខែ ដែលស្នើជាប្រាក់រំដោះពន្ធលើប្រាក់ចំណូលលើ T7001។ ត្រូវបញ្ជាក់ជាមួយគណនេយ្យកររបស់ក្រុមហ៊ុន។ | Share of the monthly turnover proposed as prepayment of tax on income on the T7001 return. To confirm with the company's accountant. | home |
| ⏳ à relire | ស្ថានភាព | Status | account, home |
| ⏳ à relire | ស្ថានភាព តួលេខ និងការផ្ទៀងផ្ទាត់នៃលិខិតប្រកាស ត្រូវបានសរសេរដោយប៊ូតុងរបស់វាតែប៉ុណ្ណោះ។ | Status, figures and validation of a return are written by its buttons only. | home |
| ⏳ à relire | T7001 (អាករលើតម្លៃបន្ថែម ប្រាក់រំដោះពន្ធលើប្រាក់ចំណូល) និង WT003 (ពន្ធកាត់ទុក) របស់ក្រុមហ៊ុន និងសាខាទាំងអស់ គណនាតាមការកត់ត្រាដែលបានប្រកាសក្នុងខែ ជារៀលតាមអត្រាអគ្គនាយកដ្ឋានពន្ធដារនៃការកត់ត្រានីមួយៗ។ នៅពេលបញ្ជាក់ លិខិតប្រកាសត្រូវបានបង្កក ហើយខែនោះត្រូវបានចាក់សោសម្រាប់ពន្ធ។ | T7001 (VAT, prepayment of tax on income) and WT003 (withholding tax) of the company and all its branches, computed from the posted entries of the month, in riels at the GDT rate of each entry. Validated, the return is frozen and the month is locked for taxes. | home |
| ⏳ à relire | T7001 – លិខិតប្រកាសពន្ធប្រចាំខែ | T7001 – Monthly tax return | home |
| ⏳ à relire | ពន្ធ (រៀល) | Tax (KHR) | home |
| ⏳ à relire | ពន្ធ (ដុល្លារ) | Tax (USD) | home |
| ⏳ à relire | លិខិតប្រកាសពន្ធ | Tax return | home |
| ⏳ à relire | ប្រអប់លិខិតប្រកាសពន្ធ | Tax return box | home |
| ⏳ à relire | លិខិតប្រកាសពន្ធ (កម្ពុជា) | Tax returns (Cambodia) | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ដែលបានបញ្ចូលមិនអាចអវិជ្ជមានបានទេ ហើយអត្រាប្រាក់កក់ជាមុនមិនអាចលើសពី 100 % ទេ។ | The amounts entered cannot be negative, nor the prepayment rate above 100 %. | home |
| ⏳ à relire | ក្រុមហ៊ុនដែលដាក់លិខិតប្រកាស សម្រាប់ខ្លួនឯង និងសាខាទាំងអស់។ | The company that files the return, for itself and all its branches. | home |
| ⏳ à relire | លិខិតប្រកាសត្រូវបានគណនាម្តងទៀតតាមការកត់ត្រាថ្ងៃនេះ រួចបង្កក ពន្ធត្រូវបានចាក់សោរហូតដល់ចុងខែ។ | The return is computed again on the entries of today, then frozen; taxes are locked until the end of the month. | home |
| ⏳ à relire | មានលិខិតប្រកាស %(form)s សម្រាប់ %(month)s រួចហើយ។ | There is already a %(form)s return for %(month)s. | home |
| ⏳ à relire | ប្រអប់នេះគណនាពីប្រអប់ផ្សេង ឬបញ្ចូលដោយដៃ៖ វាគ្មានការកត់ត្រាទេ។ | This box is computed from other boxes or entered: it has no entries. | home |
| ⏳ à relire | ទៅ | To | account, home |
| ⏳ à relire | ផលរបរ (រៀល) | Turnover (KHR) | home |
| ⏳ à relire | ផលរបរ (ដុល្លារ) | Turnover (USD) | home |
| ⏳ à relire | អត្រា USD/KHR នៃថ្ងៃចុងក្រោយនៃខែ៖ សមមូលជាដុល្លារនៃប្រអប់ដែលបញ្ចូលជារៀល។ | USD/KHR rate on the last day of the month: dollar equivalent of the boxes entered in riels. | home |
| ⏳ à relire | បញ្ជាក់ | Validate | account, home |
| ⏳ à relire | បានបញ្ជាក់ | Validated | home |
| ⏳ à relire | បញ្ជាក់ដោយ | Validated by | home |
| ⏳ à relire | បញ្ជាក់នៅ | Validated on | home |
| ⏳ à relire | WT003 – ពន្ធកាត់ទុក | WT003 – Withholding tax | home |
| ⏳ à relire | សារវែបសាយ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងវែបសាយ | Website communication history | home |
| ⏳ à relire | បានកត់ត្រាអត្រាថ្មី %(count)s។ អត្រាកំពុងអនុវត្ត៖ %(rate)s KHR (%(date)s)។ | %(count)s new rate(s) recorded. Rate in force: %(rate)s KHR (%(date)s). | home |
| ⏳ à relire | %(origine)s បង្ហាញអត្រា (%(rate)s) ចុះកាលបរិច្ឆេទ %(date)s ដែលជាថ្ងៃអនាគត៖ មិនយកមកប្រើទេ។ | %(origine)s shows a rate (%(rate)s) dated %(date)s, which is in the future: ignored. | home |
| ⏳ à relire | វិក្កយបត្រអាករ តម្រូវឱ្យមានលេខ អតប របស់អតិថិជន (VATTIN)។ សូមបញ្ចូលវានៅលើអតិថិជន « %(partner)s » ឬជ្រើសរើស « វិក្កយបត្រពាណិជ្ជកម្ម »។ | A VAT invoice requires the customer's VAT number (VATTIN). Enter it on the customer « %(partner)s », or choose « Commercial invoice ». | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជារៀល | Amounts in riels | home |
| ⏳ à relire | កម្ពុជា | Cambodia | home |
| ⏳ à relire | ប្រភេទវិក្កយបត្រ (កម្ពុជា) | Cambodian invoice type | home |
| ⏳ à relire | Chantrea៖ អត្រាផ្លូវការ USD/KHR នៃថ្ងៃ | Chantrea: official USD/KHR rate of the day | home |
| ⏳ à relire | សូមជ្រើសរើសប្រភេទវិក្កយបត្រ (អាករ ឬពាណិជ្ជកម្ម) សម្រាប់ %(name)s។ | Choose the Cambodian invoice type (VAT or commercial) for %(name)s. | home |
| ⏳ à relire | វិក្កយបត្រពាណិជ្ជកម្ម | Commercial invoice | home |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុនជាភាសាខ្មែរ | Company name in Khmer | home |
| ⏳ à relire | មិនអាចអានអត្រាពី %(origine)s បានទេ៖ %(error)s | Could not read the rate from %(origine)s: %(error)s | home |
| ⏳ à relire | អត្រាប្តូរប្រាក់ | Currency Rate | account, home |
| ⏳ à relire | វិក្កយបត្ររបស់អតិថិជនត្រូវតែជាដុល្លារអាមេរិក ឬជារៀល (%(name)s)។ | Customer invoices must be in US dollars or riels (%(name)s). | home |
| ⏳ à relire | ការជូនដំណឹងអំពីអត្រាប្តូរប្រាក់ផ្ញើទៅ | Exchange rate alerts sent to | home |
| ⏳ à relire | អគ្គនាយកដ្ឋានពន្ធដារ (GDT) | GDT (General Department of Taxation) | home |
| ⏳ à relire | KHR សម្រាប់ 1 USD | KHR for 1 USD | home |
| ⏳ à relire | បញ្ចូលដោយដៃ | Manual entry | home |
| ⏳ à relire | ធនាគារជាតិ | NBC | home |
| ⏳ à relire | ធនាគារជាតិនៃកម្ពុជា (NBC) | NBC (National Bank of Cambodia) | home |
| ⏳ à relire | មិនមានអត្រាប្តូរប្រាក់ USD/KHR ត្រូវបានកត់ត្រានៅថ្ងៃ %(date)s ឬមុននោះទេ។ | No USD/KHR exchange rate is recorded on or before %(date)s. | home |
| ⏳ à relire | មិនមានអត្រាប្តូរប្រាក់ USD/KHR ត្រូវបានកត់ត្រានៅថ្ងៃ %(date)s ឬមុននោះទេ៖ មិនអាចបញ្ជាក់វិក្កយបត្របានទេ។ សូមបញ្ចូលអត្រាផ្លូវការនៅ វិក្កយបត្រ › កំណត់ផ្លាស់ប្តូរ › អត្រា USD/KHR ឬនៅលើវិក្កយបត្រផ្ទាល់ (ផ្ទាំង កម្ពុជា)។ | No USD/KHR exchange rate is recorded on or before %(date)s: the invoice cannot be confirmed. Enter the official rate in Invoicing › Configuration › USD/KHR rates, or on the invoice itself (Cambodia tab). | home |
| ⏳ à relire | មិនទាន់មានអត្រា USD/KHR ណាមួយត្រូវបានកត់ត្រាទេ៖ មិនអាចបញ្ជាក់វិក្កយបត្ររបស់អតិថិជនបានទេ រហូតដល់មានការបញ្ចូលអត្រាដោយដៃ។ | No USD/KHR rate is recorded at all: customer invoices cannot be confirmed until a rate is entered manually. | home |
| ⏳ à relire | មិនទាន់មានអត្រា USD/KHR | No USD/KHR rate yet | home |
| ⏳ à relire | គ្មានអត្រាសម្រាប់ថ្ងៃនេះ (%(today)s)។ អត្រាដែលបានផ្សាយចុងក្រោយនៅតែអនុវត្ត៖ %(rate)s KHR សម្រាប់ 1 USD ចុះកាលបរិច្ឆេទ %(date)s។ | No rate for today (%(today)s). The last published rate stays in force: %(rate)s KHR for 1 USD, dated %(date)s. | home |
| ⏳ à relire | អត្រាផ្លូវការ USD/KHR | Official USD/KHR rate | home |
| ⏳ à relire | ប្រភពអត្រាផ្លូវការ USD/KHR | Official USD/KHR rate source | home |
| ⏳ à relire | បោះពុម្ពនៅខាងលើឈ្មោះជាអក្សរឡាតាំង លើសម្រង់តម្លៃ និងវិក្កយបត្រ។ ទុកទទេរហូតដល់បានចុះបញ្ជី។ | Printed above the Latin name on quotations and invoices. Leave empty until it is registered. | home |
| ⏳ à relire | បោះពុម្ពលើសម្រង់តម្លៃ និងវិក្កយបត្រ។ ទុកទទេរហូតដល់ក្រុមហ៊ុនបានចុះបញ្ជី។ | Printed on quotations and invoices. Leave empty until the company is registered. | home |
| ⏳ à relire | កាលបរិច្ឆេទនៃអត្រា | Rate date | home |
| ⏳ à relire | អត្រានៃថ្ងៃ %(date)s ត្រូវបានបដិសេធ៖ %(error)s | Rate of %(date)s rejected: %(error)s | home |
| ⏳ à relire | ប្រភពអត្រា | Rate source | home |
| ⏳ à relire | យកអត្រាឥឡូវនេះ | Retrieve the rate now | home |
| ⏳ à relire | យករៀងរាល់ថ្ងៃ ម៉ោង 10:00 (ភ្នំពេញ)។ បើបរាជ័យ អត្រាដែលបានផ្សាយចុងក្រោយនៅតែអនុវត្ត ហើយមានការជូនដំណឹង។ | Retrieved every day at 10:00 (Phnom Penh). On failure the last published rate stays in force and an alert is sent. | home |
| ⏳ à relire | យកនៅ | Retrieved on | home |
| ⏳ à relire | រូបិយប័ណ្ណរៀល | Riel currency | home |
| ⏳ à relire | រៀលសម្រាប់ 1 ដុល្លារអាមេរិក។ កំណត់នៅពេលបញ្ជាក់វិក្កយបត្រ តាមអត្រាផ្លូវការដែលអនុវត្តនៅកាលបរិច្ឆេទវិក្កយបត្រ។ អាចបញ្ចូលដោយដៃលើសេចក្តីព្រាង។ | Riels for 1 US dollar. Fixed when the invoice is confirmed, from the official rate in force on the invoice date. Can be entered by hand on a draft. | home |
| ⏳ à relire | ការបញ្ជាលក់ | Sales Order | home |
| ⏳ à relire | ប្រភព | Source | home, purchase |
| ⏳ à relire | មិនអាចប្តូរអត្រា USD/KHR នៃការចុះបញ្ជីដែលបានប្រកាសរួចទេ៖ សូមត្រឡប់វាទៅសេចក្តីព្រាងជាមុនសិន។ | The USD/KHR rate of a posted entry cannot be changed: reset it to draft first. | home |
| ⏳ à relire | កិច្ចការប្រចាំថ្ងៃនៃអត្រាប្តូរប្រាក់ USD/KHR ត្រូវការការយកចិត្តទុកដាក់របស់អ្នក៖ | The daily USD/KHR exchange rate task needs your attention: | home |
| ⏳ à relire | អត្រាផ្លូវការដែលអនុវត្តនៅកាលបរិច្ឆេទវិក្កយបត្រ ត្រូវបានកំណត់នៅពេលបញ្ជាក់វិក្កយបត្រ។ ដើម្បីប្រើអត្រាផ្សេង សូមបញ្ចូលវានៅទីនេះ។ | The official rate in force on the invoice date is fixed when the invoice is confirmed. To use another rate, enter it here. | home |
| ⏳ à relire | អត្រាផ្លូវការត្រូវបានយករៀងរាល់ថ្ងៃ។ អ្នកក៏អាចបញ្ចូលវាដោយដៃនៅទីនេះ (ជួរដែលបន្ថែមនៅទីនេះមានប្រភព « បញ្ចូលដោយដៃ »)។ | The official rate is retrieved every day. You can also enter it here by hand (a line added here has the source « Manual entry »). | home |
| ⏳ à relire | ដើម្បីបញ្ចូលអត្រាដោយដៃ៖ វិក្កយបត្រ › កំណត់ផ្លាស់ប្តូរ › អត្រា USD/KHR។ | To enter a rate manually: Invoicing › Configuration › USD/KHR rates. | home |
| ⏳ à relire | សរុប (KHR) | Total (KHR) | home |
| ⏳ à relire | សរុប (USD) | Total (USD) | home |
| ⏳ à relire | រូបិយប័ណ្ណដុល្លារអាមេរិក | US dollar currency | home |
| ⏳ à relire | អត្រាប្តូរប្រាក់ USD/KHR | USD/KHR exchange rate | home |
| ⏳ à relire | អត្រា USD/KHR | USD/KHR rate | home |
| ⏳ à relire | អត្រា USD/KHR | USD/KHR rates | home |
| ⏳ à relire | ចំនួនមិនរួមអាករ (KHR) | Untaxed amount (KHR) | home |
| ⏳ à relire | អតប (KHR) | VAT (KHR) | home |
| ⏳ à relire | វិក្កយបត្រអាករ | VAT invoice | home |
| ⏳ à relire | វិក្កយបត្រអាករ៖ តម្រូវឱ្យមានលេខ អតប របស់អតិថិជន (VATTIN)។ វិក្កយបត្រពាណិជ្ជកម្ម៖ សម្រាប់អតិថិជនដែលមិនបានចុះបញ្ជី អតប។ | VAT invoice: the customer's VAT number (VATTIN) is required. Commercial invoice: for customers not registered for VAT. | home |
| ⏳ à relire | [Odoo] អត្រាប្តូរប្រាក់ USD/KHR៖ ត្រូវការចាត់វិធានការ | [Odoo] USD/KHR exchange rate: action needed | home |
| ⏳ à relire | ទាញយករបាយការណ៍ (PDF) | Download the report (PDF) | home |
| ⏳ à relire | ម៉ាក | Brand | home |
| ⏳ à relire | ប្រភេទ | Category | account, helpdesk_mgmt, home |
| ⏳ à relire | កិច្ចសន្យា | Contract | contract, home, hr |
| ⏳ à relire | អតិថិជន | Customer | account, helpdesk_mgmt, home |
| ⏳ à relire | ហត្ថលេខាអតិថិជន | Customer signature | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល ៦០ ថ្ងៃ | Ends within 60 days | home |
| ⏳ à relire | ផុតកំណត់ | Expired | home, sale |
| ⏳ à relire | ជញ្ជាំងភ្លើង (Firewall) | Firewall | home |
| ⏳ à relire | ការចុះជួសជុល | Interventions | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ | License | home |
| ⏳ à relire | ម៉ូដែល | Model | home, web |
| ⏳ à relire | មិនទាន់មានឧបករណ៍ត្រូវបានកត់ត្រានៅឡើយទេ។ | No equipment recorded yet. | home |
| ⏳ à relire | មិនមានការចុះជួសជុលសម្រាប់ឧបករណ៍នេះទេ។ | No intervention for this equipment. | home |
| ⏳ à relire | មិនមានសំណើជំនួយសម្រាប់ឧបករណ៍នេះទេ។ | No ticket for this equipment. | home |
| ⏳ à relire | មិនទាន់បំពេញនៅឡើយទេ។ | Not filled in yet. | home |
| ⏳ à relire | មិនទាន់ចុះហត្ថលេខានៅឡើយទេ។ | Not signed yet. | home |
| ⏳ à relire | កាលបរិច្ឆេទទិញ | Purchase date | home |
| ⏳ à relire | ម៉ាស៊ីនមេ (Server) | Server | home |
| ⏳ à relire | ម៉ាស៊ីនមេ បណ្ដាញ កុំព្យូទ័រ និងអាជ្ញាប័ណ្ណ ព្រមទាំងការធានារបស់វា | Servers, network, workstations and licences, with their warranty | home |
| ⏳ à relire | ហត្ថលេខា | Signature | home, sale |
| ⏳ à relire | ចុះហត្ថលេខាដោយ | Signed by | home |
| ⏳ à relire | ឧបករណ៍ផ្ទុកទិន្នន័យ | Storage | home |
| ⏳ à relire | សំណើជំនួយ | Tickets | helpdesk_mgmt, home |
| ⏳ à relire | ឧបករណ៍បម្រុងថាមពល (UPS) | UPS | home |
| ⏳ à relire | ក្នុងការធានា | Under warranty | home |
| ⏳ à relire | មិនស្គាល់ | Unknown | home |
| ⏳ à relire | ការធានា | Warranty | home |
| ⏳ à relire | ថ្ងៃផុតការធានា | Warranty end | home |
| ⏳ à relire | ការធានាជិតផុតកំណត់ | Warranty ends soon | home |
| ⏳ à relire | ការធានាផុតកំណត់ | Warranty expired | home |
| ⏳ à relire | ស្ថានភាពការធានា | Warranty status | home |
| ⏳ à relire | មិនស្គាល់ការធានា | Warranty unknown | home |
| ⏳ à relire | កុំព្យូទ័រការិយាល័យ | Workstation | home |
| ⏳ à relire | ឧបករណ៍របស់លោកអ្នក | Your equipment | home |
| ⏳ à relire | %(employee)s មិនត្រូវបានកំណត់ជាឱសថការីទេ។ | %(employee)s is not marked as a pharmacist. | home |
| ⏳ à relire | %(model)s៖ វាលទាំងនេះត្រូវបានបំពេញដោយកម្មវិធី មិនមែនដោយដៃទេ៖ %(fields)s។ | %(model)s: these fields are set by the application, not by hand: %(fields)s. | home |
| ⏳ à relire | %(product)s ជាឱសថ៖ ត្រូវតាមដានក្នុងស្តុក តាមឡូត៍ និងមានកាលបរិច្ឆេទផុតកំណត់។ | %(product)s is a medicine: it must be tracked in stock, by lot, with an expiry date. | home |
| ⏳ à relire | %s មិនមែនជាផលិតផលដែលមានស្តុកទេ | %s is not a stored product | home |
| ⏳ à relire | 0៖ គ្មានកំណត់។ | 0: no limit. | home |
| ⏳ à relire | 0៖ មិនបានកំណត់ (ការព្យាបាលរយៈពេលវែង)។ | 0: not given (long-term treatment). | home |
| ⏳ à relire | 2–8 °C (ខ្សែសង្វាក់ត្រជាក់) | 2–8 °C (cold chain) | home |
| ⏳ à relire | ៖ សូមបន្តសុពលភាព។ | : renew it. | home |
| ⏳ à relire | ការលក់ថ្ងៃនេះ | Sales today | home |
| ⏳ à relire | ស្តុក | Stock | home, stock |
| ⏳ à relire | អាជ្ញាប័ណ្ណបានផុតកំណត់ហើយ។ | The licence has expired. | home |
| ⏳ à relire | ត្រូវធ្វើមុនពេលបើក ៖ | To do before opening: | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណមិនអាចផុតកំណត់មុនថ្ងៃចេញបានទេ។ | A licence cannot expire before it is issued. | home |
| ⏳ à relire | លេខកូដ ATC | ATC code | home |
| ⏳ à relire | សកម្ម | Active | home, hr_skills |
| ⏳ à relire | សកម្មភាព | Activities | account, home |
| ⏳ à relire | ការតុបតែងករណីលើកលែងនៃសកម្មភាព | Activity Exception Decoration | home, product |
| ⏳ à relire | ស្ថានភាពសកម្មភាព | Activity State | home, product |
| ⏳ à relire | រូបតំណាងប្រភេទសកម្មភាព | Activity Type Icon | home |
| ⏳ à relire | ដំបូន្មាន (អង់គ្លេស) | Advice (English) | home |
| ⏳ à relire | ដំបូន្មាន (ខ្មែរ) | Advice (Khmer) | home |
| ⏳ à relire | ក្រោយបាយ | After meals | home |
| ⏳ à relire | ឱសថធ្វើសកម្មភាពលើប្រព័ន្ធរ៉េនីន-អង់ហ្ស៊ីអូតង់ស៊ីន | Agents acting on the renin-angiotensin system | home |
| ⏳ à relire | ប្រព័ន្ធរំលាយអាហារ និងមេតាបូលីស | Alimentary tract and metabolism | home |
| ⏳ à relire | ថ្នាំបំបាត់ការឈឺចាប់ | Analgesics | home |
| ⏳ à relire | ឱសថស្ថានមួយផ្សេងទៀតកំពុងប្រើលេខកូដនេះរួចហើយ។ | Another pharmacy already uses this code. | home |
| ⏳ à relire | ថ្នាំប្រឆាំងបាក់តេរីសម្រាប់ប្រើក្នុងខ្លួន | Antibacterials for systemic use | home |
| ⏳ à relire | អង់ទីប៊ីយ៉ូទិក | Antibiotic | home |
| ⏳ à relire | អង់ទីប៊ីយ៉ូទិក | Antibiotics | home |
| ⏳ à relire | ថ្នាំប្រឆាំងរាគ ថ្នាំប្រឆាំងការរលាក និងការឆ្លងក្នុងពោះវៀន | Antidiarrheals, intestinal antiinflammatory/antiinfective agents | home |
| ⏳ à relire | ថ្នាំប្រឆាំងអ៊ីស្តាមីនសម្រាប់ប្រើក្នុងខ្លួន | Antihistamines for systemic use | home |
| ⏳ à relire | ថ្នាំប្រឆាំងការឆ្លងសម្រាប់ប្រើក្នុងខ្លួន | Antiinfectives for systemic use | home |
| ⏳ à relire | ថ្នាំប្រឆាំងការរលាក និងរោគឆ្អឹងសន្លាក់ | Antiinflammatory and antirheumatic products | home |
| ⏳ à relire | ថ្នាំប្រឆាំងផ្សិតសម្រាប់ប្រើក្នុងខ្លួន | Antimycotics for systemic use | home |
| ⏳ à relire | ថ្នាំប្រឆាំងមហារីក និងកែប្រែប្រព័ន្ធភាពស៊ាំ | Antineoplastic and immunomodulating agents | home |
| ⏳ à relire | ថ្នាំប្រឆាំងប៉ារ៉ាស៊ីត ថ្នាំសម្លាប់សត្វល្អិត និងថ្នាំការពារសត្វល្អិត | Antiparasitic products, insecticides and repellents | home |
| ⏳ à relire | ថ្នាំប្រឆាំងប្រូតូហ្សូអ៊ែរ | Antiprotozoals | home |
| ⏳ à relire | ការលាប | Application | base, home |
| ⏳ à relire | បានទុកក្នុងបណ្ណសារ | Archived | home, hr_attendance |
| ⏳ à relire | ជំនួយការ / អ្នកគិតលុយ | Assistant / Cashier | home |
| ⏳ à relire | គួរជៀសវាង | Avoid | home |
| ⏳ à relire | មុនចូលគេង | Bedtime | home |
| ⏳ à relire | មុនបាយ | Before meals | home |
| ⏳ à relire | ក្រោម 25 °C | Below 25 °C | home |
| ⏳ à relire | រារាំង | Blocking | home |
| ⏳ à relire | ឈាម និងសរីរាង្គបង្កើតឈាម | Blood and blood forming organs | home |
| ⏳ à relire | សាខារបស់ក្រុមហ៊ុនដែលដំណើរការឱសថស្ថាននេះ។ បង្កើតជាមួយឱសថស្ថាន។ | Branch of the company that runs this pharmacy. Created with the pharmacy. | home |
| ⏳ à relire | ការបំបៅដោះកូន | Breastfeeding | home |
| ⏳ à relire | អាចអនុម័តវេជ្ជបញ្ជា និងការលើកលែងនៅបញ្ជរគិតប្រាក់ដោយប្រើលេខ PIN។ | Can approve prescriptions and dispensing exceptions at the till with their PIN. | home |
| ⏳ à relire | បោះបង់ | Cancel | auth_passkey, auth_totp, home, mail, portal, sale, web |
| ⏳ à relire | គ្រាប់ថ្នាំកន្សោម | Capsule | home |
| ⏳ à relire | កាត | Card | home |
| ⏳ à relire | ប្រព័ន្ធបេះដូង និងសរសៃឈាម | Cardiovascular system | home |
| ⏳ à relire | សាច់ប្រាក់ | Cash | home, point_of_sale |
| ⏳ à relire | សាច់ប្រាក់ %s | Cash %s | home |
| ⏳ à relire | សូមជ្រើសរើសឯកសារដែលត្រូវនាំចូល។ | Choose the file to import. | home |
| ⏳ à relire | ជ្រើសរើសឱសថការីទទួលខុសត្រូវ (ផ្ទាំងបុគ្គលិក)។ | Choose the responsible pharmacist (Staff tab). | home |
| ⏳ à relire | ក្រុង | City | home |
| ⏳ à relire | ថ្នាក់ A | Class A | home |
| ⏳ à relire | ថ្នាក់ B | Class B | home |
| ⏳ à relire | ខ្សែសង្វាក់ត្រជាក់ | Cold chain | home |
| ⏳ à relire | លក្ខខណ្ឌ ការត្រួតពិនិត្យ… | Conditions, inspections… | home |
| ⏳ à relire | កំណត់រចនាសម្ព័ន្ធ | Config Settings | home |
| ⏳ à relire | កំណត់ផ្លាស់ប្តូរ | Configuration | home, mail |
| ⏳ à relire | ហាមប្រើ | Contraindicated | home |
| ⏳ à relire | ករណីហាមប្រើ | Contraindications | home |
| ⏳ à relire | សូមកែតម្រូវ %s បន្ទាត់ដែលមានកំហុសក្នុងឯកសារ រួចអានវាម្តងទៀត។ | Correct the %s line(s) in error in the file, then read it again. | home |
| ⏳ à relire | ថ្នាំក្អក និងផ្តាសាយ | Cough and cold preparations | home |
| ⏳ à relire | ប្រទេស | Country | account, home, portal |
| ⏳ à relire | ប្រទេសដើម | Country of origin | home |
| ⏳ à relire | ក្រែម | Cream | home |
| ⏳ à relire | បង្កើតបេឡាគិតលុយ (New till)។ | Create a till (New till). | home |
| ⏳ à relire | បង្កើតឱសថដំបូងរបស់អ្នក | Create your first medicine | home |
| ⏳ à relire | បង្កើតឱសថស្ថានដំបូងរបស់អ្នក | Create your first pharmacy | home |
| ⏳ à relire | រូបិយវត្ថុ | Currency | home |
| ⏳ à relire | គណនីអតិថិជន | Customer Account | home |
| ⏳ à relire | បញ្ជីតម្លៃលំនាំដើមនៃបញ្ជរគិតប្រាក់របស់ឱសថស្ថាននេះ។ | Default pricelist of the tills of this pharmacy. | home |
| ⏳ à relire | ឃ្លាំងឱសថ ក | Depot A | home |
| ⏳ à relire | ឃ្លាំងឱសថ ខ | Depot B | home |
| ⏳ à relire | ឱសថរោគស្បែក | Dermatologicals | home |
| ⏳ à relire | ការផ្តល់ឱសថ | Dispensing | home |
| ⏳ à relire | ទម្រង់ឱសថ | Dosage form | home |
| ⏳ à relire | ទម្រង់ឱសថ | Dosage forms | home |
| ⏳ à relire | របៀបប្រើប្រាស់ | Dosage instructions | home |
| ⏳ à relire | កំណត់ចំណាំអំពីការប្រើ | Dosage note | home |
| ⏳ à relire | កម្រិតក្នុងមួយដង | Dose per intake | home |
| ⏳ à relire | ទាញយកគំរូ | Download the template | home |
| ⏳ à relire | ដំណក់ | Drop | home |
| ⏳ à relire | អន្តរកម្មឱសថ | Drug interaction | home |
| ⏳ à relire | អន្តរកម្មឱសថ | Drug interactions | home |
| ⏳ à relire | ថ្នាំព្យាបាលបញ្ហាអាស៊ីតក្រពះ | Drugs for acid related disorders | home |
| ⏳ à relire | ថ្នាំព្យាបាលជំងឺទឹកនោមផ្អែម | Drugs used in diabetes | home |
| ⏳ à relire | រយៈពេល (ថ្ងៃ) | Duration (days) | home |
| ⏳ à relire | ឱសថស្ថាននីមួយៗមានសាខា ឃ្លាំង និងបញ្ជរគិតប្រាក់ផ្ទាល់ខ្លួន។ | Each pharmacy gets its own branch, warehouse and tills. | home |
| ⏳ à relire | ផ្នែកនីមួយៗនៃអន្តរកម្ម ត្រូវការឈ្មោះទូទៅ ឬថ្នាក់។ | Each side of an interaction needs a generic name or a class. | home |
| ⏳ à relire | ម្តងៗ | Each time | home |
| ⏳ à relire | ថ្នាំដាក់ត្រចៀក | Ear drops | home |
| ⏳ à relire | គ្រាប់ថ្នាំពុះ | Effervescent tablet | home |
| ⏳ à relire | អ៊ីមែល | Email | auth_signup, home, portal, web |
| ⏳ à relire | បុគ្គលិក | Employee | helpdesk_mgmt_timesheet, home, hr, hr_skills |
| ⏳ à relire | កំហុស | Error | home, point_of_sale |
| ⏳ à relire | កំហុស | Errors | home, hr_attendance |
| ⏳ à relire | ល្ងាច | Evening | home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលឱសថការីអាចធ្វើ បូករួមទាំងឱសថស្ថាន អាជ្ញាប័ណ្ណ ឱសថ និងការកំណត់ ក្នុងគ្រប់ឱសថស្ថានដែលខ្លួនមានសិទ្ធិចូល។ | Everything a pharmacist can do, plus pharmacies, licences, medicines and settings, in every pharmacy they have access to. | home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលជំនួយការអាចធ្វើ បូករួមទាំងវេជ្ជបញ្ជា ការលើកលែង ឡូត៍ ការទទួលទំនិញ និងការផ្ទេរ នៃឱសថស្ថានដែលខ្លួនត្រូវបានចាត់តាំង។ | Everything an assistant can do, plus prescriptions, dispensing exceptions, lots, receptions and transfers of the pharmacies they are assigned to. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ៖ វាត្រូវដាក់ក្នុងកន្លែងដាច់ដោយឡែកភ្លាម។ | Expired lot: it goes straight to quarantine. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ | Expired lots | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ឬត្រូវបានប្រមូលមកវិញ។ នៅក្រៅស្តុកនៃបញ្ជរគិតប្រាក់៖ មិនដែលលក់ពីទីនេះទេ។ | Expired or recalled lots. Outside the stock of the tills: they never sell from it. | home |
| ⏳ à relire | ផុតកំណត់នៅ | Expires on | home, hr |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ | Expiry date | home |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ដែលបានផ្ញើការរំលឹករួច។ កាលបរិច្ឆេទថ្មីនឹងមានការរំលឹកថ្មី។ | Expiry date for which the renewal reminder was sent; a new date gets a new reminder. | home |
| ⏳ à relire | ថ្នាំដាក់ភ្នែក | Eye drops | home |
| ⏳ à relire | ឯកសារ (CSV) | File (CSV) | home |
| ⏳ à relire | ឈ្មោះឯកសារ | File name | home |
| ⏳ à relire | គ្រាប់ថ្នាំស្រោប | Film-coated tablet | home |
| ⏳ à relire | រូបតំណាង Font Awesome ឧ. fa-tasks | Font awesome icon e.g. fa-tasks | home |
| ⏳ à relire | ដំបូន្មានសេរី ឧ. អង្រួនឱ្យល្អ រក្សាក្នុងទូទឹកកក។ | Free advice, e.g. shake well, keep in the fridge. | home |
| ⏳ à relire | កក | Frozen | home |
| ⏳ à relire | ឈ្មោះពេញ | Full name | home |
| ⏳ à relire | ជែល | Gel | home |
| ⏳ à relire | កូនសោឈ្មោះទូទៅ | Generic key | home |
| ⏳ à relire | ឈ្មោះទូទៅ (INN) | Generic name (INN) | home |
| ⏳ à relire | ឈ្មោះទូទៅ A | Generic name A | home |
| ⏳ à relire | ឈ្មោះទូទៅ B | Generic name B | home |
| ⏳ à relire | ឈ្មោះទូទៅ កម្រិតថ្នាំ និងទម្រង់ឱសថ៖ ឱសថដែលមានកូនសោដូចគ្នា គឺជាឱសថស្មើគ្នា។ | Generic name, strength and dosage form, normalised: medicines with the same key are equivalents. | home |
| ⏳ à relire | ប្រព័ន្ធប្រដាប់បន្តពូជ ផ្លូវទឹកនោម និងអរម៉ូនភេទ | Genito-urinary system and sex hormones | home |
| ⏳ à relire | រូបតំណាង | Icon | base, home |
| ⏳ à relire | រូបតំណាងសម្រាប់បង្ហាញសកម្មភាពលើកលែង។ | Icon to indicate an exception activity. | home |
| ⏳ à relire | អត្តសញ្ញាណ | Identification | home |
| ⏳ à relire | នាំចូលស្តុកដំបូង | Import opening stock | home |
| ⏳ à relire | គំរូសម្រាប់នាំចូលឱសថ | Import template for medicines | home |
| ⏳ à relire | នាំចូលស្តុកដំបូង (Import opening stock)។ | Import the opening stock (Import opening stock). | home |
| ⏳ à relire | ក្នុងឯកសារ | In the file | home |
| ⏳ à relire | ស្រូប | Inhalation | home |
| ⏳ à relire | ឧបករណ៍ស្រូបថ្នាំ | Inhaler | home |
| ⏳ à relire | ថ្នាំចាក់ | Injection | home |
| ⏳ à relire | អន្តរកម្ម | Interaction | home |
| ⏳ à relire | ឈ្មោះទូទៅអន្តរជាតិ ឧ. Amoxicillin។ | International non-proprietary name, e.g. Amoxicillin. | home |
| ⏳ à relire | ចាក់តាមសាច់ដុំ | Intramuscular | home |
| ⏳ à relire | ចាក់តាមសរសៃឈាមវ៉ែន | Intravenous | home |
| ⏳ à relire | ចេញនៅ | Issued on | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ | Licence | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណលេខ %(number)s ផុតកំណត់នៅ %(date)s។ | Licence No. %(number)s expires on %(date)s. | home |
| ⏳ à relire | ចំនួនអាជ្ញាប័ណ្ណ | Licence count | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណផុតកំណត់នៅ | Licence expires on | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណកំពុងមានសុពលភាព | Licence in force | home |
| ⏳ à relire | ការរំលឹកបន្តអាជ្ញាប័ណ្ណ (ថ្ងៃ) | Licence renewal alert (days) | home |
| ⏳ à relire | ការរំលឹកបន្តអាជ្ញាប័ណ្ណ | Licence renewal reminder | home |
| ⏳ à relire | ស្ថានភាពអាជ្ញាប័ណ្ណ | Licence status | home |
| ⏳ à relire | ប្រភេទអាជ្ញាប័ណ្ណ | Licence type | home |
| ⏳ à relire | ប្រភេទអាជ្ញាប័ណ្ណ | Licence types | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ | Licences | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណរបស់ %s | Licences of %s | home |
| ⏳ à relire | បន្ទាត់ | Line | home |
| ⏳ à relire | បន្ទាត់ | Lines | home |
| ⏳ à relire | ឡូត៍ | Lot | home |
| ⏳ à relire | អ្នកផលិត | Manufacturer | home |
| ⏳ à relire | អាហារ | Meals | home |
| ⏳ à relire | ឱសថ | Medicine | home |
| ⏳ à relire | ឱសថលក់ដោយគ្មានលេខចុះបញ្ជីត្រឹមត្រូវពីក្រសួងសុខាភិបាល។ ការកំណត់រួមសម្រាប់គ្រប់ឱសថស្ថានរបស់ក្រុមហ៊ុន។ | Medicine sold without a valid Ministry of Health registration number. Shared by every pharmacy of the company. | home |
| ⏳ à relire | ឱសថ | Medicines | home |
| ⏳ à relire | ឱសថត្រូវបានរក្សាទុកក្នុងស្តុក តាមដានតាមឡូត៍ដែលមានកាលបរិច្ឆេទផុតកំណត់ ហើយលក់តាមលំដាប់ «ផុតកំណត់មុន លក់មុន»។ | Medicines are stored, tracked by lot with an expiry date, and sold first-expiry-first-out. | home |
| ⏳ à relire | ឱសថត្រូវបានតាមដានតាមឡូត៍ដែលមានកាលបរិច្ឆេទផុតកំណត់ ហើយលក់តាមលំដាប់ «ផុតកំណត់មុន លក់មុន»។ | Medicines are tracked by lot with an expiry date and sold first-expiry-first-out. | home |
| ⏳ à relire | ឱសថដែលដាក់ជាក្រុមតាមពន្ធលក់៖ សូមពិនិត្យជាមួយគណនេយ្យកររបស់អ្នក ថាក្រុមនីមួយៗមានពន្ធត្រឹមត្រូវ។ | Medicines grouped by sales tax: check with your accountant that each group has the right tax. | home |
| ⏳ à relire | ការពិនិត្យពន្ធលើឱសថ | Medicines tax check | home |
| ⏳ à relire | អាយុអប្បបរមា (ឆ្នាំ) | Minimum age (years) | home |
| ⏳ à relire | លេខចុះបញ្ជីឱសថនៅក្រសួងសុខាភិបាល។ | Ministry of Health registration number of the medicine. | home |
| ⏳ à relire | ការចុះបញ្ជីនៅក្រសួង (វីសា) | Ministry registration (visa) | home |
| ⏳ à relire | ការត្រួតពិនិត្យការចុះបញ្ជីនៅក្រសួង | Ministry registration check | home |
| ⏳ à relire | គ្មាន | Missing | home |
| ⏳ à relire | ខ្វះជួរឈរ ៖ %s។ សូមប្រើគំរូ (product, lot, expiration_date, quantity, unit_cost)។ | Missing columns: %s. Use the template (product, lot, expiration_date, quantity, unit_cost). | home |
| ⏳ à relire | ព្រឹក | Morning | home, point_of_sale |
| ⏳ à relire | ប្រព័ន្ធសាច់ដុំ និងឆ្អឹង | Musculo-skeletal system | home |
| ⏳ à relire | ថ្ងៃកំណត់សកម្មភាពរបស់ខ្ញុំ | My Activity Deadline | home |
| ⏳ à relire | ឈ្មោះជាភាសាខ្មែរ | Name in Khmer | home |
| ⏳ à relire | ឈ្មោះឱសថស្ថានជាភាសាអង់គ្លេស ដូចនៅលើអាជ្ញាប័ណ្ណ។ | Name of the pharmacy in English, as on the licence. | home |
| ⏳ à relire | សារធាតុញៀន / ចិត្តសាស្ត្រ | Narcotic / psychotropic | home |
| ⏳ à relire | សារធាតុញៀន / ចិត្តសាស្ត្រ | Narcotics / psychotropics | home |
| ⏳ à relire | តាមច្រមុះ | Nasal | home |
| ⏳ à relire | ថ្នាំបាញ់ច្រមុះ | Nasal spray | home |
| ⏳ à relire | ប្រព័ន្ធប្រសាទ | Nervous system | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ថ្មី | New till | home |
| ⏳ à relire | ថ្ងៃកំណត់សកម្មភាពបន្ទាប់ | Next Activity Deadline | home, hr |
| ⏳ à relire | សេចក្តីសង្ខេបសកម្មភាពបន្ទាប់ | Next Activity Summary | home |
| ⏳ à relire | ប្រភេទសកម្មភាពបន្ទាប់ | Next Activity Type | account, home |
| ⏳ à relire | មិនមានអាជ្ញាប័ណ្ណពីក្រសួងសុខាភិបាលកត់ត្រាសម្រាប់ឱសថស្ថាននេះទេ។ | No Ministry of Health licence recorded for this pharmacy. | home |
| ⏳ à relire | មិនមានលេខចុះបញ្ជីពីក្រសួងសុខាភិបាល (វីសា) សម្រាប់ឱសថនេះទេ។ | No Ministry of Health registration number (visa) for this medicine. | home |
| ⏳ à relire | មិនត្រួតពិនិត្យ | No check | home |
| ⏳ à relire | មិនទាន់មានអន្តរកម្មឱសថត្រូវបានកត់ត្រាទេ | No drug interaction recorded | home |
| ⏳ à relire | គ្មានអាជ្ញាប័ណ្ណ | No licence | home |
| ⏳ à relire | មិនទាន់មានឱសថនៅឡើយទេ | No medicine yet | home |
| ⏳ à relire | គ្មានពន្ធលក់ | No sales tax | home |
| ⏳ à relire | ថ្ងៃត្រង់ | Noon | home |
| ⏳ à relire | មិនណែនាំ | Not recommended | home |
| ⏳ à relire | ចំនួនថ្ងៃមុនអាជ្ញាប័ណ្ណផុតកំណត់ ដែលឱសថការីទទួលខុសត្រូវទទួលបានការរំលឹក។ | Number of days before a pharmacy licence expires when the responsible pharmacist receives a reminder. | home |
| ⏳ à relire | ថ្នាំខាប់សម្រាប់លាប | Ointment | home |
| ⏳ à relire | មានក្នុងស្តុក | On hand | home |
| ⏳ à relire | មួយបន្ទាត់សម្រាប់មួយឡូត៍ ៖ ផលិតផល (លេខយោងផ្ទៃក្នុង បាកូដ ឬឈ្មោះ) ឡូត៍ កាលបរិច្ឆេទផុតកំណត់ (2027-06-30, 30/06/2027 ឬ 06/2027) បរិមាណតាមឯកតានៃផលិតផល (គ្រាប់ ដប…) តម្លៃដើមក្នុងមួយឯកតា (ស្រេចចិត្ត)។ ស្តុកចូលតាមរយៈការកែតម្រូវសារពើភ័ណ្ឌ ដូច្នេះបញ្ជីចាប់ផ្តើមពីសមតុល្យត្រឹមត្រូវ ៖ ឡូត៍ផុតកំណត់ត្រូវដាក់ក្នុងកន្លែងដាច់ដោយឡែកភ្លាម។ | One line per lot: product (internal reference, barcode or name), lot, expiry date (2027-06-30, 30/06/2027 or 06/2027), quantity in the product's unit (tablet, bottle…), unit cost (optional). The stock enters by an inventory adjustment, so the registers start from the right balance; expired lots go straight to quarantine. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចបង្កើតឱសថស្ថានបាន។ | Only a pharmacies manager can create a pharmacy. | home |
| ⏳ à relire | លុះត្រាតែឱសថស្ថាននេះបានចុះបញ្ជីអាករលើតម្លៃបន្ថែម។ បោះពុម្ពលើបង្កាន់ដៃ និងវិក្កយបត្រ។ | Only if this pharmacy is registered for VAT. Printed on receipts and invoices. | home |
| ⏳ à relire | វគ្គកំពុងបើក | Open sessions | home |
| ⏳ à relire | ម៉ោងបើក | Opening hours | home |
| ⏳ à relire | ស្តុកដំបូង | Opening stock | home |
| ⏳ à relire | បន្ទាត់ស្តុកដំបូង | Opening stock line | home |
| ⏳ à relire | ស្តុកដំបូងរបស់ឱសថស្ថាន | Opening stock of a pharmacy | home |
| ⏳ à relire | តាមភ្នែក | Ophthalmic | home |
| ⏳ à relire | តាមមាត់ | Oral | home |
| ⏳ à relire | សូលុយស្យុងសម្រាប់លេប | Oral solution | home |
| ⏳ à relire | ថ្នាំរាវព្យួរសម្រាប់លេប | Oral suspension | home |
| ⏳ à relire | លំដាប់នៃបញ្ជី៖ ហាមប្រើមុន បន្ទាប់មកគួរជៀសវាង ហើយបន្ទាប់មកប្រុងប្រយ័ត្ន។ | Order of the list: contraindicated first, then avoid, then precaution. | home |
| ⏳ à relire | ការរៀបចំ | Organisation | home |
| ⏳ à relire | តាមត្រចៀក | Otic | home |
| ⏳ à relire | លក់ដោយសេរី | Over the counter | home |
| ⏳ à relire | លក់ដោយសេរី៖ លក់បានដោយគ្មានលក្ខខណ្ឌ។ តាមដំបូន្មានឱសថការី៖ មានការរំលឹកនៅបញ្ជរគិតប្រាក់។ តាមវេជ្ជបញ្ជា៖ ត្រូវមានវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ សារធាតុញៀន / ចិត្តសាស្ត្រ៖ ត្រូវមានវេជ្ជបញ្ជាជានិច្ច គ្មានការលើកលែង ហើយកត់ត្រាក្នុងបញ្ជី។ | Over the counter: free sale. Pharmacist advice: a reminder at the till. Prescription only: prescription or exception approved by a pharmacist. Narcotic / psychotropic: prescription always, no exception, recorded in the register. | home |
| ⏳ à relire | ផ្លូវមេ | Parent Path | home |
| ⏳ à relire | ថ្នាក់មេ | Parent class | home |
| ⏳ à relire | ឱសថស្ថាន | Pharmacies | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងឱសថស្ថាន | Pharmacies Manager | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរំលឹកបន្តអាជ្ញាប័ណ្ណ | Pharmacies: licence renewal reminders | home |
| ⏳ à relire | តាមដំបូន្មានឱសថការី | Pharmacist advice | home |
| ⏳ à relire | លេខចុះឈ្មោះឱសថការី | Pharmacist registration No. | home |
| ⏳ à relire | ឱសថស្ថាន | Pharmacy | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណឱសថស្ថាន | Pharmacy licence | home |
| ⏳ à relire | ប្រភេទអាជ្ញាប័ណ្ណឱសថស្ថាន | Pharmacy licence type | home |
| ⏳ à relire | ឱសថស្ថាននៃសាខាដែលបញ្ជរគិតប្រាក់នេះជាកម្មសិទ្ធិ។ | Pharmacy of the branch this till belongs to. | home |
| ⏳ à relire | ទូរស័ព្ទ | Phone | home, hr, portal |
| ⏳ à relire | ការកំណត់រចនាសម្ព័ន្ធផ្ទាំងលក់ | Point of Sale Configuration | home |
| ⏳ à relire | ម្សៅសម្រាប់ធ្វើថ្នាំរាវព្យួរ | Powder for oral suspension | home |
| ⏳ à relire | ប្រុងប្រយ័ត្ន | Precaution | home |
| ⏳ à relire | ការមានផ្ទៃពោះ | Pregnancy | home |
| ⏳ à relire | តាមវេជ្ជបញ្ជា | Prescription only | home |
| ⏳ à relire | បញ្ជីតម្លៃ | Pricelist | home |
| ⏳ à relire | បោះពុម្ពលើបង្កាន់ដៃ និងឯកសារ ពីលើឈ្មោះជាភាសាអង់គ្លេស។ | Printed on receipts and documents, above the English name. | home |
| ⏳ à relire | ខេត្ត | Province | home |
| ⏳ à relire | ថ្នាំជំរុញចិត្ត | Psychoanaleptics | home |
| ⏳ à relire | ថ្នាំបន្ធូរចិត្ត | Psycholeptics | home |
| ⏳ à relire | ព័ត៌មានសាធារណៈរបស់បុគ្គលិក | Public Employee | home |
| ⏳ à relire | ការបាញ់ | Puff | home |
| ⏳ à relire | បរិមាណប្រើម្តងៗ ឧ. ១ គ្រាប់ ៥ ml។ | Quantity taken each time, e.g. 1 tablet, 5 ml. | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | Quarantine | home |
| ⏳ à relire | ទីតាំងដាក់ដាច់ដោយឡែក | Quarantine location | home |
| ⏳ à relire | លំដាប់ | Rank | home |
| ⏳ à relire | អានម្តងទៀត | Read again | home |
| ⏳ à relire | អានឯកសារ | Read the file | home |
| ⏳ à relire | សូមអានឯកសារជាមុនសិន។ | Read the file first. | home |
| ⏳ à relire | ទទួលការរំលឹកអំពីអាជ្ញាប័ណ្ណ និងការផុតកំណត់។ | Receives the licence and expiry reminders. | home |
| ⏳ à relire | កត់ត្រាអាជ្ញាប័ណ្ណរបស់ក្រសួងសុខាភិបាលដែលនៅមានសុពលភាព (អាជ្ញាប័ណ្ណ)។ | Record the Ministry of Health licence in force (Licences). | home |
| ⏳ à relire | កត់ត្រាអាជ្ញាប័ណ្ណពីក្រសួងសុខាភិបាលរបស់ឱសថស្ថាននីមួយៗ | Record the Ministry of Health licence of each pharmacy | home |
| ⏳ à relire | តាមរន្ធគូថ | Rectal | home |
| ⏳ à relire | ការចុះបញ្ជី | Registration | home |
| ⏳ à relire | លេខចុះបញ្ជី (វីសា) | Registration No. (visa) | home |
| ⏳ à relire | ការចុះបញ្ជីផុតកំណត់ ឬគ្មាន | Registration expired or missing | home |
| ⏳ à relire | ការចុះបញ្ជីផុតកំណត់នៅ | Registration expires on | home |
| ⏳ à relire | លេខចុះឈ្មោះឱសថការីនៅគណៈវិជ្ជាជីវៈ (ស្រេចចិត្ត)។ | Registration number of the pharmacist with the professional body (optional). | home |
| ⏳ à relire | បទប្បញ្ញត្តិ | Regulation | home |
| ⏳ à relire | បានផ្ញើការរំលឹកសម្រាប់ | Reminder sent for | home |
| ⏳ à relire | បន្តអាជ្ញាប័ណ្ណ %(type)s របស់ %(pharmacy)s | Renew the %(type)s licence of %(pharmacy)s | home |
| ⏳ à relire | ប្រព័ន្ធផ្លូវដង្ហើម | Respiratory system | home |
| ⏳ à relire | អ្នកប្រើប្រាស់ទទួលខុសត្រូវ | Responsible User | account, home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវ | Responsible pharmacist | home |
| ⏳ à relire | សីតុណ្ហភាពបន្ទប់ | Room temperature | home |
| ⏳ à relire | ផ្លូវប្រើ | Route | home, stock |
| ⏳ à relire | ផ្លូវប្រើប្រាស់ឱសថ | Route of administration | home |
| ⏳ à relire | ផ្លូវប្រើប្រាស់ឱសថ | Routes of administration | home |
| ⏳ à relire | កញ្ចប់ | Sachet | home |
| ⏳ à relire | ការលក់របស់ %s | Sales of %s | home |
| ⏳ à relire | ពន្ធលក់ | Sales taxes | home |
| ⏳ à relire | ការរក្សាទុកនឹងបង្កើតសាខារបស់ឱសថស្ថាននេះ ឃ្លាំងរបស់វា (ផុតកំណត់មុន លក់មុន) និងទីតាំងដាក់ដាច់ដោយឡែក។ | Saving creates the branch of this pharmacy, its warehouse (first-expiry-first-out) and its quarantine location. | home |
| ⏳ à relire | ច្បាប់ស្កេននៃអាជ្ញាប័ណ្ណ | Scan of the licence | home |
| ⏳ à relire | លក់នៅបញ្ជរគិតប្រាក់។ ឱសថតាមវេជ្ជបញ្ជាលុះត្រាតែមានលេខ PIN របស់ឱសថការី។ | Sells at the till. Prescription medicines only with the PIN of a pharmacist. | home |
| ⏳ à relire | សរីរាង្គញ្ញាណ | Sensory organs | home |
| ⏳ à relire | ភាពធ្ងន់ធ្ងរ | Seriousness | home |
| ⏳ à relire | វគ្គរបស់ %s | Sessions of %s | home |
| ⏳ à relire | ការកំណត់ | Settings | base, home |
| ⏳ à relire | ចំណុចត្រូវរៀបចំ | Setup points | home |
| ⏳ à relire | លេខកូដខ្លី (យ៉ាងច្រើន 5 តួអក្សរ)៖ លេខកូដឃ្លាំង និងបុព្វបទនៃបញ្ជរគិតប្រាក់។ | Short code (5 characters at most): code of the warehouse and prefix of its tills. | home |
| ⏳ à relire | បុគ្គលិក | Staff | home |
| ⏳ à relire | ចំនួនបុគ្គលិក | Staff count | home |
| ⏳ à relire | បុគ្គលិករបស់ %s | Staff of %s | home |
| ⏳ à relire | ស្ថានភាពផ្អែកលើសកម្មភាព ហួសកំណត់៖ ថ្ងៃកំណត់បានកន្លងផុតហើយ ថ្ងៃនេះ៖ សកម្មភាពនៅថ្ងៃនេះ គ្រោងទុក៖ សកម្មភាពនាពេលអនាគត។ | Status based on activities Overdue: Due date is already passed Today: Activity date is today Planned: Future activities. | home, product |
| ⏳ à relire | ស្តុកត្រូវបានរក្សាជាឯកតាតូចបំផុតដែលផ្តល់ (គ្រាប់ កន្សោម អំពូល…)។ បន្ទះ និងប្រអប់ ជាកញ្ចប់នៃឯកតានោះ (ផ្ទាំងព័ត៌មានទូទៅ)៖ ការស្កេនប្រអប់នៅបញ្ជរគិតប្រាក់នឹងបន្ថែម ចំនួនឯកតាដែលត្រូវគ្នា។ | Stock is kept in the smallest unit dispensed (tablet, capsule, ampoule…). Blisters and boxes are packagings of that unit (General Information tab): scanning a box at the till adds the corresponding number of units. | home |
| ⏳ à relire | ស្តុករបស់ %s | Stock of %s | home |
| ⏳ à relire | ការរក្សាទុក | Storage | home |
| ⏳ à relire | ផ្លូវ | Street | home |
| ⏳ à relire | ផ្លូវ ២… | Street 2… | home |
| ⏳ à relire | ផ្លូវ ២ | Street2 | base, home |
| ⏳ à relire | ផ្លូវ… | Street… | home |
| ⏳ à relire | កម្រិតឱសថ | Strength | home |
| ⏳ à relire | ចាក់ក្រោមស្បែក | Subcutaneous | home |
| ⏳ à relire | ក្រោមអណ្តាត | Sublingual | home |
| ⏳ à relire | ថ្នាំដាក់រន្ធគូថ | Suppository | home |
| ⏳ à relire | ស៊ីរ៉ូ | Syrup | home |
| ⏳ à relire | អរម៉ូនសម្រាប់ប្រើក្នុងខ្លួន លើកលែងអរម៉ូនភេទ និងអាំងស៊ុយលីន | Systemic hormonal preparations, excluding sex hormones and insulins | home |
| ⏳ à relire | គ្រាប់ថ្នាំ | Tablet | home |
| ⏳ à relire | ការចុះបញ្ជីឱសថនេះនៅក្រសួងសុខាភិបាល (វីសា) បានផុតកំណត់ហើយ។ | The Ministry of Health registration (visa) of this medicine has expired. | home |
| ⏳ à relire | ឯកសារគ្មានបន្ទាត់ទេ។ | The file has no lines. | home |
| ⏳ à relire | ឯកសារត្រូវតែជាឯកសារ CSV ដែលបានអ៊ិនកូដជា UTF-8។ | The file must be a CSV file encoded in UTF-8. | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណផុតកំណត់នៅ | The licence expires on | home |
| ⏳ à relire | ការរំលឹកបន្តអាជ្ញាប័ណ្ណមិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | The licence renewal alert cannot be negative. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវនឹងទទួលការរំលឹកមុនពេលផុតកំណត់។ | The responsible pharmacist is reminded before it expires. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលសកម្មភាពមួយ ចំនួនថ្ងៃនេះមុនអាជ្ញាប័ណ្ណផុតកំណត់។ | The responsible pharmacist receives an activity this many days before a licence expires. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវ កត់ត្រាអន្តរកម្មដែលត្រូវពិនិត្យ៖ ឈ្មោះទូទៅ ឬថ្នាក់ព្យាបាលនៃ ផ្នែកនីមួយៗ ភាពធ្ងន់ធ្ងរ និងដំបូន្មានជាភាសាអង់គ្លេស និងខ្មែរ។ ម៉ាស៊ីនគិតលុយជូនដំណឹងនៅពេលការលក់ ឬឱសថរបស់អ្នកជំងឺ ក្នុងរយៈពេល ៣០ ថ្ងៃចុងក្រោយ ជួបគ្នាទាំងពីរផ្នែក។ មិនមានបញ្ជីវេជ្ជសាស្ត្រផ្តល់ជូនទេ។ | The responsible pharmacist records the interactions to check: generic name or therapeutic class on each side, seriousness and advice in English and Khmer. The till warns when a sale, or the patient's medicines of the last 30 days, bring both sides together. No clinical list is supplied. | home |
| ⏳ à relire | ស្តុកនៃឡូត៍ទាំងនេះនឹងត្រូវបន្ថែមទៅឱសថស្ថាន តាមរយៈការកែតម្រូវសារពើភ័ណ្ឌ។ បន្តទេ? | The stock of these lots will be added to the pharmacy by an inventory adjustment. Continue? | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ %(till)s ត្រូវលក់ពីឃ្លាំងរបស់ %(pharmacy)s (%(warehouse)s)។ | The till %(till)s must sell from the warehouse of %(pharmacy)s (%(warehouse)s). | home |
| ⏳ à relire | ឃ្លាំងរបស់ %(pharmacy)s ត្រូវតែជារបស់សាខារបស់វា។ | The warehouse of %(pharmacy)s must belong to its branch. | home |
| ⏳ à relire | ថ្នាក់ព្យាបាល | Therapeutic class | home |
| ⏳ à relire | ថ្នាក់ព្យាបាល | Therapeutic classes | home |
| ⏳ à relire | សាខានេះមានឱសថស្ថានរួចហើយ។ | This branch already has a pharmacy. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់នេះមិនមែនជារបស់ឱសថស្ថានណាមួយទេ៖ សូមបង្កើតវាពីឱសថស្ថាន (ប៊ូតុង «បញ្ជរគិតប្រាក់ថ្មី») ដើម្បីឱ្យវាលក់ពីស្តុករបស់ឱសថស្ថាន។ | This till belongs to no pharmacy: create it from the pharmacy (button « New till ») so that it sells from the pharmacy's own stock. | home |
| ⏳ à relire | ធីក « Pharmacist » នៅលើទម្រង់បុគ្គលិករបស់ឱសថការីម្នាក់ៗ។ | Tick « Pharmacist » on the employee form of each pharmacist. | home |
| ⏳ à relire | ធីកសម្រាប់ថ្នាក់ព្យាបាល J01 (ថ្នាំប្រឆាំងបាក់តេរី)៖ តាមវេជ្ជបញ្ជាជាលំនាំដើម។ | Ticked for the therapeutic classes J01 (antibacterials); prescription only by default. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ %s | Till %s | home |
| ⏳ à relire | ចំនួនបញ្ជរគិតប្រាក់ | Till count | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ | Tills | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់របស់ %s | Tills of %s | home |
| ⏳ à relire | ត្រូវធ្វើមុនពេលបើក | To do before opening | home |
| ⏳ à relire | ត្រូវបន្ត | To renew | home |
| ⏳ à relire | លាបលើស្បែក | Topical | home |
| ⏳ à relire | ប្រភេទ | Type | account, base, fieldservice_portal, home |
| ⏳ à relire | ប្រភេទសកម្មភាពលើកលែងលើកំណត់ត្រា។ | Type of the exception activity on record. | home, product |
| ⏳ à relire | តម្លៃដើមក្នុងមួយឯកតា | Unit cost | home |
| ⏳ à relire | ឯកតានៃកម្រិត | Unit of the dose | home |
| ⏳ à relire | របៀបប្រើប្រាស់ធម្មតា | Usual dosage | home |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ (VATTIN) | VAT number (VATTIN) | home |
| ⏳ à relire | តាមទ្វារមាស | Vaginal | home |
| ⏳ à relire | មានសុពលភាព | Valid | home |
| ⏳ à relire | ផ្ទៀងផ្ទាត់ស្តុកដំបូង | Validate the opening stock | home |
| ⏳ à relire | ផ្សេងៗ | Various | home |
| ⏳ à relire | វីតាមីន | Vitamins | home |
| ⏳ à relire | លេខកូដ ATC (កាយវិភាគសាស្ត្រ ការព្យាបាល និងគីមី) របស់អង្គការសុខភាពពិភពលោក ឧ. J01។ | WHO Anatomical Therapeutic Chemical code, e.g. J01. | home |
| ⏳ à relire | ឃ្លាំង | Warehouse | home, point_of_sale |
| ⏳ à relire | ព្រមាន | Warning | home, mail |
| ⏳ à relire | អ្វីដែលកើតឡើងពេលលក់ឱសថដែលគ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)៖ គ្មានអ្វីសោះ មានការព្រមាន ឬការលក់ត្រូវបានបដិសេធ។ | What happens when a medicine without a valid Ministry of Health registration (visa) is sold: nothing, a warning, or the sale is refused. | home |
| ⏳ à relire | ពេលបាយ | With meals | home |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ | Zip | base, home |
| ⏳ à relire | ថ្ងៃ | days | account, home, product, stock |
| ⏳ à relire | ឧ. 1234 MoH/PHD | e.g. 1234 MoH/PHD | home |
| ⏳ à relire | ឧ. 500 mg | e.g. 500 mg | home |
| ⏳ à relire | ឧ. 500 mg, 250 mg/5 ml។ | e.g. 500 mg, 250 mg/5 ml. | home |
| ⏳ à relire | ឧ. Amoxicillin | e.g. Amoxicillin | home |
| ⏳ à relire | ឧ. Phnom Penh Central Pharmacy | e.g. Phnom Penh Central Pharmacy | home |
| ⏳ à relire | ឧ. Warfarin។ ទទេ៖ ប្រើថ្នាក់។ | e.g. Warfarin. Empty: use the class. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ៖ ពួកវានឹងត្រូវដាក់ក្នុងកន្លែងដាច់ដោយឡែក។ | expired lot(s): they will go to quarantine. | home |
| ⏳ à relire | តម្រូវឱ្យមានកាលបរិច្ឆេទផុតកំណត់ | expiry date required | home |
| ⏳ à relire | បន្ទាត់មានកំហុស ៖ សូមកែតម្រូវឯកសារ រួចអានវាម្តងទៀត។ | line(s) in error: correct the file and read it again. | home |
| ⏳ à relire | ឡូត៍ %(lot)s មានរួចហើយ ដែលមានកាលបរិច្ឆេទផុតកំណត់ផ្សេង (%(date)s) | lot %(lot)s already exists with another expiry date (%(date)s) | home |
| ⏳ à relire | តម្រូវឱ្យមានលេខឡូត៍ | lot number required | home |
| ⏳ à relire | បរិមាណត្រូវតែជាលេខវិជ្ជមាន | quantity must be a positive number | home |
| ⏳ à relire | មានផលិតផលច្រើនដែលត្រូវនឹង « %s » | several products match « %s » | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់, | till(s), | home |
| ⏳ à relire | ថ្ងៃនេះ | today | home |
| ⏳ à relire | តម្លៃដើមក្នុងមួយឯកតាត្រូវតែជាលេខ | unit cost must be a number | home |
| ⏳ à relire | ផលិតផលមិនស្គាល់ « %s » | unknown product « %s » | home |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់អានមិនបាន « %s » (2027-06-30, 30/06/2027 ឬ 06/2027) | unreadable expiry date « %s » (2027-06-30, 30/06/2027 or 06/2027) | home |
| ⏳ à relire | ឱសថស្ថាន… | ឱសថស្ថាន… | home |
| ⏳ à relire | %(moves)s៖ មិនមែនជាលិខិតឥណទានរបស់ %(supplier)s នៅក្នុងឱសថស្ថាននេះទេ។ | %(moves)s: not a credit note of %(supplier)s in this pharmacy. | home |
| ⏳ à relire | %(orders)s៖ តម្លៃទិញខ្លះទុកប្រាក់ចំណេញដុលទាបជាងអប្បបរមា។ សូមបញ្ជាក់ការបញ្ជាទិញទាំងនេះម្តងមួយៗ ដើម្បីទទួលយកតម្លៃរបស់វា។ | %(orders)s: purchase prices leave a margin below the minimum. Confirm these orders one by one to accept their prices. | home |
| ⏳ à relire | %(supplier)s៖ នៅរង់ចាំ %(amount)s សម្រាប់ការប្រគល់វិញ %(picking)s ថ្ងៃទី %(date)s។ | %(supplier)s: %(amount)s still expected for the return %(picking)s of %(date)s. | home |
| ⏳ à relire | %(value)s សម្រាប់ %(quantity)s %(unit)s តាមតម្លៃនៃការទិញរួម | %(value)s for %(quantity)s %(unit)s at the price of the grouped purchase | home |
| ⏳ à relire | %s មិនមែនជាឱសថស្ថានមួយនៃការទិញនេះទេ។ | %s is not one of the pharmacies of this purchase. | home |
| ⏳ à relire | %s៖ ការបញ្ជាទិញដែលបានបញ្ជាក់របស់ឱសថស្ថាន ត្រូវកែប្រែដោយអ្នកគ្រប់គ្រងឱសថស្ថាន។ | %s: a confirmed order of a pharmacy is changed by a pharmacies manager. | home |
| ⏳ à relire | %s៖ សូមទទួលយកតម្លៃទិញជាមុនសិន (ប៊ូតុង បញ្ជាក់ការបញ្ជាទិញ)។ | %s: accept the purchase prices first (button Confirm Order). | home |
| ⏳ à relire | តាមឱសថ | By medicine | home |
| ⏳ à relire | លិខិតឥណទាន | Credit notes | home |
| ⏳ à relire | តម្លៃអ្នកផ្គត់ផ្គង់ | Supplier prices | home |
| ⏳ à relire | ឱសថស្ថានផ្សេងមានឱសថខ្លះលើសពីតម្រូវការ (ជួរឈរ « ឱសថស្ថានផ្សេង »)៖ សូមស្នើពីវាជំនួសឱ្យការទិញ។ អ្នកគ្រប់គ្រងឱសថស្ថានបញ្ជាក់ការផ្ទេរ។ | Another pharmacy has more than it needs of some medicines (column "Another pharmacy"): ask it instead of buying. A pharmacies manager validates the transfer. | home |
| ⏳ à relire | ឥណទានដែលនៅរង់ចាំក្នុងចំនួនថ្ងៃនេះ បន្ទាប់ពីទំនិញត្រូវបានប្រគល់ទៅអ្នកផ្គត់ផ្គង់វិញ នឹងត្រូវរំលឹកទៅអ្នកទទួលបន្ទុកទិញនៃការបញ្ជាទិញដើម (ឬឱសថការីទទួលខុសត្រូវ)។ 0៖ គ្មានការរំលឹក។ | A credit still expected this many days after the goods went back to the supplier is reminded to the buyer of the original order (or the responsible pharmacist). 0: no reminder. | home |
| ⏳ à relire | ឱសថស្ថានដែលភ្ជាប់គ្នា (« បំពេញស្តុកដោយ ») មានឱសថនេះលើសពីតម្រូវការ។ | A linked pharmacy (« Resupplied by ») has more than it needs of this medicine. | home |
| ⏳ à relire | ឱសថមួយមានតែម្តងគត់ក្នុងមួយឱសថស្ថាន ក្នុងការទិញរួម។ | A medicine appears once per pharmacy in a grouped purchase. | home |
| ⏳ à relire | ការបញ្ជាទិញត្រូវបញ្ជាក់ដោយប៊ូតុងរបស់វា។ | A purchase order is confirmed with its button. | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញត្រូវបានសម្គាល់ នៅពេលអ្នកផ្គត់ផ្គង់ផ្សេងទៀតថោកជាងយ៉ាងហោចណាស់ភាគរយនេះ (12 ខែចុងក្រោយ ឬតារាងតម្លៃ)។ | A purchase order line is flagged when another supplier is cheaper by at least this percentage (last 12 months or price list). | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញត្រូវបានសម្គាល់ នៅពេលអ្នកផ្គត់ផ្គង់ផ្សេងទៀតបានលក់ឱសថនេះថោកជាងក្នុង 12 ខែចុងក្រោយ ឬផ្តល់ជូនថោកជាងតាមតារាងតម្លៃរបស់ខ្លួន យ៉ាងហោចណាស់ភាគរយនេះ។ 0៖ គ្រប់គម្លាត។ | A purchase order line is flagged when another supplier sold this medicine cheaper in the last 12 months, or offers it cheaper in its price list, by at least this percentage. 0: any difference. | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញត្រូវបានសម្គាល់ នៅពេលប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈ (ក្នុងមួយឯកតា មិនរួមពន្ធ) ទាបជាងភាគរយនេះ ហើយអ្នកគ្រប់គ្រងទទួលយកតម្លៃទាំងនេះនៅពេលបញ្ជាក់ការបញ្ជាទិញ។ 0៖ សម្គាល់តែនៅពេលតម្លៃទិញស្មើតម្លៃលក់ប៉ុណ្ណោះ។ | A purchase order line is flagged when the margin on the public sale price (per unit, excluding taxes) is below this percentage; a manager accepts these prices when confirming the order. 0: flagged only when the purchase price reaches the sale price. | home |
| ⏳ à relire | លើសតម្លៃល្អបំផុត (%) | Above the best (%) | home |
| ⏳ à relire | ទទួលយកតម្លៃទិញ | Accept the purchase prices | home |
| ⏳ à relire | សូមបន្ថែមឱសថយ៉ាងតិចមួយ ជាមួយបរិមាណ។ | Add at least one medicine with a quantity. | home |
| ⏳ à relire | កិច្ចព្រមព្រៀងជាមួយអ្នកផ្គត់ផ្គង់ ការដឹកជញ្ជូន… | Agreement with the supplier, delivery… | home |
| ⏳ à relire | រួមទាំងឱសថដែលអ្នកផ្គត់ផ្គង់នេះមិនលក់ | Also medicines not sold by this supplier | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ (មិនរួមពន្ធ) | Amount (excl. tax) | home |
| ⏳ à relire | ឥណទានអ្នកផ្គត់ផ្គង់ដែលរង់ចាំ ត្រូវបានបង្កើតនៅពេលបញ្ជាក់ការប្រគល់វិញ។ | An expected supplier credit is created when a return is validated. | home |
| ⏳ à relire | ឱសថស្ថានផ្សេង | Another pharmacy | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ផ្សេងទៀតថោកជាងសម្រាប់ឱសថខ្លះ (ជួរឈរ « អ្នកផ្គត់ផ្គង់ថោកជាង »)៖ មើល | Another supplier is cheaper for some medicines (column "Cheaper supplier"): see | home |
| ⏳ à relire | ការមកដល់ឱសថស្ថាននៃចំណែករបស់វាពីការទិញរួម៖ វាយតម្លៃតាមតម្លៃទិញក្នុងមួយឯកតានេះ (រូបិយប័ណ្ណរបស់ក្រុមហ៊ុន) មិនមែនតាមតម្លៃដើមរបស់ឱសថស្ថានទេ។ | Arrival in a pharmacy of its share of a grouped purchase: valued at this purchase price per unit (currency of the company), not at the cost of the pharmacy. | home |
| ⏳ à relire | បានស្នើពីឱសថស្ថានផ្សេងជំនួសឱ្យការទិញ៖ %s។ អ្នកគ្រប់គ្រងឱសថស្ថានបញ្ជាក់ការផ្ទេរ។ | Asked to another pharmacy instead of buying: %s. A pharmacies manager validates the transfer. | home |
| ⏳ à relire | តាមតម្លៃដើម | At cost | home, sale |
| ⏳ à relire | មាននៅឱសថស្ថានផ្សេង | Available in another pharmacy | home |
| ⏳ à relire | តម្លៃមធ្យម (12 ខែ) | Average price (12 months) | home |
| ⏳ à relire | តម្លៃមូលដ្ឋាននៃតារាងតម្លៃរបស់អ្នកផ្គត់ផ្គង់ ក្នុងមួយឯកតា។ | Base price of the supplier's price list, per unit. | home |
| ⏳ à relire | ក្រោមប្រាក់ចំណេញដុលនេះលើតម្លៃលក់សាធារណៈ ជួរនៃការបញ្ជាទិញត្រូវបានសម្គាល់ ហើយអ្នកគ្រប់គ្រងទទួលយកតម្លៃនៅពេលបញ្ជាក់។ 0 %៖ តែនៅពេលតម្លៃទិញស្មើតម្លៃលក់ប៉ុណ្ណោះ។ | Below this margin on the public sale price, a purchase order line is flagged and a manager accepts the prices when confirming. 0 %: only when the purchase price reaches the sale price. | home |
| ⏳ à relire | តម្លៃល្អបំផុតផ្សេងទៀត | Best other price | home |
| ⏳ à relire | តម្លៃល្អបំផុត | Best price | home |
| ⏳ à relire | តម្លៃល្អបំផុតរបស់អ្នកផ្គត់ផ្គង់នេះ | Best price of this supplier | home |
| ⏳ à relire | បានទិញ (12 ខែ) | Bought (12 months) | home |
| ⏳ à relire | បានទិញក្នុង 12 ខែ | Bought in 12 months | home |
| ⏳ à relire | ទិញសម្រាប់ឱសថស្ថានច្រើនក្នុងពេលតែមួយ | Buy for several pharmacies at once | home |
| ⏳ à relire | អ្នកទទួលបន្ទុកទិញ | Buyer | home, purchase |
| ⏳ à relire | អ្នកទទួលបន្ទុកទិញនៃការបញ្ជាទិញដើម បើមិនដូច្នេះទេ ឱសថការីទទួលខុសត្រូវ៖ ត្រូវរំលឹកនៅពេលឥណទានយឺត។ | Buyer of the original order, otherwise the responsible pharmacist: reminded when the credit is late. | home |
| ⏳ à relire | សូមលុបចោលការបញ្ជាទិញដែលបានបញ្ជាក់ជាមុនសិន។ | Cancel the confirmed purchase orders first. | home |
| ⏳ à relire | លុបចោលការទិញរួមនេះ និងសំណើសុំតម្លៃរបស់វាឬ? | Cancel this grouped purchase and its requests for quotation? | home |
| ⏳ à relire | បានបោះបង់ | Cancelled | home |
| ⏳ à relire | ថោកជាងនៅកន្លែងផ្សេង | Cheaper elsewhere | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ថោកជាង | Cheaper supplier | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ថោកជាង៖ គម្លាតអប្បបរមា (%) | Cheaper supplier: minimum difference (%) | home |
| ⏳ à relire | ថោកបំផុត | Cheapest | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថស្ថាន។ | Choose the pharmacies. | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថស្ថានដែលទទួលទំនិញ។ | Choose the pharmacy that receives the goods. | home |
| ⏳ à relire | សូមជ្រើសរើសអ្នកផ្គត់ផ្គង់ និងឱសថស្ថាន បន្ទាប់មក « បំពេញតាមតម្រូវការ »៖ ឱសថស្ថាននីមួយៗទទួលបានបរិមាណដែលនាំស្តុករបស់ខ្លួនទៅកម្រិតអតិបរមាវិញ។ តម្លៃរបស់អ្នកផ្គត់ផ្គង់គឺតម្លៃនៃបរិមាណសរុប។ ទំនិញត្រូវដឹកទៅឱសថស្ថានមួយ ដែលផ្ញើចំណែកទៅឱសថស្ថានផ្សេងទៀត ឬដោយការបញ្ជាទិញមួយក្នុងមួយឱសថស្ថាន។ | Choose the supplier and the pharmacies, then "Fill from needs": each pharmacy gets what brings its stock back to its maximum. The supplier price is the one of the total quantity. The goods are delivered to one pharmacy that sends their share to the others, or with one order per pharmacy. | home |
| ⏳ à relire | បញ្ជាក់ការបញ្ជាទិញ | Confirm the order | home |
| ⏳ à relire | បញ្ជាក់ការបញ្ជាទិញ | Confirm the orders | home |
| ⏳ à relire | បង្កើតលិខិតឥណទាន | Create the credit note | home |
| ⏳ à relire | បង្កើតសំណើសុំតម្លៃ | Create the requests for quotation | home |
| ⏳ à relire | ឥណទាន | Credit | home |
| ⏳ à relire | ឥណទានរំពឹងទុក បន្ទាប់ពីការប្រគល់វិញ %s។ | Credit expected after the return %s. | home |
| ⏳ à relire | លិខិតឥណទាន | Credit note | home |
| ⏳ à relire | លិខិតឥណទាន %s ត្រូវបានភ្ជាប់។ | Credit note %s attached. | home |
| ⏳ à relire | លិខិតឥណទានរបស់អ្នកផ្គត់ផ្គង់សម្រាប់ការប្រគល់វិញនេះ (រាប់តែលិខិតដែលបានកត់ត្រាក្នុងបញ្ជី)។ | Credit notes of the supplier for this return (posted ones count). | home |
| ⏳ à relire | កាត់ចេញពីវិក្កយបត្រ | Deducted from the bill | home |
| ⏳ à relire | ឯកតារង្វាស់លំនាំដើមសម្រាប់ប្រតិបត្តិការស្តុកទាំងអស់។ | Default unit of measure used for all stock operations. | home, point_of_sale |
| ⏳ à relire | ការដឹកជញ្ជូន | Delivery | base, home |
| ⏳ à relire | សេចក្តីព្រាងលិខិតឥណទានត្រូវបានបង្កើត៖ សូមកត់ត្រាវាក្នុងបញ្ជី នៅពេលលិខិតឥណទានរបស់អ្នកផ្គត់ផ្គង់មកដល់ (លេខរបស់វាជាឯកសារយោង)។ | Draft credit note created: post it when the supplier's credit note arrives (its number in the reference). | home |
| ⏳ à relire | រាល់ការប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញ (ឡូត៍ផុតកំណត់ ខូច ឬត្រូវប្រមូលមកវិញ) បង្កើតឥណទានរំពឹងទុក ដែលវាយតម្លៃតាមតម្លៃទិញនៃការបញ្ជាទិញដើម។ សូមបង្កើតលិខិតឥណទានពីទីនេះ ឬភ្ជាប់លិខិតឥណទានរបស់អ្នកផ្គត់ផ្គង់នៅពេលវាមកដល់។ | Each return to a supplier (expired, damaged or recalled lots) creates an expected credit, valued at the purchase price of the original order. Create the credit note from it, or attach the supplier's credit note when it arrives. | home |
| ⏳ à relire | សូមបញ្ចូលមូលហេតុនៃការលុបចោលឥណទាននេះ (វាក្លាយជាការខាតបង់)។ | Enter the reason for writing off this credit (it becomes a loss). | home |
| ⏳ à relire | រង់ចាំម្តងទៀត | Expect again | home |
| ⏳ à relire | រំពឹងទុក | Expected | home |
| ⏳ à relire | រំពឹងទុក (មិនរួមពន្ធ) | Expected (excl. tax) | home |
| ⏳ à relire | ឥណទានរំពឹងទុកពីអ្នកផ្គត់ផ្គង់ | Expected supplier credit | home |
| ⏳ à relire | ឥណទានរំពឹងទុកពីអ្នកផ្គត់ផ្គង់៖ ឡូត៍ | Expected supplier credit: lot | home |
| ⏳ à relire | បំពេញតាមតម្រូវការ | Fill from needs | home |
| ⏳ à relire | បំពេញតាមតម្រូវការជាមួយឱសថទាំងអស់ដែលត្រូវបញ្ជាទិញ មិនមែនតែឱសថក្នុងតារាងតម្លៃរបស់អ្នកផ្គត់ផ្គង់នេះ ឬដែលធ្លាប់ទិញពីគាត់ប៉ុណ្ណោះទេ។ | Fill from needs with every medicine to order, not only those in this supplier's price list or already bought from it. | home |
| ⏳ à relire | តាមដានដោយ | Follow-up by | home |
| ⏳ à relire | ការទិញរួម | Grouped purchase | home |
| ⏳ à relire | ជួរនៃការទិញរួម | Grouped purchase lines | home |
| ⏳ à relire | តម្លៃនៃការទិញរួម | Grouped purchase price | home |
| ⏳ à relire | ការទិញរួម៖ ជួរ | Grouped purchase: line | home |
| ⏳ à relire | ការទិញរួម | Grouped purchases | home |
| ⏳ à relire | ខ្ញុំទទួលយកតម្លៃដែលមានប្រាក់ចំណេញដុលទាប | I accept the prices with a low margin | home |
| ⏳ à relire | ខ្ញុំទទួលយកតម្លៃទិញទាំងនេះ | I accept these purchase prices | home |
| ⏳ à relire | កំពុងដំណើរការ | In progress | home |
| ⏳ à relire | គិតជាឯកតារបស់ឱសថ។ | In the unit of the medicine. | home |
| ⏳ à relire | គិតជាឯកតារបស់ឱសថ៖ បរិមាណដែលវាអាចផ្ញើ ដោយរក្សាចំនួនថ្ងៃនៃការលក់របស់វា (ការកំណត់ការថ្លឹងថ្លែងស្តុក)។ | In the unit of the medicine: what it can send while keeping its days of sales (stock balancing settings). | home |
| ⏳ à relire | ជាឱសថ | Is a medicine | home |
| ⏳ à relire | អាចផ្ញើបាន | It can send | home |
| ⏳ à relire | តម្លៃចុងក្រោយ | Last price | home |
| ⏳ à relire | ការទិញចុងក្រោយ | Last purchase | home |
| ⏳ à relire | យឺត | Late | account, home, stock |
| ⏳ à relire | ជួរនៃ %s | Lines of %s | home |
| ⏳ à relire | ជួរដែលមានប្រាក់ចំណេញដុលទាប | Lines with a low margin | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ | Lot recalls | home |
| ⏳ à relire | ឡូត៍/លេខស៊េរី | Lot/Serial | home, stock |
| ⏳ à relire | ឡូត៍ | Lots | home |
| ⏳ à relire | ឱសថដែលមានប្រាក់ចំណេញដុលទាប | Low margin medicines | home |
| ⏳ à relire | តម្លៃទាបបំផុតក្នុងមួយឯកតា ក្នុងចំណោមអ្នកផ្គត់ផ្គង់ទាំងអស់នៃឱសថនេះ សម្រាប់ឱសថស្ថាននេះ។ | Lowest price per unit among all the suppliers of this medicine, for this pharmacy. | home |
| ⏳ à relire | តម្លៃទាបបំផុតក្នុងមួយឯកតារបស់អ្នកផ្គត់ផ្គង់ផ្សេងទៀត៖ ការទិញចុងក្រោយក្នុង 12 ខែចុងក្រោយ ឬតារាងតម្លៃ។ | Lowest price per unit of another supplier: last purchase in the last 12 months or price list. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុល (%) | Margin (%) | home, point_of_sale |
| ⏳ à relire | ប្រាក់ចំណេញដុលនៃតម្លៃលក់ធៀបនឹងតម្លៃចុងក្រោយរបស់អ្នកផ្គត់ផ្គង់នេះ (តារាងតម្លៃ បើមិនទាន់មានការទិញ)។ | Margin of the sale price over the last price of this supplier (price list without purchase). | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈ មិនរួមពន្ធ។ | Margin on the public sale price, excluding taxes. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលទាបពេក | Margin too low | home |
| ⏳ à relire | ឱសថដែលតម្លៃទិញចុងក្រោយពីអ្នកផ្គត់ផ្គង់ ទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមាក្នុងការកំណត់។ | Medicines whose last purchase price from a supplier leaves a margin on the public sale price below the minimum of the settings. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលអប្បបរមាលើការទិញ (%) | Minimum margin on purchases (%) | home |
| ⏳ à relire | តម្រូវការ | Need | home |
| ⏳ à relire | ថ្មី | New | account, fieldservice, helpdesk_mgmt, home, mail, sale |
| ⏳ à relire | គ្មានឱសថណាទាបជាងប្រាក់ចំណេញដុលអប្បបរមាទេ | No medicine below the minimum margin | home |
| ⏳ à relire | គ្មានឱសថស្ថានផ្សេងអាចផ្ញើឱសថទាំងនេះបានទេ។ | No other pharmacy can send these medicines. | home |
| ⏳ à relire | រកមិនឃើញការបញ្ជាទិញសម្រាប់ឡូត៍នេះ៖ វាយតម្លៃតាមតម្លៃដើម។ | No purchase order found for this lot: valued at cost. | home |
| ⏳ à relire | គ្មានសំណើសុំតម្លៃត្រូវបញ្ជាក់ទេ។ | No request for quotation to confirm. | home |
| ⏳ à relire | គ្មានឥណទានរំពឹងទុកពីអ្នកផ្គត់ផ្គង់ទេ | No supplier credit expected | home |
| ⏳ à relire | មិនទាន់មានតម្លៃអ្នកផ្គត់ផ្គង់នៅឡើយ | No supplier price yet | home |
| ⏳ à relire | មិនមែនថោកបំផុត | Not the cheapest | home |
| ⏳ à relire | លេខ | Number | account, helpdesk_mgmt, home |
| ⏳ à relire | ការបញ្ជាទិញមួយក្នុងមួយឱសថស្ថាន | One order per pharmacy | home |
| ⏳ à relire | ឱសថស្ថានមួយទទួល ហើយចែកចាយ | One pharmacy receives and distributes | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចបញ្ជាក់ការបញ្ជាទិញរបស់ឱសថស្ថាន។ សូមផ្ញើសំណើសុំតម្លៃទៅអ្នកគ្រប់គ្រង។ | Only a pharmacies manager can confirm a purchase order of a pharmacy. Send the request for quotation to a manager. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចរៀបចំ ឬបញ្ជាក់ការទិញរួម។ | Only a pharmacies manager can prepare or confirm a grouped purchase. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចលុបចោលឥណទានពីអ្នកផ្គត់ផ្គង់។ | Only a pharmacies manager can write off a supplier credit. | home |
| ⏳ à relire | មានតែឱសថការីទេ ដែលអាចតាមដានឥណទានពីអ្នកផ្គត់ផ្គង់។ | Only a pharmacist can follow supplier credits. | home |
| ⏳ à relire | មានតែសំណើសុំតម្លៃរបស់ឱសថស្ថានមួយប៉ុណ្ណោះ ដែលអាចជំនួសដោយការផ្ទេរបាន។ | Only a request for quotation of one pharmacy can be replaced by a transfer. | home |
| ⏳ à relire | បានបញ្ជាទិញ | Ordered | home |
| ⏳ à relire | ការបញ្ជាទិញ | Orders | home, point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញ (12 ខែ) | Orders (12 months) | home |
| ⏳ à relire | ការបញ្ជាទិញបានបញ្ជាក់៖ %s | Orders confirmed: %s | home |
| ⏳ à relire | ការបញ្ជាទិញត្រូវបញ្ជាក់ | Orders to confirm | home |
| ⏳ à relire | បានទទួលមួយផ្នែក | Partly received | home |
| ⏳ à relire | ក្នុងមួយ | Per | home |
| ⏳ à relire | ឱសថស្ថាន៖ រំលឹកឥណទានពីអ្នកផ្គត់ផ្គង់ដែលយឺត | Pharmacies: remind of late supplier credits | home |
| ⏳ à relire | តារាងតម្លៃ | Price list | home, point_of_sale |
| ⏳ à relire | តម្លៃក្នុងមួយឯកតា | Price per unit | home |
| ⏳ à relire | តម្លៃក្នុងមួយឯកតានៃការបញ្ជាទិញចុងក្រោយដែលបានបញ្ជាក់ (12 ខែ)។ | Price per unit of the last confirmed order (12 months). | home |
| ⏳ à relire | តម្លៃត្រូវបានទទួលយកដោយ | Prices accepted by | home |
| ⏳ à relire | តម្លៃត្រូវបានទទួលយកនៅថ្ងៃ | Prices accepted on | home |
| ⏳ à relire | តម្លៃបានមកពីការបញ្ជាទិញដែលបានបញ្ជាក់ក្នុង 12 ខែចុងក្រោយ និងពីតារាងតម្លៃរបស់អ្នកផ្គត់ផ្គង់ ក្នុងមួយឯកតានៃឱសថ (គ្រាប់ គ្រាប់ក្បាលកាប់…)។ អ្នកផ្គត់ផ្គង់ថោកបំផុតមានពណ៌បៃតង ពណ៌ក្រហម៖ ប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមា។ | Prices come from the purchase orders confirmed in the last 12 months and from the supplier price lists, per unit of the medicine (tablet, capsule…). The cheapest supplier is in green; red: the margin on the public sale price is below the minimum. | home |
| ⏳ à relire | វ៉ារ្យ៉ង់ផលិតផល | Product Variant | home, product |
| ⏳ à relire | តម្លៃលក់សាធារណៈនៃឱសថក្នុងមួយឯកតា មិនរួមពន្ធ។ | Public sale price of the medicine per unit, excluding taxes. | home |
| ⏳ à relire | តម្លៃលក់សាធារណៈ មិនរួមពន្ធ។ | Public sale price, excluding taxes. | home |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase Order | home, purchase |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញ | Purchase Order Line | home, purchase |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase order | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញ | Purchase order line | home |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase orders | home |
| ⏳ à relire | តម្លៃទិញនៃការបញ្ជាទិញដើម ក្នុងមួយឯកតា (តម្លៃដើម បើគ្មាន)។ | Purchase price of the original order, per unit (cost if none). | home |
| ⏳ à relire | តម្លៃទិញក្នុងមួយឯកតានៃឱសថ (គ្រាប់ គ្រាប់ក្បាលកាប់…) បន្ទាប់ពីដកការបញ្ចុះតម្លៃ គិតជារូបិយប័ណ្ណរបស់ក្រុមហ៊ុន។ | Purchase price per unit of the medicine (tablet, capsule…), discount deducted, in the currency of the company. | home |
| ⏳ à relire | តម្លៃទិញត្រូវបានទទួលយកដោយ %(user)s ទោះបីប្រាក់ចំណេញដុលទាប៖ %(lines)s | Purchase prices accepted by %(user)s despite a low margin: %(lines)s | home |
| ⏳ à relire | ការកំណត់ការទិញមិនអាចអវិជ្ជមានបានទេ។ | Purchase settings cannot be negative. | home |
| ⏳ à relire | ការទិញ | Purchases | account, home, purchase_stock |
| ⏳ à relire | មូលហេតុ | Reason | home, mail |
| ⏳ à relire | មូលហេតុនៃការលុបចោល | Reason for writing off | home |
| ⏳ à relire | បានទទួល (មិនរួមពន្ធ) | Received (excl. tax) | home |
| ⏳ à relire | ទទួលដោយ | Received by | home |
| ⏳ à relire | បានទទួលសម្រាប់ឱសថស្ថាននេះ | Received for this pharmacy | home |
| ⏳ à relire | រំលឹកឥណទានពីអ្នកផ្គត់ផ្គង់បន្ទាប់ពី (ថ្ងៃ) | Remind of a supplier credit after (days) | home |
| ⏳ à relire | បានរំលឹកនៅថ្ងៃ | Reminded on | home |
| ⏳ à relire | ការរំលឹក នៅពេលឥណទានពីអ្នកផ្គត់ផ្គង់នៅរង់ចាំក្នុងចំនួនថ្ងៃនេះ បន្ទាប់ពីការប្រគល់វិញ។ 0៖ គ្មានការរំលឹក។ | Reminder when a credit from a supplier is still expected this many days after a return. 0: no reminder. | home |
| ⏳ à relire | សំណើសុំតម្លៃ | Request for quotation | home |
| ⏳ à relire | សំណើសុំតម្លៃត្រូវបានបង្កើត៖ %s | Requests for quotation created: %s | home |
| ⏳ à relire | ការប្រគល់វិញ | Return | home, stock |
| ⏳ à relire | ការប្រគល់វិញ %s | Return %s | home |
| ⏳ à relire | ប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញ | Return to supplier | home |
| ⏳ à relire | ប្រគល់វិញមុនវិក្កយបត្ររបស់អ្នកផ្គត់ផ្គង់៖ វិក្កយបត្រនៃការបញ្ជាទិញតិចជាងមុន មិនត្រូវការលិខិតឥណទានទេ។ | Returned before the supplier's bill: the bill of the order is for less, no credit note is needed. | home |
| ⏳ à relire | បានប្រគល់វិញនៅថ្ងៃ | Returned on | home |
| ⏳ à relire | តម្លៃលក់ក្នុងមួយឯកតា | Sale price per unit | home |
| ⏳ à relire | ដាក់ជាសេចក្តីព្រាងវិញ | Set to draft | home |
| ⏳ à relire | បានទូទាត់ | Settled | home |
| ⏳ à relire | ចំណែករបស់ %(pharmacy)s ក្នុងការទិញរួម %(purchase)s ដែលបានទទួលជាមួយ %(reception)s។ | Share of %(pharmacy)s in the grouped purchase %(purchase)s, received with %(reception)s. | home |
| ⏳ à relire | ចំណែករបស់ឱសថស្ថាននេះក្នុងការទទួលរហូតមកដល់ពេលនេះ (ផ្ញើដោយការផ្ទេរ ឬរក្សាទុកដោយឱសថស្ថានដែលទទួល)។ | Share of this pharmacy in the receptions so far (sent by transfer, or kept by the pharmacy that receives). | home |
| ⏳ à relire | តម្លៃទិញខ្លះទុកប្រាក់ចំណេញដុលទាបជាងអប្បបរមា៖ សូមធីក « ខ្ញុំទទួលយកតម្លៃដែលមានប្រាក់ចំណេញដុលទាប » ឬកែប្រែវា។ | Some purchase prices leave a margin below the minimum: tick "I accept the prices with a low margin" or change them. | home |
| ⏳ à relire | តម្លៃទិញខ្លះទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមា (ជួរពណ៌ក្រហម)។ សូមធីក « ខ្ញុំទទួលយកតម្លៃដែលមានប្រាក់ចំណេញដុលទាប » ដើម្បីបញ្ជាក់ការបញ្ជាទិញ ឬកែប្រែតម្លៃជាមួយអ្នកផ្គត់ផ្គង់។ | Some purchase prices leave a margin on the public sale price below the minimum (red lines). Tick "I accept the prices with a low margin" to confirm the orders, or change the prices with the supplier. | home |
| ⏳ à relire | តម្លៃទិញខ្លះទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមា (ជួរពណ៌ក្រហម)៖ អ្នកគ្រប់គ្រងឱសថស្ថានទទួលយកវានៅពេលបញ្ជាក់។ | Some purchase prices leave a margin on the public sale price below the minimum (red lines): a pharmacies manager accepts them when confirming. | home |
| ⏳ à relire | តម្លៃទិញខ្លះទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមា។ | Some purchase prices leave a margin on the public sale price below the minimum. | home |
| ⏳ à relire | នៅរង់ចាំ | Still expected | home |
| ⏳ à relire | ចលនាស្តុក | Stock Move | home |
| ⏳ à relire | សំណើថ្លឹងថ្លែងស្តុក | Stock balancing proposal | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ | Supplier | home |
| ⏳ à relire | តារាងតម្លៃអ្នកផ្គត់ផ្គង់ | Supplier Pricelist | home |
| ⏳ à relire | ឥណទានពីអ្នកផ្គត់ផ្គង់ | Supplier credit | home |
| ⏳ à relire | ឥណទានពីអ្នកផ្គត់ផ្គង់នៅរង់ចាំ | Supplier credit still expected | home |
| ⏳ à relire | ឥណទានពីអ្នកផ្គត់ផ្គង់ | Supplier credits | home |
| ⏳ à relire | តម្លៃរបស់អ្នកផ្គត់ផ្គង់សម្រាប់បរិមាណសរុបនៃការទិញរួម ក្នុងមួយឯកតា។ | Supplier price for the total quantity of the grouped purchase, per unit. | home |
| ⏳ à relire | តម្លៃអ្នកផ្គត់ផ្គង់សម្រាប់ %s | Supplier prices for %s | home |
| ⏳ à relire | តម្លៃអ្នកផ្គត់ផ្គង់នៃឱសថ | Supplier prices of a medicine | home |
| ⏳ à relire | តម្លៃទាបជាងរវាងតម្លៃចុងក្រោយ និងតារាងតម្លៃ។ | The lower of the last price and the price list. | home |
| ⏳ à relire | ការបញ្ជាទិញនៃ %s ត្រូវបានបង្កើតរួចហើយ។ | The orders of %s are already created. | home |
| ⏳ à relire | ឱសថស្ថានដែលទទួល ត្រូវតែជាឱសថស្ថានមួយនៃការទិញនេះ។ | The pharmacy that receives must be one of the pharmacies of the purchase. | home |
| ⏳ à relire | ឱសថស្ថានដែលអ្នកផ្គត់ផ្គង់ដឹកជញ្ជូនទំនិញទាំងអស់ ហើយវាផ្ញើចំណែកទៅឱសថស្ថានផ្សេងទៀត។ | The pharmacy where the supplier delivers everything; it sends their share to the other pharmacies. | home |
| ⏳ à relire | មូលហេតុនៃឥណទានដែលបានបោះបង់ មិនអាចកែប្រែបានទេ។ | The reason of a written-off credit cannot be changed. | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់នឹងមិនផ្តល់ឥណទាននេះទេ៖ វាក្លាយជាការខាតបង់។ បន្តឬ? | The supplier will not give this credit: it becomes a loss. Continue? | home |
| ⏳ à relire | តម្លៃទិញទាំងនេះទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមាក្នុងការកំណត់។ សូមពិនិត្យជាមួយអ្នកផ្គត់ផ្គង់ ឬប្តូរតម្លៃលក់ មុនពេលបញ្ជាក់។ | These purchase prices leave a margin on the public sale price below the minimum set in the settings. Check them with the supplier, or change the sale price, before confirming. | home |
| ⏳ à relire | ឥណទាននេះលែងរំពឹងទុកទៀតហើយ។ | This credit is not expected any more. | home |
| ⏳ à relire | សូមធីកប្រអប់ដើម្បីទទួលយកតម្លៃទិញទាំងនេះ ឬកែប្រែវា។ | Tick the box to accept these purchase prices, or change them. | home |
| ⏳ à relire | ដើម្បីនាំស្តុកទៅកម្រិតអតិបរមាវិញ (រយៈពេលដឹកជញ្ជូនរបស់អ្នកផ្គត់ផ្គង់ + ស្តុកត្រូវរក្សាទុក) បង្គត់ឡើងតាមឯកតារបស់អ្នកផ្គត់ផ្គង់។ | To bring the stock back to its maximum (supplier lead time + stock to keep), rounded up to the supplier's unit. | home |
| ⏳ à relire | ត្រូវទទួល | To receive | home |
| ⏳ à relire | ការផ្ទេរ | Transfer | home, stock |
| ⏳ à relire | ការផ្ទេរ %(ref)s ត្រូវបានបដិសេធដោយ %(user)s (%(reason)s)៖ ឱសថទាំងនេះត្រូវទិញម្តងទៀត។ | Transfer %(ref)s refused by %(user)s (%(reason)s): these medicines must be bought again. | home |
| ⏳ à relire | ផ្ទេរជំនួសវិញ | Transfer instead | home |
| ⏳ à relire | ការផ្ទេរ | Transfers | home, stock |
| ⏳ à relire | ការផ្ទេរជំនួស | Transfers instead | home |
| ⏳ à relire | ការផ្ទេរជំនួសឱ្យការទិញ | Transfers instead of buying | home |
| ⏳ à relire | ការផ្ទេរទៅឱសថស្ថាន | Transfers to pharmacies | home |
| ⏳ à relire | ឯកតា | Unit | account, home |
| ⏳ à relire | ហេតុអ្វីបានជាអ្នកផ្គត់ផ្គង់មិនផ្តល់ឥណទាននេះ… | Why the supplier will not give this credit… | home |
| ⏳ à relire | លុបចោល | Write off | home |
| ⏳ à relire | ការលុបចោល | Write-off | home |
| ⏳ à relire | បានលុបចោល | Written off | home |
| ⏳ à relire | អ្នកមិនមានសិទ្ធិចូលប្រើ %s ទេ។ | You have no access to %s. | home |
| ⏳ à relire | %(user)s មិនអាចទទួលការជូនដំណឹងរបស់ %(pharmacy)s បានទេ៖ មានតែឱសថការី ឬអ្នកគ្រប់គ្រងសកម្មនៃឱសថស្ថាននេះទេដែលអាចទទួល។ | %(user)s cannot receive the alerts of %(pharmacy)s: only an active pharmacist or manager of this pharmacy can. | home |
| ⏳ à relire | %s ក៏ទទួលការជូនដំណឹងរបស់ឱសថស្ថានដែលអ្នកមិនបានគ្រប់គ្រងដែរ៖ បុគ្គលនេះត្រូវភ្ជាប់ Telegram ពីចំណូលចិត្តផ្ទាល់ខ្លួនរបស់ខ្លួន។ | %s also receives the alerts of pharmacies you do not manage: they link their Telegram from their own preferences. | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ %s មិនទាន់ប្រគល់ជូននៅឡើយ | %s remote order(s) not handed over yet | home |
| ⏳ à relire | Telegram បានភ្ជាប់៖ ការជូនដំណឹងរបស់ឱសថស្ថានក៏មកដល់ទីនោះដែរ។ | Telegram linked: the pharmacy alerts also come there. | home |
| ⏳ à relire | ការជជែក Telegram គឺជាលេខ។ | A Telegram chat is a number. | home |
| ⏳ à relire | តំណភ្ជាប់មានសុពលភាព ១៥ នាទី៖ សូមផ្ញើទៅបុគ្គលនេះ ដែលនឹងបើកវានៅលើទូរស័ព្ទរបស់គាត់។ | A link valid 15 minutes: send it to this person, who opens it on their phone. | home |
| ⏳ à relire | បន្ថែមអ្នកគ្រប់គ្រង និងឱសថការីដែលត្រូវជូនដំណឹង៖ សេចក្ដីសង្ខេបប្រចាំថ្ងៃ និងការជូនដំណឹងភ្លាមៗរបស់ឱសថស្ថានរបស់ពួកគេ តាមអ៊ីមែល ហើយនៅពេលពួកគេបានភ្ជាប់ Telegram រួច («Link Telegram» ក្នុងចំណូលចិត្តរបស់ពួកគេ ឬនៅទីនេះ) តាម Telegram។ គ្មានអ្វីត្រូវបានផ្ញើទៅអ្នកដែលមិនមានក្នុងបញ្ជីទេ។ | Add the managers and pharmacists who must be told: the daily summary and the instant alerts of their pharmacy, by email and, once they have linked their Telegram (« Link Telegram » in their preferences, or here), on Telegram. Nothing is sent to anyone who is not listed. | home |
| ⏳ à relire | ការជូនដំណឹង | Alert | home, mail, web |
| ⏳ à relire | អ្នកទទួលការជូនដំណឹង | Alert recipient | home |
| ⏳ à relire | អ្នកទទួលការជូនដំណឹង | Alert recipients | home |
| ⏳ à relire | ការជូនដំណឹង | Alerts | account, home |
| ⏳ à relire | តាមអ៊ីមែល | By email | home |
| ⏳ à relire | បិទ | Close | account, account_payment, home, portal, sale, web |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំថ្ងៃ | Daily summary | home |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំថ្ងៃនៅម៉ោង | Daily summary at | home |
| ⏳ à relire | ការចែកចាយតាមការលើកលែង | Dispensing on an exception | home |
| ⏳ à relire | ការលើកលែង សារធាតុញៀន ការហៅឡូត៍មកវិញ និងការលក់ដែលត្រូវពិនិត្យ ត្រូវបានផ្ញើភ្លាមៗ ហើយដែលបន្ទាប់របស់ឱសថស្ថានដដែលត្រូវដាក់ជាក្រុមក្នុងរយៈពេលចំនួននាទីនេះ។ | Exceptions, narcotics, lot recalls and sales to check are sent at once; the next ones of the same pharmacy are grouped for this many minutes. | home |
| ⏳ à relire | រយៈពេលដាក់ជាក្រុម (នាទី) | Grouping window (minutes) | home |
| ⏳ à relire | ការជូនដំណឹងភ្លាមៗ | Instant alert | home |
| ⏳ à relire | ការជូនដំណឹងភ្លាមៗ | Instant alerts | home |
| ⏳ à relire | ការជូនដំណឹងភ្លាមៗរបស់ឱសថស្ថានត្រូវបានដាក់ជាក្រុម ៖ បន្ទាប់ពីសារមួយ សារបន្ទាប់រង់ចាំចំនួននាទីនេះ ហើយចេញទៅជាមួយគ្នា។ | Instant alerts of a pharmacy are grouped: after one message, the next ones wait for this many minutes and leave together. | home |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំថ្ងៃចុងក្រោយ | Last daily summary | home |
| ⏳ à relire | ការជូនដំណឹងភ្លាមៗចុងក្រោយ | Last instant alert | home |
| ⏳ à relire | តំណភ្ជាប់ | Link | home |
| ⏳ à relire | ភ្ជាប់ Telegram | Link Telegram | home |
| ⏳ à relire | សូមភ្ជាប់ Telegram ផ្ទាល់ខ្លួនរបស់អ្នកពីចំណូលចិត្តរបស់អ្នក។ | Link your own Telegram from your preferences. | home |
| ⏳ à relire | បានភ្ជាប់ទៅ %(user)s៖ ការជូនដំណឹងរបស់ឱសថស្ថាននឹងមកដល់ទីនេះ។ ផ្ញើ /stop ដើម្បីបញ្ឈប់។ | Linked to %(user)s: the pharmacy alerts will come here. Send /stop to stop them. | home |
| ⏳ à relire | ការហៅឡូត៍មកវិញ | Lot recall | home |
| ⏳ à relire | បានចាប់ផ្តើមការហៅឡូត៍មកវិញ %s ៖ ស្តុកដែលពាក់ព័ន្ធត្រូវបានដាក់ដាច់ដោយឡែក | Lot recall %s launched: affected stock is in quarantine | home |
| ⏳ à relire | បានចាប់ផ្តើមការហៅឡូត៍មកវិញ | Lot recall launched | home |
| ⏳ à relire | ថ្នាំត្រូវបានចែកតាមការលើកលែង (ការលក់ %s) | Medicine dispensed on an exception (sale %s) | home |
| ⏳ à relire | ឱសថដែលត្រូវការឱសថការី បានលក់ដោយគ្មានឱសថការីចុះវត្តមាន នៅថ្ងៃ %s (ការលក់ដែលម៉ាស៊ីនគិតលុយផ្ញើមកយឺត) | Medicines that need a pharmacist sold while none was checked in, on %s (sales sent late by a till) | home |
| ⏳ à relire | ឱសថដែលត្រូវការឱសថការី បានលក់ដោយគ្មានឱសថការីចុះវត្តមាន ចាប់ពី %s | Medicines that need a pharmacist sold while none was checked in, since %s | home |
| ⏳ à relire | សារធាតុញៀន ឬថ្នាំសកម្មលើប្រសាទត្រូវបានចែក | Narcotic or psychotropic dispensed | home |
| ⏳ à relire | សារធាតុញៀន ឬថ្នាំសកម្មលើប្រសាទត្រូវបានចែក (ការលក់ %s) | Narcotic or psychotropic dispensed (sale %s) | home |
| ⏳ à relire | មិនទាន់មានអ្នកទទួលការជូនដំណឹងនៅឡើយទេ។ | No one receives alerts yet. | home |
| ⏳ à relire | គ្មានអ្វីត្រូវរាយការណ៍ថ្ងៃនេះទេ។ | Nothing to report today. | home |
| ⏳ à relire | លេខនៃការលក់ ឬនៃការហៅឡូត៍មកវិញ ៖ ការចាប់ផ្តើមនៃរយៈពេលគ្មានឱសថការី ៖ បុគ្គលិក និងម៉ោងនៃលេខកូដផ្ទៀងផ្ទាត់ដែលត្រូវបានរារាំង។ | Number of the sale or of the recall; start of the period without a pharmacist; employee and time of a blocked validation code. | home |
| ⏳ à relire | លេខនៃការជជែករបស់អ្នកប្រើជាមួយបូតឱសថស្ថាន ដែលបានបញ្ចូលមុនពេលមានប៊ូតុង «Link Telegram»។ | Number of the user's chat with the pharmacy bot, entered before the « Link Telegram » button. | home |
| ⏳ à relire | ម្តងក្នុងមួយថ្ងៃ ចាប់ពីម៉ោងនេះ (ម៉ោងកម្ពុជា) អ្នកទទួលនីមួយៗក្នុងបញ្ជីទទួលបានចំណុចត្រូវយកចិត្តទុកដាក់នៃឱសថស្ថានរបស់ខ្លួន។ | Once a day, from this time (Cambodia time), each listed recipient receives the points to watch of their pharmacy. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងប៉ុណ្ណោះ ដែលរៀបចំតំណភ្ជាប់ Telegram របស់អ្នកដទៃ។ | Only a manager prepares the Telegram link of someone else. | home |
| ⏳ à relire | មានតែឱសថការី និងអ្នកគ្រប់គ្រងប៉ុណ្ណោះ ដែលទទួលការជូនដំណឹងរបស់ឱសថស្ថាន។ | Only pharmacists and managers receive the pharmacy alerts. | home |
| ⏳ à relire | បើកតំណភ្ជាប់នេះនៅលើទូរស័ព្ទដែលបានដំឡើង Telegram រួចចុច Start ក្នុងបូតឱសថស្ថាន។ វាប្រើបានតែម្ដង ក្នុងរយៈពេល ១៥ នាទី។ | Open this link on the phone where Telegram is installed, then press Start in the pharmacy bot. It works once, for 15 minutes. | home |
| ⏳ à relire | រយៈពេលគ្មានឱសថការី | Period without a pharmacist | home |
| ⏳ à relire | ឱសថស្ថាន ៖ សេចក្តីសង្ខេបប្រចាំថ្ងៃជូនអ្នកទទួល | Pharmacies: daily summary to the recipients | home |
| ⏳ à relire | ឱសថស្ថាន ៖ ការជូនដំណឹងភ្លាមៗជូនអ្នកទទួល | Pharmacies: instant alerts to the recipients | home |
| ⏳ à relire | ឱសថស្ថាន ៖ %s | Pharmacy: %s | home |
| ⏳ à relire | អ្នកទទួល | Recipients | home |
| ⏳ à relire | យោង | Reference | home |
| ⏳ à relire | ការលក់ %s ត្រូវពិនិត្យបន្ទាប់ពីការធ្វើសមកាលកម្ម | Sale %s to check after synchronisation | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យបន្ទាប់ពីការធ្វើសមកាលកម្ម | Sale to check after synchronisation | home |
| ⏳ à relire | ការលក់ដោយគ្មានឱសថការីចុះវត្តមាន | Sales without a pharmacist checked in | home |
| ⏳ à relire | បានផ្ញើនៅ | Sent on | home |
| ⏳ à relire | សូមកំណត់បូតឱសថស្ថានជាមុនសិន (Settings › Remote orders › Telegram)។ | Set up the pharmacy bot first (Settings › Remote orders › Telegram). | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅ Telegram បានទេ៖ សូមព្យាយាមម្ដងទៀតពេលក្រោយ។ (%s) | Telegram cannot be reached: try again later. (%s) | home |
| ⏳ à relire | ការជជែក Telegram (ការជូនដំណឹង) | Telegram chat (alerts) | home |
| ⏳ à relire | ការជជែក Telegram (បញ្ចូលដោយដៃ) | Telegram chat (entered by hand) | home |
| ⏳ à relire | ការសន្ទនា Telegram | Telegram conversation | home |
| ⏳ à relire | Telegram មិនបានផ្ដល់ឈ្មោះបូតទេ៖ សូមព្យាយាមម្ដងទៀតពេលក្រោយ។ | Telegram did not give the bot's name: try again later. | home |
| ⏳ à relire | លេខកូដតំណភ្ជាប់ Telegram (បានបំប្លែង) | Telegram link code (hashed) | home |
| ⏳ à relire | តំណភ្ជាប់ Telegram មានសុពលភាពរហូតដល់ | Telegram link valid until | home |
| ⏳ à relire | Telegram បានភ្ជាប់ | Telegram linked | home |
| ⏳ à relire | រយៈពេលដាក់ជាក្រុមត្រូវនៅចន្លោះពី ១ ដល់ ១២០ នាទី។ | The grouping window must be between 1 and 120 minutes. | home |
| ⏳ à relire | ម៉ោងនៃសេចក្តីសង្ខេបប្រចាំថ្ងៃត្រូវនៅចន្លោះពី ០:០០ ដល់ ២៣:៥៩។ | The hour of the daily summary must be between 0:00 and 23:59. | home |
| ⏳ à relire | បូតឱសថស្ថានផ្ញើការជូនដំណឹងរបស់អ្នកប្រើនេះតាម Telegram។ | The pharmacy bot sends this user's alerts on Telegram. | home |
| ⏳ à relire | អ្នកប្រើបានភ្ជាប់ Telegram របស់ខ្លួនទៅបូតឱសថស្ថាន៖ ការជូនដំណឹងក៏ទៅទីនោះដែរ។ | The user linked their Telegram to the pharmacy bot: alerts also go there. | home |
| ⏳ à relire | ការជូនដំណឹងនេះមានរួចហើយ។ | This alert already exists. | home |
| ⏳ à relire | តំណភ្ជាប់នេះលែងមានសុពលភាពហើយ៖ សូមស្នើសុំថ្មីក្នុង Odoo (ចំណូលចិត្ត › Link Telegram)។ | This link is no longer valid: ask for a new one in Odoo (Preferences › Link Telegram). | home |
| ⏳ à relire | អ្នកប្រើប្រាស់នេះជាអ្នកទទួលសម្រាប់ឱសថស្ថាននេះរួចហើយ។ | This user is already a recipient for this pharmacy. | home |
| ⏳ à relire | ម៉ោង (ល្វែងម៉ោងរបស់ឱសថស្ថាន) ដែលចាប់ពីនោះសេចក្តីសង្ខេបប្រចាំថ្ងៃត្រូវបានផ្ញើ ម្តងក្នុងមួយថ្ងៃ។ | Time of day (pharmacy time zone) from which the daily summary is sent, once a day. | home |
| ⏳ à relire | ផ្ដាច់ Telegram | Unlink Telegram | home |
| ⏳ à relire | បានផ្ដាច់៖ ការជូនដំណឹងរបស់ឱសថស្ថាននឹងលែងមកដល់ទីនេះទៀតហើយ។ | Unlinked: the pharmacy alerts will no longer come here. | home |
| ⏳ à relire | សូមប្រើ «Link Telegram»៖ ការជជែក Telegram លែងបញ្ចូលដោយដៃទៀតហើយ។ | Use « Link Telegram »: a Telegram chat is no longer entered by hand. | home |
| ⏳ à relire | អ្នកប្រើប្រាស់ | User | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ត្រូវបានរារាំង | Validation code blocked | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ត្រូវបានរារាំង 15 នាទី បន្ទាប់ពីលេខកូដខុស 5 ដង៖ %s។ ប្រសិនបើមិនមែនជាគាត់ទេ មាននរណាម្នាក់កំពុងសាកល្បងលេខកូដរបស់គាត់។ | Validation code blocked for 15 minutes after 5 wrong codes: %s. If it was not them, someone is trying their code. | home |
| ⏳ à relire | គណនី Odoo របស់អ្នកត្រូវបានភ្ជាប់ទៅការជជែក Telegram មួយ៖ ការជូនដំណឹងរបស់ឱសថស្ថានទៅទីនោះ។ បើមិនមែនជាអ្នកទេ សូមចុច «Unlink Telegram» ក្នុងចំណូលចិត្តរបស់អ្នក។ | Your Odoo account was linked to a Telegram chat: the pharmacy alerts go there. If it was not you, press « Unlink Telegram » in your preferences. | home |
| ⏳ à relire | បន្ទាត់ធនាគារ %(count)s ត្រូវបាននាំចូលពី %(file)s (SHA-256 %(hash)s)។ | %(count)s bank line(s) imported from %(file)s (SHA-256 %(hash)s). | home |
| ⏳ à relire | %(methods)s៖ មិនមែនជាវិធីបង់ប្រាក់ KHQR នៃម៉ាស៊ីនគិតលុយរបស់ %(pharmacy)s ទេ។ | %(methods)s: not a KHQR payment method of a till of %(pharmacy)s. | home |
| ⏳ à relire | %(what)s ការពន្យល់ដោយ %(user)s៖ « %(old)s » → « %(new)s »។ | %(what)s, explanation by %(user)s: « %(old)s » → « %(new)s ». | home |
| ⏳ à relire | ការបង់ប្រាក់ KHQR %s មិនមាននៅក្នុងរបាយការណ៍ធនាគារ | %s KHQR payment(s) not found on the bank statement | home |
| ⏳ à relire | ប្រាក់ចូលធនាគារ %s គ្មានការបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ | %s bank receipt(s) without a till payment | home |
| ⏳ à relire | ការបង់ប្រាក់ និងបន្ទាត់ធនាគារដែលមានចំនួនដូចគ្នា ត្រូវគ្នាក្នុងរយៈពេលនេះ។ | A payment and a bank line of the same amount match within this time. | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ និងម៉ោង | Amount and time | home |
| ⏳ à relire | ជួរឈរចំនួនទឹកប្រាក់ | Amount column | home |
| ⏳ à relire | របាយការណ៍ធនាគារដែលបាននាំចូលរួច មិនអាចលុបបានទេ៖ វារក្សាទុកឯកសាររបស់ធនាគារ និងការបង់ប្រាក់ដែលខ្វះពីឯកសារទាំងនោះ។ | An imported statement cannot be deleted: it keeps the bank files and the payments missing from them. | home |
| ⏳ à relire | ធនាគារ | Bank | home |
| ⏳ à relire | ទម្រង់ធនាគារ | Bank format | home |
| ⏳ à relire | បន្ទាត់ធនាគារ %(amount)s %(currency)s ថ្ងៃ %(day)s | Bank line of %(amount)s %(currency)s on %(day)s | home |
| ⏳ à relire | បន្ទាត់ធនាគារ | Bank lines | home |
| ⏳ à relire | បន្ទាត់ធនាគារគ្មានការបង់ប្រាក់ | Bank lines without a payment | home |
| ⏳ à relire | ទម្រង់របាយការណ៍ធនាគារ | Bank statement format | home |
| ⏳ à relire | ទម្រង់របាយការណ៍ធនាគារ | Bank statement formats | home |
| ⏳ à relire | ឯកសារ CSV | CSV file | home |
| ⏳ à relire | អ្នកគិតលុយ | Cashier | home, pos_hr |
| ⏳ à relire | ជ្រើសរើសឯកសារ CSV នៃរបាយការណ៍ធនាគារជាមុនសិន។ | Choose the CSV file of the bank statement first. | home |
| ⏳ à relire | រកមិនឃើញជួរឈរ « %(column)s »។ ជួរឈរនៃឯកសារ៖ %(columns)s។ | Column « %(column)s » not found. Columns of the file: %(columns)s. | home |
| ⏳ à relire | ជួរឈរ (ឈ្មោះដូចក្នុងឯកសារ) | Columns (names as in the file) | home |
| ⏳ à relire | សញ្ញាក្បៀស | Comma | base_import, home |
| ⏳ à relire | ជួរឈររូបិយប័ណ្ណ | Currency column | home |
| ⏳ à relire | រូបិយប័ណ្ណនៃគណនី នៅពេលឯកសារគ្មានជួរឈររូបិយប័ណ្ណ។ | Currency of the account when the file has no currency column. | home |
| ⏳ à relire | កាលបរិច្ឆេទ និងម៉ោង | Date and time | home |
| ⏳ à relire | ជួរឈរកាលបរិច្ឆេទ | Date column | home |
| ⏳ à relire | ទម្រង់កាលបរិច្ឆេទ | Date formats | home |
| ⏳ à relire | ថ្ងៃ | Day | home, web |
| ⏳ à relire | ការពិពណ៌នា | Description | account, contract, fieldservice_portal, helpdesk_mgmt, helpdesk_mgmt_timesheet, home, portal |
| ⏳ à relire | ជួរឈរការពិពណ៌នា | Description column | home |
| ⏳ à relire | ទទេ នៅពេលធនាគារផ្តល់តែថ្ងៃ។ | Empty when the bank gives only the day. | home |
| ⏳ à relire | ការអ៊ិនកូដ | Encoding | home |
| ⏳ à relire | ការពន្យល់ | Explanation | home |
| ⏳ à relire | នាំចេញរបាយការណ៍នៃគណនី Bakong របស់ឱសថស្ថានពីធនាគារជា CSV រួចនាំចូលនៅទីនេះ៖ ការបង់ប្រាក់ KHQR នីមួយៗនៃម៉ាស៊ីនគិតលុយត្រូវស្វែងរកនៅលើវា តាមលេខយោង Bakong បើមិនដូច្នោះទេ តាមចំនួនទឹកប្រាក់ និងម៉ោង។ ការបង់ប្រាក់ដែលមិនមាននៅក្នុងរបាយការណ៍ និងប្រាក់ទទួលបានដោយគ្មានការបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ ត្រូវបង្ហាញនៅទីនេះ និងនៅលើផ្ទាំងគ្រប់គ្រង។ | Export the statement of the pharmacy's Bakong account from the bank as CSV, then import it here: every KHQR payment of the tills is looked for on it, by its Bakong reference, else by amount and time. Payments missing from the statement, and money received without a till payment, are shown here and on the dashboard. | home |
| ⏳ à relire | ឯកសារ | File | home, web |
| ⏳ à relire | បានរកឃើញ | Found | home |
| ⏳ à relire | រកឃើញតាម | Found by | home |
| ⏳ à relire | បានរកឃើញនៅលើរបាយការណ៍ក្រោយ | Found on a later statement | home |
| ⏳ à relire | នាំចូលរបាយការណ៍ធនាគារ | Import a bank statement | home |
| ⏳ à relire | នាំចូល និងផ្ទៀងផ្ទាត់ | Import and match | home |
| ⏳ à relire | របាយការណ៍ធនាគារ KHQR | KHQR bank statement | home |
| ⏳ à relire | បន្ទាត់របាយការណ៍ធនាគារ KHQR | KHQR bank statement line | home |
| ⏳ à relire | របាយការណ៍ធនាគារ KHQR | KHQR bank statements | home |
| ⏳ à relire | វិធីបង់ប្រាក់ KHQR | KHQR payment methods | home |
| ⏳ à relire | វិធីបង់ប្រាក់ KHQR នៃម៉ាស៊ីនគិតលុយរបស់ឱសថស្ថាននេះ ដែលចូលគណនីធនាគារនេះ។ | KHQR payment methods of the tills of this pharmacy paid into this bank account. | home |
| ⏳ à relire | ការបង់ប្រាក់ KHQR មិនមាននៅក្នុងរបាយការណ៍ធនាគារ | KHQR payment missing from the bank statement | home |
| ⏳ à relire | ការបង់ប្រាក់ KHQR មិនមាននៅក្នុងរបាយការណ៍ | KHQR payment(s) missing from the statement | home |
| ⏳ à relire | បន្ទាត់ %(line)s៖ មិនយល់ចំនួនទឹកប្រាក់ « %(value)s »។ | Line %(line)s: amount « %(value)s » not understood. | home |
| ⏳ à relire | បន្ទាត់ %(line)s៖ មិនស្គាល់រូបិយប័ណ្ណ « %(value)s » (USD ឬ KHR)។ | Line %(line)s: currency « %(value)s » unknown (USD or KHR). | home |
| ⏳ à relire | បន្ទាត់ %(line)s៖ មិនយល់កាលបរិច្ឆេទ « %(value)s » (ទម្រង់៖ %(formats)s)។ | Line %(line)s: date « %(value)s » not understood (formats: %(formats)s). | home |
| ⏳ à relire | បន្ទាត់មុនក្បាល | Lines before the header | home |
| ⏳ à relire | បន្ទាត់នៃឯកសារត្រូវរំលង មុនបន្ទាត់ដែលមានឈ្មោះជួរឈរ។ | Lines of the file to skip before the line with the column names. | home |
| ⏳ à relire | ផ្ទៀងផ្ទាត់ម្តងទៀត | Match again | home |
| ⏳ à relire | បានផ្ទៀងផ្ទាត់ | Matched | home |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់ | Matching | home |
| ⏳ à relire | ការបង់ប្រាក់ដែលខ្វះ %(amount)s %(currency)s (%(sale)s) | Missing payment of %(amount)s %(currency)s (%(sale)s) | home |
| ⏳ à relire | ប្រាក់ទទួលបាន។ បន្ទាត់គ្មានចំនួនទឹកប្រាក់ ឬអវិជ្ជមាន (ប្រាក់ចេញ) ត្រូវរំលង។ | Money received. Lines with no amount, or a negative one (money out), are skipped. | home |
| ⏳ à relire | គ្មានប្រាក់ទទួលបាននៅក្នុងឯកសារនេះទេ។ | No money received in this file. | home |
| ⏳ à relire | ចំនួនបន្ទាត់ធនាគារ | Number of bank lines | home |
| ⏳ à relire | ចំនួនការបង់ប្រាក់ដែលបាត់ | Number of payments missing | home |
| ⏳ à relire | លេខ | Numbers | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលនាំចូល និងផ្ទៀងផ្ទាត់របាយការណ៍ធនាគារ។ | Only a pharmacies manager imports and matches bank statements. | home |
| ⏳ à relire | ការបង់ប្រាក់ដែលបាត់ | Payments missing | home |
| ⏳ à relire | រយៈពេល | Period | account, home |
| ⏳ à relire | ទម្រង់ Python សាកល្បងម្តងមួយៗ បំបែកដោយ /។ ទម្រង់ដែលមានម៉ោង អាចរកការបង់ប្រាក់តាមម៉ោង បើគ្មានម៉ោង តាមថ្ងៃ។ | Python formats tried in turn, separated by /. A format with an hour lets a payment be found by its time; without one, by its day. | home |
| ⏳ à relire | លេខយោង | Reference | home |
| ⏳ à relire | ជួរឈរលេខយោង | Reference column | home |
| ⏳ à relire | ដាក់របាយការណ៍ជាសេចក្តីព្រាងវិញ មុនពេលកែប្រែ។ | Reset the statement to draft before changing it. | home |
| ⏳ à relire | ដាក់ជាសេចក្តីព្រាងវិញ | Reset to draft | home |
| ⏳ à relire | ការលក់ | Sale | account, home |
| ⏳ à relire | សញ្ញាចុចក្បៀស | Semicolon | base_import, home |
| ⏳ à relire | សញ្ញាបំបែក | Separator | home |
| ⏳ à relire | របាយការណ៍ | Statement | home |
| ⏳ à relire | បុគ្គលិកដែលប្រើម៉ាស៊ីនគិតលុយ។ | The employee who uses the cash register. | home, pos_hr |
| ⏳ à relire | ឯកសារទទេ។ | The file is empty. | home |
| ⏳ à relire | ឯកសារធំពេក (យ៉ាងច្រើន 5 MB)។ | The file is too big (5 MB at most). | home |
| ⏳ à relire | គម្លាតពេលវេលាដែលអនុញ្ញាត យ៉ាងច្រើន %s នាទី (មួយថ្ងៃ)។ | The time difference allowed is at most %s minutes (one day). | home |
| ⏳ à relire | លេខទាំងនេះមិនអាចអវិជ្ជមានបានទេ។ | These numbers cannot be negative. | home |
| ⏳ à relire | ទម្រង់ធនាគារនេះ ត្រូវបានប្រើដោយរបាយការណ៍របស់ឱសថស្ថានដែលអ្នកមិនបានគ្រប់គ្រង៖ សូមបង្កើតទម្រង់ផ្ទាល់ខ្លួនរបស់អ្នកជំនួសវិញ។ | This bank format is used by the statements of pharmacies you do not manage: create your own format instead. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយ | Till | home |
| ⏳ à relire | ការបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ | Till payment | home |
| ⏳ à relire | គម្លាតម៉ោងដែលអនុញ្ញាត (នាទី) | Time difference allowed (minutes) | home |
| ⏳ à relire | ដល់ | To | home |
| ⏳ à relire | បន្ទាត់ច្រើនពេក (យ៉ាងច្រើន %s)៖ នាំចូលរបាយការណ៍ម្តងមួយខែ។ | Too many lines (%s at most): import the statement month by month. | home |
| ⏳ à relire | លេខយោងប្រតិបត្តិការ៖ លេខយោង Bakong (hash) ឬតួអក្សរ 8 ដំបូងរបស់វា រកឃើញការបង់ប្រាក់ច្បាស់លាស់។ | Transaction reference: the Bakong reference (hash), or its first 8 characters, finds the payment for sure. | home |
| ⏳ à relire | USD ឬ KHR។ ទទេ៖ បន្ទាត់នីមួយៗជារូបិយប័ណ្ណខាងក្រោម។ | USD or KHR. Empty: every line is in the currency below. | home |
| ⏳ à relire | សារពីគេហទំព័រ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងតាមគេហទំព័រ | Website communication history | home |
| ⏳ à relire | អ្វីដែលបានរកឃើញ៖ បង់តាមវិធីផ្សេង សងប្រាក់អតិថិជនវិញ កំហុសធនាគារ… | What was found: paid another way, customer refunded, bank error… | home |
| ⏳ à relire | ហេតុអ្វីប្រាក់នេះគ្មានការបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ (ការផ្ទេរប្រាក់របស់អតិថិជន ការសងប្រាក់វិញ…)។ | Why this money has no till payment (bank transfer of a customer, refund…). | home |
| ⏳ à relire | មានការបង់ប្រាក់ដែលបាត់ | With payments missing | home |
| ⏳ à relire | មានម៉ោង | With time | home |
| ⏳ à relire | បន្ទាត់ធនាគារគ្មានការបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ | bank line(s) without a till payment | home |
| ⏳ à relire | បន្ទាត់ធនាគារបានរកឃើញនៅម៉ាស៊ីនគិតលុយ | bank lines found at the tills | home |
| ⏳ à relire | ក្នុងចំណោម | of | home |
| ⏳ à relire | %(amount)s ជាឥណទាន ច្រើនជាងអ្វីដែល %(name)s បានយល់ព្រម (%(approved)s)។ | %(amount)s on credit, more than what %(name)s approved (%(approved)s). | home |
| ⏳ à relire | %(amount)s ត្រូវបានដកចេញពីគណនីរបស់ %(customer)s ក្នុងការលក់ដែលមិនមែនជាការទូទាត់បំណុល។ | %(amount)s taken off the account of %(customer)s in a sale that is not a debt payment. | home |
| ⏳ à relire | %s មិនមែនជាអតិថិជនអាជីពទេ៖ គ្មានបំណុលត្រូវទូទាត់នៅម៉ាស៊ីនគិតលុយទេ។ | %s is not a professional customer: there is no debt to settle at the till. | home |
| ⏳ à relire | %s មិនមានសិទ្ធិទិញជាឥណទានទេ៖ មានតែអតិថិជនអាជីព ដែលមានដែនកំណត់ឥណទាន កំណត់ដោយអ្នកគ្រប់គ្រងឱសថស្ថាន។ | %s is not allowed credit: only professional customers with a credit limit, set by a pharmacies manager. | home |
| ⏳ à relire | %s មិនជំពាក់អ្វីទេ។ | %s owes nothing. | home |
| ⏳ à relire | ជូនចំពោះអតិថិជន វិក្កយបត្រមួយនៃគណនីរបស់អ្នកនៅឱសថស្ថានរបស់យើងបានហួសកំណត់។ សូមមើលរបាយការណ៍គណនីរបស់អ្នកដែលភ្ជាប់មកជាមួយ។ សូមអរគុណសម្រាប់ការទូទាត់ចំនួនទឹកប្រាក់ដែលហួសកំណត់ ឬទាក់ទងមកយើងខ្ញុំប្រសិនបើមានអ្វីមិនច្បាស់។ — | Dear customer, An invoice of your account with our pharmacies is overdue. Please find your statement of account attached. Thank you for paying the overdue amount, or for contacting us if anything is unclear. — | home |
| ⏳ à relire | ការលក់ជាឥណទានឱ្យអតិថិជនដែលមានវិក្កយបត្រយឺតលើសពីនេះ ត្រូវការការយល់ព្រមពីឱសថការី (0៖ មិនពិនិត្យ)។ | A credit sale to a customer with an invoice overdue by more than this needs a pharmacist's approval (0: no check). | home |
| ⏳ à relire | ការទូទាត់បំណុលត្រូវរក្សាទុកដូចដែលម៉ាស៊ីនគិតលុយបានផ្ញើ។ | A debt payment is kept as the till sent it. | home |
| ⏳ à relire | ការទូទាត់បំណុលមិនលក់អ្វីទេ៖ បញ្ចប់វាសិន រួចលក់នៅលើវិក្កយបត្រថ្មី។ | A debt payment sells nothing: finish it, then sell on a new ticket. | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជាឥណទានដែលឱសថការីបានយល់ព្រម (ចុះហត្ថលេខាដោយសញ្ញាសម្គាល់)។ | Amount on credit approved by the pharmacist (signed by the token). | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជំពាក់ | Amount owed | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់បានបង់ | Amount paid | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់បានបង់លើបំណុល | Amount paid on the debt | home |
| ⏳ à relire | វិក្កយបត្រមួយរបស់អតិថិជននេះហួសកាលកំណត់។ | An invoice of this customer is overdue. | home |
| ⏳ à relire | អនុវត្តនៅម៉ាស៊ីនគិតលុយនៃឱសថស្ថាននីមួយៗ នៅពេលជ្រើសរើសអតិថិជននេះ (ដូចគ្នាគ្រប់សាខា)។ | Applied at the till of every pharmacy when this customer is chosen (the same in all branches). | home |
| ⏳ à relire | យល់ព្រមបន្ទាប់ពី | Approval after | home |
| ⏳ à relire | យ៉ាងច្រើន %s សម្រាប់វិក្កយបត្រដែលបានគូសធីក៖ មិនទទួលប្រាក់កក់ទុកមុនទេ។ | At most %s for the invoices ticked: no advance payment. | home |
| ⏳ à relire | ជ្រើសរើសអតិថិជនអាជីពដែលទិញជាឥណទាន។ | Choose the professional customer who buys on credit. | home |
| ⏳ à relire | ជ្រើសរើសអតិថិជនអាជីពដែលបង់ប្រាក់ជាមុនសិន (ប៊ូតុងអតិថិជន)។ | Choose the professional customer who pays first (Customer button). | home |
| ⏳ à relire | គ្លីនិក | Clinic | home |
| ⏳ à relire | គ្លីនិក អង្គការក្រៅរដ្ឋាភិបាល ក្រុមហ៊ុន និងឱសថស្ថានផ្សេងទៀត។ ផ្តល់ឱ្យពួកគេនូវតារាងតម្លៃអាជីព ដែលអនុវត្តនៅម៉ាស៊ីនគិតលុយ នៅពេលជ្រើសរើស និងដែនកំណត់ឥណទាន ដើម្បីឱ្យពួកគេទិញលើគណនីអតិថិជន។ | Clinics, NGOs, companies and other pharmacies. Give them a professional pricelist, applied at the till when they are chosen, and a credit limit to let them buy on the customer account. | home |
| ⏳ à relire | គ្លីនិក អង្គការក្រៅរដ្ឋាភិបាល ក្រុមហ៊ុន និងឱសថស្ថានផ្សេងទៀត៖ តារាងតម្លៃផ្ទាល់ខ្លួននៅម៉ាស៊ីនគិតលុយ ហើយបើមានដែនកំណត់ឥណទាន ការលក់ជាឥណទានលើគណនីអតិថិជន។ កំណត់ដោយអ្នកគ្រប់គ្រងឱសថស្ថាន។ | Clinics, NGOs, companies and other pharmacies: their own pricelist at the till and, with a credit limit, credit sales on the customer account. Set by a pharmacies manager. | home |
| ⏳ à relire | អនុញ្ញាតឥណទាន | Credit allowed | home |
| ⏳ à relire | ការយល់ព្រមឥណទានបានពិនិត្យដោយម៉ាស៊ីនមេ | Credit approval checked by the server | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការយល់ព្រមឥណទាន | Credit approval token | home |
| ⏳ à relire | ឥណទានយល់ព្រមដោយ | Credit approved by | home |
| ⏳ à relire | ឥណទានយល់ព្រមដោយ %s ដោយម៉ាស៊ីនមេមិនបានពិនិត្យលេខកូដផ្ទៀងផ្ទាត់ (គ្មានអ៊ីនធឺណិត ឬគ្មានលេខកូដ)។ | Credit approved by %s without the server checking their validation code (offline, or no code). | home |
| ⏳ à relire | ឥណទានបានយល់ព្រមរហូតដល់ | Credit approved up to | home |
| ⏳ à relire | ឥណទានដែលនៅសល់ (ម៉ាស៊ីនគិតលុយ) | Credit available (till) | home |
| ⏳ à relire | ដែនកំណត់ឥណទាន | Credit limit | home |
| ⏳ à relire | លើសដែនកំណត់ឥណទាន %(limit)s៖ ជំពាក់ %(owed)s បូក %(sale)s លើការលក់នេះ។ | Credit limit of %(limit)s exceeded: %(owed)s owed plus %(sale)s on this sale. | home |
| ⏳ à relire | ការលក់ជាឥណទាន | Credit sale | home |
| ⏳ à relire | ការលក់ជាឥណទាន ដោយគ្មានការយល់ព្រមពីឱសថការី៖ %s | Credit sale without a pharmacist's approval: %s | home |
| ⏳ à relire | ការលក់ជាឥណទាន | Credit sales | home |
| ⏳ à relire | ការលក់ជាឥណទានសម្រាប់តែអតិថិជនអាជីពដែលមានដែនកំណត់ឥណទាន។ លើសដែនកំណត់ ឬមានវិក្កយបត្រយឺតលើសពីនេះ ឱសថការីយល់ព្រមដោយលេខកូដផ្ទៀងផ្ទាត់ (0៖ មិនពិនិត្យវិក្កយបត្រយឺត)។ | Credit sales are for professional customers with a credit limit. Above the limit, or with an invoice overdue for longer than this, a pharmacist approves with their validation code (0: no check on overdue invoices). | home |
| ⏳ à relire | ការលក់ជាឥណទានមិនទាន់ចេញវិក្កយបត្រ | Credit sales not yet invoiced | home |
| ⏳ à relire | ការលក់ជាឥណទានរបស់ %s មិនទាន់ចេញវិក្កយបត្រ | Credit sales of %s not invoiced | home |
| ⏳ à relire | ចំនួនថ្ងៃយឺត | Days overdue | home |
| ⏳ à relire | ចំនួនថ្ងៃចាប់ពីថ្ងៃផុតកំណត់នៃវិក្កយបត្រមិនទាន់បង់ចាស់ជាងគេ (0៖ គ្មានការយឺត)។ | Days since the due date of the oldest unpaid invoice (0: none overdue). | home |
| ⏳ à relire | ការទូទាត់បំណុល | Debt payment | home |
| ⏳ à relire | ការទូទាត់បំណុលនៅម៉ាស៊ីនគិតលុយ | Debt payment at the till | home |
| ⏳ à relire | ការទូទាត់បំណុលសម្រាប់ %s ដែលមិនមែនជាអតិថិជនអាជីព។ | Debt payment for %s, who is not a professional customer. | home |
| ⏳ à relire | ការទូទាត់បំណុលដែលដាក់ឈ្មោះវិក្កយបត្រ ដែលមិនមែនជាវិក្កយបត្រមិនទាន់បង់របស់ %s។ | Debt payment naming invoices that are not unpaid invoices of %s. | home |
| ⏳ à relire | ការទូទាត់បំណុល %(amount)s ខណៈដែល %(customer)s ជំពាក់ %(owed)s៖ ប្រាក់លើសនៅសល់លើគណនីរបស់គេ។ | Debt payment of %(amount)s while %(customer)s owed %(owed)s: the rest stays on their account. | home |
| ⏳ à relire | ការទូទាត់បំណុលគ្មានចំនួនទឹកប្រាក់។ | Debt payment of no amount. | home |
| ⏳ à relire | បង្កាន់ដៃទូទាត់បំណុល | Debt payment receipt | home |
| ⏳ à relire | ការទូទាត់បំណុលមានទំនិញលក់៖ ការទូទាត់បំណុលមិនលក់អ្វីទេ។ | Debt payment with items sold: a debt payment sells nothing. | home |
| ⏳ à relire | ការទូទាត់បំណុល | Debt payments | home |
| ⏳ à relire | បំណុលដែលបានជ្រើសរើសនៅម៉ាស៊ីនគិតលុយ | Debts chosen at the till | home |
| ⏳ à relire | ថ្ងៃផុតកំណត់ | Due | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន | Each credit sale | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន៖ ចេញវិក្កយបត្រភ្លាម។ ប្រចាំខែ៖ នៅថ្ងៃទី១ វិក្កយបត្រមួយសម្រាប់អតិថិជន និងម៉ាស៊ីនគិតលុយនីមួយៗ សម្រាប់ការលក់ជាឥណទាននៃខែមុន។ | Each credit sale: invoiced at once. Monthly: on the 1st, one invoice per customer and till for the credit sales of the past month. | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន៖ វិក្កយបត្រចេញភ្លាម តាមលក្ខខណ្ឌទូទាត់របស់អតិថិជន។ ប្រចាំខែ៖ នៅថ្ងៃទី១ វិក្កយបត្រមួយសម្រាប់អតិថិជន និងម៉ាស៊ីនគិតលុយនីមួយៗ ប្រមូលការលក់ជាឥណទាននៃខែមុន។ | Each credit sale: the invoice is made at once, on the customer's payment terms. Monthly: on the 1st, one invoice per customer and till groups the credit sales of the past month. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ អតិថិជនអាជីពដែលមានវិក្កយបត្រយឺតតាមចំនួនថ្ងៃទាំងនេះ ទទួលបានរបាយការណ៍គណនីតាមអ៊ីមែល (បើមានអាសយដ្ឋាន) ហើយឱសថការីទទួលខុសត្រូវទទួលបានសកម្មភាព (0៖ គ្មានការរំលឹកនៅកម្រិតនេះ)។ | Each day, a professional customer with an invoice overdue by these numbers of days receives their statement of account by email (if they have an address) and the responsible pharmacist an activity (0: no reminder at this level). | home |
| ⏳ à relire | ការរំលឹកលើកទី១ (ថ្ងៃយឺត) | First reminder (days overdue) | home |
| ⏳ à relire | ជារូបិយប័ណ្ណរបស់ឱសថស្ថាន។ 0៖ មិនលក់ជាឥណទាន។ លើសពីនេះ ឬមានវិក្កយបត្រយឺតយូរ ការលក់ជាឥណទានត្រូវការការយល់ព្រមពីឱសថការី។ | In the currency of the pharmacies. 0: no credit sales. Above it, or with an invoice long overdue, a credit sale needs a pharmacist's approval. | home |
| ⏳ à relire | វិក្កយបត្រ | Invoice | account, home |
| ⏳ à relire | ចេញវិក្កយបត្រការលក់ជាឥណទាន | Invoice credit sales | home |
| ⏳ à relire | ចេញវិក្កយបត្រឥឡូវនេះ សម្រាប់ការលក់ជាឥណទានទាំងអស់របស់អតិថិជននេះ ដែលមិនទាន់ចេញវិក្កយបត្រ? | Invoice now all the credit sales of this customer not yet invoiced? | home |
| ⏳ à relire | វិក្កយបត្រយឺត %(days)s ថ្ងៃ។ របាយការណ៍ %(sent)s ។ ទូរស័ព្ទទៅអតិថិជន។ | Invoice overdue by %(days)s days. Statement %(sent)s; call the customer. | home |
| ⏳ à relire | វិក្កយបត្រយឺត %s ថ្ងៃ។ | Invoice overdue by %s days. | home |
| ⏳ à relire | វិក្កយបត្រ | Invoices | account, home |
| ⏳ à relire | វិក្កយបត្របានជ្រើសរើសនៅម៉ាស៊ីនគិតលុយ ចាស់ជាងគេមុន (0៖ ការលក់ជាឥណទានមិនទាន់ចេញវិក្កយបត្រ)។ | Invoices chosen at the till, oldest first (0: credit sales not yet invoiced). | home |
| ⏳ à relire | វិក្កយបត្របានបង់ | Invoices paid | home |
| ⏳ à relire | ការចេញវិក្កយបត្រការលក់ជាឥណទាន | Invoicing of credit sales | home |
| ⏳ à relire | បន្ទាត់ទិន្នានុប្បវត្តិ | Journal Item | home |
| ⏳ à relire | រក្សាទុកដោយម៉ាស៊ីនគិតលុយសម្រាប់ពេលដាច់អ៊ីនធឺណិត៖ ឥណទានដែលនៅសល់ និងវិក្កយបត្រហួសកាលកំណត់ មិនបង្ហាញឡើយ។ | Kept by the till for an outage: credit still available and invoice overdue, never shown. | home |
| ⏳ à relire | ការរំលឹកចុងក្រោយ | Last reminder | home |
| ⏳ à relire | ការរំលឹកចុងក្រោយ (ថ្ងៃយឺត) | Last reminder (days overdue) | home |
| ⏳ à relire | ផ្ទុកដោយម៉ាស៊ីនគិតលុយនៃឱសថស្ថាន ហើយអនុវត្តនៅពេលជ្រើសរើសអតិថិជនអាជីពដែលមានវា (ផ្ទាំងលក់ និងទិញ របស់អតិថិជន តារាងតម្លៃអាជីព)។ មិនផ្តល់ជូនអតិថិជនផ្សេងទៀតទេ។ | Loaded by the pharmacy tills and applied when a professional customer who has it (Sales & Purchase tab of the customer, Professional pricelist) is chosen. Not offered to other customers. | home |
| ⏳ à relire | ប្រចាំខែ វិក្កយបត្រមួយក្នុងមួយអតិថិជន | Monthly, one invoice per customer | home |
| ⏳ à relire | អង្គការក្រៅរដ្ឋាភិបាល | NGO | home |
| ⏳ à relire | អេក្រង់បន្ទាប់៖ ទទួលប្រាក់ (សាច់ប្រាក់ ឬ KHQR)។ វិក្កយបត្រត្រូវបានកត់ថាបានបង់ នៅពេលបិទម៉ាស៊ីនគិតលុយ។ | Next screen: take the money (cash or KHQR). The invoices are marked paid when the till is closed. | home |
| ⏳ à relire | គ្មានការលក់ជាឥណទានត្រូវចេញវិក្កយបត្រទេ។ | No credit sale to invoice. | home |
| ⏳ à relire | មិនទាន់មានអតិថិជនអាជីពនៅឡើយ | No professional customer yet | home |
| ⏳ à relire | ជាឥណទាន | On credit | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចចេញវិក្កយបត្រការលក់ជាឥណទាន។ | Only a pharmacies manager can invoice the credit sales. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចកំណត់អតិថិជនអាជីព ឬដែនកំណត់ឥណទានរបស់វា។ | Only a pharmacies manager can set a professional customer or its credit limit. | home |
| ⏳ à relire | មានតែអ្នកប្រើម៉ាស៊ីនគិតលុយទេ ដែលអាចទូទាត់បំណុលរបស់អតិថិជន។ | Only till users can settle a customer's debt. | home |
| ⏳ à relire | ផ្សេងៗ | Other | account, home |
| ⏳ à relire | វិក្កយបត្រយឺត៖ យល់ព្រមបន្ទាប់ពី (ថ្ងៃ) | Overdue invoices: approval after (days) | home |
| ⏳ à relire | បង់ឥឡូវនេះ | Paid now | home |
| ⏳ à relire | ផ្នែកនៃការលក់ដែលបង់លើគណនីអតិថិជន។ | Part of the sale paid on the customer account. | home |
| ⏳ à relire | ការរំលឹកការទូទាត់ %(level)s៖ %(customer)s | Payment reminder %(level)s: %(customer)s | home |
| ⏳ à relire | ការរំលឹកការទូទាត់ | Payment reminders | home |
| ⏳ à relire | ការរំលឹកដែលបានផ្ញើសម្រាប់វិក្កយបត្រយឺតបច្ចុប្បន្ន (0៖ គ្មាន)។ | Payment reminders sent for the current overdue invoices (0: none). | home |
| ⏳ à relire | ការបង់ប្រាក់ នៅម៉ាស៊ីនគិតលុយ នូវវិក្កយបត្រ ឬការលក់ជាឥណទានរបស់អតិថិជនអាជីព៖ គ្មានទំនិញលក់ទេ។ | Payment, at the till, of invoices or credit sales of a professional customer: no item sold. | home |
| ⏳ à relire | ឱសថស្ថាន៖ វិក្កយបត្រប្រចាំខែនៃការលក់ជាឥណទាន | Pharmacies: monthly invoices of credit sales | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរំលឹកការទូទាត់របស់អតិថិជនអាជីព | Pharmacies: payment reminders of professional customers | home |
| ⏳ à relire | ឱសថការីដែលបានយល់ព្រមការលក់ជាឥណទានលើសដែនកំណត់របស់អតិថិជន ឬមានវិក្កយបត្រយឺតយូរ។ | Pharmacist who approved a credit sale above the customer's limit or with an invoice long overdue. | home |
| ⏳ à relire | ការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនគិតលុយ | Point of Sale Configuration | home |
| ⏳ à relire | ការបញ្ជាទិញនៅម៉ាស៊ីនគិតលុយ | Point of Sale Orders | home |
| ⏳ à relire | វិធីបង់ប្រាក់នៃចំណុចលក់ | Point of Sale Payment Methods | home |
| ⏳ à relire | វគ្គនៃចំណុចលក់ | Point of Sale Session | home |
| ⏳ à relire | តារាងតម្លៃ | Pricelist | home, loyalty |
| ⏳ à relire | អតិថិជនអាជីព | Professional customer | home |
| ⏳ à relire | អតិថិជនអាជីពដែលមានដែនកំណត់ឥណទាន (លើក្រុមហ៊ុននៃទំនាក់ទំនង)។ | Professional customer with a credit limit (on the company of a contact). | home |
| ⏳ à relire | អតិថិជនអាជីព៖ ការរំលឹកការទូទាត់ | Professional customer: payment reminder | home |
| ⏳ à relire | អតិថិជនអាជីព | Professional customers | home |
| ⏳ à relire | តារាងតម្លៃអាជីព | Professional pricelist | home |
| ⏳ à relire | តារាងតម្លៃអាជីព %(pricelist)s ត្រូវបានប្រើសម្រាប់ %(customer)s ដែលមិនមានសិទ្ធិលើវា។ | Professional pricelist %(pricelist)s used for %(customer)s, who does not have it. | home |
| ⏳ à relire | មូលហេតុនៃឥណទាន | Reason for the credit | home |
| ⏳ à relire | កម្រិតការរំលឹក | Reminder level | home |
| ⏳ à relire | ការលក់ជាឥណទានឱ្យ %s ដែលមិនមានសិទ្ធិទិញជាឥណទាន។ | Sale on credit to %s, who is not allowed credit. | home |
| ⏳ à relire | ការរំលឹកលើកទី២ (ថ្ងៃយឺត) | Second reminder (days overdue) | home |
| ⏳ à relire | ទូទាត់បំណុល | Settle a debt | home |
| ⏳ à relire | ទូទាត់បំណុលលើវិក្កយបត្រទទេ៖ បើកវិក្កយបត្រថ្មីជាមុនសិន។ | Settle a debt on an empty ticket: open a new ticket first. | home |
| ⏳ à relire | ទូទាត់បំណុល | Settle debt | home |
| ⏳ à relire | របាយការណ៍គណនី | Statement of account | home |
| ⏳ à relire | របាយការណ៍គណនី – {{ object.name }} | Statement of account – {{ object.name }} | home |
| ⏳ à relire | នៅជំពាក់ | Still due | home |
| ⏳ à relire | ទទួលប្រាក់ | Take the payment | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយគ្មានអ៊ីនធឺណិត៖ បំណុលត្រូវអានពីម៉ាស៊ីនមេ ទូទាត់វានៅពេលបណ្តាញមកវិញ។ | The till is offline: debts are read on the server, settle them once the network is back. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយគ្មានអ៊ីនធឺណិត៖ មិនអាចពិនិត្យបំណុលរបស់អតិថិជនបានទេ។ | The till is offline: the customer's debt cannot be checked. | home |
| ⏳ à relire | ការលក់នេះលើសដែនកំណត់ឥណទានរបស់អតិថិជន។ | This sale goes over the customer's credit limit. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយនេះគ្មានវិធីបង់ប្រាក់ « គណនីអតិថិជន » ទេ។ | This till has no « Customer Account » payment method. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយនេះមិនមែនជារបស់ឱសថស្ថានរបស់អ្នកទេ។ | This till is not one of your pharmacies. | home |
| ⏳ à relire | គូសធីកវិក្កយបត្រយ៉ាងហោចណាស់មួយ។ | Tick at least one invoice. | home |
| ⏳ à relire | វាយបញ្ចូលចំនួនទឹកប្រាក់ដែលអតិថិជនបង់។ | Type the amount the customer pays. | home |
| ⏳ à relire | សមតុល្យមិនទាន់បង់នៃគណនីអតិថិជននៅគ្រប់ឱសថស្ថាន បូកការលក់ជាឥណទាននៃវគ្គដែលមិនទាន់បិទ។ | Unpaid balance of the customer account in every pharmacy, plus the credit sales of sessions not yet closed. | home |
| ⏳ à relire | អតិថិជនដើរចូល | a walk-in customer | home |
| ⏳ à relire | យ៉ាងច្រើន | at most | home |
| ⏳ à relire | ថ្ងៃ | d | home |
| ⏳ à relire | ថ្ងៃយឺត | days overdue | home |
| ⏳ à relire | មិនបានផ្ញើ (គ្មានអ៊ីមែល) | not sent (no email) | home |
| ⏳ à relire | ជំពាក់នៅគ្រប់ឱសថស្ថាន | owed in all pharmacies | home |
| ⏳ à relire | បានផ្ញើតាមអ៊ីមែល | sent by email | home |
| ⏳ à relire | %(product)s៖ ការបញ្ចុះតម្លៃជិតផុតកំណត់លើសពីការអនុម័តលើឡូត៍ %(lot)s (%(paid)s ជំនួសឱ្យ %(price)s, %(reference)s)។ | %(product)s: short-expiry discount larger than validated on lot %(lot)s (%(paid)s instead of %(price)s, %(reference)s). | home |
| ⏳ à relire | %(product)s៖ ការបញ្ចុះតម្លៃជិតផុតកំណត់នៃឡូត៍ %(lot)s បានបញ្ចប់មុនពេលការលក់មកដល់ម៉ាស៊ីនមេ (ការលក់ចុះថ្ងៃ %(date)s)៖ សូមពិនិត្យថាវាត្រូវបានលក់ពេលគ្មានអ៊ីនធឺណិត។ | %(product)s: short-expiry discount of lot %(lot)s ended before the sale reached the server (sale dated %(date)s): check that it was sold offline. | home |
| ⏳ à relire | %(product)s៖ ការបញ្ចុះតម្លៃជិតផុតកំណត់លើឡូត៍ %(lot)s ដែលគ្មានការបញ្ចុះតម្លៃជិតផុតកំណត់បានអនុម័តនៅឱសថស្ថាននេះ នៅពេលលក់។ | %(product)s: short-expiry discount on lot %(lot)s, which had no validated short-expiry discount in this pharmacy when sold. | home |
| ⏳ à relire | %(qty)s ត្រូវបានដាក់ដាច់ដោយឡែក (%(reference)s)៖ ឡូត៍ផុតកំណត់នៅថ្ងៃ %(date)s។ សូមប្រគល់ទៅអ្នកផ្គត់ផ្គង់វិញ ឬបំផ្លាញវា (កំណត់ហេតុនៃការបំផ្លាញ)។ | %(qty)s moved to quarantine (%(reference)s): the lot expires on %(date)s. Return it to the supplier (Return to supplier) or destroy it (Destruction report). | home |
| ⏳ à relire | %(reference)s៖ %(price)s ទាបជាងតម្លៃដើម។ សូមផ្ដល់មូលហេតុនៃការលក់ក្រោមតម្លៃដើមជាមុនសិន ឬដំឡើងតម្លៃ។ | %(reference)s: %(price)s is below cost. Give the reason for selling below cost first, or raise the price. | home |
| ⏳ à relire | %s មិនអាចទទួលការបញ្ចុះតម្លៃជិតផុតកំណត់ទៀតទេ (ឱសថតាមវេជ្ជបញ្ជា សារធាតុញៀន ឬថ្នាក់ដែលបានដកចេញ)។ | %s can no longer get a short-expiry discount (prescription medicine, narcotic or excluded class). | home |
| ⏳ à relire | ឡូត៍ %s កំពុងបញ្ចុះតម្លៃជិតផុតកំណត់ | %s lot(s) on short-expiry discount | home |
| ⏳ à relire | ឡូត៍ %s កំពុងបញ្ចុះតម្លៃជិតផុតកំណត់៖ សូមបោះពុម្ពស្ទីគ័ររបស់វា | %s lot(s) on short-expiry discount: print their stickers | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់បានផ្ដល់ %s | %s of short-expiry discounts given | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ %s ត្រូវអនុម័ត | %s short-expiry discount(s) to validate | home |
| ⏳ à relire | %s៖ តម្លៃជិតផុតកំណត់មិនអាចលើសតម្លៃធម្មតាបានទេ។ | %s: the short-expiry price cannot be above the normal price. | home |
| ⏳ à relire | %s៖ តម្លៃជិតផុតកំណត់ត្រូវតែធំជាងសូន្យ។ | %s: the short-expiry price must be above zero. | home |
| ⏳ à relire | 'ស្ទីគ័រជិតផុតកំណត់' | 'Short-expiry stickers' | home |
| ⏳ à relire | 0៖ មួយសម្រាប់ប្រអប់នីមួយៗនៃឡូត៍ក្នុងស្តុកដែលអាចលក់បាននៃឱសថស្ថាន (តាមការវេចខ្ចប់ធំបំផុតរបស់វា)។ | 0: one per box of the lot in the sellable stock of the pharmacy (in its largest packaging). | home |
| ⏳ à relire | 1៖ ដំណាក់កាលទីមួយ (ឆ្ងាយបំផុតពីថ្ងៃផុតកំណត់) បន្ទាប់មក 2, 3។ | 1: first step (furthest from expiry), then 2, 3. | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនពេលលក់អស់ (ហើយគ្មានការផ្ទេរណាជួយសង្គ្រោះ) ទទួលសំណើបញ្ចុះតម្លៃនៅដំណាក់កាលនីមួយៗ គិតជាថ្ងៃមុនថ្ងៃផុតកំណត់។ សម្រាប់តែឱសថមិនតាមវេជ្ជបញ្ជា និងផលិតផលមិនមែនឱសថ។ 0 ថ្ងៃ៖ មិនប្រើដំណាក់កាលនេះ។ | A lot that will expire before it is sold (and that no transfer saves) gets a discount proposal at each step, counted in days before its expiry date. Non-prescription medicines and products that are not medicines only. 0 days: step not used. | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនលក់អស់ ទទួលសំណើបញ្ចុះតម្លៃជិតផុតកំណត់ ចាប់ពីចំនួនថ្ងៃនេះមុនថ្ងៃផុតកំណត់។ 0៖ គ្មានការបញ្ចុះតម្លៃជិតផុតកំណត់។ | A lot that will expire unsold gets a short-expiry discount proposal from this many days before its expiry date. 0: no short-expiry discount. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ដែលបានសម្រេចរួច មិនអាចកែប្រែបានទេ។ | A short-expiry discount already decided cannot be modified. | home |
| ⏳ à relire | សន្លឹក A4 ស្ទីគ័រ 3 × 8 | A4 sheet, 3 × 8 stickers | home |
| ⏳ à relire | យ៉ាងច្រើនស្ទីគ័រ %s ក្នុងមួយលើក។ | At most %s stickers at a time. | home |
| ⏳ à relire | ក្រោមតម្លៃដើម | Below cost | home |
| ⏳ à relire | ក្រោមតម្លៃដើម ដោយបង្ខំ៖ %s | Below cost, forced: %s | home |
| ⏳ à relire | អាចសម្រេចបាន | Can decide | home |
| ⏳ à relire | តម្លៃដើមនៃផលិតផលនៅឱសថស្ថាន (មិនរួមពន្ធ) នៅពេលស្នើ។ | Cost of the product in the pharmacy (excluding taxes) when proposed. | home |
| ⏳ à relire | ថ្ងៃនៅសល់ | Days left | home |
| ⏳ à relire | សម្រេចដោយ | Decided by | home |
| ⏳ à relire | សម្រេចនៅថ្ងៃ | Decided on | home |
| ⏳ à relire | ការសម្រេច | Decision | home |
| ⏳ à relire | បញ្ចុះតម្លៃ (%) | Discount (%) | account, contract, home |
| ⏳ à relire | បញ្ចុះតម្លៃចាប់ពី | Discount from | home |
| ⏳ à relire | កំពុងបញ្ចុះតម្លៃ | Discount in progress | home |
| ⏳ à relire | បញ្ចុះតម្លៃរហូតដល់ | Discount until | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃបានផ្ដល់ | Discounts given | home |
| ⏳ à relire | រៀងរាល់យប់ បន្ទាប់ពីការធ្វើតុល្យភាពស្តុក ឡូត៍ដែលនឹងផុតកំណត់មុនលក់អស់ ហើយគ្មានការផ្ទេរណាជួយសង្គ្រោះ ត្រូវបានស្នើនៅទីនេះ ជាមួយការបញ្ចុះតម្លៃនៃដំណាក់កាលដែលវាបានដល់ (ថ្ងៃមុនផុតកំណត់ ការកំណត់)។ សម្រាប់តែឱសថមិនតាមវេជ្ជបញ្ជា និងផលិតផលមិនមែនឱសថ។ អ្នកគ្រប់គ្រងឱសថស្ថានកែតម្លៃជិតផុតកំណត់បើចាំបាច់ (មិនដែលក្រោមតម្លៃដើមដោយគ្មានមូលហេតុ) រួចអនុម័ត ឬបដិសេធជួរដែលបានជ្រើស បន្ទាប់មកម៉ាស៊ីនគិតលុយអនុវត្តតម្លៃនេះលើឡូត៍នេះ។ សូមបោះពុម្ពស្ទីគ័រ ហើយដាក់ប្រអប់ដោយឡែក។ | Each night, after the stock balancing, a lot that will expire before it is sold and that no transfer saves is proposed here with the discount of the step it reached (days before expiry, settings). Only non-prescription medicines and products that are not medicines. A pharmacies manager changes the short-expiry price if needed (never below cost without a reason), then validates or refuses the selected lines; the till then applies the price to this lot. Print the stickers and put the boxes aside. | home |
| ⏳ à relire | ថ្ងៃផុតកំណត់ (ជិតផុតកំណត់) | Expiry date (short expiry) | home |
| ⏳ à relire | ថ្ងៃផុតកំណត់នៃឡូត៍ ដែលបោះពុម្ពលើបង្កាន់ដៃ។ | Expiry date of the lot, printed on the receipt. | home |
| ⏳ à relire | បានបញ្ចប់ | Finished | home |
| ⏳ à relire | ដំណាក់កាលទីមួយ (ថ្ងៃមុនផុតកំណត់) | First step (days before expiry) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃដំណាក់កាលទីមួយ (%) | First step discount (%) | home |
| ⏳ à relire | ដំណាក់កាលទីមួយ៖ ថ្ងៃ | First step: days | home |
| ⏳ à relire | ទម្រង់ | Format | home |
| ⏳ à relire | សូមផ្ដល់មូលហេតុនៃការបដិសេធជាមុនសិន (ជួរឈរ « មូលហេតុនៃការបដិសេធ »)៖ %s។ | Give the reason for the refusal first (column « Reason for refusal »): %s. | home |
| ⏳ à relire | ប្រវត្តិ | History | base, fieldservice_portal, home |
| ⏳ à relire | ក្នុងស្តុក | In stock | home |
| ⏳ à relire | ក្នុងស្តុកនៅពេលស្នើ | In stock when proposed | home |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពស្លាក មួយក្នុងមួយស្លាក | Label printer, one per label | home |
| ⏳ à relire | កំណត់ដោយតម្លៃដើម | Limited by the cost | home |
| ⏳ à relire | ឡូត៍ %s ជិតថ្ងៃផុតកំណត់ពេក៖ វាត្រូវដាក់ដាច់ដោយឡែក។ | Lot %s is too close to its expiry date: it goes to quarantine. | home |
| ⏳ à relire | លេខឡូត៍ | Lot number | home |
| ⏳ à relire | ឡូត៍ដែលការបញ្ចុះតម្លៃជិតផុតកំណត់ត្រូវបានអនុម័ត (ឬដល់ដំណាក់កាលថ្មី) តាំងពីស្ទីគ័ររបស់វាត្រូវបានបោះពុម្ព។ សូមជ្រើសរើស រួច « បោះពុម្ពស្ទីគ័រ »៖ មួយក្នុងមួយប្រអប់ លើសន្លឹក A4 ឬម៉ាស៊ីនបោះពុម្ពស្លាក។ | Lots whose short-expiry discount was validated (or reached a new step) since their stickers were printed. Select them, then « Print stickers »: one per box, on the A4 sheet or the label printer. | home |
| ⏳ à relire | តម្លៃទាបបំផុតស្មើតម្លៃដើម | Lowest price at cost | home |
| ⏳ à relire | តម្លៃបង្គត់ទាបបំផុត ដែលចំនួនមិនរួមពន្ធគ្របដណ្ដប់តម្លៃដើម។ | Lowest rounded price whose amount excluding taxes covers the cost. | home |
| ⏳ à relire | គ្មានប្រអប់នៃឡូត៍ទាំងនេះនៅសល់ក្នុងស្តុកដែលអាចលក់បានទេ។ | No box of these lots is left in the sellable stock. | home |
| ⏳ à relire | គ្មានឡូត៍ត្រូវលក់បញ្ចុះតម្លៃទេ | No lot to sell at a discount | home |
| ⏳ à relire | គ្មានការបញ្ចុះតម្លៃជិតផុតកំណត់ | No short-expiry discount | home |
| ⏳ à relire | គ្មានស្ទីគ័រត្រូវបោះពុម្ពទេ | No sticker to print | home |
| ⏳ à relire | តម្លៃធម្មតា | Normal price | home |
| ⏳ à relire | ស្ទីគ័រមួយក្នុងមួយប្រអប់៖ បិទលើប្រអប់នីមួយៗនៃឡូត៍ ហើយដាក់ប្រអប់ដោយឡែក (ថាស « តម្លៃបញ្ចុះ »)។ សូមបោះពុម្ពម្ដងទៀតនៅដំណាក់កាលថ្មីនីមួយៗ។ | One sticker per box: stick it on each box of the lot and put the boxes aside (« reduced price » tray). Print them again at each new step. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចគណនាការបញ្ចុះតម្លៃជិតផុតកំណត់ឡើងវិញ។ | Only a pharmacies manager can recompute the short-expiry discounts. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលដកថ្នាក់មួយចេញពីការបញ្ចុះតម្លៃជិតផុតកំណត់។ | Only a pharmacies manager excludes a class from short-expiry discounts. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអនុម័ត ឬបដិសេធការបញ្ចុះតម្លៃជិតផុតកំណត់។ | Only a pharmacies manager validates or refuses a short-expiry discount. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះ ដែលបោះពុម្ពស្ទីគ័រជិតផុតកំណត់។ | Only a pharmacist prints the short-expiry stickers. | home |
| ⏳ à relire | មានតែស្ទីគ័រនៃការបញ្ចុះតម្លៃជិតផុតកំណត់ដែលកំពុងដំណើរការប៉ុណ្ណោះ ដែលត្រូវបោះពុម្ព។ | Only the stickers of a short-expiry discount in progress are printed. | home |
| ⏳ à relire | ផ្នែកនៃការបញ្ចុះតម្លៃដែលម៉ាស៊ីនគិតលុយអនុវត្ត ព្រោះឡូត៍កំពុងបញ្ចុះតម្លៃជិតផុតកំណត់។ | Part of the discount applied by the till because the lot is on a short-expiry discount. | home |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Order Lines | home |
| ⏳ à relire | ដំណាក់កាលមុន | Previous step | home |
| ⏳ à relire | តម្លៃ | Price | account, home |
| ⏳ à relire | តម្លៃដែលម៉ាស៊ីនគិតលុយអនុវត្តលើឡូត៍នេះ៖ តម្លៃធម្មតាដកការបញ្ចុះតម្លៃនៃដំណាក់កាល បង្គត់ឡើងដូចតម្លៃលក់ មិនដែលក្រោមតម្លៃដើម លើកលែងតែបង្ខំ។ | Price applied by the till to this lot: the normal price less the step discount, rounded up like the sale prices, never below cost unless forced. | home |
| ⏳ à relire | តម្លៃផលិតផលនៅឱសថស្ថាន (បញ្ជីតម្លៃរបស់វា) នៅពេលស្នើ។ | Price of the product in the pharmacy (its pricelist) when proposed. | home |
| ⏳ à relire | បោះពុម្ពស្ទីគ័រជិតផុតកំណត់ | Print short-expiry stickers | home |
| ⏳ à relire | បោះពុម្ពស្ទីគ័រ | Print stickers | home |
| ⏳ à relire | ប្រភេទផលិតផល | Product category | home |
| ⏳ à relire | គំរូផលិតផល | Product template | home |
| ⏳ à relire | បរិមាណនៃឡូត៍ក្នុងស្តុកដែលអាចលក់បាននៃឱសថស្ថាន (មិនរាប់ការដាក់ដាច់ដោយឡែក)។ | Quantity of the lot in the sellable stock of the pharmacy (quarantine excluded). | home |
| ⏳ à relire | បរិមាណនៃឡូត៍ដែលនៅសល់ក្នុងស្តុកនៅថ្ងៃផុតកំណត់ តាមល្បឿនលក់បច្ចុប្បន្ន នៅពេលស្នើ។ | Quantity of the lot still in stock at its expiry date at the current pace of sales, when proposed. | home |
| ⏳ à relire | មូលហេតុនៃការបដិសេធ | Reason for refusal | home |
| ⏳ à relire | មូលហេតុនៃការលក់ក្រោមតម្លៃដើម | Reason for selling below cost | home |
| ⏳ à relire | គណនាឡើងវិញ | Recompute | home |
| ⏳ à relire | បដិសេធ | Refuse | home, hr_attendance |
| ⏳ à relire | បានបដិសេធ | Refused | home, hr_attendance |
| ⏳ à relire | ជំនួសដោយដំណាក់កាលបន្ទាប់ | Replaced by the next step | home |
| ⏳ à relire | ចាំបាច់ដើម្បីអនុម័តតម្លៃក្រោមតម្លៃដើម។ | Required to validate a price below cost. | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យ៖ មូលហេតុ | Sale to check: reason | home |
| ⏳ à relire | ការលក់ | Sales | account, home, sale_stock |
| ⏳ à relire | រក្សាទុកបានដោយការលក់ជិតផុតកំណត់ | Saved by short-expiry sales | home |
| ⏳ à relire | បានសង្គ្រោះពីការផុតកំណត់ | Saved from expiry | home |
| ⏳ à relire | ដំណាក់កាលទីពីរ (ថ្ងៃមុនផុតកំណត់) | Second step (days before expiry) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃដំណាក់កាលទីពីរ (%) | Second step discount (%) | home |
| ⏳ à relire | ដំណាក់កាលទីពីរ៖ ថ្ងៃ | Second step: days | home |
| ⏳ à relire | សូមជ្រើសការបញ្ចុះតម្លៃជិតផុតកំណត់ដែលកំពុងដំណើរការ ដើម្បីបោះពុម្ពស្ទីគ័ររបស់វា។ | Select short-expiry discounts in progress to print their stickers. | home |
| ⏳ à relire | សូមជ្រើសការបញ្ចុះតម្លៃជិតផុតកំណត់ដែលត្រូវបដិសេធ។ | Select short-expiry discounts to refuse. | home |
| ⏳ à relire | សូមជ្រើសការបញ្ចុះតម្លៃជិតផុតកំណត់ដែលត្រូវអនុម័ត។ | Select short-expiry discounts to validate. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ | Short-expiry discount | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ (%) | Short-expiry discount (%) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់បានផ្ដល់ | Short-expiry discount given | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ | Short-expiry discounts | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់ត្រូវបានស្នើដោយកម្មវិធី។ | Short-expiry discounts are proposed by the application. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់លើការលក់នៃឡូត៍នេះ។ | Short-expiry discounts on the sales of this lot. | home |
| ⏳ à relire | តម្លៃជិតផុតកំណត់ | Short-expiry price | home |
| ⏳ à relire | ការលក់ជិតផុតកំណត់បានបញ្ឈប់៖ ប្រគល់វិញ ឬបំផ្លាញ %(product)s ឡូត៍ %(lot)s (%(pharmacy)s) | Short-expiry sale stopped: return or destroy %(product)s, lot %(lot)s (%(pharmacy)s) | home |
| ⏳ à relire | ការលក់ជិតផុតកំណត់ | Short-expiry sales | home |
| ⏳ à relire | ដំណាក់កាលជិតផុតកំណត់៖ ចំនួនថ្ងៃមិនអាចអវិជ្ជមាន ហើយការបញ្ចុះតម្លៃស្ថិតនៅចន្លោះ 0 និង 100 %។ | Short-expiry steps: days cannot be negative and discounts are between 0 and 100 %. | home |
| ⏳ à relire | ស្ទីគ័រជិតផុតកំណត់ | Short-expiry stickers | home |
| ⏳ à relire | ស្ទីគ័រជិតផុតកំណត់ (សន្លឹក A4) | Short-expiry stickers (A4 sheet) | home |
| ⏳ à relire | ស្ទីគ័រជិតផុតកំណត់ (ម៉ាស៊ីនបោះពុម្ពស្លាក) | Short-expiry stickers (label printer) | home |
| ⏳ à relire | ស្ទីគ័រជិតផុតកំណត់ត្រូវបោះពុម្ព | Short-expiry stickers to print | home |
| ⏳ à relire | លក់ដោយបញ្ចុះតម្លៃ | Sold at a discount | home |
| ⏳ à relire | លក់អស់ | Sold out | home |
| ⏳ à relire | លំដាប់ស្ថានភាព | Status order | home |
| ⏳ à relire | ជំហាន | Step | home, web |
| ⏳ à relire | ការបញ្ចុះតម្លៃនៃដំណាក់កាល (%) | Step discount (%) | home |
| ⏳ à relire | ស្ទីគ័រក្នុងមួយឡូត៍ | Stickers per lot | home |
| ⏳ à relire | ស្ទីគ័របានបោះពុម្ព | Stickers printed | home |
| ⏳ à relire | ស្ទីគ័រត្រូវបោះពុម្ព | Stickers to print | home |
| ⏳ à relire | បញ្ឈប់ការលក់ជិតផុតកំណត់ (ថ្ងៃមុនផុតកំណត់) | Stop short-expiry sales (days before expiry) | home |
| ⏳ à relire | បានបញ្ឈប់ ដាក់ដាច់ដោយឡែក | Stopped, in quarantine | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃឈប់ចំនួនថ្ងៃនេះមុនថ្ងៃផុតកំណត់៖ ឡូត៍ដែលនៅសល់ត្រូវដាក់ដាច់ដោយឡែក ហើយឱសថការីទទួលខុសត្រូវប្រគល់ទៅអ្នកផ្គត់ផ្គង់វិញ ឬបំផ្លាញវា។ | The discount stops this many days before the expiry date: the rest of the lot goes to quarantine and the responsible pharmacist returns it to the supplier or destroys it. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃឈប់ចំនួនថ្ងៃនេះមុនថ្ងៃផុតកំណត់៖ ឡូត៍ដែលនៅសល់ត្រូវដាក់ដាច់ដោយឡែក ដើម្បីប្រគល់ទៅអ្នកផ្គត់ផ្គង់វិញ ឬបំផ្លាញ។ អ្នកជំងឺមានពេលគ្រប់គ្រាន់ដើម្បីប្រើថ្នាំឱ្យចប់។ | The discount stops this many days before the expiry date: the rest of the lot goes to quarantine, to be returned to the supplier or destroyed. The patient has time to finish the treatment. | home |
| ⏳ à relire | ឱសថនៃថ្នាក់នេះ (និងថ្នាក់រងរបស់វា) មិនដែលទទួលការបញ្ចុះតម្លៃជិតផុតកំណត់ទេ។ | The medicines of this class (and of its sub-classes) never get a short-expiry discount. | home |
| ⏳ à relire | ចំនួនស្ទីគ័រមិនអាចអវិជ្ជមានបានទេ។ | The number of stickers cannot be negative. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃជិតផុតកំណត់នៃជួរលក់ ត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេ។ | The short-expiry discount of a sale line is checked by the server. | home |
| ⏳ à relire | តម្លៃជិតផុតកំណត់មិនអាចអវិជ្ជមានបានទេ។ | The short-expiry price cannot be negative. | home |
| ⏳ à relire | ស្ទីគ័រជិតផុតកំណត់នៃដំណាក់កាលនេះត្រូវបានបោះពុម្ព។ | The short-expiry stickers of this step were printed. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃនៃដំណាក់កាលនឹងធ្វើឱ្យលក់ក្រោមតម្លៃដើម៖ តម្លៃត្រូវរក្សានៅតម្លៃដើម។ | The step discount would sell below cost: the price is kept at cost. | home |
| ⏳ à relire | ដំណាក់កាលទីបី (ថ្ងៃមុនផុតកំណត់) | Third step (days before expiry) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃដំណាក់កាលទីបី (%) | Third step discount (%) | home |
| ⏳ à relire | ដំណាក់កាលទីបី៖ ថ្ងៃ | Third step: days | home |
| ⏳ à relire | នេះជាកាលបរិច្ឆេទដែលទំនិញមានលេខស៊េរីនេះអាចក្លាយជាគ្រោះថ្នាក់ ហើយមិនត្រូវប្រើប្រាស់ទៀតទេ។ | This is the date on which the goods with this Serial Number may become dangerous and must not be consumed. | home, product_expiry |
| ⏳ à relire | ត្រូវបញ្ជាក់ | To validate | account, home |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីតែមួយ | Unique Lot/Serial Number | home |
| ⏳ à relire | អនុម័តដោយ %(user)s៖ %(price)s ជំនួសឱ្យ %(normal)s (−%(discount)s %%)។ | Validated by %(user)s: %(price)s instead of %(normal)s (−%(discount)s %%). | home |
| ⏳ à relire | តម្លៃតាមតម្លៃដើមនៃបរិមាណដែលបានលក់តាមតម្លៃជិតផុតកំណត់។ | Value at cost of the quantities sold at the short-expiry price. | home |
| ⏳ à relire | នឹងផុតកំណត់មុនលក់អស់ | Would expire unsold | home |
| ⏳ à relire | អ្នកមិនគ្រប់គ្រងឱសថស្ថាននៃ %s ទេ។ | You do not manage the pharmacy of %s. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ (%) | discount (%) | home |
| ⏳ à relire | %(file)s ជារបស់ឯកសារផ្សេង៖ សូមផ្ទុកឯកសារនេះឡើងម្ដងទៀតនៅលើ %(name)s។ | %(file)s belongs to another document: upload the file again on %(name)s. | home |
| ⏳ à relire | %(name)s រួចរាល់ហើយ៖ %(amount)s និងកូដ KHQR ត្រូវបានផ្ញើទៅអ្នកជំងឺ។ | %(name)s is ready: %(amount)s and the KHQR code are sent to the patient. | home |
| ⏳ à relire | %(name)s រួចរាល់ហើយ៖ %(amount)s ត្រូវបង់ពេលប្រគល់។ | %(name)s is ready: %(amount)s to pay at handover. | home |
| ⏳ à relire | %(patient)s មានការបញ្ជាទិញពីចម្ងាយកំពុងដំណើរការ %(count)s រួចហើយ។ | %(patient)s already has %(count)s remote orders under way. | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s ត្រូវបានទុកដាក់ដោយឡែកសម្រាប់ការបញ្ជាទិញពីចម្ងាយ %(orders)s ហើយត្រូវបានលក់នៅទីនេះ៖ សូមរៀបចំការបញ្ជាទិញនោះម្ដងទៀត។ | %(product)s: lot %(lot)s was set aside for remote order %(orders)s and sold here: prepare that order again. | home |
| ⏳ à relire | %s មិនមានការបង់ប្រាក់ KHQR កំពុងរង់ចាំទេ។ | %s has no KHQR payment waiting. | home |
| ⏳ à relire | %s មិនមានរូបថតវេជ្ជបញ្ជាទេ។ | %s has no prescription photo. | home |
| ⏳ à relire | %s ជាសារធាតុញៀន៖ មិនលក់ពីចម្ងាយទេ អ្នកជំងឺត្រូវមកផ្ទាល់។ | %s is a narcotic: never sold remotely, the patient must come in person. | home |
| ⏳ à relire | %s ជាការបញ្ជាទិញដែលត្រូវមកយកនៅឱសថស្ថាន។ | %s is a pick-up order. | home |
| ⏳ à relire | %s បានបង់ប្រាក់រួចហើយ៖ មិនអាចរៀបចំម្តងទៀតបានទេ។ | %s is already paid: it cannot be prepared again. | home |
| ⏳ à relire | %s ត្រូវបានរៀបចំរួចហើយ៖ ឱសថស្ថាន អ្នកជំងឺ របៀបប្រគល់ និងថ្លៃដឹកជញ្ជូន មិនអាចផ្លាស់ប្ដូរបានទៀតទេ។ | %s is already prepared: pharmacy, patient, handover and delivery fee can no longer change. | home |
| ⏳ à relire | %s បានលក់រួចហើយ៖ សូមធ្វើការសងប្រាក់វិញនៅម៉ាស៊ីនគិតលុយ។ | %s is already sold: make a refund at the till. | home |
| ⏳ à relire | %s មិនទាន់បង់ប្រាក់នៅឡើយ៖ សូមទទួលប្រាក់នៅម៉ាស៊ីនគិតលុយ ពេលអ្នកដឹកជញ្ជូនត្រឡប់មកវិញ។ | %s is not paid yet: cash it at the till when the driver comes back. | home |
| ⏳ à relire | %s ត្រូវការវេជ្ជបញ្ជា៖ ឱសថការីត្រូវពិនិត្យរូបថតវេជ្ជបញ្ជា មុននឹងចុច « ការបញ្ជាទិញរួចរាល់ »។ | %s needs a prescription: a pharmacist must check the prescription photo before « Order ready ». | home |
| ⏳ à relire | %s ត្រូវការវេជ្ជបញ្ជា៖ ឱសថការីត្រូវពិនិត្យរូបថតវេជ្ជបញ្ជានៃការបញ្ជាទិញនេះជាមុនសិន។ | %s needs a prescription: a pharmacist must first check the prescription photo of this order. | home |
| ⏳ à relire | %s ត្រូវការវេជ្ជបញ្ជា៖ មិនលក់ពីចម្ងាយទេ។ | %s needs a prescription: not sold remotely. | home |
| ⏳ à relire | រូបថត ឬឯកសារ %s៖ សូមមើលការបញ្ជាទិញ។ | %s photo(s) or document(s): see the order. | home |
| ⏳ à relire |  |  | auth_totp_portal, base, home, hr, hr_attendance, hr_skills, payment, point_of_sale, portal, product, product_expiry, stock |
| ⏳ à relire | ការសន្ទនា Telegram ត្រូវបានសរសេរដោយបូតតែប៉ុណ្ណោះ (លើកលែងតែ « បានរារាំង »)។ | A Telegram conversation is written by the bot only (except « Blocked »). | home |
| ⏳ à relire | សូមបន្ថែមឱសថ រួចចុច « ការបញ្ជាទិញរួចរាល់ »។ | Add the medicines, then press « Order ready ». | home |
| ⏳ à relire | បានបន្ថែមទៅក្នុងការបញ្ជាទិញ %(name)s របស់អ្នក។ | Added to your order %(name)s. | home |
| ⏳ à relire | កំពុងរៀបចំ | Being prepared | home |
| ⏳ à relire | ត្រូវបានរារាំង | Blocked | home |
| ⏳ à relire | បោះបង់ការបញ្ជាទិញពីចម្ងាយ %s ឬ? | Cancel remote order %s? | home |
| ⏳ à relire | បោះបង់ការបញ្ជាទិញ | Cancel the order | home |
| ⏳ à relire | ការបោះបង់ | Cancellation | home |
| ⏳ à relire | បានស្នើឱ្យបោះបង់ | Cancellation proposed | home |
| ⏳ à relire | ស្នើឱ្យបោះបង់ក្រោយ (ថ្ងៃ) | Cancellation proposed after (days) | home |
| ⏳ à relire | មូលហេតុនៃការបោះបង់ | Cancellation reason | home |
| ⏳ à relire | បានបោះបង់ដោយអ្នកជំងឺ | Cancelled by the patient | home |
| ⏳ à relire | ទទួលប្រាក់ (អ្នកដឹកជញ្ជូនត្រឡប់មកវិញ) | Cash in (driver back) | home |
| ⏳ à relire | ឆានែល | Channel | home |
| ⏳ à relire | រូបថតដែលបានពិនិត្យ៖ ឱសថការីពិនិត្យរូបថតវេជ្ជបញ្ជា មុនពេលការបញ្ជាទិញរួចរាល់ វេជ្ជបញ្ជាច្បាប់ដើមត្រូវបង្ហាញពេលប្រគល់ ហើយសារធាតុញៀនមិនលក់ពីចម្ងាយឡើយ។ | Checked photo: a pharmacist checks the prescription photo before the order is ready, the original is shown at handover, narcotics are never sold remotely. | home |
| ⏳ à relire | រូបថតវេជ្ជបញ្ជាដែលបានពិនិត្យ គ្មានសារធាតុញៀន | Checked prescription photo, no narcotics | home |
| ⏳ à relire | ការព្រមានដែលបានបញ្ជាក់ | Checked warnings | home |
| ⏳ à relire | ជម្រើសដែលផ្តល់ដោយបូត Telegram និងនៅលើការបញ្ជាទិញដែលបញ្ចូលដោយបុគ្គលិក។ | Choices offered by the Telegram bot and on the orders entered by the staff. | home |
| ⏳ à relire | ការកក់អ្នកដឹកជញ្ជូន | Courier booking | home |
| ⏳ à relire | សេវាដឹកជញ្ជូន | Courier service | home |
| ⏳ à relire | បង្កើតបូតជាមួយ @BotFather ក្នុង Telegram ហើយបិទភ្ជាប់ token របស់វានៅទីនេះ។ សារត្រូវបានអានរៀងរាល់នាទី។ | Create the bot with @BotFather in Telegram and paste its token here. Messages are read every minute. | home |
| ⏳ à relire | បានដឹកដល់ | Delivered | home, mail |
| ⏳ à relire | ដឹកដោយ | Delivered by | home |
| ⏳ à relire | ការដឹកជញ្ជូន | Deliveries | home, stock |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូន | Delivery address | home, portal |
| ⏳ à relire | ដឹកជញ្ជូនដោយសេវាដឹកជញ្ជូន | Delivery by a courier service | home |
| ⏳ à relire | ដឹកជញ្ជូនតាមសេវាដឹកជញ្ជូន (Grab, Nham24…) | Delivery by courier (Grab, Nham24…) | home |
| ⏳ à relire | ដឹកជញ្ជូនដោយឱសថស្ថាន | Delivery by the pharmacy | home |
| ⏳ à relire | ថ្លៃដឹកជញ្ជូន | Delivery fee | home |
| ⏳ à relire | ផលិតផលថ្លៃដឹកជញ្ជូន | Delivery fee product | home |
| ⏳ à relire | តំបន់ដឹកជញ្ជូន | Delivery zone | home |
| ⏳ à relire | តំបន់ដឹកជញ្ជូន? | Delivery zone? | home |
| ⏳ à relire | តំបន់ដឹកជញ្ជូន | Delivery zones | home |
| ⏳ à relire | តើអ្នកបានឃើញការបង់ប្រាក់ KHQR នេះក្នុងកម្មវិធីធនាគាររបស់ឱសថស្ថានដែរឬទេ? | Did you see this KHQR payment in the banking app of the pharmacy? | home |
| ⏳ à relire | ឯកសារដែលអ្នកជំងឺបានផ្ញើ៖ %s | Document sent by the patient: %s | home |
| ⏳ à relire | ឯកសារ | Documents | home, hr, sale |
| ⏳ à relire | បញ្ចូលដោយបុគ្គលិក | Entered by the staff | home |
| ⏳ à relire | ផ្តល់ដោយ @BotFather ពេលបង្កើតបូតរបស់ឱសថស្ថាន។ ទទេ៖ គ្មានបូត ការបញ្ជាទិញពីចម្ងាយត្រូវបញ្ចូលដោយបុគ្គលិក។ | Given by @BotFather when the bot of the pharmacies is created. Empty: no bot, remote orders are entered by the staff. | home |
| ⏳ à relire | ប្រគល់ | Hand over | home |
| ⏳ à relire | ប្រគល់ឱ្យអ្នកដឹកជញ្ជូន | Hand over to the driver | home |
| ⏳ à relire | បានប្រគល់ | Handed over | home |
| ⏳ à relire | ប្រគល់នៅថ្ងៃ | Handed over on | home |
| ⏳ à relire | ការប្រគល់ | Handover | home |
| ⏳ à relire | វិធីប្រគល់ដែលផ្តល់ជូនអ្នកជំងឺ | Handover offered to the patient | home |
| ⏳ à relire | ម៉ោងចាប់ផ្តើមនៅ | Hour started on | home |
| ⏳ à relire | តើអ្នកចង់ទទួលការបញ្ជាទិញរបស់អ្នកដោយរបៀបណា? | How do you want to receive your order? | home |
| ⏳ à relire | លេខទូរស័ព្ទមិនត្រឹមត្រូវ។ | Invalid phone number. | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ KHQR | KHQR amount | home |
| ⏳ à relire | កូដ KHQR | KHQR code | home |
| ⏳ à relire | ការបង់ប្រាក់ KHQR ត្រូវបានផ្ទៀងផ្ទាត់ដោយ Bakong (%s)។ | KHQR payment checked by Bakong (%s). | home |
| ⏳ à relire | វិធីបង់ប្រាក់ KHQR | KHQR payment method | home |
| ⏳ à relire | ភាសា | Language | base, home |
| ⏳ à relire | សារចុងក្រោយ | Last message | home |
| ⏳ à relire | កំពុងផ្ទុក… | Loading… | home, mail |
| ⏳ à relire | កំណត់ការបញ្ជាទិញថាកំពុងរៀបចំ ហើយជូនដំណឹងដល់អ្នកជំងឺ។ ឱសថត្រូវបន្ថែមនៅម៉ាស៊ីនគិតលុយ។ | Marks the order as being prepared and tells the patient; the medicines are added at the till. | home |
| ⏳ à relire | សារ | Message | home, mail |
| ⏳ à relire | សារជាភាសារបស់អ្នកជំងឺ… | Message in the language of the patient… | home |
| ⏳ à relire | សារទៅអ្នកជំងឺ | Message to the patient | home |
| ⏳ à relire | សាររបស់ការសន្ទនាដែលត្រូវបានរារាំងមិនត្រូវបានយកមកពិចារណាទេ។ | Messages of a blocked conversation are ignored. | home |
| ⏳ à relire | សារក្នុងម៉ោងនេះ | Messages this hour | home |
| ⏳ à relire | ការបញ្ជាទិញថ្មី %(name)s សម្រាប់ %(pharmacy)s (%(handover)s)។ ផ្ញើ /start ដើម្បីប្តូរជម្រើសទាំងនេះ។ | New order %(name)s for %(pharmacy)s (%(handover)s). Send /start to change these choices. | home |
| ⏳ à relire | គ្មានឱសថតាមវេជ្ជបញ្ជា | No prescription-only medicines | home |
| ⏳ à relire | គ្មានការបញ្ជាទិញពីចម្ងាយកំពុងដំណើរការ | No remote order under way | home |
| ⏳ à relire | គ្មានការបញ្ជាទិញពីចម្ងាយកំពុងដំណើរការទេ។ | No remote order under way. | home |
| ⏳ à relire | គ្មានអត្ថបទ៖ សូមមើលរូបថត។ | No text: see the photos. | home |
| ⏳ à relire | មិនបានបន្ថែម | Not added | home |
| ⏳ à relire | ការសន្ទនាមួយសម្រាប់ការជជែក Telegram មួយ។ | One conversation per Telegram chat. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចពិនិត្យវេជ្ជបញ្ជាបាន។ | Only a pharmacist can check a prescription. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចបញ្ជាក់ការបង់ប្រាក់បាន។ | Only a pharmacist can confirm a payment. | home |
| ⏳ à relire | ទទួលយកតែរូបថត និងឯកសារ PDF ដែលមានទំហំមិនលើសពី 10 MB ប៉ុណ្ណោះ។ | Only photos and PDF files of 10 MB at most are accepted. | home |
| ⏳ à relire | ការបញ្ជាទិញ | Order | home, loyalty |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s ត្រូវបានប្រគល់ហើយ។ សូមឱ្យឆាប់បានជាសះស្បើយ! | Order %(name)s handed over. Get well soon! | home |
| ⏳ à relire | ការបញ្ជាទិញរួចរាល់ | Order ready | home |
| ⏳ à relire | ការបញ្ជាទិញដែលអ្នកជំងឺផ្ញើទៅបូត Telegram របស់ឱសថស្ថាន ឬបញ្ចូលនៅទីនេះសម្រាប់ការបញ្ជាទិញដែលទទួលបានតាម ទូរស័ព្ទ Facebook ឬ WhatsApp។ ពួកវាត្រូវរៀបចំនៅម៉ាស៊ីនគិតលុយ។ | Orders sent by patients to the Telegram bot of the pharmacies, or entered here for orders received by phone, Facebook or WhatsApp. They are prepared at the till. | home |
| ⏳ à relire | កំពុងដឹកជញ្ជូន | Out for delivery | home |
| ⏳ à relire | បានបង់ %(amount)s តាម KHQR៖ សូមសងប្រាក់ឱ្យអ្នកជំងឺវិញពីកម្មវិធីធនាគារ។ | Paid %(amount)s by KHQR: refund the patient from the banking app. | home |
| ⏳ à relire | បានបង់តាម KHQR | Paid by KHQR | home |
| ⏳ à relire | បានបង់នៅថ្ងៃ | Paid on | account, home |
| ⏳ à relire | អ្នកជំងឺ | Patient | home |
| ⏳ à relire | បានទទួលការបង់ប្រាក់សម្រាប់ %(name)s សូមអរគុណ។ យើងនឹងដឹកជូនឆាប់ៗនេះ។ | Payment received for %(name)s, thank you. We will deliver it soon. | home |
| ⏳ à relire | បានទទួលការបង់ប្រាក់សម្រាប់ %(name)s សូមអរគុណ។ ការបញ្ជាទិញរបស់អ្នកកំពុងរង់ចាំអ្នកនៅ %(pharmacy)s។ | Payment received for %(name)s, thank you. Your order is waiting for you at %(pharmacy)s. | home |
| ⏳ à relire | លេខទូរស័ព្ទ | Phone number | home |
| ⏳ à relire | រូបថត និងឯកសារ | Photos and documents | home |
| ⏳ à relire | មកយកផ្ទាល់ | Pick-up | home |
| ⏳ à relire | មកយកផ្ទាល់នៅឱសថស្ថាន | Pick-up at the pharmacy | home |
| ⏳ à relire | សូមចែករំលែកលេខទូរស័ព្ទផ្ទាល់ខ្លួនរបស់អ្នក ដោយប្រើប៊ូតុងខាងក្រោម។ | Please share your own phone number with the button below. | home |
| ⏳ à relire | សូមចែករំលែកលេខទូរស័ព្ទរបស់អ្នក ដោយប្រើប៊ូតុងខាងក្រោម ដើម្បីឱ្យឱសថស្ថានអាចរកឃើញកំណត់ត្រាអ្នកជំងឺរបស់អ្នក និងហៅទូរស័ព្ទទៅអ្នកបើចាំបាច់។ | Please share your phone number with the button below, so that the pharmacy can find your patient record and call you if needed. | home |
| ⏳ à relire | សូមបង្ហាញវេជ្ជបញ្ជាច្បាប់ដើម ពេលអ្នកទទួលឱសថ។ | Please show the original prescription when you receive the medicines. | home |
| ⏳ à relire | របៀបប្រើ | Posology | home |
| ⏳ à relire | ការរៀបចំ | Preparation | home, point_of_sale |
| ⏳ à relire | រៀបចំ | Prepare | home |
| ⏳ à relire | រៀបចំ %(order)s ម្ដងទៀត៖ ឡូត៍ %(lot)s ត្រូវបានលក់ | Prepare %(order)s again: lot %(lot)s sold | home |
| ⏳ à relire | រៀបចំ %s | Prepare %s | home |
| ⏳ à relire | រៀបចំម្តងទៀត | Prepare again | home |
| ⏳ à relire | រៀបចំនៅម៉ាស៊ីនគិតលុយ | Prepare at the till | home |
| ⏳ à relire | រៀបចំដោយ | Prepared by | home |
| ⏳ à relire | បន្ទាត់ដែលបានរៀបចំ | Prepared lines | home |
| ⏳ à relire | វេជ្ជបញ្ជាបានពិនិត្យ | Prescription checked | home |
| ⏳ à relire | វេជ្ជបញ្ជាពិនិត្យដោយ | Prescription checked by | home |
| ⏳ à relire | វេជ្ជបញ្ជាមិនទាន់បានពិនិត្យ (ការិយាល័យ ឱសថការី) | Prescription not checked yet (back office, pharmacist) | home |
| ⏳ à relire | រូបថតវេជ្ជបញ្ជា និងឯកសារផ្សេងទៀតដែលអ្នកជំងឺបានផ្ញើ។ | Prescription photos and other documents sent by the patient. | home |
| ⏳ à relire | ឱសថតាមវេជ្ជបញ្ជា | Prescription-only medicines | home |
| ⏳ à relire | ឱសថតាមវេជ្ជបញ្ជាដែលបញ្ជាទិញពីចម្ងាយ | Prescription-only medicines ordered remotely | home |
| ⏳ à relire | រួចរាល់ | Ready | home, stock |
| ⏳ à relire | រួចរាល់ %s ថ្ងៃហើយ តែមិនទាន់មកយក។ | Ready for %s days and not collected. | home |
| ⏳ à relire | រួចរាល់នៅថ្ងៃ | Ready on | home |
| ⏳ à relire | ការបញ្ជាទិញរួចរាល់ដែលមិនទាន់មកយក៖ អ្នកជំងឺត្រូវបានរំលឹក បន្ទាប់មកការបោះបង់ត្រូវបានស្នើទៅឱសថការីទទួលខុសត្រូវ។ | Ready orders not collected: the patient is reminded, then cancellation is proposed to the responsible pharmacist. | home |
| ⏳ à relire | ធ្វើឱ្យថ្មី | Refresh | base_geolocalize, home |
| ⏳ à relire | សងប្រាក់ KHQR នៃ %s វិញ | Refund the KHQR payment of %s | home |
| ⏳ à relire | រំលឹកក្រោយ (ថ្ងៃ) | Reminder after (days) | home |
| ⏳ à relire | ការរំលឹកបានផ្ញើនៅថ្ងៃ | Reminder sent on | home |
| ⏳ à relire | ការរំលឹក | Reminders | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ | Remote order | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ %(name)s ស្ថិតក្នុងស្ថានភាព « %(state)s »៖ មិនអាចធ្វើជំហាននេះបានទេ។ | Remote order %(name)s is %(state)s: this step is not possible. | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ %(name)s៖ ឱសថដែលបានរៀបចំ មិនមាននៅលើវិក្កយបត្រលក់៖ %(products)s។ | Remote order %(name)s: prepared medicines missing from the ticket: %(products)s. | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ %(name)s៖ សរុបនៃវិក្កយបត្រលក់ %(total)s តិចជាងចំនួនដែលបានរៀបចំ %(amount)s។ | Remote order %(name)s: ticket total %(total)s below the prepared amount %(amount)s. | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ (ម៉ាស៊ីនគិតលុយ) | Remote order (till) | home |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញពីចម្ងាយ | Remote order line | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ | Remote orders | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយមិនទាន់បើកនៅឡើយទេ។ សូមទូរស័ព្ទទៅឱសថស្ថាន។ | Remote orders are not open yet. Please call the pharmacy. | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ៖ សារ Telegram និងការបង់ប្រាក់ KHQR | Remote orders: Telegram messages and KHQR payments | home |
| ⏳ à relire | ការបញ្ជាទិញពីចម្ងាយ៖ ការរំលឹក | Remote orders: reminders | home |
| ⏳ à relire | ស្នើសុំ | Request | home |
| ⏳ à relire | ការលក់ %(sale)s បានយកឡូត៍ %(lot)s នៃ %(product)s ដែលទុកដាក់ដោយឡែកសម្រាប់ការបញ្ជាទិញនេះ។ | Sale %(sale)s took lot %(lot)s of %(product)s set aside for this order. | home |
| ⏳ à relire | ច្បាប់ដូចនៅបញ្ជរ | Same rules as at the counter | home |
| ⏳ à relire | រក្សាទុកការរៀបចំនៃ %s ហើយផ្ញើចំនួនទឹកប្រាក់ទៅអ្នកជំងឺឬ? | Save the preparation of %s and send the amount to the patient? | home |
| ⏳ à relire | ផ្ញើ | Send | account, home, mail, portal, sale |
| ⏳ à relire | សូមផ្ញើអាសយដ្ឋានដឹកជញ្ជូនរបស់អ្នក (អត្ថបទ) ឬចែករំលែកទីតាំងរបស់អ្នក។ | Send your delivery address (text), or share your location. | home |
| ⏳ à relire | សូមផ្ញើការបញ្ជាទិញរបស់អ្នក៖ ឱសថដែលអ្នកត្រូវការ (អត្ថបទ) និង/ឬរូបថតវេជ្ជបញ្ជារបស់អ្នក។ ឱសថស្ថាននឹងឆ្លើយតបនៅទីនេះ។ | Send your order: the medicines you need (text) and/or a photo of your prescription. The pharmacy answers here. | home |
| ⏳ à relire | ផ្ញើទៅអ្នកជំងឺតាម Telegram | Sent to the patient by Telegram | home |
| ⏳ à relire | ផ្ញើទៅអ្នកជំងឺតាម Telegram ឬកត់ទុកលើការបញ្ជាទិញ ដើម្បីឱ្យអ្នកប្រាប់គាត់ដោយខ្លួនឯង។ | Sent to the patient by Telegram, or noted on the order to tell them yourself. | home |
| ⏳ à relire | សេវា និងលេខកក់ (Grab, Nham24…)។ | Service and booking number (Grab, Nham24…). | home |
| ⏳ à relire | មានប័ណ្ណអ្នកជំងឺច្រើនដែលមានលេខទូរស័ព្ទនេះ៖ សូមពិនិត្យថា %s ជាអ្នកជំងឺត្រឹមត្រូវ។ | Several patient records have this phone number: check that %s is the right patient. | home |
| ⏳ à relire | ចែករំលែកលេខទូរស័ព្ទរបស់ខ្ញុំ | Share my phone number | home |
| ⏳ à relire | បង្ហាញដល់អ្នកជំងឺ ឧ. « ក្រុងកំពត », « រហូតដល់ 5 គីឡូម៉ែត្រ »។ | Shown to the patient, e.g. « Kampot town », « Up to 5 km ». | home |
| ⏳ à relire | បូត Telegram | Telegram bot | home |
| ⏳ à relire | Token របស់បូត Telegram | Telegram bot token | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅ Telegram បានទេ៖ %s | Telegram cannot be reached: %s | home |
| ⏳ à relire | ការជជែក Telegram | Telegram chat | home |
| ⏳ à relire | ការសន្ទនា Telegram | Telegram conversations | home |
| ⏳ à relire | ឈ្មោះ Telegram | Telegram name | home |
| ⏳ à relire | Telegram បានបដិសេធ %(method)s៖ %(message)s | Telegram refused %(method)s: %(message)s | home |
| ⏳ à relire | វិធីបង់ប្រាក់ KHQR នៃការបញ្ជាទិញនេះមិនមាននៅលើម៉ាស៊ីនគិតលុយនេះទេ៖ សូមបន្ថែមការបង់ប្រាក់ដោយដៃ។ | The KHQR payment method of this order is not on this till: add the payment by hand. | home |
| ⏳ à relire | តំបន់ដឹកជញ្ជូន %s ជារបស់ឱសថស្ថានផ្សេង។ | The delivery zone %s belongs to another pharmacy. | home |
| ⏳ à relire | អ្នកជំងឺនឹងត្រូវបានប្រាប់ពីមូលហេតុនៃការបោះបង់។ | The patient is told the reason of the cancellation. | home |
| ⏳ à relire | វិក្កយបត្រទទេ។ | The ticket is empty. | home |
| ⏳ à relire | វិក្កយបត្រទទេ៖ សូមបន្ថែមឱសថនៃការបញ្ជាទិញជាមុនសិន។ | The ticket is empty: add the medicines of the order first. | home |
| ⏳ à relire | បន្ទាត់ទាំងនេះមិនអាចបន្ថែមបានទេ (ឡូត៍បានលក់ ឬផុតកំណត់ក្រោយការរៀបចំ?)៖ %s | These lines could not be added (lot sold or expired since the preparation?): %s | home |
| ⏳ à relire | វិធីប្រគល់នេះមិនត្រូវបានផ្តល់ជូនទេ៖ សូមមើល ឱសថស្ថាន › ការកំណត់ › ការបញ្ជាទិញពីចម្ងាយ។ | This handover is not offered: see Pharmacies › Settings › Remote orders. | home |
| ⏳ à relire | ត្រូវប្រាប់អ្នកជំងឺ (ទូរស័ព្ទ សារ) | To tell the patient (phone, message) | home |
| ⏳ à relire | សារច្រើនពេក៖ សូមរង់ចាំបន្តិច ឱសថស្ថាននឹងឆ្លើយតបអ្នក។ | Too many messages: please wait a little, the pharmacy will answer you. | home |
| ⏳ à relire | មិនបានធីក៖ ការបង់ប្រាក់ត្រូវបានបញ្ជាក់ដោយបុគ្គលិកតាមកម្មវិធីធនាគារ (ផ្ទៀងផ្ទាត់ម្តងទៀតនៅពេលយប់)។ | Unchecked: payment confirmed by the staff from the banking app (checked again at night). | home |
| ⏳ à relire | កំពុងដំណើរការ | Under way | home |
| ⏳ à relire | តម្លៃឯកតា | Unit price | home |
| ⏳ à relire | កំពុងរង់ចាំការបង់ប្រាក់ | Waiting for payment | home |
| ⏳ à relire | យើងបានទទួលការបញ្ជាទិញ %(name)s របស់អ្នកហើយ។ ឱសថការីនឹងរៀបចំវា។ | We have received your order %(name)s. A pharmacist will prepare it. | home |
| ⏳ à relire | អ្វីដែលអ្នកជំងឺស្នើសុំ តាមពាក្យរបស់គាត់។ | What the patient asks for, in their words. | home |
| ⏳ à relire | ឱសថស្ថានមួយណា? | Which pharmacy? | home |
| ⏳ à relire | អ្នកមានការបញ្ជាទិញកំពុងដំណើរការ %s រួចហើយ៖ សូមរង់ចាំរហូតដល់វារួចរាល់។ | You already have %s orders under way: please wait until they are ready. | home |
| ⏳ à relire | អ្នកមិនមានការបញ្ជាទិញកំពុងដំណើរការទេ។ | You have no order under way. | home |
| ⏳ à relire | ថ្ងៃនេះអ្នកបានផ្ញើឯកសារច្រើនហើយ៖ សូមរង់ចាំដល់ថ្ងៃស្អែក ឬទូរស័ព្ទទៅឱសថស្ថាន។ | You have sent many files today: please wait until tomorrow, or call the pharmacy. | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នកត្រូវបានបោះបង់។ %(reason)s | Your order %(name)s has been cancelled. %(reason)s | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នកកំពុងត្រូវបានរៀបចំ។ | Your order %(name)s is being prepared. | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នកកំពុងដឹកមក។ | Your order %(name)s is on its way. | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នករួចរាល់ហើយ៖ %(lines)s សរុប៖ %(amount)s ត្រូវបង់ %(handover)s។ | Your order %(name)s is ready: %(lines)s Total: %(amount)s, to pay at %(handover)s. | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នករួចរាល់ហើយ៖ %(lines)s សរុប៖ %(amount)s។ សូមបង់ប្រាក់ដោយស្កេនកូដ KHQR ខាងក្រោម (កម្មវិធីធនាគារកម្ពុជាណាមួយក៏បាន) ឬបង់ %(handover)s។ | Your order %(name)s is ready: %(lines)s Total: %(amount)s. Pay with the KHQR code below (any Cambodian banking app), or at %(handover)s. | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s របស់អ្នកនៅតែរង់ចាំអ្នកនៅ %(pharmacy)s។ | Your order %(name)s is still waiting for you at %(pharmacy)s. | home |
| ⏳ à relire | ការបញ្ជាទិញ %s របស់អ្នកកំពុងត្រូវបានរៀបចំហើយ៖ សូមទូរស័ព្ទទៅឱសថស្ថានដើម្បីបោះបង់។ | Your order %s is already being prepared: call the pharmacy to cancel it. | home |
| ⏳ à relire | ការបញ្ជាទិញ %s របស់អ្នកត្រូវបានបោះបង់។ | Your order %s is cancelled. | home |
| ⏳ à relire | តំបន់ | Zone | home |
| ⏳ à relire | ពេលដឹកដល់ | delivery | home |
| ⏳ à relire | នៅឱសថស្ថាន (មកយកផ្ទាល់) | the pharmacy (pick-up) | home |
| ⏳ à relire | ភាសាខ្មែរ | ភាសាខ្មែរ | home |
| ⏳ à relire | %(employee)s មិនធ្វើការនៅ %(pharmacy)s ទេ។ | %(employee)s does not work in %(pharmacy)s. | home |
| ⏳ à relire | %s មានវេនរួចហើយនៅម៉ោងនោះ។ | %s already has a shift at that time. | home |
| ⏳ à relire | បានកត់ត្រាការមកដល់របស់ %s។ | %s checked in. | home |
| ⏳ à relire | បានកត់ត្រាការចេញរបស់ %s។ | %s checked out. | home |
| ⏳ à relire | %s មិនទាន់បានចុះវត្តមានទេ។ ចុះវត្តមានឥឡូវនេះ? | %s is not checked in. Check in now? | home |
| ⏳ à relire | %s ត្រូវការឱសថការី ហើយគ្មានឱសថការីណាម្នាក់នៃឱសថស្ថានបានចុះវត្តមានទេ។ | %s needs a pharmacist, and no pharmacist of the pharmacy is checked in. | home |
| ⏳ à relire | %s ត្រូវការឱសថការី ហើយគ្មានឱសថការីណាម្នាក់នៃឱសថស្ថានបានចុះវត្តមានទេ។ ឱសថការីត្រូវចុះវត្តមាន (សកម្មភាព › វត្តមាន ឬម៉ាស៊ីនចុះវត្តមាន)។ | %s needs a pharmacist, and no pharmacist of the pharmacy is checked in. A pharmacist must check in (Actions › Attendance, or the attendance kiosk). | home |
| ⏳ à relire | %s រយៈពេលគ្មានឱសថការី ក្នុង 7 ថ្ងៃចុងក្រោយ | %s period(s) without a pharmacist in the last 7 days | home |
| ⏳ à relire | បានចម្លងវេនចំនួន %s។ | %s shift(s) copied. | home |
| ⏳ à relire | %s ត្រូវបានរំលង៖ បុគ្គលិកមានវេនរួចហើយនៅម៉ោងនោះ។ | %s skipped: the employee already has a shift at that time. | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងឱសថស្ថានអាចអនុញ្ញាតការលក់នេះ ហើយវានឹងត្រូវបានរាយការណ៍។ | A pharmacies manager can allow this sale; it will be reported. | home |
| ⏳ à relire | មានឱសថការីតាមផែនការពេញម៉ោងបើកទាំងអស់នៃសប្តាហ៍។ | A pharmacist is planned during all the opening hours of the week. | home |
| ⏳ à relire | វេនមួយចាប់ផ្តើម និងបញ្ចប់នៅថ្ងៃតែមួយ ហើយម៉ោងបញ្ចប់នៅក្រោយម៉ោងចាប់ផ្តើម។ | A shift starts and ends on the same day, the end after the start. | home |
| ⏳ à relire | បេឡាមួយនៃ %(pharmacy)s កំពុងបើក ហើយគ្មានឱសថការីចុះវត្តមានទេ (តាំងពី %(time)s)។ ឱសថដែលត្រូវការឱសថការីត្រូវបានរារាំងនៅបេឡា។ | A till of %(pharmacy)s is open and no pharmacist is checked in (since %(time)s). Medicines that need a pharmacist are blocked at the till. | home |
| ⏳ à relire | អនុញ្ញាត | Allow | home |
| ⏳ à relire | អនុញ្ញាតដោយអ្នកគ្រប់គ្រង | Allowed by the manager | home |
| ⏳ à relire | អនុញ្ញាតដោយគ្មានឱសថការីដោយ | Allowed without a pharmacist by | home |
| ⏳ à relire | បានចុះវត្តមានរួចហើយ។ | Already checked in. | home |
| ⏳ à relire | បានកត់ត្រាការចេញរួចហើយ។ | Already checked out. | home |
| ⏳ à relire | ថ្ងៃណាមួយនៃខែ។ | Any day of the month. | home |
| ⏳ à relire | ការមកដល់យឺតជាង 10 នាទីបន្ទាប់ពីការចាប់ផ្តើមវេនតាមផែនការ។ | Arrivals more than 10 minutes after the start of the planned shift. | home |
| ⏳ à relire | វត្តមាន | Attendance | home, hr_attendance |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាន | Attendance kiosk | home |
| ⏳ à relire | វត្តមាន | Attendances | home, hr_attendance |
| ⏳ à relire | វត្តមានគ្មានម៉ោងចេញ | Attendances without check-out | home |
| ⏳ à relire | សាខានៃក្រុមហ៊ុនដែលដំណើរការឱសថស្ថាននេះ។ បង្កើតជាមួយឱសថស្ថាន។ | Branch of the company that runs this pharmacy. Created with the pharmacy. | home |
| ⏳ à relire | អាចអនុម័តវេជ្ជបញ្ជា និងការលើកលែងនៃការផ្តល់ឱសថនៅបេឡាដោយប្រើលេខ PIN របស់ខ្លួន។ | Can approve prescriptions and dispensing exceptions at the till with their PIN. | home |
| ⏳ à relire | ចុះវត្តមានចូល | Check in | home, hr_attendance |
| ⏳ à relire | ចុះវត្តមានចេញ | Check out | home, hr_attendance |
| ⏳ à relire | ការចេញដែលភ្លេច ឬបិទដោយស្វ័យប្រវត្តិ៖ ត្រូវកែមុនពេលបើកប្រាក់ខែ។ | Check-outs forgotten or closed automatically: to correct before the payroll. | home |
| ⏳ à relire | ពិនិត្យរៀងរាល់ 15 នាទី៖ បេឡាបើក ខណៈគ្មានឱសថការីនៃឱសថស្ថានចុះវត្តមាន។ | Checked every 15 minutes: a till open while no pharmacist of the pharmacy is checked in. | home |
| ⏳ à relire | បានចុះវត្តមាន | Checked in | home |
| ⏳ à relire | ចុះវត្តមានដោយលេខកូដរបស់បុគ្គលិក | Checked in with the employee's code | home |
| ⏳ à relire | សូមជ្រើសរើសសប្តាហ៍ពីរផ្សេងគ្នា។ | Choose two different weeks. | home |
| ⏳ à relire | ចម្លង | Copy | auth_totp_portal, home, purchase, sale |
| ⏳ à relire | ចម្លងសប្តាហ៍មួយ | Copy a week | home |
| ⏳ à relire | ចម្លងវេនរបស់សប្តាហ៍មួយ | Copy a week of shifts | home |
| ⏳ à relire | ចម្លងសប្តាហ៍មួយទៅសប្តាហ៍បន្ទាប់ដោយ « ចម្លងសប្តាហ៍មួយ » រួចពិនិត្យថាមានឱសថការីតាមផែនការពេញម៉ោងបើក ដោយ « ការគ្របដណ្តប់ដោយឱសថការី »។ | Copy a week to the next one with « Copy a week », then check that a pharmacist is planned during all the opening hours with « Pharmacist coverage ». | home |
| ⏳ à relire | ចម្លងសប្តាហ៍នៃ | Copy the week of | home |
| ⏳ à relire | មានកាលបរិច្ឆេទ %(time)s នៅពេលមានឱសថការីចុះវត្តមាន ប៉ុន្តែបានទទួលនៅពេលក្រោយ នៅពេលគ្មានឱសថការីណាម្នាក់ចុះវត្តមាន៖ បានលក់ពេលគ្មានអ៊ីនធឺណិត ឬដាក់កាលបរិច្ឆេទថយក្រោយ ត្រូវបញ្ជាក់ (%(products)s)។ | Dated %(time)s, when a pharmacist was checked in, but received later when none was: sold offline or backdated, to confirm (%(products)s). | home |
| ⏳ à relire | ថ្ងៃធ្វើការ | Days worked | home |
| ⏳ à relire | បុគ្គលិក | Employees | home, hr |
| ⏳ à relire | ទទេ៖ នៅតែគ្មានឱសថការី។ | Empty: still without a pharmacist. | home |
| ⏳ à relire | ម៉ោងបន្ថែម | Extra hours | home, hr_attendance |
| ⏳ à relire | ផ្អែកលើវត្តមាន និងវេនប្រចាំខែ។ មិនគណនាប្រាក់ខែទេ (Odoo Payroll ជាកម្មវិធី Enterprise)៖ សូមផ្តល់របាយការណ៍នេះទៅអ្នកបើកប្រាក់ខែ។ | From the attendances and the shifts of the month. No payroll is computed (Odoo Payroll is an Enterprise app): give this statement to whoever pays the salaries. | home |
| ⏳ à relire | ម៉ោង | Hours | base, home, uom |
| ⏳ à relire | ម៉ោងតាមផែនការ | Hours planned | home |
| ⏳ à relire | របាយការណ៍ម៉ោងធ្វើការ | Hours statement | home |
| ⏳ à relire | ម៉ោងធ្វើការ | Hours worked | home |
| ⏳ à relire | នៅក្នុងឱសថស្ថាន សូមចុះវត្តមាននៅម៉ាស៊ីនចុះវត្តមាន ឬនៅម៉ាស៊ីនគិតលុយ។ | In a pharmacy, check in at the attendance kiosk or at the till. | home |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមានត្រូវបានរារាំងរហូតដល់ | Kiosk blocked until | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពចុងក្រោយដោយ | Last Updated by | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពចុងក្រោយនៅ | Last Updated on | home |
| ⏳ à relire | មកយឺត | Late arrivals | home |
| ⏳ à relire | ធ្វើនៅម៉ាស៊ីនចុះវត្តមាន ឬនៅម៉ាស៊ីនគិតលុយ ដោយលេខកូដផ្ទៀងផ្ទាត់របស់បុគ្គលិក។ មានតែវត្តមានទាំងនេះទេ ដែលធ្វើឱ្យឱសថការីមានវត្តមានសម្រាប់ម៉ាស៊ីនគិតលុយ។ វត្តមានដែលបញ្ចូល ឬកែដោយដៃ រាប់សម្រាប់ម៉ោងធ្វើការ។ | Made at the attendance kiosk or at the till with the employee's validation code. Only these attendances make a pharmacist present for the till; attendances entered or changed by hand count for the hours. | home |
| ⏳ à relire | អ្នកគ្រប់គ្រង (បេឡា) | Manager (till) | home |
| ⏳ à relire | ការអនុញ្ញាតរបស់អ្នកគ្រប់គ្រងត្រូវបានផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេ | Manager approval checked by the server | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការអនុញ្ញាតរបស់អ្នកគ្រប់គ្រង | Manager approval token | home |
| ⏳ à relire | លេខ PIN បេឡារបស់អ្នកគ្រប់គ្រង | Manager's till PIN | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់អ្នកគ្រប់គ្រង | Manager's validation code | home |
| ⏳ à relire | នាទីយឺត | Minutes late | home |
| ⏳ à relire | ម៉ោងប្រចាំខែរបស់បុគ្គលិក | Monthly hours of an employee | home |
| ⏳ à relire | របាយការណ៍ម៉ោងធ្វើការប្រចាំខែ | Monthly hours statement | home |
| ⏳ à relire | គ្មានឱសថការី | No pharmacist | home |
| ⏳ à relire | គ្មានឱសថការីចុះវត្តមាន | No pharmacist checked in | home |
| ⏳ à relire | គ្មានបេឡាណាបើកដោយគ្មានឱសថការីចុះវត្តមានទេ។ | No till was open without a pharmacist checked in. | home |
| ⏳ à relire | មិនទាន់ចុះវត្តមាន | Not checked in | home |
| ⏳ à relire | គ្មានការពន្យល់ | Not explained | home |
| ⏳ à relire | កំណត់ចំណាំ | Notes | home |
| ⏳ à relire | គ្មានអ៊ីនធឺណិត៖ សូមចុះវត្តមាននៅម៉ាស៊ីនចុះវត្តមាននៃឱសថស្ថាន។ | Offline: check in at the attendance kiosk of the pharmacy. | home |
| ⏳ à relire | កំពុងបន្ត | Ongoing | home, point_of_sale |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលរៀបចំវេន។ | Only a pharmacies manager plans the shifts. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលអានរបាយការណ៍ម៉ោងធ្វើការ។ | Only a pharmacies manager reads the hours statement. | home |
| ⏳ à relire | មានតែអ្នកប្រើបេឡាទេដែលអាចធ្វើបាន។ | Only till users can do this. | home |
| ⏳ à relire | បើកដោយគ្មានឱសថការីចុះវត្តមាន | Open without a pharmacist checked in | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការី | Opening hours without a pharmacist | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការីនៅសប្តាហ៍ក្រោយ | Opening hours without a pharmacist next week | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការីតាមផែនការ | Opening hours without a pharmacist planned | home |
| ⏳ à relire | រយៈពេលគ្មានឱសថការី | Periods without a pharmacist | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងឱសថស្ថាន | Pharmacies manager | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងឱសថស្ថានដែលបានអនុញ្ញាតដោយលេខកូដផ្ទៀងផ្ទាត់របស់ខ្លួន នូវការលក់ឱសថដែលត្រូវការឱសថការី ខណៈគ្មានឱសថការីណាចុះវត្តមាន។ | Pharmacies manager who allowed, with their validation code, this sale of medicines that need a pharmacist while none was checked in. | home |
| ⏳ à relire | ឱសថស្ថាន៖ ម៉ោងបើកដោយគ្មានឱសថការីនៅសប្តាហ៍ក្រោយ | Pharmacies: next week's opening hours without a pharmacist | home |
| ⏳ à relire | ឱសថស្ថាន៖ បេឡាបើកដោយគ្មានឱសថការី | Pharmacies: tills open without a pharmacist | home |
| ⏳ à relire | ការគ្របដណ្តប់ដោយឱសថការី | Pharmacist coverage | home |
| ⏳ à relire | ការគ្របដណ្តប់ដោយឱសថការីនៃសប្តាហ៍មួយ | Pharmacist coverage of a week | home |
| ⏳ à relire | ឱសថការី | Pharmacists | home |
| ⏳ à relire | ឱសថស្ថានបើកដោយគ្មានឱសថការី | Pharmacy open without a pharmacist | home |
| ⏳ à relire | រៀបចំថាអ្នកណាធ្វើការពេលណា តាមឱសថស្ថាននីមួយៗ។ | Plan who works when, pharmacy by pharmacy. | home |
| ⏳ à relire | វេនតាមផែនការដែលមិនបានធ្វើ | Planned shifts not worked | home |
| ⏳ à relire | ការបញ្ជាទិញនៃចំណុចលក់ | Point of Sale Orders | home |
| ⏳ à relire | បោះពុម្ព (PDF) | Print (PDF) | home |
| ⏳ à relire | បុគ្គលិកសាធារណៈ | Public Employee | home |
| ⏳ à relire | មូលហេតុ (គ្មានឱសថការី) | Reason (no pharmacist) | home |
| ⏳ à relire | សូមកំណត់ម៉ោងបើករបស់ឱសថស្ថានជាមុនសិន (ទម្រង់ឱសថស្ថាន ម៉ោងបើក)។ | Set the opening hours of the pharmacy first (pharmacy form, Opening hours). | home |
| ⏳ à relire | វេន | Shift | home |
| ⏳ à relire | វេន | Shifts | home |
| ⏳ à relire | បានលក់ដោយគ្មានឱសថការីចុះវត្តមាន អនុញ្ញាតដោយ %(manager)s (%(reason)s)៖ %(products)s។ | Sold without a pharmacist checked in, allowed by %(manager)s (%(reason)s): %(products)s. | home |
| ⏳ à relire | បានលក់ដោយគ្មានឱសថការីចុះវត្តមាន អនុញ្ញាតដោយ %(manager)s ដោយម៉ាស៊ីនមេមិនបានផ្ទៀងផ្ទាត់លេខកូដរបស់គាត់ (គ្មានអ៊ីនធឺណិត)៖ %(products)s។ | Sold without a pharmacist checked in, allowed by %(manager)s without the server checking their validation code (offline): %(products)s. | home |
| ⏳ à relire | បានលក់ដោយគ្មានឱសថការីចុះវត្តមាន៖ %s។ | Sold without a pharmacist checked in: %s. | home |
| ⏳ à relire | ចាប់ផ្តើម | Start | home |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាននៃឱសថស្ថានតែងតែសួរលេខ PIN របស់បុគ្គលិក។ | The attendance kiosk of a pharmacy always asks for the employee's validation code. | home |
| ⏳ à relire | វេននៃសប្តាហ៍ទីមួយត្រូវបានចម្លងទៅថ្ងៃដូចគ្នានៃសប្តាហ៍ទីពីរ ហើយវេនដែលជាន់វេនផ្សេងទៀតរបស់បុគ្គលិកត្រូវបានរំលង។ | The shifts of the first week are copied to the same days of the second one; a shift that would overlap another shift of the employee is skipped. | home |
| ⏳ à relire | អ្នកប្រើរបស់បុគ្គលិកនេះជាអ្នកគ្រប់គ្រងឱសថស្ថាន៖ គាត់អាចអនុញ្ញាតដោយលេខកូដផ្ទៀងផ្ទាត់ នូវការលក់ដែលត្រូវការឱសថការី នៅពេលគ្មានឱសថការីចុះវត្តមាន។ | The user of this employee is a pharmacies manager: they can allow, with their validation code, a sale that needs a pharmacist when none is checked in. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនអាចអនុញ្ញាតការលក់ដោយគ្មានឱសថការីបានទេ។ | This employee cannot allow a sale without a pharmacist. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនធ្វើការនៅឱសថស្ថាននេះទេ។ | This employee does not work in this pharmacy. | home |
| ⏳ à relire | បុគ្គលិកនេះគ្មានលេខកូដផ្ទៀងផ្ទាត់ទេ៖ សូមចុះវត្តមាននៅម៉ាស៊ីនចុះវត្តមាន។ | This employee has no validation code: check in at the attendance kiosk. | home |
| ⏳ à relire | បេឡានេះមិនមែនជាបេឡារបស់ឱសថស្ថានទេ។ | This till is not a pharmacy till. | home |
| ⏳ à relire | បេឡា %s | Till %s | home |
| ⏳ à relire | ទៅសប្តាហ៍នៃ | To the week of | home |
| ⏳ à relire | លេខកូដខុសច្រើនពេក៖ បុគ្គលិកនេះត្រូវបានរារាំងរយៈពេល 15 នាទី។ | Too many wrong codes: this employee is blocked for 15 minutes. | home |
| ⏳ à relire | សកម្មភាពវត្តមានមិនស្គាល់។ | Unknown attendance action. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ | Validation code | home |
| ⏳ à relire | សប្តាហ៍នៃ | Week of | home |
| ⏳ à relire | ម៉ោងបន្ថែមដែលគណនាដោយ Odoo (ការកំណត់វត្តមាន)។ | Worked extra hours computed by Odoo (Attendances settings). | home |
| ⏳ à relire | សរសេរដោយអ្នកគ្រប់គ្រងក្រោយពេលពិនិត្យ។ | Written by a manager after checking. | home |
| ⏳ à relire | លេខ PIN ខុសនៅម៉ាស៊ីនចុះវត្តមាន | Wrong kiosk PINs | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ខុស។ | Wrong validation code. | home |
| ⏳ à relire | បាទ/ចាស | Yes | home, mail |
| ⏳ à relire | ឧ. ករណីបន្ទាន់ ឱសថការីកំពុងធ្វើដំណើរមក | e.g. emergency, the pharmacist is on the way | home |
| ⏳ à relire | ឱសថមិនអាចផ្តល់ជារង្វាន់ភក្ដីភាពបានទេ (%s)។ | A medicine cannot be given as a loyalty reward (%s). | home |
| ⏳ à relire | កែដោយដៃដោយ %s | Changed by hand by %s | home |
| ⏳ à relire | ប្រវត្តិនៃកាតភក្ដីភាព និងកាបូបអេឡិចត្រូនិក | History for Loyalty cards and Ewallets | home |
| ⏳ à relire | គូប៉ុងភក្ដីភាព | Loyalty Coupon | home |
| ⏳ à relire | រង្វាន់ភក្ដីភាព | Loyalty Reward | home |
| ⏳ à relire | ច្បាប់ភក្ដីភាព | Loyalty Rule | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃភក្ដីភាព %(discount)s លើផលិតផលមិនមែនឱសថ %(other)s៖ ឱសថ ឬផលិតផលជិតផុតកំណត់ត្រូវបានបញ្ចុះតម្លៃ។ | Loyalty discount of %(discount)s on %(other)s of products that are not medicines: medicines or short-expiry products were discounted. | home |
| ⏳ à relire | ពិន្ទុភក្ដីភាពបានបញ្ចូលរួច | Loyalty points credited | home |
| ⏳ à relire | កម្មវិធីភក្ដីភាព | Loyalty programs | home |
| ⏳ à relire | ឱសថត្រូវបានផ្ដល់ជារង្វាន់ភក្ដីភាព៖ %s។ | Medicine given as a loyalty reward: %s. | home |
| ⏳ à relire | មិនទាន់មានកម្មវិធីភក្ដីភាពនៅឡើយ | No loyalty program yet | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចកែពិន្ទុនៃកាតភក្ដីភាពដោយដៃបាន។ | Only a pharmacies manager changes the points of a loyalty card by hand. | home |
| ⏳ à relire | ពិន្ទុ និងរង្វាន់នៅម៉ាស៊ីនគិតលុយនៃឱសថស្ថាន។ ឱសថមិនដែលទទួលបានពិន្ទុ មិនដែលបញ្ចុះតម្លៃដោយ រង្វាន់ ហើយមិនដែលផ្តល់ឱ្យដោយឥតគិតថ្លៃទេ។ អតិថិជនអាជីពមិនសន្សំពិន្ទុទេ។ | Points and rewards at the pharmacy tills. Medicines never earn points, are never discounted by a reward and are never given away; professional customers do not earn points. | home |
| ⏳ à relire | កែប្រែពិន្ទុនៃកាតភក្ដីភាព | Update Loyalty Card Points | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងប្រព័ន្ធ | Administrator | base, home |
| ⏳ à relire | ការអនុម័ត ការលក់ត្រូវពិនិត្យ ការទទួលទំនិញ ការផុតកំណត់ ការប្រមូលឡូត៍មកវិញ បញ្ជី និងការរាប់ស្តុក។ | Approvals, sales to check, receipts, expiry, recalls, registers, stock counts. | home |
| ⏳ à relire | សៀវភៅណែនាំអ្នកគិតលុយ | Cashier guide | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង របាយការណ៍ សាច់ប្រាក់ ការទិញ បុគ្គលិក ភាគីទីបីដែលបង់ថ្លៃ និងពន្ធ។ | Dashboard, reports, cash, buying, staff, third-party payers, taxes. | home |
| ⏳ à relire | សៀវភៅណែនាំពេញលេញ (មានរូបអេក្រង់) និងសន្លឹកសង្ខេបមួយទំព័រ ជាភាសាខ្មែរ និងភាសាអង់គ្លេស។ | Full guide (with screens) and one-page sheet, in Khmer and in English. | home |
| ⏳ à relire | សៀវភៅណែនាំ – English | Guide – English | home |
| ⏳ à relire | សៀវភៅណែនាំ – ខ្មែរ | Guide – ខ្មែរ | home |
| ⏳ à relire | សៀវភៅណែនាំ | Guides | home |
| ⏳ à relire | ឱសថស្ថានថ្មី បញ្ជរគិតប្រាក់ បុគ្គលិក អ្នកប្រើប្រាស់ ឱសថ និងការកំណត់។ | New pharmacy, tills, employees, users, medicines, settings. | home |
| ⏳ à relire | សន្លឹកសង្ខេប – English | One-page sheet – English | home |
| ⏳ à relire | សន្លឹកសង្ខេប – ខ្មែរ | One-page sheet – ខ្មែរ | home |
| ⏳ à relire | ការបើកបញ្ជរគិតប្រាក់ ការលក់ វេជ្ជបញ្ជា ការទូទាត់ជាដុល្លារ និងរៀល និងការបិទបញ្ជរ។ | Opening the till, selling, prescriptions, payment in dollars and riels, closing. | home |
| ⏳ à relire | សៀវភៅណែនាំអ្នកប្រើប្រាស់ | User guides | home |
| ⏳ à relire | ការសងប្រាក់វិញ %(count)s ដង សរុប %(amount)s ក្នុងរយៈពេល %(days)s ថ្ងៃ ធៀបនឹងការលក់ %(sales)s (ជូនដំណឹងលើសពី %(limit)s %%)។ សូមមើល របាយការណ៍ › ការបញ្ចុះតម្លៃ និងការសងប្រាក់វិញ។ | %(count)s refund(s) for %(amount)s in %(days)s days, against %(sales)s of sales (alert above %(limit)s %%). See Reporting › Discounts and refunds. | home |
| ⏳ à relire | %(fields)s នៃការលក់ ត្រូវរក្សាទុកដូចដែលម៉ាស៊ីនគិតលុយបានផ្ញើមក។ | %(fields)s of a sale are kept as the till sent them. | home |
| ⏳ à relire | %(order)s៖ %(amount)s, %(state)s | %(order)s: %(amount)s, %(state)s | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង %(allergies)s។ នៅតែលក់ %(product)s ឬ? | %(patient)s is allergic to %(allergies)s. Sell %(product)s anyway? | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង៖ %(details)s។ នៅតែបញ្ជាក់ការលក់ឬ? | %(patient)s is allergic to: %(details)s. Validate the sale anyway? | home |
| ⏳ à relire | %(product)s + %(other)s (អ្នកជំងឺ ៣០ ថ្ងៃចុងក្រោយ)៖ អន្តរកម្មមិនទាន់បានបញ្ជាក់នៅបេឡាទេ។ | %(product)s + %(other)s (patient, last 30 days): interaction not confirmed at the till. | home |
| ⏳ à relire | %(product)s — %(price)s — មានក្នុងស្តុក %(stock)s | %(product)s — %(price)s — %(stock)s in stock | home |
| ⏳ à relire | %(product)s ៖ បានអនុម័តដោយ %(pharmacist)s ដោយម៉ាស៊ីនមេមិនបានពិនិត្យលេខកូដផ្ទៀងផ្ទាត់របស់គាត់ (គ្មានអ៊ីនធឺណិត ឬគ្មានលេខកូដ)។ | %(product)s: approved by %(pharmacist)s without the server checking their validation code (offline, or no code). | home |
| ⏳ à relire | %(product)s៖ ហាមប្រើសម្រាប់អ្នកជំងឺនេះ (%(what)s) ត្រូវបានលក់ដោយគ្មានការយល់ព្រមពីឱសថការី ដែលម៉ាស៊ីនមេបានផ្ទៀងផ្ទាត់។ | %(product)s: contraindicated for this patient (%(what)s), sold without a pharmacist's approval checked by the server. | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s ត្រូវបានប្រមូលមកវិញ។ សូមប្រាប់អតិថិជនឱ្យយកវាមកវិញ។ | %(product)s: lot %(lot)s is recalled. Tell the customer to bring it back. | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s ត្រូវបានលក់លើសស្តុករបស់ឱសថស្ថាន (ខ្វះ %(missing)s)។ | %(product)s: lot %(lot)s sold beyond the pharmacy's stock (%(missing)s missing). | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s បានផុតកំណត់នៅពេលលក់។ | %(product)s: lot %(lot)s was expired when sold. | home |
| ⏳ à relire | %(product)s៖ មិនទាន់បានបញ្ជាក់នៅបេឡាសម្រាប់អ្នកជំងឺនេះទេ (%(what)s)។ | %(product)s: not confirmed at the till for this patient (%(what)s). | home |
| ⏳ à relire | %(product)s៖ មិនស្គាល់ឡូត៍ %(lot)s។ | %(product)s: unknown lot %(lot)s. | home |
| ⏳ à relire | %(usd)s ជាដុល្លារ %(khr)s រៀល។ កំណត់ចំណាំពេលបិទ៖ %(note)s | %(usd)s in dollars, %(khr)s riels. Closing note: %(note)s | home |
| ⏳ à relire | ការទូទាត់ KHQR %s រកមិនឃើញនៅ Bakong | %s KHQR payment(s) not found at Bakong | home |
| ⏳ à relire | %s គ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)។ | %s has no valid Ministry of Health registration (visa). | home |
| ⏳ à relire | %s គ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)។ នៅតែលក់ឬ? | %s has no valid Ministry of Health registration (visa). Sell it anyway? | home |
| ⏳ à relire | %s អស់ស្តុក៖ ឱសថស្មើគ្នាដែលមានក្នុងស្តុក | %s is out of stock: equivalent medicines in stock | home |
| ⏳ à relire | %s៖ ការផ្តល់ឱសថមិនត្រូវបានឱសថការីអនុម័ត។ | %s: dispensing not approved by a pharmacist. | home |
| ⏳ à relire | %s៖ ការលើកលែងគ្មានមូលហេតុ។ | %s: exception without a reason. | home |
| ⏳ à relire | %s៖ សូមផ្តល់ដំបូន្មានរបស់ឱសថការី។ | %s: give the pharmacist's advice. | home |
| ⏳ à relire | %s៖ វេជ្ជបញ្ជាមិនពេញលេញ។ | %s: incomplete prescription. | home |
| ⏳ à relire | %s៖ សារធាតុញៀន ឬចិត្តសាស្ត្រ ត្រូវបានលក់ដោយការលើកលែង។ | %s: narcotic or psychotropic sold on an exception. | home |
| ⏳ à relire | %s៖ ឱសថតាមវេជ្ជបញ្ជាត្រូវបានលក់ដោយគ្មានវេជ្ជបញ្ជា ឬការលើកលែងដែលបានអនុម័ត។ | %s: prescription medicine sold without a prescription or an approved exception. | home |
| ⏳ à relire | %s៖ ត្រូវបានលក់ដោយគ្មានលេខឡូត៍។ | %s: sold without a lot number. | home |
| ⏳ à relire | %s៖ ត្រូវបានលក់ដោយគ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួង (វីសា)។ | %s: sold without a valid Ministry registration (visa). | home |
| ⏳ à relire | %s៖ វេជ្ជបញ្ជា ឬការលើកលែង ជារបស់ការលក់ផ្សេងទៀត។ | %s: the prescription or exception belongs to another sale. | home |
| ⏳ à relire | (អ្នកជំងឺ ៣០ ថ្ងៃចុងក្រោយ) | (patient, last 30 days) | home |
| ⏳ à relire | លេខ 6 ដល់ 12 ខ្ទង់ ដែលឱសថការីវាយបញ្ចូលដើម្បីយល់ព្រមវេជ្ជបញ្ជា ឬការលើកលែងនៅម៉ាស៊ីនគិតលុយ និងដោយបុគ្គលិកណាម្នាក់ដែលបិទម៉ាស៊ីនគិតលុយដែលមានគម្លាតសាច់ប្រាក់។ ត្រូវបានផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេ មិនដែលផ្ញើទៅម៉ាស៊ីនគិតលុយទេ៖ ខុសពីលេខ PIN របស់ម៉ាស៊ីនគិតលុយ។ | 6 to 12 digits, typed by the pharmacist to approve a prescription or an exception at the till, and by any employee who closes a till with a cash difference. Checked by the server, never sent to the till: different from the till PIN. | home |
| ⏳ à relire | ៖ បុគ្គលិកដែលបិទម៉ាស៊ីនគិតលុយទទួលខុសត្រូវចំពោះវា។ គាត់បញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់។ | : the employee who closes the till is responsible for it. They confirm with their validation code. | home |
| ⏳ à relire | បានកំណត់លេខកូដផ្ទៀងផ្ទាត់។ គ្មានលេខកូដផ្ទៀងផ្ទាត់៖ ការយល់ព្រម និងការបិទម៉ាស៊ីនគិតលុយ មិនត្រូវបានផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេទេ។ | A validation code is set. No validation code: approvals and closings at the till are not checked by the server. | home |
| ⏳ à relire | បានពិនិត្យ៖ | Checked: | home |
| ⏳ à relire | ត្រូវពិនិត្យ៖ | To check: | home |
| ⏳ à relire | ការផ្តល់ឱសថដែលមាន uuid នេះមានរួចហើយ។ | A dispensing with this uuid already exists. | home |
| ⏳ à relire | ឱសថបន្ថែមលើវេជ្ជបញ្ជាដែលបានបញ្ចូលរួចក្នុងការលក់៖ ឱសថការីត្រូវអនុម័តម្តងទៀតសម្រាប់ថ្នាំញៀន ឬលើសពីចំនួនឱសថនេះ។ | A further medicine on a prescription already entered in the sale: the pharmacist approves again for a narcotic, or beyond this number of medicines. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃច្រើនជាងនេះលើជួរមួយ ត្រូវការការយល់ព្រមពីឱសថការីនៅម៉ាស៊ីនគិតលុយ។ 0៖ គ្មានការត្រួតពិនិត្យ។ | A larger discount on a line needs the approval of a pharmacist at the till. 0: no control. | home |
| ⏳ à relire | ការលក់ដែលបានបង់ប្រាក់រួច ត្រូវរក្សាទុកដូចដែលបេឡាបានផ្ញើមក៖ សូមធ្វើការសងប្រាក់វិញជំនួសវិញ។ | A paid sale is kept as the till sent it: make a refund instead. | home |
| ⏳ à relire | ឱសថការីត្រូវយល់ព្រមលើឱសថដែលហាមប្រើសម្រាប់អ្នកជំងឺនេះ ប៉ុន្តែមិនមានឱសថការីណាម្នាក់ត្រូវបានកំណត់នៅបេឡានេះទេ។ | A pharmacist must approve a medicine contraindicated for this patient, but no pharmacist is set up on this till. | home |
| ⏳ à relire | ឱសថការីត្រូវយល់ព្រមលើការបញ្ចុះតម្លៃ ឬការសងប្រាក់វិញនេះ ប៉ុន្តែគ្មានឱសថការីត្រូវបានកំណត់នៅម៉ាស៊ីនគិតលុយនេះទេ។ | A pharmacist must approve this discount or refund, but no pharmacist is set up on this till. | home |
| ⏳ à relire | ឱសថការីត្រូវអនុម័តឱសថនេះ ប៉ុន្តែគ្មានឱសថការីត្រូវបានកំណត់នៅបញ្ជរគិតប្រាក់នេះទេ (បុគ្គលិកដែលធីក «ឱសថការី» ហើយបើក «ចូលដោយបុគ្គលិក»)។ | A pharmacist must approve this medicine, but no pharmacist is set up on this till (employees with « Pharmacist » ticked, and « Log in with Employees » enabled). | home |
| ⏳ à relire | ឱសថការី ឬអ្នកគ្រប់គ្រង ពិនិត្យការលក់នីមួយៗដែលម៉ាស៊ីនមេបានរាយការណ៍ (ឱសថស្ថាន › វេជ្ជបញ្ជា › ការលក់ត្រូវពិនិត្យ)។ បើមិនទាន់ពិនិត្យក្រោយចំនួនថ្ងៃនេះ៖ រាយការណ៍ទៅអ្នកគ្រប់គ្រងក្នុងសេចក្តីសង្ខេបប្រចាំថ្ងៃ។ | A pharmacist or a manager checks each sale flagged by the server (Pharmacies › Prescriptions › Sales to check). Not checked after this many days: reported to the managers in the daily summary. | home |
| ⏳ à relire | វេជ្ជបញ្ជា ឬការលើកលែង នៅជាប់នឹងការលក់ដែលវាត្រូវបានកត់ត្រាសម្រាប់។ | A prescription or exception stays with the sale it was recorded for. | home |
| ⏳ à relire | បរិមាណដែលទុកដាក់ដោយឡែក ត្រូវតែជាចំនួនវិជ្ជមាន។ | A quantity set aside must be positive. | home |
| ⏳ à relire | ការលក់ត្រូវបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ ឬដោយប៊ូតុងបង់ប្រាក់ មិនមែនបង្កើតជាបានបង់រួចទេ។ | A sale is paid at the till or with the payment button, not created paid. | home |
| ⏳ à relire | ការលក់ត្រូវបង់ប្រាក់នៅម៉ាស៊ីនគិតលុយ ឬដោយប៊ូតុងបង់ប្រាក់។ | A sale is paid at the till or with the payment button. | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យ ដែលគ្មាននរណាពិនិត្យក្រោយចំនួនថ្ងៃនេះ គឺយឺត៖ វាត្រូវបានរាយការណ៍ទៅអ្នកគ្រប់គ្រងឱសថស្ថានក្នុងសេចក្តីសង្ខេបប្រចាំថ្ងៃ។ 0៖ មិនដែលយឺត។ | A sale to check that nobody has checked after this many days is late: it is reported to the pharmacies managers in the daily summary. 0: never late. | home |
| ⏳ à relire | បោះបង់នៅ | Abandoned on | home |
| ⏳ à relire | សំបុត្រដែលបានបោះបង់ | Abandoned ticket | home |
| ⏳ à relire | អាយុ | Age | home |
| ⏳ à relire | អាយុជាឆ្នាំ មានផ្ទៃពោះ បំបៅដោះកូន៖ ផ្ញើទៅបេឡាតែពេលមានការយល់ព្រមពីអ្នកជំងឺប៉ុណ្ណោះ។ | Age in years, pregnant, breastfeeding: sent to the till only with the patient's consent. | home |
| ⏳ à relire | អាយុ ការមានផ្ទៃពោះ ការបំបៅដោះកូន (ពិនិត្យនៅបេឡា) | Age, pregnancy, breastfeeding (checked at the till) | home |
| ⏳ à relire | អាយុ ការមានផ្ទៃពោះ ការបំបៅដោះកូន (បេឡា) | Age, pregnancy, breastfeeding (till) | home |
| ⏳ à relire | ការជូនដំណឹងដែលបានបញ្ជាក់ | Alerts confirmed | home |
| ⏳ à relire | អាឡែស៊ី (ឈ្មោះទូទៅ) | Allergies (generic names) | home |
| ⏳ à relire | អាឡែស៊ី (ថ្នាក់ព្យាបាល) | Allergies (therapeutic classes) | home |
| ⏳ à relire | អាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergies (till) | home |
| ⏳ à relire | អាឡែស៊ី | Allergy | home |
| ⏳ à relire | កូនសោអាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergy keys (till) | home |
| ⏳ à relire | មានឱសថ %s មុខរួចហើយលើវេជ្ជបញ្ជានេះ៖ ឱសថការីត្រូវអនុម័តម្តងទៀត។ | Already %s medicines on this prescription: the pharmacist approves again. | home |
| ⏳ à relire | ពិនិត្យដោយម៉ាស៊ីនមេជានិច្ច (មិនអនុម័តពេលគ្មានអ៊ីនធឺណិត) | Always verified by the server (no approval offline) | home |
| ⏳ à relire | សំបុត្រដែលបានបោះបង់ត្រូវរក្សាទុក៖ វាបង្ហាញផលិតផលដែលបានដកចេញមុនការបង់ប្រាក់។ | An abandoned ticket is kept: it shows products removed before payment. | home |
| ⏳ à relire | វេជ្ជបញ្ជាផ្សេងទៀត… | Another prescription… | home |
| ⏳ à relire | ការយល់ព្រមបានពិនិត្យដោយម៉ាស៊ីនមេ | Approval checked by the server | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការយល់ព្រម | Approval token | home |
| ⏳ à relire | អនុម័ត | Approve | home, hr_attendance |
| ⏳ à relire | យល់ព្រមនៅម៉ាស៊ីនគិតលុយដោយលេខកូដបញ្ជាក់របស់ឱសថការី ដូចវេជ្ជបញ្ជា។ ជួរដែលបានលុបពីការលក់ត្រូវបានកត់ត្រា។ | Approved at the till with a pharmacist's validation code, like prescriptions. Lines deleted from a sale are recorded. | home |
| ⏳ à relire | អនុម័តដោយ | Approved by | home |
| ⏳ à relire | អនុម័តដោយឱសថការី | Approved by pharmacist | home |
| ⏳ à relire | អនុម័តនៅ | Approved on | home |
| ⏳ à relire | បានយល់ព្រមរហូតដល់ | Approved up to | home |
| ⏳ à relire | ទាមទារលេខ PIN របស់ឱសថការីដើម្បីអនុម័តវេជ្ជបញ្ជា ទោះបីបុគ្គលិកដែលចូលបញ្ជរគិតប្រាក់ជាឱសថការីក៏ដោយ។ | Ask for a pharmacist's PIN to approve a prescription even when the employee logged in at the till is a pharmacist. | home |
| ⏳ à relire | សួរអ្នកជំងឺ | Ask the patient | home |
| ⏳ à relire | លេខសម្គាល់គណនី Bakong | Bakong account ID | home |
| ⏳ à relire | គណនី Bakong របស់ឱសថស្ថាននេះ (ឧ. pharmacy@aclb)។ «កំណត់ KHQR» បង្កើតទិនានុប្បវត្តិធនាគារ និងមធ្យោបាយទូទាត់ KHQR (ដុល្លារ និងរៀល) សម្រាប់បញ្ជរគិតប្រាក់របស់វា។ | Bakong account of this pharmacy (e.g. pharmacy@aclb). « Set up KHQR » creates its bank journal and the KHQR payment methods (dollars and riels) of its tills. | home |
| ⏳ à relire | ពុម្ពអក្សរទាំងពីរត្រូវបានបញ្ចូលក្នុងបញ្ជរគិតប្រាក់ ដូច្នេះបង្កាន់ដៃបោះពុម្ពដូចគ្នានៅលើគ្រប់ឧបករណ៍។ | Both fonts are embedded in the till, so receipts print the same on every device. | home |
| ⏳ à relire | ប្រអប់ / បន្ទះ | Box / blister | home |
| ⏳ à relire | ការបំបៅដោះកូនដែលបានឆ្លើយនៅបេឡា ត្រូវពិនិត្យម្ដងទៀតបន្ទាប់ពីចំនួនខែនេះ។ | Breastfeeding answered at the till is checked again after this many months. | home |
| ⏳ à relire | ការបំបៅដោះកូនដែលបានឆ្លើយនៅបេឡា ត្រូវរក្សាទុកក្នុងឯកសារអ្នកជំងឺ ហើយពិនិត្យម្ដងទៀតបន្ទាប់ពីចំនួនខែនេះ។ | Breastfeeding answered at the till is kept on the patient's form and checked again after this many months. | home |
| ⏳ à relire | ការបំបៅដោះកូន៖ ពិនិត្យឡើងវិញបន្ទាប់ពី (ខែ) | Breastfeeding: review after (months) | home |
| ⏳ à relire | ការបំបៅដោះកូន៖ ពិនិត្យឡើងវិញនៅថ្ងៃ | Breastfeeding: review on | home |
| ⏳ à relire | កំពុងបំបៅដោះកូនឬទេ? | Breastfeeding? | home |
| ⏳ à relire | តាមលំនាំដើម ឱសថការីដែលបានចូលបញ្ជរគិតប្រាក់ អនុម័តវេជ្ជបញ្ជាដោយមិនចាំបាច់វាយលេខ PIN ម្តងទៀត។ | By default, a pharmacist logged in at the till approves prescriptions without typing their PIN again. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ | Cash difference of | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ %(value)s នៅ %(session)s | Cash difference of %(value)s at %(session)s | home |
| ⏳ à relire | អ្នកគិតលុយ | Cashiers | home |
| ⏳ à relire | ពិនិត្យមុនពេលលក់ | Check before selling | home |
| ⏳ à relire | មតិយោបល់នៃការពិនិត្យ | Check comment | home |
| ⏳ à relire | បានពិនិត្យ | Checked | home |
| ⏳ à relire | ពិនិត្យដោយ | Checked by | home |
| ⏳ à relire | ពិនិត្យដោយ %(user)s៖ %(conclusion)s។ %(note)s | Checked by %(user)s: %(conclusion)s. %(note)s | home |
| ⏳ à relire | ពិនិត្យនៅ | Checked on | home |
| ⏳ à relire | បានពិនិត្យ លក់ | Checked, sell | home |
| ⏳ à relire | ការត្រួតពិនិត្យដែលបានបញ្ជាក់ (កូនសោ) | Checks confirmed (keys) | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថការីដែលអនុម័ត។ | Choose the pharmacist who approves. | home |
| ⏳ à relire | សូមជ្រើសរើសអ្នកបិទម៉ាស៊ីនគិតលុយ ហើយវាយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់។ | Choose who closes the till and type their validation code. | home |
| ⏳ à relire | ជំងឺរ៉ាំរ៉ៃ ការមានផ្ទៃពោះ ការព្យាបាលបច្ចុប្បន្ន… | Chronic conditions, pregnancy, current treatments… | home |
| ⏳ à relire | បិទដោយគ្មានលេខកូដ | Close without a code | home |
| ⏳ à relire | បិទដោយ | Closed by | home |
| ⏳ à relire | លេខកូដបានពិនិត្យដោយម៉ាស៊ីនមេ | Code checked by the server | home |
| ⏳ à relire | ឈ្មោះទូទៅបំបែកដោយក្បៀស ឧ. amoxicillin, aspirin។ បញ្ជរគិតប្រាក់ព្រមានមុនពេលលក់។ | Comma-separated generic names, e.g. amoxicillin, aspirin. The till warns before selling them. | home |
| ⏳ à relire | មតិយោបល់ | Comment | home |
| ⏳ à relire | សេចក្តីសន្និដ្ឋាន | Conclusion | home |
| ⏳ à relire | បញ្ជាក់ ហើយបិទ | Confirm and close | home |
| ⏳ à relire | បានបញ្ជាក់ដោយលេខកូដ | Confirmed by code | home |
| ⏳ à relire | បានបញ្ជាក់ដោយអ្នកគិតលុយ ប៉ុន្តែ Bakong មិនបង្ហាញទេ៖ សូមពិនិត្យក្នុងកម្មវិធីធនាគារ។ | Confirmed by the cashier, but Bakong does not show them: check them in the banking app. | home |
| ⏳ à relire | បានយល់ព្រមនៅ | Consent given on | home |
| ⏳ à relire | យល់ព្រមឱ្យរក្សាទុកទិន្នន័យសុខភាព | Consent to keep health data | home |
| ⏳ à relire | បន្ត | Continue | home, point_of_sale |
| ⏳ à relire | ឱសថហាមប្រើដែលបានយល់ព្រម | Contraindicated medicines approved | home |
| ⏳ à relire | ការយល់ព្រមលើការហាមប្រើ ត្រូវបានម៉ាស៊ីនមេផ្ទៀងផ្ទាត់ | Contraindication approval checked by the server | home |
| ⏳ à relire | និមិត្តសញ្ញានៃការយល់ព្រមលើការហាមប្រើ | Contraindication approval token | home |
| ⏳ à relire | ការហាមប្រើ យល់ព្រមដោយ | Contraindication approved by | home |
| ⏳ à relire | ករណីហាមប្រើ និងអន្តរកម្មឱសថ ដែលបង្ហាញនៅម៉ាស៊ីនគិតលុយ ហើយបានបញ្ជាក់មុនពេលលក់។ | Contraindications and drug interactions shown at the till and confirmed before the sale. | home |
| ⏳ à relire | បានកែតម្រូវ | Corrected | home |
| ⏳ à relire | ការណែនាំនៅតុលក់ | Counter advice | home |
| ⏳ à relire | ឥណទានអតិថិជន | Customer credit | home |
| ⏳ à relire | ថ្ងៃខែឆ្នាំកំណើត | Date of birth | home |
| ⏳ à relire | ជួរដែលបានលុប | Deleted lines | home |
| ⏳ à relire | ព័ត៌មានលម្អិត | Detail | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ / ការសងប្រាក់វិញ យល់ព្រមដោយ | Discount / refund approved by | home |
| ⏳ à relire | បញ្ចុះតម្លៃលើសពី %(limit)s %%៖ %(products)s | Discount above %(limit)s %%: %(products)s | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃដែលបានផ្តល់ | Discount given | home |
| ⏳ à relire | បញ្ចុះតម្លៃ %(discount)s %% ដោយគ្មានការយល់ព្រមពីឱសថការី (កម្រិត %(limit)s %%)។ | Discount of %(discount)s %% without a pharmacist's approval (limit %(limit)s %%). | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ ឬការសងប្រាក់វិញ | Discount or refund | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ ឬការសងប្រាក់វិញ យល់ព្រមដោយ %s ដោយម៉ាស៊ីនមេមិនបានពិនិត្យលេខកូដបញ្ជាក់ (គ្មានអ៊ីនធឺណិត ឬគ្មានលេខកូដ)។ | Discount or refund approved by %s without the server checking their validation code (offline, or no code). | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ ឬការប្រគល់ប្រាក់វិញ ធំជាងអ្វីដែល %(name)s បានយល់ព្រម (%(approved)s)។ | Discount or refund larger than what %(name)s approved (%(approved)s). | home |
| ⏳ à relire | បញ្ចុះតម្លៃដោយគ្មានការយល់ព្រមរហូតដល់ (%) | Discount without approval up to (%) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ និងការសងប្រាក់វិញ | Discounts and refunds | home |
| ⏳ à relire | ចំនួនការផ្តល់ឱសថ | Dispensing count | home |
| ⏳ à relire | ការលើកលែង | Dispensing exception | home |
| ⏳ à relire | ស្លាកចេញឱសថ | Dispensing labels | home |
| ⏳ à relire | ការផ្តល់ឱសថ | Dispensings | home |
| ⏳ à relire | ការផ្តល់ឱសថរបស់ %s | Dispensings of %s | home |
| ⏳ à relire | កុំលក់ | Do not sell | home |
| ⏳ à relire | ឯកសារ | Document | home, hr |
| ⏳ à relire | ម៉ូដែលឯកសារ | Document model | home |
| ⏳ à relire | វេជ្ជ. … | Dr … | home |
| ⏳ à relire | រៀងរាល់សប្តាហ៍ បុគ្គលិកដែលការសងប្រាក់វិញលើសពីភាគរយនេះនៃការលក់របស់ខ្លួន ត្រូវបានរាយការណ៍ទៅអ្នកគ្រប់គ្រងឱសថស្ថាន។ 0៖ គ្មានការជូនដំណឹង។ | Each week, an employee whose refunds are above this share of their sales is reported to the pharmacies managers. 0: no alert. | home |
| ⏳ à relire | បុគ្គលិកដែលបានចូលម៉ាស៊ីនគិតលុយនៅពេលបិទ៖ ទទួលខុសត្រូវចំពោះគម្លាតសាច់ប្រាក់។ | Employee logged in at the till when it was closed: responsible for the cash difference. | home |
| ⏳ à relire | បុគ្គលិកដែលបានទទួលប្រាក់ក្នុងវគ្គនេះ។ | Employees who took payments during the session. | home |
| ⏳ à relire | បើក « Log in with Employees » នៅលើ %s ៖ ឱសថការីអនុម័តវេជ្ជបញ្ជាដោយប្រើលេខ PIN របស់ពួកគេ។ | Enable « Log in with Employees » on %s: the pharmacists approve prescriptions with their PIN. | home |
| ⏳ à relire | សូមបញ្ចូលលេខសម្គាល់ Bakong របស់ឱសថស្ថាន ឧ. pharmacy@aclb។ | Enter the Bakong account ID of the pharmacy, e.g. pharmacy@aclb. | home |
| ⏳ à relire | សូមបញ្ចូលទីក្រុងរបស់ឱសថស្ថាន៖ កូដ KHQR បង្ហាញវាដល់អតិថិជន។ | Enter the city of the pharmacy: KHQR codes show it to the customer. | home |
| ⏳ à relire | សូមបញ្ចូលថ្ងៃខែឆ្នាំកំណើតរបស់អ្នកជំងឺ។ | Enter the patient's date of birth. | home |
| ⏳ à relire | សូមបញ្ចូលឈ្មោះអ្នកជំងឺ។ | Enter the patient's name. | home |
| ⏳ à relire | សូមបញ្ចូលវេជ្ជបណ្ឌិតដែលចេញវេជ្ជបញ្ជា។ | Enter the prescriber. | home |
| ⏳ à relire | សូមបញ្ចូលកាលបរិច្ឆេទវេជ្ជបញ្ជា។ | Enter the prescription date. | home |
| ⏳ à relire | សូមបញ្ចូលលេខវេជ្ជបញ្ជា។ | Enter the prescription number. | home |
| ⏳ à relire | ឱសថស្មើគ្នា | Equivalents | home |
| ⏳ à relire | ឱសថស្មើនឹង %s ដែលមានក្នុងស្តុក | Equivalents of %s in stock | home |
| ⏳ à relire | ការសងប្រាក់វិញនីមួយៗនៅម៉ាស៊ីនគិតលុយ ត្រូវការការយល់ព្រមពីឱសថការី។ | Every refund at the till needs the approval of a pharmacist. | home |
| ⏳ à relire | ការលើកលែង | Exception | home, mail |
| ⏳ à relire | ការលើកលែងដោយគ្មានវេជ្ជបញ្ជា | Exception without prescription | home |
| ⏳ à relire | ការលើកលែង – %s | Exception – %s | home |
| ⏳ à relire | ថ្ងៃគ្រប់ខែរំពឹងទុក (បើដឹង) | Expected due date (if known) | home |
| ⏳ à relire | ឱសថផុតកំណត់ | Expired medicine | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ | Fixed till rate | home |
| ⏳ à relire | ពុម្ពអក្សរដែលបញ្ចូលក្នុងបញ្ជរគិតប្រាក់សម្រាប់អក្សរខ្មែរលើបង្កាន់ដៃ (D14)។ | Font embedded in the till for the Khmer text of receipts (D14). | home |
| ⏳ à relire | សូមបញ្ជាក់មូលហេតុនៃការលើកលែង។ | Give the reason for the exception. | home |
| ⏳ à relire | សូមផ្តល់មូលហេតុ។ | Give the reason. | home |
| ⏳ à relire | មានលេខកូដផ្ទៀងផ្ទាត់ | Has a validation code | home |
| ⏳ à relire | សុខភាព | Health | home |
| ⏳ à relire | ទិន្នន័យសុខភាពត្រូវបានកត់ត្រានៅបេឡាដោយ %s (អាយុ ការមានផ្ទៃពោះ ឬការបំបៅដោះកូន)។ | Health data recorded at the till by %s (age, pregnancy or breastfeeding). | home |
| ⏳ à relire | កំណត់ចំណាំសុខភាព | Health notes | home |
| ⏳ à relire | មន្ទីរពេទ្យ / គ្លីនិក | Hospital / clinic | home |
| ⏳ à relire | នៅកម្ពុជា ជាញឹកញាប់គេមិនបង្ហាញវេជ្ជបញ្ជាទេ៖ តាមលំនាំដើម បញ្ជរគិតប្រាក់ស្នើឱ្យកត់ត្រាវេជ្ជបញ្ជា ដោយមិនរារាំងការលក់។ | In Cambodia prescriptions are often not presented: by default the till offers to record one, without blocking the sale. | home |
| ⏳ à relire | ក្នុងការលក់មួយ ឱសថបន្ថែមលើវេជ្ជបញ្ជាដែលបានបញ្ចូលរួច ត្រូវការការអនុម័តពីឱសថការីម្តងទៀតលើសពីចំនួននេះ ហើយថ្នាំញៀនត្រូវការជានិច្ច (D159)។ 0៖ គ្មានដែនកំណត់សម្រាប់ឱសថផ្សេងទៀត។ | In a sale, a further medicine added to a prescription already entered needs the pharmacist's approval again beyond this number; a narcotic always does (D159). 0: no limit for other medicines. | home |
| ⏳ à relire | អ្នកប្រើប្រាស់ដែលពាក់ព័ន្ធ | Involved users | home |
| ⏳ à relire | តើអ្នកជំងឺកំពុងបំបៅដោះកូនឬទេ? | Is the patient breastfeeding? | home |
| ⏳ à relire | តើអ្នកជំងឺមានផ្ទៃពោះឬទេ? | Is the patient pregnant? | home |
| ⏳ à relire | មានហេតុផល | Justified | home |
| ⏳ à relire | មានហេតុផល៖ ការលក់ត្រឹមត្រូវ (បន្ទាន់ អ្នកជំងឺស្គាល់…)។ បានកែតម្រូវ៖ កំហុសត្រូវបានកែ (ស្តុក ការសងប្រាក់វិញ បន្ថែមវេជ្ជបញ្ជា…)។ បានរាយការណ៍៖ បញ្ជូនទៅអ្នកគ្រប់គ្រង ឬអាជ្ញាធរ។ | Justified: the sale was right (emergency, known patient…). Corrected: the error was put right (stock, refund, prescription added…). Reported: passed on to the manager or the authorities. | home |
| ⏳ à relire | KHQR ជាដុល្លារ | KHQR in dollars | home |
| ⏳ à relire | KHQR ជារៀល | KHQR in riels | home |
| ⏳ à relire | មធ្យោបាយទូទាត់ KHQR | KHQR payment methods | home |
| ⏳ à relire | បានកំណត់ KHQR នៅបញ្ជរគិតប្រាក់របស់ %s។ | KHQR set up on the tills of %s. | home |
| ⏳ à relire | បានកំណត់ KHQR។ សូមបិទវគ្គរបស់ %s រួចចុចម្តងទៀត ដើម្បីបន្ថែមទៅបញ្ជរគិតប្រាក់ទាំងនេះ។ | KHQR set up. Close the session of %s, then click again to add it to these tills. | home |
| ⏳ à relire | រក្សាទុកតែអ្វីដែលចាំបាច់សម្រាប់ការផ្តល់ឱសថប្រកបដោយសុវត្ថិភាព ដោយមានការយល់ព្រមពីអ្នកជំងឺ។ | Keep only what is needed for safe dispensing, with the patient's consent. | home |
| ⏳ à relire | ពុម្ពអក្សរខ្មែរលើបង្កាន់ដៃ | Khmer font of receipts | home |
| ⏳ à relire | កម្ពស់ស្លាក (mm) | Label height (mm) | home |
| ⏳ à relire | ទទឹងស្លាក (mm) | Label width (mm) | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃធំបំផុត (%) | Largest discount (%) | home |
| ⏳ à relire | ជួរដែលបានលុប | Lines deleted | home |
| ⏳ à relire | ជួរដែលបានបញ្ចូល រួចលុបមុនពេលទូទាត់ (ផលិតផល បរិមាណ តម្លៃ ម៉ោង បុគ្គលិក)។ | Lines entered then deleted before payment (product, quantity, price, time, employee). | home |
| ⏳ à relire | ឡូត៍ %(lot)s នៃ %(product)s បានផុតកំណត់៖ មិនអាចលក់បានទេ។ | Lot %(lot)s of %(product)s has expired: it cannot be sold. | home |
| ⏳ à relire | ឡូត៍ %(lot)s នៃ %(product)s មិនមាននៅក្នុងស្តុករបស់ឱសថស្ថាននេះទេ។ | Lot %(lot)s of %(product)s is not in the stock of this pharmacy. | home |
| ⏳ à relire | ឡូត៍ %(lot)s នៃ %(product)s ត្រូវបានប្រមូលមកវិញ៖ កុំលក់ ដាក់ប្រអប់ដោយឡែក ហើយប្រាប់ឱសថការី។ | Lot %(lot)s of %(product)s is recalled: do not sell it, put the box aside and tell the pharmacist. | home |
| ⏳ à relire | ឡូត៍ត្រូវបានបដិសេធ | Lot refused | home |
| ⏳ à relire | ភក្ដីភាពអតិថិជន | Loyalty | home |
| ⏳ à relire | សម្គាល់ថាបានពិនិត្យ | Mark as checked | home |
| ⏳ à relire | សម្គាល់ការលក់ថាបានពិនិត្យ | Mark sales as checked | home |
| ⏳ à relire | ឱសថក្នុង ៣០ ថ្ងៃចុងក្រោយ (ម៉ាស៊ីនគិតលុយ) | Medicines of the last 30 days (till) | home |
| ⏳ à relire | ឱសថលើវេជ្ជបញ្ជាមួយដោយមិនចាំបាច់អនុម័តថ្មី | Medicines on one prescription without a new approval | home |
| ⏳ à relire | ឱសថដែលបានលក់ឱ្យអ្នកជំងឺនេះក្នុងរយៈពេល ៣០ ថ្ងៃចុងក្រោយ៖ ម៉ាស៊ីនគិតលុយពិនិត្យអន្តរកម្មជាមួយពួកវា។ | Medicines sold to this patient in the last 30 days: the till checks drug interactions with them. | home |
| ⏳ à relire | ការចុះបញ្ជីនៅក្រសួង | Ministry registration | home |
| ⏳ à relire | មានថ្នាំញៀន ឬថ្នាំចិត្តសាស្ត្រលើវេជ្ជបញ្ជានេះ៖ ឱសថការីត្រូវអនុម័តម្តងទៀត។ | Narcotic or psychotropic on this prescription: the pharmacist approves again. | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ តែងតែត្រូវការវេជ្ជបញ្ជាដែលឱសថការីអនុម័ត ទោះបីការកំណត់សម្រាប់ឱសថតាមវេជ្ជបញ្ជាយ៉ាងណាក៏ដោយ។ | Narcotics and psychotropics always need a prescription approved by a pharmacist, whatever the setting for prescription-only medicines. | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ៖ វេជ្ជបញ្ជាដែលឱសថការីអនុម័ត គ្មានការលើកលែង។ | Narcotics and psychotropics: prescription approved by a pharmacist, no exception. | home |
| ⏳ à relire | សារធាតុញៀន៖ ត្រូវមានវេជ្ជបញ្ជាជានិច្ច | Narcotics: prescription always required | home |
| ⏳ à relire | លេខកូដថ្មី (6 ដល់ 12 ខ្ទង់) | New code (6 to 12 digits) | home |
| ⏳ à relire | ទេ | No | account, home, mail |
| ⏳ à relire | គ្មានការយល់ព្រមក្នុងឯកសារអ្នកជំងឺ៖ ចម្លើយប្រើសម្រាប់ការលក់នេះតែប៉ុណ្ណោះ។ | No consent on the patient's form: the answer is used for this sale only. | home |
| ⏳ à relire | គ្មានបុគ្គលិកណាម្នាក់នៃម៉ាស៊ីនគិតលុយនេះមានលេខកូដផ្ទៀងផ្ទាត់ទេ៖ គម្លាតនឹងត្រូវរាយការណ៍ថាមិនទាន់បញ្ជាក់។ | No employee of this till has a validation code: the difference will be reported as not confirmed. | home |
| ⏳ à relire | គ្មានឱសថស្មើនឹង %s ក្នុងស្តុកទេ។ | No equivalent of %s in stock. | home |
| ⏳ à relire | មិនអនុញ្ញាតការលើកលែងសម្រាប់សារធាតុញៀន ឬចិត្តសាស្ត្រទេ៖ ត្រូវមានវេជ្ជបញ្ជា។ | No exception is allowed for a narcotic or psychotropic: a prescription is required. | home |
| ⏳ à relire | គ្មានស្លាក | No labels | home |
| ⏳ à relire | គ្មានឡូត៍ | No lot available | home |
| ⏳ à relire | គ្មានឡូត៍ណាមួយនៃ %s អាចលក់បាននៅឱសថស្ថាននេះទេ (មិនរាប់បញ្ចូលឡូត៍ផុតកំណត់ និងឡូត៍ដែលត្រូវប្រមូលមកវិញ)។ | No lot of %s can be sold in this pharmacy (expired and recalled lots are excluded). | home |
| ⏳ à relire | គ្មានការលក់ណាមួយក្នុងចំណោមនេះកំពុងរង់ចាំការពិនិត្យទេ។ | None of these sales is waiting to be checked. | home |
| ⏳ à relire | មិនសួរ | Not asked | home |
| ⏳ à relire | ឡូត៍មិនគ្រប់គ្រាន់ ៖ បរិមាណត្រូវបានបែងចែកទៅឡូត៍បន្ទាប់ (ផុតកំណត់មុន លក់មុន)។ %s | Not enough left in the lot: split over the next lots (first to expire first). %s | home |
| ⏳ à relire | កំណត់ចំណាំ (ឧ. អង្រួនឱ្យល្អ) | Note (e.g. shake well) | home |
| ⏳ à relire | ចំនួនការលក់ | Number of sales | home |
| ⏳ à relire | លេខអាជ្ញាប័ណ្ណដែលកំពុងមានសុពលភាព បោះពុម្ពលើបង្កាន់ដៃ។ | Number of the licence in force, printed on receipts. | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស ដូចនៅលើវិក្កយបត្រ។ អត្រាថេរ៖ អត្រាដែលបិទនៅហាង ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC), as on invoices. Fixed rate: the rate posted in the shop, for example 4,000 riels per dollar. | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស។ អត្រាថេរ៖ អត្រាដែលបិទនៅឱសថស្ថាន ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC). Fixed rate: the rate posted in the pharmacy, for example 4,000 riels per dollar. | home |
| ⏳ à relire | គ្មានអ៊ីនធឺណិត ៖ ម៉ាស៊ីនមេមិនអាចពិនិត្យលេខកូដផ្ទៀងផ្ទាត់បានទេ។ សូមវាយលេខ PIN បេឡារបស់ឱសថការីជំនួសវិញ ៖ ការចែកចាយនឹងត្រូវបានរាយការណ៍ដើម្បីត្រួតពិនិត្យ។ | Offline: the server cannot check the validation code. Enter the pharmacist's till PIN instead; the dispensing will be flagged for review. | home |
| ⏳ à relire | នៅលើម៉ាស៊ីនបោះពុម្ពស្លាក | On a label printer | home |
| ⏳ à relire | នៅលើម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ | On the receipt printer | home |
| ⏳ à relire | ស្លាកមួយសម្រាប់ឱសថនីមួយៗ បន្ទាប់ពីបង្កាន់ដៃ។ ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ៖ ក្រដាសរមូរដដែល កាត់មួយដងសម្រាប់ស្លាកនីមួយៗ។ ម៉ាស៊ីនបោះពុម្ពស្លាក៖ ម៉ាស៊ីនបោះពុម្ពរបស់កុំព្យូទ័រ បោះពុម្ពដោយកម្មវិធីរុករកតាមទំហំខាងក្រោម។ | One label per medicine after the receipt. Receipt printer: same roll, one cut per label. Label printer: printer of the computer, printed by the browser at the size below. | home |
| ⏳ à relire | ស្លាកមួយសម្រាប់ឱសថនីមួយៗ បន្ទាប់ពីបង្កាន់ដៃ៖ របៀបប្រើជាភាសាខ្មែរ និងអង់គ្លេស ជាមួយរូបតំណាង។ | One label per medicine after the receipt: posology in Khmer and English with pictograms. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចរៀបចំការទូទាត់ KHQR បាន។ | Only a pharmacies manager can set up KHQR payments. | home |
| ⏳ à relire | មានតែឱសថការីទទួលខុសត្រូវនៃ %(pharmacy)s ឬអ្នកគ្រប់គ្រងប៉ុណ្ណោះ ដែលពិនិត្យការលក់ %(sale)s។ | Only the responsible pharmacist of %(pharmacy)s or a manager checks the sale %(sale)s. | home |
| ⏳ à relire | មានតែអ្នកប្រើប្រាស់បេឡាប៉ុណ្ណោះដែលអាចពិនិត្យលេខកូដរបស់ឱសថការីបាន។ | Only till users can check a pharmacist's code. | home |
| ⏳ à relire | មានតែអ្នកប្រើប្រាស់ម៉ាស៊ីនគិតលុយប៉ុណ្ណោះ ដែលអាចផ្ទុកទិន្នន័យរបស់ម៉ាស៊ីនគិតលុយឡើងវិញបាន។ | Only till users can reload the data of a till. | home |
| ⏳ à relire | មានតែអ្នកប្រើបេឡាប៉ុណ្ណោះ ដែលកត់ត្រាចម្លើយរបស់អ្នកជំងឺនៅបេឡា។ | Only till users record a patient's answers at the till. | home |
| ⏳ à relire | ស្រេចចិត្ត | Optional | home |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញ | Order lines | home, point_of_sale |
| ⏳ à relire | PIN សូម្បីតែឱសថការីដែលបានចូល | PIN even for the logged-in pharmacist | home |
| ⏳ à relire | ទូរស័ព្ទអ្នកជំងឺ | Patient phone | home |
| ⏳ à relire | ឱសថស្ថាន៖ លុបការមានផ្ទៃពោះ និងការបំបៅដោះកូនដែលបានកន្លងផុត | Pharmacies: clear past pregnancies and breastfeeding | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការសងប្រាក់វិញលើសកម្រិតជូនដំណឹង | Pharmacies: refunds above the alert threshold | home |
| ⏳ à relire | ការអនុម័តដោយឱសថការី | Pharmacist approval | home |
| ⏳ à relire | ឱសថការីបានចូលបញ្ជរគិតប្រាក់ | Pharmacist logged in at the till | home |
| ⏳ à relire | ការយល់ព្រមរបស់ឱសថការី | Pharmacist's approval | home |
| ⏳ à relire | លេខ PIN បេឡារបស់ឱសថការី | Pharmacist's till PIN | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការី | Pharmacist's validation code | home |
| ⏳ à relire | ការត្រួតពិនិត្យឱសថស្ថាន | Pharmacy check | home |
| ⏳ à relire | ឈ្មោះឱសថស្ថាន | Pharmacy name | home |
| ⏳ à relire | ឈ្មោះឱសថស្ថានជាភាសាខ្មែរ | Pharmacy name in Khmer | home |
| ⏳ à relire | វិធានរបស់ឱសថស្ថានដែលការលក់នេះមិនបានគោរព បានរកឃើញពេលការលក់មកដល់ម៉ាស៊ីនមេ (ឧ. ការលក់ក្រៅបណ្តាញ)។ ការលក់ត្រូវបានរក្សាទុក ហើយឱសថការីទទួលខុសត្រូវត្រូវបានជូនដំណឹង។ | Pharmacy rules not met by this sale, found when it reached the server (for instance a sale made offline). The sale is kept; the responsible pharmacist is notified. | home |
| ⏳ à relire | វិធានរបស់ឱសថស្ថានដែលមិនបានគោរព៖ | Pharmacy rules not met: | home |
| ⏳ à relire | ទូរស័ព្ទ (ស្រេចចិត្ត) | Phone (optional) | home |
| ⏳ à relire | បានភ្ជាប់រូបថត | Photo attached | home |
| ⏳ à relire | រូបថតវេជ្ជបញ្ជា | Photo of the prescription | home |
| ⏳ à relire | រូបថតវេជ្ជបញ្ជា (ស្រេចចិត្ត) | Photo of the prescription (optional) | home |
| ⏳ à relire | ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Orders | home |
| ⏳ à relire | វគ្គនៃផ្ទាំងលក់ | Point of Sale Session | home |
| ⏳ à relire | មានផ្ទៃពោះ៖ ថ្ងៃគ្រប់ខែរំពឹងទុក | Pregnant: expected due date | home |
| ⏳ à relire | មានផ្ទៃពោះឬទេ? | Pregnant? | home |
| ⏳ à relire | វេជ្ជបណ្ឌិតចេញវេជ្ជបញ្ជា | Prescriber | home |
| ⏳ à relire | វេជ្ជបញ្ជា %(number)s៖ %(products)s (ថ្នាំញៀន ឬថ្នាំចិត្តសាស្ត្រ) ប្រើការអនុម័តតែមួយរបស់ឱសថការីរួមជាមួយឱសថផ្សេងទៀត។ | Prescription %(number)s: %(products)s (narcotic or psychotropic) shares one pharmacist's approval with other medicines. | home |
| ⏳ à relire | វេជ្ជបញ្ជា %(number)s៖ ឱសថត្រូវបានបន្ថែមដោយឱសថការីមិនបានអនុម័តម្តងទៀត (លើសពី %(limit)s លើការអនុម័តតែមួយ)។ | Prescription %(number)s: medicines added without the pharmacist approving again (more than %(limit)s on one approval). | home |
| ⏳ à relire | វេជ្ជបញ្ជា %s | Prescription %s | home |
| ⏳ à relire | វេជ្ជបញ្ជា / ការលើកលែង | Prescription / exception | home |
| ⏳ à relire | លេខវេជ្ជបញ្ជា | Prescription No. | home |
| ⏳ à relire | កាលបរិច្ឆេទវេជ្ជបញ្ជា | Prescription date | home |
| ⏳ à relire | ការផ្តល់ឱសថតាមវេជ្ជបញ្ជា | Prescription dispensing | home |
| ⏳ à relire | ត្រូវការវេជ្ជបញ្ជា | Prescription required | home |
| ⏳ à relire | វេជ្ជបញ្ជា | Prescriptions | home |
| ⏳ à relire | វេជ្ជបញ្ជា និងការលើកលែង | Prescriptions and exceptions | home |
| ⏳ à relire | វេជ្ជបញ្ជា និងការអនុញ្ញាតពិសេស ត្រូវបានអនុម័តដោយលេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការី ដែលពិនិត្យដោយម៉ាស៊ីនមេ និងមិនដែលផ្ញើទៅបេឡាទេ (D43)។ ពេលគ្មានអ៊ីនធឺណិត លេខ PIN បេឡាត្រូវបានពិនិត្យនៅនឹងកន្លែង ហើយការចែកចាយត្រូវបានរាយការណ៍ទៅឱសថការីទទួលខុសត្រូវ។ « ជានិច្ច » ៖ មិនអនុម័តពេលគ្មានអ៊ីនធឺណិត។ « តែលេខ PIN បេឡា » ៖ របៀបចាស់ ៖ លេខ PIN បេឡាអាចត្រូវបានរកឃើញពីទិន្នន័យរបស់បេឡា។ | Prescriptions and exceptions are approved with the pharmacist's validation code, checked by the server and never sent to the till (D43). Offline, the till PIN is checked on the spot and the dispensing is flagged to the responsible pharmacist. « Always »: no approval offline. « Till PIN only »: former behaviour; the till PIN can be recovered from the till's data. | home |
| ⏳ à relire | វេជ្ជបញ្ជា និងការអនុញ្ញាតពិសេស ត្រូវបានកត់ត្រាដោយបេឡាគិតលុយ ៖ មានតែឱសថការីប៉ុណ្ណោះដែលអាចកែតម្រូវបាន។ | Prescriptions and exceptions are recorded by the till; only a pharmacist can correct them. | home |
| ⏳ à relire | តម្លៃត្រូវបានបញ្ចុះនៅម៉ាស៊ីនគិតលុយ ជំនួសឱ្យការបញ្ចុះតម្លៃ៖ %s។ | Price lowered at the till instead of a discount: %s. | home |
| ⏳ à relire | តម្លៃនៃជួរដែលបានបញ្ចុះមុនការបញ្ចុះ ដក តម្លៃក្រោយការបញ្ចុះ (មិនរួមពន្ធ)។ | Price of the discounted lines before the discount, minus their price after it (without taxes). | home |
| ⏳ à relire | បោះពុម្ពស្លាក | Print labels | home |
| ⏳ à relire | ឱសថដែលឱសថការីបានយល់ព្រម ទោះបីអាយុ ការមានផ្ទៃពោះ ឬការបំបៅដោះកូនរបស់អ្នកជំងឺក៏ដោយ។ | Product templates the pharmacist approved despite the patient's age, pregnancy or breastfeeding. | home |
| ⏳ à relire | មូលហេតុនៃការលក់ ទោះបីមានការហាមប្រើ | Reason for selling despite the contraindication | home |
| ⏳ à relire | មូលហេតុនៃការបញ្ចុះតម្លៃ / ការសងប្រាក់វិញ | Reason for the discount / refund | home |
| ⏳ à relire | មូលហេតុនៃការលើកលែង | Reason for the exception | home |
| ⏳ à relire | មូលហេតុត្រូវពិនិត្យ | Reasons to check | home |
| ⏳ à relire | ត្រូវប្រមូលមកវិញ | Recalled | home |
| ⏳ à relire | ត្រូវប្រមូលមកវិញដោយអ្នកផលិត ក្រសួង ឬអ្នកផ្គត់ផ្គង់៖ មិនលក់ទេ រក្សាទុកដាច់ដោយឡែក។ | Recalled by the manufacturer, the Ministry or the supplier: never sold, kept in quarantine. | home |
| ⏳ à relire | សូមកត់ត្រាការយល់ព្រមរបស់ %s មុនរក្សាទុកទិន្នន័យសុខភាព។ | Record the consent of %s before keeping their health data. | home |
| ⏳ à relire | ការសងប្រាក់វិញ | Refund | account, home |
| ⏳ à relire | ការសងប្រាក់វិញដោយគ្មានការយល់ព្រមពីឱសថការី។ | Refund without a pharmacist's approval. | home |
| ⏳ à relire | ជូនដំណឹងការសងប្រាក់វិញលើសពី (% នៃការលក់) | Refunds alert above (% of sales) | home |
| ⏳ à relire | ការសងប្រាក់វិញយល់ព្រមដោយឱសថការី | Refunds approved by a pharmacist | home |
| ⏳ à relire | ការសងប្រាក់វិញរបស់ %(employee)s៖ %(share)s %% នៃការលក់ | Refunds of %(employee)s: %(share)s %% of their sales | home |
| ⏳ à relire | បានរាយការណ៍ | Reported | home |
| ⏳ à relire | ចាំបាច់ | Required | home |
| ⏳ à relire | ចាំបាច់៖ ការលក់ត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ ស្រេចចិត្ត៖ បញ្ជរគិតប្រាក់ស្នើឱ្យកត់ត្រាវេជ្ជបញ្ជា ការលក់អាចបន្តដោយគ្មានវា។ មិនសួរ៖ គ្មានអ្វីនៅបញ្ជរគិតប្រាក់ទេ។ | Required: the sale needs a prescription or an exception approved by a pharmacist. Optional: the till offers to record the prescription, the sale can go on without it. Not asked: nothing at the till. | home |
| ⏳ à relire | អ្នកទទួលខុសត្រូវ៖ %s មិនបានបញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់ទេ។ | Responsible: %s, not confirmed by a validation code. | home |
| ⏳ à relire | អត្រាប្រាក់រៀល | Riel rate | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀល | Riel rounding | home |
| ⏳ à relire | ប្រាក់រៀលនៅបញ្ជរគិតប្រាក់ | Riels at the till | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ពេលអត្រាថេរ។ | Riels for 1 US dollar when the rate is fixed. | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ប្រើពេលអត្រាបញ្ជរគិតប្រាក់ថេរ។ | Riels for 1 US dollar, used when the till rate is fixed. | home |
| ⏳ à relire | ការលក់មានកាលបរិច្ឆេទក្រោយពេលវាមកដល់ម៉ាស៊ីនមេ (%s)៖ សូមពិនិត្យនាឡិកានៃម៉ាស៊ីនគិតលុយ។ | Sale dated after it reached the server (%s): check the till clock. | home |
| ⏳ à relire | ការលក់ត្រូវបានបដិសេធ | Sale refused | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យ | Sales to check | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យ៖ យឺតក្រោយ (ថ្ងៃ) | Sales to check: late after (days) | home |
| ⏳ à relire | វេជ្ជបញ្ជាដដែល | Same prescription | home |
| ⏳ à relire | វេជ្ជបញ្ជាដដែល៖ | Same prescription: | home |
| ⏳ à relire | រក្សាទុក | Save | account, auth_passkey, home |
| ⏳ à relire | លក់តាម | Sell by | home |
| ⏳ à relire | លក់ដោយគ្មានវេជ្ជបញ្ជា | Sell without prescription | home |
| ⏳ à relire | កំណត់លេខកូដផ្ទៀងផ្ទាត់សម្រាប់ %s (ទម្រង់បុគ្គលិក) ៖ ការអនុម័តនៅបេឡាត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេ។ | Set a validation code for %s (employee form): approvals at the till are checked by the server. | home |
| ⏳ à relire | ទុកដាក់ដោយឡែកសម្រាប់ | Set aside for | home |
| ⏳ à relire | កំណត់ KHQR | Set up KHQR | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ។ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង ប្រាក់អាប់ជារៀលត្រូវបង្គត់ទៅជិតបំផុត។ | Smallest riel note given back. Amounts to pay in riels are rounded up to it, change in riels to the nearest. | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ៖ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង។ | Smallest riel note given back: amounts to pay in riels are rounded up to it. | home |
| ⏳ à relire | លេខឡូត៍ ឬលេខសៀរៀលនៃផលិតផល នៅលើបន្ទាត់លក់របស់បេឡា | Specify product lot/serial number in pos order line | home |
| ⏳ à relire | ស្តុកដែលទុកដាក់ដោយឡែក | Stock set aside | home |
| ⏳ à relire | មិនអាចរក្សាទុកចម្លើយក្នុងឯកសារអ្នកជំងឺបានទេ (គ្មានអ៊ីនធឺណិត)៖ វាត្រូវបានប្រើសម្រាប់ការលក់នេះ។ | The answer could not be saved on the patient's form (offline): it is used for this sale. | home |
| ⏳ à relire | ចម្លើយត្រូវរក្សាទុកក្នុងឯកសារអ្នកជំងឺ។ | The answer is kept on the patient's form. | home |
| ⏳ à relire | អតិថិជននៃការលក់ដែលបានបង់ប្រាក់រួច មិនអាចប្ដូរបានទេ៖ សូមធ្វើការសងប្រាក់វិញជំនួសវិញ។ | The customer of a paid sale cannot be changed: make a refund instead. | home |
| ⏳ à relire | ថ្ងៃខែឆ្នាំកំណើតមិនអាចនៅថ្ងៃអនាគតបានទេ។ | The date of birth cannot be in the future. | home |
| ⏳ à relire | មិនអាចបោះពុម្ពស្លាកចេញឱសថបានទេ៖ %s | The dispensing labels could not be printed: %s | home |
| ⏳ à relire | បុគ្គលិកដែលបានបិទម៉ាស៊ីនគិតលុយបានបញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់ (ផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេ)។ បើមិនដូច្នោះទេ៖ បុគ្គលិកដែលបានចូលម៉ាស៊ីនគិតលុយ ដោយប្រើតែលេខ PIN ប៉ុណ្ណោះ។ | The employee who closed the till confirmed with their validation code (checked by the server). Otherwise: the employee logged in at the till, with the till PIN only. | home |
| ⏳ à relire | ថ្ងៃគ្រប់ខែរំពឹងទុកមិនអាចជាថ្ងៃកន្លងផុតបានទេ។ | The expected due date cannot be in the past. | home |
| ⏳ à relire | ថ្ងៃគ្រប់ខែរំពឹងទុកត្រូវស្ថិតក្នុងរយៈពេលប្រាំបួនខែខាងមុខ។ | The expected due date must be within the next nine months. | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ត្រូវធំជាងសូន្យ។ | The fixed till rate must be greater than zero. | home |
| ⏳ à relire | ជួរនៃសំបុត្រដែលបានបោះបង់ត្រូវរក្សាទុក។ | The lines of an abandoned ticket are kept. | home |
| ⏳ à relire | អ្នកជំងឺយល់ព្រមឱ្យឱសថស្ថានរក្សាទុកអាឡែស៊ី និងកំណត់ចំណាំសុខភាពរបស់ខ្លួន។ | The patient agrees that the pharmacy keeps their allergies and health notes. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការីត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេពេលអនុម័ត។ មិនបានពិនិត្យ ៖ បានអនុម័តពេលគ្មានអ៊ីនធឺណិតដោយលេខ PIN បេឡា (ឬមុន D43)។ | The pharmacist's validation code was checked by the server when approving. Not checked: approved offline with the till PIN (or before D43). | home |
| ⏳ à relire | លេខកូដបញ្ជាក់របស់ឱសថការីត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេ។ មិនបានពិនិត្យ៖ យល់ព្រមពេលគ្មានអ៊ីនធឺណិតដោយ PIN នៃម៉ាស៊ីនគិតលុយ។ | The pharmacist's validation code was checked by the server. Not checked: approved offline with the till PIN. | home |
| ⏳ à relire | វេជ្ជបញ្ជានៃជួរលក់ ត្រូវកត់ត្រាដោយម៉ាស៊ីនគិតលុយ។ | The prescription of a sale line is recorded by the till. | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀលត្រូវធំជាងសូន្យ។ | The riel rounding must be greater than zero. | home |
| ⏳ à relire | ការលក់ %s មិនកំពុងរង់ចាំការត្រួតពិនិត្យទេ។ | The sale %s is not waiting to be checked. | home |
| ⏳ à relire | ប្រអប់ដែលបានស្កេនបានផុតកំណត់នៅ %s៖ មិនអាចលក់បានទេ។ | The scanned box expired on %s: it cannot be sold. | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅម៉ាស៊ីនមេបានទេ ៖ ការអនុម័តត្រូវការម៉ាស៊ីនមេ (ការកំណត់)។ | The server cannot be reached: approvals need the server (setting). | home |
| ⏳ à relire | បេឡាពិនិត្យឱសថដែលមិនណែនាំ ឬហាមប្រើពេលមានផ្ទៃពោះ រហូតដល់ថ្ងៃនេះ ហើយលុបដោយស្វ័យប្រវត្តិបន្ទាប់ពីនោះ។ | The till checks medicines not recommended or contraindicated in pregnancy until this date; cleared automatically after it. | home |
| ⏳ à relire | បេឡាពិនិត្យឱសថដែលមិនណែនាំ ឬហាមប្រើពេលបំបៅដោះកូន រហូតដល់ថ្ងៃនេះ ហើយលុបដោយស្វ័យប្រវត្តិបន្ទាប់ពីនោះ។ | The till checks medicines not recommended or contraindicated when breastfeeding until this date; cleared automatically after it. | home |
| ⏳ à relire | បេឡាពិនិត្យអាយុអប្បបរមានៃឱសថ។ | The till checks the minimum age of medicines. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ព្រមានមុនលក់ឱសថនៃថ្នាក់ទាំងនេះ (ឬថ្នាក់រង) ដល់អ្នកជំងឺនេះ។ | The till warns before selling a medicine of these classes (or their sub-classes) to this patient. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ត្រូវមានពី 6 ដល់ 12 ខ្ទង់។ | The validation code must have 6 to 12 digits. | home |
| ⏳ à relire | ឱសថទាំងនេះត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត៖ %s។ សូមដកចេញ ហើយបន្ថែមម្តងទៀតដើម្បីបញ្ចូល។ | These medicines need a prescription or an exception approved by a pharmacist: %s. Remove them and add them again to enter it. | home |
| ⏳ à relire | ភាគីទីបីដែលបង់ថ្លៃ | Third-party payer | home |
| ⏳ à relire | ថ្ងៃខែឆ្នាំកំណើតនេះមិនអាចទៅរួចទេ។ | This date of birth is not possible. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនអាចអនុម័តការចែកចាយនៅទីនេះបានទេ។ | This employee cannot approve dispensings here. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនមានលេខកូដផ្ទៀងផ្ទាត់ទេ។ | This employee has no validation code. | home |
| ⏳ à relire | ឱសថការីនេះគ្មានលេខ PIN ទេ៖ សូមកំណត់នៅលើបុគ្គលិក (ផ្ទាំងការកំណត់ធនធានមនុស្ស)។ | This pharmacist has no PIN: set it on the employee (HR Settings tab). | home |
| ⏳ à relire | ឱសថការីនេះគ្មានលេខកូដផ្ទៀងផ្ទាត់ទេ ៖ សូមកំណត់វានៅលើទម្រង់បុគ្គលិក។ | This pharmacist has no validation code: set it on the employee form. | home |
| ⏳ à relire | វគ្គនេះត្រូវបានបិទរួចហើយ។ | This session is already closed. | home |
| ⏳ à relire | សំបុត្រដែលបានលុបនៅម៉ាស៊ីនគិតលុយ ខណៈមានទំនិញ (ឬមានជួរដែលបានលុបរួចហើយ)៖ រក្សាទុកជាការលក់ដែលបានបោះបង់។ | Ticket deleted at the till with products on it (or lines already deleted): kept as a cancelled sale. | home |
| ⏳ à relire | តែលេខ PIN បេឡាប៉ុណ្ណោះ (មិនណែនាំ) | Till PIN only (not recommended) | home |
| ⏳ à relire | ត្រូវពិនិត្យ ហើយមិនទាន់ពិនិត្យក្រោយចំនួនថ្ងៃដែលបានកំណត់ក្នុងការកំណត់។ | To check, and not checked after the number of days set in the settings. | home |
| ⏳ à relire | លេខកូដខុសច្រើនដងពេក៖ បុគ្គលិកនេះត្រូវបានរារាំង 15 នាទី។ | Too many wrong codes: this employee is blocked for 15 minutes. | home |
| ⏳ à relire | លេខកូដខុសច្រើនពេក ៖ ឱសថការីនេះត្រូវបានបិទ 15 នាទី។ | Too many wrong codes: this pharmacist is blocked for 15 minutes. | home |
| ⏳ à relire | ការយល់ព្រមមិនស្គាល់។ | Unknown approval. | home |
| ⏳ à relire | អ្នកប្រើប្រាស់ដែលបានធ្វើការលក់ ឬបានអនុម័តផ្នែកណាមួយរបស់វា ដូចដែលម៉ាស៊ីនមេបានឃើញនៅពេលពិនិត្យការលក់៖ ពួកគេមិនត្រួតពិនិត្យវាទេ។ | Users who made the sale or approved part of it, as the server saw them when it checked the sale: they do not check it. | home |
| ⏳ à relire | ការអនុម័តត្រូវបានបិទរហូតដល់ | Validation blocked until | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ (hash) | Validation code (hash) | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការីម្នាក់ៗ (ទម្រង់បុគ្គលិក) ពិនិត្យដោយម៉ាស៊ីនមេ និងមិនដែលផ្ញើទៅបេឡាទេ។ | Validation code of each pharmacist (employee form), checked by the server and never sent to the till. | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការអនុម័ត | Validation token | home |
| ⏳ à relire | ពិនិត្យដោយម៉ាស៊ីនមេពេលបេឡាមានអ៊ីនធឺណិត | Verified by the server when the till is online | home |
| ⏳ à relire | អ្វីដែលឱសថការីបានយល់ព្រម៖ ការបញ្ចុះតម្លៃធំបំផុត (%) និងចំនួនប្រាក់ប្រគល់វិញ (មិនរួមពន្ធ) « បញ្ចុះតម្លៃ/ប្រគល់វិញ »។ | What the pharmacist approved: largest discount (%) and refunded amount (excl. tax), « discount/refund ». | home |
| ⏳ à relire | អ្វីដែលបានរកឃើញ និងអ្វីដែលបានធ្វើ | What was found, what was done | home |
| ⏳ à relire | តើនរណាបិទម៉ាស៊ីនគិតលុយ? | Who closes the till? | home |
| ⏳ à relire | លេខ PIN មិនត្រឹមត្រូវ។ | Wrong PIN. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ខុស | Wrong validation codes | home |
| ⏳ à relire | អ្នកបានធ្វើការលក់ %s ឬបានអនុម័តផ្នែកណាមួយរបស់វា៖ អ្នកគ្រប់គ្រងម្នាក់ទៀតនឹងពិនិត្យវា។ | You made the sale %s or approved part of it: another manager checks it. | home |
| ⏳ à relire | អាយុ %(age)s អប្បបរមា %(min)s ឆ្នាំ | age %(age)s, minimum %(min)s years | home |
| ⏳ à relire | ការបំបៅដោះកូន | breastfeeding | home |
| ⏳ à relire | ឧ. amoxicillin, aspirin | e.g. amoxicillin, aspirin | home |
| ⏳ à relire | ឧ. អតិថិជនប្រចាំ ប្រអប់ខូច លក់ឱសថខុស | e.g. regular customer, damaged box, wrong medicine sold | home |
| ⏳ à relire | ឧ. បន្តការព្យាបាលរយៈពេលវែង ភ្លេចយកវេជ្ជបញ្ជាមក | e.g. renewal of a long-term treatment, prescription forgotten | home |
| ⏳ à relire | ការមានផ្ទៃពោះ | pregnancy | home |
| ⏳ à relire | · ផុតកំណត់ | · Exp. | home |
| ⏳ à relire | ក្រោយបាយ | ក្រោយបាយ | home |
| ⏳ à relire | ពេលបាយ | ពេលបាយ | home |
| ⏳ à relire | មុនបាយ | មុនបាយ | home |
| ⏳ à relire | អ្នកជំងឺ / Patient: | អ្នកជំងឺ / Patient: | home |
| ⏳ à relire | — សារធាតុញៀន ឬចិត្តសាស្ត្រ៖ ត្រូវមានវេជ្ជបញ្ជា គ្មានការលើកលែង។ | — narcotic or psychotropic: prescription required, no exception. | home |
| ⏳ à relire | — ឱសថតាមវេជ្ជបញ្ជា៖ សូមកត់ត្រាវេជ្ជបញ្ជា ប្រសិនបើអ្នកជំងឺមាន។ | — prescription medicine: record the prescription if the patient has one. | home |
| ⏳ à relire | — តាមវេជ្ជបញ្ជា៖ វេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ | — prescription only: prescription, or exception approved by a pharmacist. | home |
| ⏳ à relire | ការប្តូរតម្លៃលក់ %s ត្រូវបញ្ជាក់ | %s sale price change(s) to validate | home |
| ⏳ à relire | 'ស្លាកតម្លៃលើធ្នើ' | 'Shelf labels' | home |
| ⏳ à relire | តម្លៃគណនាថ្មីត្រូវបានស្នើទៅអ្នកគ្រប់គ្រងឱសថស្ថាន នៅពេលវាខុសពីតម្លៃបច្ចុប្បន្នលើសពីភាគរយនេះ។ | A new computed price is proposed to a pharmacies manager when it differs from the current price by more than this percentage. | home |
| ⏳ à relire | តម្លៃគណនាថ្មីត្រូវបានស្នើទៅអ្នកគ្រប់គ្រងឱសថស្ថាន នៅពេលវាខុសពីតម្លៃលក់បច្ចុប្បន្នលើសពីភាគរយនេះ។ | A new computed price is proposed to a pharmacies manager when it differs from the current sale price by more than this percentage. | home |
| ⏳ à relire | ការប្តូរតម្លៃដែលបានសម្រេចរួច មិនអាចកែប្រែបានទេ។ | A price change already decided cannot be modified. | home |
| ⏳ à relire | មេគុណតម្លៃ ឬការបង្គត់តម្លៃ មិនអាចអវិជ្ជមានបានទេ។ | A price coefficient or rounding cannot be negative. | home |
| ⏳ à relire | គម្លាតដាច់ខាត (%) | Absolute change (%) | home |
| ⏳ à relire | សកម្មភាព | Action | home |
| ⏳ à relire | បន្ទាប់ | After | home |
| ⏳ à relire | ក្បួនទាំងអស់ | All rules | home |
| ⏳ à relire | ស្លាកតម្លៃលើធ្នើទាំងអស់ទាន់សម័យ | All shelf labels are up to date | home |
| ⏳ à relire | បានអនុវត្ត | Applied | home |
| ⏳ à relire | អនុវត្តចំពោះ | Applies to | home |
| ⏳ à relire | អនុវត្តតម្លៃថ្មី | Apply the new prices | home |
| ⏳ à relire | អតិបរមា %s ស្លាកក្នុងមួយលើក។ | At most %s labels at a time. | home |
| ⏳ à relire | មុន | Before | account, home |
| ⏳ à relire | គម្លាត (%) | Change (%) | home |
| ⏳ à relire | កែប្រែដោយ | Changed by | home |
| ⏳ à relire | កែប្រែដោយដៃ | Changed by hand | home |
| ⏳ à relire | ជ្រើសរើសឱសថស្ថានដែលតម្លៃរបស់វាត្រូវបោះពុម្ព។ | Choose the pharmacy whose prices are printed. | home |
| ⏳ à relire | ជ្រើសរើសប្លង់សន្លឹកដើម្បីបោះពុម្ពស្លាក | Choose the sheet layout to print the labels | home |
| ⏳ à relire | មេគុណ | Coefficient | home |
| ⏳ à relire | មេគុណ និងការបង្គត់នៃផលិតផលក្នុងប្រភេទនីមួយៗ ប្រើនៅពេលឱសថ និងថ្នាក់ព្យាបាលរបស់វាគ្មាន (ឧ. ផលិតផលថែទាំសុខភាព)។ 0៖ របស់ប្រភេទមេ បន្ទាប់មករបស់ការកំណត់។ | Coefficient and rounding of the products of each category, used when the medicine and its therapeutic class have none (parapharmacy, for instance). 0: the parent category's, then the settings. | home |
| ⏳ à relire | តម្លៃគណនា | Computed price | home |
| ⏳ à relire | តម្លៃគណនាត្រូវបង្គត់ឡើងទៅពហុគុណនៃចំនួននេះ (ឧ. 0.05 $) លើកលែងតែថ្នាក់ ឬប្រភេទមានការបង្គត់ផ្ទាល់ខ្លួន។ | Computed prices are rounded up to a multiple of this amount (e.g. 0.05 $), unless the class or the category has its own rounding. | home |
| ⏳ à relire | តម្លៃគណនាត្រូវបង្គត់ឡើងទៅពហុគុណនៃចំនួននេះ លើកលែងតែថ្នាក់ ឬប្រភេទមានការបង្គត់ផ្ទាល់ខ្លួន។ | Computed prices are rounded up to a multiple of this amount, unless the class or the category has its own rounding. | home |
| ⏳ à relire | តម្លៃគណនាបង្គត់ឡើងទៅពហុគុណនៃចំនួននេះ។ 0៖ របស់ប្រភេទមេ។ | Computed prices rounded up to a multiple of this amount. 0: the parent category's. | home |
| ⏳ à relire | តម្លៃគណនាបង្គត់ឡើងទៅពហុគុណនៃចំនួននេះ។ 0៖ របស់ថ្នាក់មេ។ | Computed prices rounded up to a multiple of this amount. 0: the parent class's. | home |
| ⏳ à relire | តម្លៃបច្ចុប្បន្ន | Current price | home |
| ⏳ à relire | មេគុណតម្លៃលំនាំដើម | Default price coefficient | home |
| ⏳ à relire | ការបង្គត់តម្លៃលំនាំដើម | Default price rounding | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ និងតម្លៃនៃបញ្ជីតម្លៃ (បញ្ជីតម្លៃឱសថស្ថាន តារាងតម្លៃអាជីព) ប្តូរតម្លៃដែលត្រូវបង់ ដោយមិនប្តូរតម្លៃលក់៖ រាល់ក្បួនដែលបានបង្កើត កែប្រែ ឬលុប ត្រូវបានរក្សាទុកនៅទីនេះ។ | Discounts and prices of the pricelists (pharmacy pricelists, professional pricelists) change the price paid without changing the sale price: every rule created, changed or deleted is kept here. | home |
| ⏳ à relire | រៀងរាល់យប់ និងនៅពេលបញ្ជាក់ការទិញ តម្លៃលក់នៃផលិតផលនីមួយៗត្រូវបានគណនា៖ តម្លៃដើមយោង (តម្លៃទិញចុងក្រោយក្នុងមួយឯកតា គ្រប់ឱសថស្ថាន) × មេគុណរបស់ឱសថ ថ្នាក់ព្យាបាល ឬប្រភេទផលិតផលរបស់វា បង្គត់ឡើង។ នៅពេលវាខុសពីតម្លៃបច្ចុប្បន្នលើសពីកម្រិត (ការកំណត់) វាត្រូវបានស្នើនៅទីនេះ។ អ្នកគ្រប់គ្រងឱសថស្ថានកែតម្លៃថ្មីបើចាំបាច់ រួចអនុវត្ត ឬបដិសេធបន្ទាត់ដែលបានជ្រើស បន្ទាប់មកបោះពុម្ពស្លាកតម្លៃលើធ្នើ។ | Each night and when a purchase is confirmed, the sale price of each product is computed: reference cost (last purchase price per unit, all pharmacies) × coefficient of the medicine, of its therapeutic class or of its product category, rounded up. When it differs from the current price by more than the threshold (settings), it is proposed here. A pharmacies manager changes the new price if needed, then applies or refuses the selected lines; then print the shelf labels. | home |
| ⏳ à relire | រាល់ការប្តូរតម្លៃលក់ ដោយដៃ ឬដោយការប្តូរតម្លៃដែលបានបញ្ជាក់៖ កាលបរិច្ឆេទ តម្លៃចាស់ និងថ្មី អ្នកដែលបានប្តូរ។ | Every change of a sale price, by hand or by a validated price change: date, old and new price, who changed it. | home |
| ⏳ à relire | ប្រាក់ចំណេញនៃតម្លៃថ្មី (មិនរួមពន្ធ) លើតម្លៃដើមយោង។ | Margin of the new price (excluding taxes) on the reference cost. | home |
| ⏳ à relire | ឈ្មោះបញ្ជីតម្លៃនៅពេលក្បួនត្រូវបានប្តូរ រក្សាទុកទោះបីបញ្ជីតម្លៃត្រូវបានលុបក៏ដោយ។ | Name of the pricelist when the rule changed, kept if the pricelist is deleted. | home |
| ⏳ à relire | តម្លៃថ្មី | New price | home |
| ⏳ à relire | ការគណនាពេលយប់ | Nightly computation | home |
| ⏳ à relire | គ្មានតម្លៃត្រូវប្តូរ | No price to change | home |
| ⏳ à relire | មិនទាន់មានក្បួនបញ្ជីតម្លៃត្រូវបានប្តូរនៅឡើយទេ | No pricelist rule changed yet | home |
| ⏳ à relire | គ្មានផលិតផលត្រូវបោះពុម្ព។ | No product to print. | home |
| ⏳ à relire | មិនទាន់មានតម្លៃលក់ត្រូវបានប្តូរនៅឡើយ | No sale price changed yet | home |
| ⏳ à relire | តម្លៃចាស់ | Old price | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលកំណត់គោលនយោបាយតម្លៃ (មេគុណ ការបង្គត់)។ | Only a pharmacies manager sets the price policy (coefficients, rounding). | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលបញ្ជាក់ ឬបដិសេធការប្តូរតម្លៃ។ | Only a pharmacies manager validates or refuses a price change. | home |
| ⏳ à relire | មានតែឱសថការីទេ ដែលបោះពុម្ពស្លាកតម្លៃលើធ្នើរបស់ឱសថស្ថាន។ | Only a pharmacist prints the pharmacy shelf labels. | home |
| ⏳ à relire | ប្រភព | Origin | account, home |
| ⏳ à relire | មេគុណតម្លៃផ្ទាល់ខ្លួន | Own price coefficient | home |
| ⏳ à relire | ឱសថស្ថាន៖ តម្លៃលក់ត្រូវបញ្ជាក់ | Pharmacies: sale prices to validate | home |
| ⏳ à relire | ស្លាកតម្លៃលើធ្នើឱសថស្ថាន | Pharmacy shelf labels | home |
| ⏳ à relire | ស្លាកតម្លៃលើធ្នើឱសថស្ថាន 3 x 8 (ខ្មែរ និងអង់គ្លេស $ និង ៛) | Pharmacy shelf labels 3 x 8 (Khmer and English, $ and ៛) | home |
| ⏳ à relire | ឱសថស្ថានដែលតារាងតម្លៃ អត្រាប្តូររៀល និងការបង្គត់រៀលរបស់វាត្រូវបោះពុម្ព។ | Pharmacy whose price list, riel rate and riel rounding are printed. | home |
| ⏳ à relire | តម្លៃដែលអនុវត្តនៅពេលបញ្ជាក់៖ តម្លៃគណនា ឬតម្លៃដែលអ្នកគ្រប់គ្រងកំណត់។ | Price applied on validation: the computed price, or the one the manager sets. | home |
| ⏳ à relire | ការប្តូរតម្លៃ | Price change | home |
| ⏳ à relire | ការប្តូរតម្លៃត្រូវបញ្ជាក់លើសពី (%) | Price change to validate above (%) | home |
| ⏳ à relire | ការប្តូរតម្លៃដែលបានបញ្ជាក់ | Price change validated | home |
| ⏳ à relire | ការប្តូរតម្លៃ | Price changes | home |
| ⏳ à relire | ការប្តូរតម្លៃត្រូវបានស្នើដោយកម្មវិធី។ | Price changes are proposed by the application. | home |
| ⏳ à relire | មេគុណតម្លៃ | Price coefficient | home |
| ⏳ à relire | មេគុណតម្លៃតាមប្រភេទ | Price coefficients by category | home |
| ⏳ à relire | តម្លៃចុះ | Price down | home |
| ⏳ à relire | ប្រវត្តិតម្លៃ | Price history | home |
| ⏳ à relire | តម្លៃក្នុងមួយឯកតានៃការទិញចុងក្រោយដែលបានបញ្ជាក់ (គ្រប់ឱសថស្ថាន) បើមិនដូច្នោះទេ តម្លៃដើមខ្ពស់បំផុតនៃឱសថស្ថាន។ | Price per unit of the last confirmed purchase (all pharmacies), else the highest cost of the pharmacies. | home |
| ⏳ à relire | ការបង្គត់តម្លៃ | Price rounding | home |
| ⏳ à relire | តម្លៃកំណត់ដោយដៃ | Price set by hand | home |
| ⏳ à relire | តម្លៃឡើង | Price up | home |
| ⏳ à relire | ក្បួនបញ្ជីតម្លៃ | Pricelist Rule | home |
| ⏳ à relire | បញ្ជីតម្លៃត្រូវបានដាក់ក្នុងបណ្ណសារ | Pricelist archived | home |
| ⏳ à relire | ឈ្មោះបញ្ជីតម្លៃ | Pricelist name | home |
| ⏳ à relire | បញ្ជីតម្លៃត្រូវបានស្ដារឡើងវិញ | Pricelist restored | home |
| ⏳ à relire | ប្រវត្តិក្បួនបញ្ជីតម្លៃ | Pricelist rule history | home |
| ⏳ à relire | បោះពុម្ពស្លាកតម្លៃលើធ្នើ | Print shelf labels | home |
| ⏳ à relire | ប្រភេទផលិតផល | Product Category | account, home |
| ⏳ à relire | ប្រភេទផលិតផល | Product categories | home |
| ⏳ à relire | ផលិតផលដែលតម្លៃលក់បានប្តូរតាំងពីស្លាកចុងក្រោយ៖ ជ្រើសរើសពួកវា រួច សកម្មភាព › បោះពុម្ពស្លាកតម្លៃលើធ្នើ។ | Products whose sale price changed since their last shelf label: select them, then Actions › Print shelf labels. | home |
| ⏳ à relire | ការទិញបានបញ្ជាក់ | Purchase confirmed | home |
| ⏳ à relire | តម្លៃដើមយោង | Reference cost | home |
| ⏳ à relire | តម្លៃដើមយោង × មេគុណ បង្គត់ឡើង។ | Reference cost × coefficient, rounded up. | home |
| ⏳ à relire | ក្បួនត្រូវបានកែប្រែ | Rule changed | home |
| ⏳ à relire | ក្បួនត្រូវបានបង្កើត | Rule created | home |
| ⏳ à relire | ក្បួនត្រូវបានលុប | Rule deleted | home |
| ⏳ à relire | តម្លៃលក់ (ឱសថស្ថាន) | Sale price (pharmacies) | home |
| ⏳ à relire | តម្លៃលក់ = តម្លៃដើមយោង (តម្លៃទិញចុងក្រោយក្នុងមួយឯកតា) × មេគុណ។ កំណត់មេគុណតាមថ្នាក់ព្យាបាល និងតាមប្រភេទផលិតផល មេគុណនេះអនុវត្តចំពោះផលិតផលផ្សេងទៀត។ 0៖ គ្មានតម្លៃគណនាសម្រាប់ពួកវា។ | Sale price = reference cost (last purchase price per unit) × coefficient. Set coefficients by therapeutic class and by product category; this one applies to the others. 0: no computed price for them. | home |
| ⏳ à relire | តម្លៃលក់ = តម្លៃដើមយោង × មេគុណ នៅពេលឱសថ ថ្នាក់ព្យាបាល និងប្រភេទផលិតផលរបស់វាគ្មានមេគុណ។ 0៖ គ្មានតម្លៃគណនាសម្រាប់ផលិតផលទាំងនេះ។ | Sale price = reference cost × coefficient, when neither the medicine, its therapeutic class nor its product category has one. 0: no computed price for these products. | home |
| ⏳ à relire | តម្លៃលក់ = តម្លៃដើមយោង × មេគុណនេះ។ 0៖ មេគុណនៃថ្នាក់ព្យាបាល បើមិនដូច្នោះទេ នៃប្រភេទផលិតផល។ | Sale price = reference cost × this coefficient. 0: the coefficient of the therapeutic class, else of the product category. | home |
| ⏳ à relire | ការប្តូរតម្លៃលក់ត្រូវបញ្ជាក់ | Sale price change to validate | home |
| ⏳ à relire | ប្រវត្តិតម្លៃលក់ | Sale price history | home |
| ⏳ à relire | តម្លៃលក់នៃឱសថក្នុងថ្នាក់នេះ = តម្លៃដើមយោង × មេគុណ។ 0៖ របស់ថ្នាក់មេ។ | Sale price of the medicines of this class = reference cost × coefficient. 0: the parent class's. | home |
| ⏳ à relire | តម្លៃលក់នៃផលិតផលក្នុងប្រភេទនេះ (រួមទាំងឱសថដែលគ្មានមេគុណថ្នាក់) = តម្លៃដើមយោង × មេគុណ។ 0៖ របស់ប្រភេទមេ។ | Sale price of the products of this category (medicines without a class coefficient included) = reference cost × coefficient. 0: the parent category's. | home |
| ⏳ à relire | ការកំណត់តម្លៃលក់មិនអាចអវិជ្ជមានបានទេ។ | Sale price settings cannot be negative. | home |
| ⏳ à relire | តម្លៃលក់ | Sale prices | home |
| ⏳ à relire | ជ្រើសរើសការប្តូរតម្លៃដើម្បីបដិសេធ។ | Select price changes to refuse. | home |
| ⏳ à relire | ជ្រើសរើសការប្តូរតម្លៃដើម្បីបញ្ជាក់។ | Select price changes to validate. | home |
| ⏳ à relire | ស្លាកតម្លៃលើធ្នើត្រូវបោះពុម្ព | Shelf label to print | home |
| ⏳ à relire | ស្លាកតម្លៃលើធ្នើត្រូវបោះពុម្ព | Shelf labels to print | home |
| ⏳ à relire | តម្លៃថ្មីត្រូវតែធំជាងសូន្យ។ | The new price must be greater than zero. | home |
| ⏳ à relire | ប្រវត្តិតម្លៃត្រូវបានកត់ត្រាដោយកម្មវិធី។ | The price history is written by the application. | home |
| ⏳ à relire | តម្លៃលក់បានប្តូរតាំងពីស្លាកតម្លៃលើធ្នើចុងក្រោយដែលបានបោះពុម្ពក្នុងទម្រង់ឱសថស្ថាន។ | The sale price changed since the last shelf label printed in the pharmacy format. | home |
| ⏳ à relire | តម្លៃលក់មិនត្រូវគណនាឡើងវិញ ឬស្នើឡើយ៖ វាត្រូវប្តូរដោយដៃប៉ុណ្ណោះ។ | The sale price is never recomputed nor proposed: it is changed by hand only. | home |
| ⏳ à relire | អ្នកត្រូវកំណត់បរិមាណវិជ្ជមាន។ | You need to set a positive quantity. | home |
| ⏳ à relire | ចាប់ពី %s ឯកតា | from %s units | home |
| ⏳ à relire | — ឡូត៍មានស្រាប់ រក្សាកាលបរិច្ឆេទផុតកំណត់ដដែល៖ %s | — known lot, expiry kept: %s | home |
| ⏳ à relire | %(count)s នៃ %(pharmacy)s៖ គម្លាត %(nb)s តម្លៃ %(value).2f។ បញ្ជាក់ដោយ %(user)s។ | %(count)s of %(pharmacy)s: %(nb)s variance(s), value %(value).2f. Validated by %(user)s. | home |
| ⏳ à relire | %(destination)s លែងត្រូវបានបំពេញស្តុកដោយ %(sender)s ទៀតហើយ។ | %(destination)s is no longer resupplied by %(sender)s. | home |
| ⏳ à relire | %(lot)s មាននៅលើការរាប់ស្តុក %(count)s រួចហើយ៖ សូមបញ្ជាក់ ឬបោះបង់ការរាប់នោះជាមុនសិន។ | %(lot)s is already on the count %(count)s: validate or cancel that count first. | home |
| ⏳ à relire | %(lot)s៖ មានតែ %(qty)s ប៉ុណ្ណោះនៅទីតាំងនេះ។ | %(lot)s: only %(qty)s in this location. | home |
| ⏳ à relire | %(pharmacy)s៖ %(qty)s | %(pharmacy)s: %(qty)s | home |
| ⏳ à relire | %(picking)s៖ សូមបញ្ចូលកាលបរិច្ឆេទផុតកំណត់ដែលបោះពុម្ពលើប្រអប់។ ខ្វះ ឬមិនក្រោយថ្ងៃនេះ សម្រាប់៖ %(lots)s។ ឡូត៍ផុតកំណត់មិនអាចទទួលបានទេ។ | %(picking)s: enter the expiry date printed on the box. Missing, or not after today, for: %(lots)s. An expired lot cannot be received. | home |
| ⏳ à relire | %(picking)s៖ ឡូត៍ទាំងនេះនឹងផុតកំណត់ក្នុងរយៈពេល %(days)s ថ្ងៃ៖ %(lots)s។ ឱសថការីត្រូវយល់ព្រមទទួល (ប៊ូតុង « យល់ព្រមទទួលឡូត៍ជិតផុតកំណត់ ») ឬដកវាចេញពីការទទួល។ | %(picking)s: these lots expire within %(days)s days: %(lots)s. A pharmacist must accept them (button « Accept short-dated lots »), or remove them from the reception. | home |
| ⏳ à relire | %(product)s ឡូត៍ %(lot)s៖ មានតែ %(qty)s ប៉ុណ្ណោះនៅ %(location)s។ | %(product)s, lot %(lot)s: only %(qty)s in %(location)s. | home |
| ⏳ à relire | %(product)s៖ មិនអាចផ្ញើលើសពីបរិមាណដែលបានស្នើ (%(quantity)s) បានទេ ឱសថស្ថានដែលផ្ញើរក្សាចំនួនថ្ងៃនៃការលក់របស់វា។ | %(product)s: no more than the proposed quantity (%(quantity)s) can be sent, the sending pharmacy keeps its days of sales. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក ផុតកំណត់នៅ %(date)s។ | %(qty)s in stock, expires on %(date)s. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក។ សូមដាក់ដាច់ដោយឡែក៖ មិនអាចលក់បានទៀតទេ។ | %(qty)s in stock. Move it to quarantine; it can no longer be sold. | home |
| ⏳ à relire | នៅសល់ %(qty)s នៃឡូត៍ដែលត្រូវប្រមូលមកវិញនៅក្នុងឱសថស្ថាន៖ សូមប្រគល់វិញ ឬបំផ្លាញ ឬផ្តល់មូលហេតុដើម្បីបិទទោះយ៉ាងណាក៏ដោយ។ | %(qty)s of the recalled lots is still in the pharmacies: send it back or destroy it, or give the reason for closing anyway. | home |
| ⏳ à relire | %(usd)s ជាដុល្លារ និង %(khr)s រៀល ចាប់តាំងពីការដាក់ប្រាក់ចុងក្រោយ (ជូនដំណឹងលើសពី %(limit)s)។ សូមកត់ត្រាការដាក់ប្រាក់ក្នុង ស្តុក និងបញ្ជី › ការដាក់ប្រាក់នៅធនាគារ។ | %(usd)s in dollars and %(khr)s riels since the last deposits (alert above %(limit)s). Record the deposit in Stock and registers › Bank deposits. | home |
| ⏳ à relire | បានបន្ថែមកូដ %s៖ | %s code(s) added: | home |
| ⏳ à relire | %s ត្រូវបានដាក់ដាច់ដោយឡែកក្នុង Odoo៖ សូមដកប្រអប់ចេញពីធ្នើឥឡូវនេះ ហើយប្រាប់អ្នកគិតលុយ។ ម៉ាស៊ីនគិតលុយបដិសេធឡូត៍ទាំងនេះ។ | %s is in quarantine in Odoo: take the boxes off the shelves now and tell the cashiers; the tills refuse these lots. | home |
| ⏳ à relire | %s មិនមែនជាទីតាំងរបស់ឱសថស្ថាននេះទេ។ | %s is not a location of this pharmacy. | home |
| ⏳ à relire | %s មិនកំពុងរង់ចាំការសម្រេចចិត្តទេ។ | %s is not waiting for a decision. | home |
| ⏳ à relire | %s មាននៅលើពីរជួរសម្រាប់ទីតាំងតែមួយ៖ សូមរក្សាទុកតែមួយ។ | %s is on two lines for the same location: keep one. | home |
| ⏳ à relire | បានរកឃើញការលក់ថ្មី %s នៃឡូត៍ដែលត្រូវប្រមូលមកវិញ។ | %s new sale(s) of the recalled lots found. | home |
| ⏳ à relire | %s៖ សូមបញ្ចូលកាលបរិច្ឆេទផុតកំណត់ដែលបោះពុម្ពលើប្រអប់។ | %s: enter the expiry date printed on the box. | home |
| ⏳ à relire | %s៖ សូមបញ្ចូលឡូត៍ដែលបោះពុម្ពលើប្រអប់។ | %s: enter the lot printed on the box. | home |
| ⏳ à relire | %s៖ កូដនេះគ្មានឡូត៍ ឬកាលបរិច្ឆេទផុតកំណត់ទេ (សូមបញ្ចូលដោយដៃ) | %s: no lot or expiry date in this code (enter them by hand) | home |
| ⏳ à relire | ការរាប់ផលិតផលដល់ពេលត្រូវរាប់ យកផលិតផលចំនួននេះ ដោយចាប់ពីផលិតផលដែលហួសពេលយូរជាងគេ។ 0៖ ផលិតផលទាំងអស់ដែលដល់ពេលរាប់។ | A count of the products due for counting takes this many products, the most overdue first. 0: all the products due. | home |
| ⏳ à relire | សេចក្តីព្រាងកំណត់ហេតុនៃការបំផ្លាញនឹងត្រូវរៀបចំនៅឱសថស្ថាននីមួយៗរបស់អ្នក ជាមួយស្តុកដែលត្រូវប្រមូលមកវិញ ដែលកំពុងដាក់ដាច់ដោយឡែក។ បន្តឬ? | A draft destruction report is prepared in each of your pharmacies with the recalled stock in quarantine. Continue? | home |
| ⏳ à relire | A រៀងរាល់ | A every | home |
| ⏳ à relire | ការប្រមូលមកវិញដែលបានចាប់ផ្តើមហើយ មិនអាចបោះបង់បានទេ៖ សូមបិទវា នៅពេលស្តុកអស់។ | A launched recall cannot be cancelled: close it once the stock is gone. | home |
| ⏳ à relire | ឡូត៍ដែលទទួលពីអ្នកផ្គត់ផ្គង់ ហើយនឹងផុតកំណត់ក្នុងចំនួនថ្ងៃនេះ ត្រូវការការយល់ព្រមពីឱសថការី។ 0៖ គ្មានការត្រួតពិនិត្យ។ | A lot received from a supplier that expires within this many days needs a pharmacist's approval. 0: no check. | home |
| ⏳ à relire | សារធាតុញៀនមានគម្លាត ឬគម្លាត (ខ្វះ និងលើសបូកបញ្ចូលគ្នា) មានតម្លៃលើសកម្រិតក្នុងការកំណត់៖ អ្នកគ្រប់គ្រងឱសថស្ថានអនុម័តការរាប់។ | A narcotic has a variance, or the variances (shortages and surpluses added up) are worth more than the threshold of the settings: a pharmacies manager approves the count. | home |
| ⏳ à relire | សារធាតុញៀនមានគម្លាត ឬគម្លាតមានតម្លៃលើសកម្រិត៖ អ្នកគ្រប់គ្រងឱសថស្ថានអនុម័តការរាប់នេះ មុនពេលកែតម្រូវស្តុក។ | A narcotic has a variance, or the variances are worth more than the threshold: a pharmacies manager approves this count before the stock is adjusted. | home |
| ⏳ à relire | ឱសថការីបើកការរាប់ស្តុក ហើយជ្រើសអ្នករាប់។ បរិមាណត្រូវបញ្ចូលដោយមិនឃើញ ស្តុក។ គម្លាតបង្ហាញនៅពេលការរាប់បានបញ្ចប់។ | A pharmacist opens a count and chooses who counts. The quantities are entered without seeing the stock; the variances appear when the count is finished. | home |
| ⏳ à relire | ឱសថការីបញ្ជាក់គម្លាតនៃការរាប់ស្តុក។ លើសពីតម្លៃនេះគិតតាមតម្លៃដើម (ខ្វះ និងលើសបូកបញ្ចូលគ្នា) ឬសម្រាប់សារធាតុញៀន អ្នកគ្រប់គ្រងឱសថស្ថានត្រូវអនុម័តជាមុន (0៖ គ្មានកម្រិត)។ | A pharmacist validates the variances of a stock count. Above this value at cost (shortages and surpluses added up), or for a narcotic, a pharmacies manager approves first (0: no threshold). | home |
| ⏳ à relire | ឱសថស្ថានផ្ញើតែស្តុកដែលលើសពីចំនួនថ្ងៃនៃការលក់រំពឹងទុកនេះប៉ុណ្ណោះ (ស្តុកមិនមានចលនា៖ ទាំងអស់)។ | A pharmacy sends only the stock above this many days of its expected sales (dormant stock: all). | home |
| ⏳ à relire | បរិមាណមិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | A quantity cannot be negative. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចបោះបង់បានទេ។ | A report sent to the Ministry cannot be cancelled. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចកែប្រែបានទេ។ | A report sent to the Ministry cannot be changed. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចលុបបានទេ។ | A report sent to the Ministry cannot be deleted. | home |
| ⏳ à relire | ការប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញនឹងត្រូវរៀបចំនៅឱសថស្ថាននីមួយៗរបស់អ្នក ជាមួយស្តុកដែលត្រូវប្រមូលមកវិញ ដែលកំពុងដាក់ដាច់ដោយឡែក។ បន្តឬ? | A return to the supplier is prepared in each of your pharmacies with the recalled stock in quarantine. Continue? | home |
| ⏳ à relire | ការរាប់ស្តុកដែលគម្លាត (ខ្វះ និងលើសបូកបញ្ចូលគ្នា គិតតាមតម្លៃដើម) មានតម្លៃលើសពីនេះ ត្រូវការការអនុម័តពីអ្នកគ្រប់គ្រងឱសថស្ថាន។ គម្លាតលើសារធាតុញៀនតែងតែត្រូវការការអនុម័ត។ 0៖ គ្មានកម្រិត។ | A stock count whose variances (shortages and surpluses added up, at cost) are worth more than this needs the approval of a pharmacies manager. A variance on a narcotic always needs it. 0: no threshold. | home |
| ⏳ à relire | ការលក់នៅម៉ាស៊ីនគិតលុយដែលបំពានច្បាប់ឱសថស្ថាន (ឱសថតាមវេជ្ជបញ្ជាដោយគ្មានវេជ្ជបញ្ជា ឡូត៍ផុតកំណត់ ឬ ឡូត៍ដែលត្រូវបានហៅមកវិញ ការយល់ព្រមដែលមិនបានផ្ទៀងផ្ទាត់…) ត្រូវបានរក្សាទុក ហើយបង្ហាញនៅទីនេះ តាមមូលហេតុ។ ជ្រើសរើសការលក់ ហើយ « សម្គាល់ថាបានពិនិត្យ » ជាមួយសេចក្តីសន្និដ្ឋាន៖ ឱសថការីទទួលខុសត្រូវ ឬអ្នកគ្រប់គ្រងពិនិត្យវា មិនមែន អ្នកដែលបានធ្វើ ឬអនុម័តការលក់នោះទេ។ | A till sale that breaks a pharmacy rule (prescription medicine without a prescription, expired or recalled lot, unchecked approval…) is kept and appears here, grouped by reason. Select sales and « Mark as checked » with a conclusion: the responsible pharmacist or a manager checks them, never the person who made or approved the sale. | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថានពីរ ត្រូវបានស្នើតែនៅពេលវាមានតម្លៃយ៉ាងហោចណាស់ប៉ុណ្ណេះ គិតតាមតម្លៃដើម។ | A transfer between two pharmacies is proposed only if it is worth at least this, at cost. | home |
| ⏳ à relire | ការរាប់ដែលបានបញ្ជាក់រួចមិនអាចបោះបង់បានទេ៖ ស្តុកត្រូវបានកែតម្រូវហើយ។ | A validated count cannot be cancelled: the stock has been adjusted. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ហើយ មិនអាចបោះបង់បានទេ៖ សូមកត់ត្រាការកែតម្រូវជំនួសវិញ។ | A validated deposit cannot be cancelled: record a correction instead. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ហើយ មិនអាចលុបបានទេ។ | A validated deposit cannot be deleted. | home |
| ⏳ à relire | ការបំផ្លាញដែលបានបញ្ជាក់រួចមិនអាចបោះបង់បានទេ៖ ទំនិញលែងមានហើយ។ | A validated destruction cannot be cancelled: the goods are gone. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់ហើយ មិនអាចកែប្រែបានទេ។ | A validated destruction report cannot be changed. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់រួចមិនអាចលុបបានទេ។ | A validated destruction report cannot be deleted. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ ឬបានលុបចោលហើយ មិនអាចកែប្រែបានទេ។ | A validated or cancelled deposit cannot be changed. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់ ឬបានលុបចោលហើយ មិនអាចកែប្រែបានទេ។ | A validated or cancelled destruction report cannot be changed. | home |
| ⏳ à relire | ថ្នាក់ ABC | ABC class | home |
| ⏳ à relire | សំបុត្រដែលបានបោះបង់ | Abandoned tickets | home |
| ⏳ à relire | លើសពីអប្បបរមា ការបញ្ជាទិញនាំស្តុកឡើងដល់ចំនួនថ្ងៃនៃការលក់នេះ។ | Above the minimum, an order brings the stock up to this many days of sales. | home |
| ⏳ à relire | យល់ព្រមទទួលឡូត៍ជិតផុតកំណត់ | Accept short-dated lots | home |
| ⏳ à relire | វិធានការដែលបានអនុវត្ត | Actions taken | home |
| ⏳ à relire | បន្ថែមស្តុកដែលដាក់ដាច់ដោយឡែក | Add quarantine stock | home |
| ⏳ à relire | សូមបន្ថែមឡូត៍ដែលត្រូវបំផ្លាញ។ | Add the lots to destroy. | home |
| ⏳ à relire | បន្ថែមទៅក្នុងការទទួល | Add to the reception | home |
| ⏳ à relire | បន្ថែមដោយដៃ | Added by hand | home |
| ⏳ à relire | របាយការណ៍ប្រតិកម្មមិនល្អនៃឱសថ | Adverse drug reaction report | home |
| ⏳ à relire | បានរាយការណ៍ប្រតិកម្មមិនល្អ (%(report)s, %(seriousness)s)។ | Adverse reaction reported (%(report)s, %(seriousness)s). | home |
| ⏳ à relire | របាយការណ៍ប្រតិកម្មមិនល្អដែលលើកឡើងពីឡូត៍នេះ។ | Adverse reaction reports that name this lot. | home |
| ⏳ à relire | ប្រតិកម្មមិនល្អ | Adverse reactions | home |
| ⏳ à relire | ប្រតិកម្មមិនល្អ៖ %s | Adverse reactions: %s | home |
| ⏳ à relire | ឡូត៍ទាំងអស់ | All lots | home |
| ⏳ à relire | ស្តុកទាំងអស់ | All stock | home |
| ⏳ à relire | បានដាក់ដាច់ដោយឡែករួចហើយ | Already in quarantine | home |
| ⏳ à relire | ឱសថស្ថានមួយផ្សេងទៀតរបស់អ្នកលក់ផលិតផលនេះលឿនជាង៖ ការផ្ទេរអាចជួយសង្គ្រោះឡូត៍នេះបាន។ | Another of your pharmacies that sells this product faster: a transfer could save the lot. | home |
| ⏳ à relire | ថ្នាំអង់ទីប៊ីយ៉ូទិក | Antibiotics | home |
| ⏳ à relire | បានអនុវត្តលើស្តុក | Applied to stock | home |
| ⏳ à relire | ត្រូវអនុម័តលើសពី | Approval above | home |
| ⏳ à relire | ត្រូវការការអនុម័ត | Approval needed | home |
| ⏳ à relire | យ៉ាងហោចណាស់ឱសថមួយត្រូវរក្សាឱ្យត្រជាក់ក្នុងពេលដឹកជញ្ជូន។ | At least one medicine must stay cold during the transport. | home |
| ⏳ à relire | តាមតម្លៃដើមនៃផលិតផលក្នុងឱសថស្ថាន។ | At the cost of the product in the pharmacy. | home |
| ⏳ à relire | តំណាងអាជ្ញាធរ | Authority representative | home |
| ⏳ à relire | មាននៅប្រភព | Available at the source | home |
| ⏳ à relire | មធ្យមភាគនៃ 30 ថ្ងៃចុងក្រោយ ដកការប្រគល់មកវិញ។ | Average of the last 30 days, returns deducted. | home |
| ⏳ à relire | សមតុល្យ | Balance | account, analytic, home |
| ⏳ à relire | ការដាក់ប្រាក់នៅធនាគារ | Bank deposit | home |
| ⏳ à relire | ការដាក់ប្រាក់នៅធនាគារ | Bank deposits | home |
| ⏳ à relire | ពិការភាពពីកំណើត | Birth defect | home |
| ⏳ à relire | ប្រអប់អាចស្កេនបានតែក្នុងការទទួលរបស់ឱសថស្ថានដែលកំពុងដំណើរការប៉ុណ្ណោះ។ | Boxes can only be scanned into a pharmacy reception in progress. | home |
| ⏳ à relire | បែកបាក់ | Breakage | home |
| ⏳ à relire | ម៉ោងមមាញឹក | Busy hours | home |
| ⏳ à relire | សូមទូរស័ព្ទទៅអ្នកជំងឺម្នាក់ៗដែលបានទិញឡូត៍ទាំងនេះ៖ គូស « បានជូនដំណឹង » ហើយកត់ត្រាអ្វីដែលបានព្រមព្រៀង។ ការលក់ដែលគ្មានអ្នកជំងឺ មិនអាចតាមដានបានទេ៖ សូមបិទសេចក្តីជូនដំណឹងនៅក្នុងឱសថស្ថាន។ | Call each patient who bought these lots: tick « Told » and note what was agreed. A sale without a patient cannot be traced: put up a notice in the pharmacy. | home |
| ⏳ à relire | អាចផ្ទេរបាន | Can be transferred | home |
| ⏳ à relire | សាច់ប្រាក់ដែលរាប់បាននៅពេលបិទនីមួយៗ ចាប់ពីកាលបរិច្ឆេទចាប់ផ្តើមក្នុងការកំណត់ ដកប្រាក់ដើមគ្រា ដកការដាក់ប្រាក់ដែលបានបញ្ជាក់។ រៀលតាមអត្រានៃម៉ាស៊ីនគិតលុយ។ | Cash counted at each closing since the start date of the settings, opening float deducted, minus the validated bank deposits; riels at the rate of the tills. | home |
| ⏳ à relire | សាច់ប្រាក់ដែលរាប់បាននៅពេលបិទនីមួយៗ ដកប្រាក់ដើមគ្រា ដកការដាក់ប្រាក់នៅធនាគារ។ រៀងរាល់ថ្ងៃ មានការរំលឹកនៅពេលលើសកម្រិត។ | Cash counted at each closing, opening float deducted, minus the bank deposits. Each day, a reminder above the threshold. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ | Cash differences | home |
| ⏳ à relire | សាច់ប្រាក់ត្រូវដាក់ធនាគារ | Cash to deposit | home |
| ⏳ à relire | សាច់ប្រាក់ត្រូវដាក់នៅធនាគារ៖ %s | Cash to deposit at the bank: %s | home |
| ⏳ à relire | សាច់ប្រាក់ត្រូវដាក់ រាប់ចាប់ពី | Cash to deposit counted from | home |
| ⏳ à relire | សូមជ្រើសទីតាំងដែលត្រូវរាប់។ | Choose the location to count. | home |
| ⏳ à relire | សូមជ្រើសផលិតផលដែលត្រូវរាប់។ | Choose the products to count. | home |
| ⏳ à relire | សូមជ្រើសឡូត៍ដែលត្រូវប្រមូលមកវិញ ឬគូស « ឡូត៍ទាំងអស់ »។ | Choose the recalled lots, or tick « All lots ». | home |
| ⏳ à relire | សូមជ្រើសអ្នកផ្គត់ផ្គង់ដែលទទួលយកស្តុកដែលត្រូវប្រមូលមកវិញ (« ប្រគល់ជូន »)។ | Choose the supplier who takes the recalled stock back (« Return to »). | home |
| ⏳ à relire | សូមជ្រើសរើសអ្នកផ្គត់ផ្គង់។ | Choose the supplier. | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថស្ថានពីរផ្សេងគ្នា។ | Choose two different pharmacies. | home |
| ⏳ à relire | ផលិតផលដែលបានជ្រើស | Chosen products | home |
| ⏳ à relire | បិទការប្រមូលមកវិញ | Close the recall | home |
| ⏳ à relire | បានបិទ | Closed | home |
| ⏳ à relire | បានបិទនៅ | Closed on | home |
| ⏳ à relire | ការបិទ និងការដាក់ប្រាក់មុនកាលបរិច្ឆេទនេះ មិនត្រូវបានរាប់ទេ (ការចាប់ផ្តើមតាមដាន)។ | Closings and bank deposits before this date are ignored (start of the follow-up). | home |
| ⏳ à relire | លេខកូដមិនបានពិនិត្យ | Code not checked | home |
| ⏳ à relire | ខ្សែសង្វាក់ត្រជាក់៖ រក្សាឱសថទាំងនេះនៅចន្លោះ 2 ទៅ 8 °C ក្នុងពេលដឹកជញ្ជូន។ | Cold chain: keep these medicines between 2 and 8 °C during the transport. | home |
| ⏳ à relire | បានគណនា | Computed | home |
| ⏳ à relire | មានសារធាតុញៀន | Contains narcotics | home |
| ⏳ à relire | សារធាតុញៀនមិនត្រូវបានផ្ទេរតាមសំណើទេ៖ %s។ | Controlled drugs are not transferred on a proposal: %s. | home |
| ⏳ à relire | តម្លៃដើមរបស់ឱសថនៅឱសថស្ថានដែលផ្ញើ។ | Cost of the medicine in the sending pharmacy. | home |
| ⏳ à relire | តម្លៃដើមនៃផលិតផលក្នុងសាខា កំណត់ជាស្ថាពរនៅពេលបញ្ជាក់។ | Cost of the product in the branch, fixed at validation. | home |
| ⏳ à relire | ថ្លៃដើមនៃផលិតផលនៅក្នុងសាខា។ | Cost of the product in the branch. | home |
| ⏳ à relire | ការរាប់លើក្រដាសដែលបញ្ចូលពេលក្រោយ៖ ម៉ោងដែលធ្នើត្រូវបានរាប់។ ទទេ៖ ជួរនីមួយៗត្រូវប្រៀបធៀបជាមួយស្តុកនៅម៉ោងដែលបរិមាណរបស់វាត្រូវបានបញ្ចូល។ | Count on paper keyed in later: time at which the shelves were counted. Empty: each line is compared with the stock at the time its quantity is entered. | home |
| ⏳ à relire | សន្លឹករាប់ស្តុក | Count sheet | home |
| ⏳ à relire | ការរាប់បានបញ្ជាក់ដោយ %(user)s៖ គម្លាត %(nb)s បានអនុវត្តលើស្តុក តម្លៃ %(value).2f។ | Count validated by %(user)s: %(nb)s variance(s) applied to the stock, value %(value).2f. | home |
| ⏳ à relire | បានរាប់ | Counted | home, point_of_sale |
| ⏳ à relire | ម៉ោងរាប់ | Counted at | home |
| ⏳ à relire | អ្នករាប់ | Counted by | home |
| ⏳ à relire | បរិមាណរាប់បាន ដក ស្តុកតាមប្រព័ន្ធ គិតតាមតម្លៃដើម៖ តម្លៃអវិជ្ជមានគឺស្តុកដែលបាត់។ សូមដាក់ជាក្រុមតាមមូលហេតុ ផលិតផល ឬអ្នករាប់ ដើម្បីមើលថាស្តុកបាត់ទៅណា។ | Counted minus expected, at cost: a negative value is stock that is missing. Group by reason, product or counter to see where the stock goes. | home |
| ⏳ à relire | បរិមាណរាប់បាន ដក ស្តុកតាមប្រព័ន្ធ គិតតាមតម្លៃដើមរបស់សាខា។ អវិជ្ជមាន៖ ស្តុកបាត់។ | Counted minus expected, at the cost of the branch. Negative: stock is missing. | home |
| ⏳ à relire | បរិមាណរាប់បាន ដក ស្តុកតាមប្រព័ន្ធ។ អវិជ្ជមាន៖ ស្តុកបាត់។ | Counted minus expected. Negative: stock is missing. | home |
| ⏳ à relire | រាប់នៅ | Counted on | home |
| ⏳ à relire | បរិមាណរាប់បាន | Counted quantity | home |
| ⏳ à relire | កំពុងរាប់ | Counting | home |
| ⏳ à relire | ការរាប់បានបញ្ចប់ | Counting finished | home |
| ⏳ à relire | ការរាប់បានបញ្ចប់ដោយ %(user)s៖ រាប់បាន %(counted)s ជួរ មិនទាន់រាប់ %(left)s ជួរ។ | Counting finished by %(user)s: %(counted)s line(s) counted, %(left)s not counted. | home |
| ⏳ à relire | បង្កើតការដឹកជញ្ជូនពីឱសថស្ថានប្រភព (ឡូត៍ផុតកំណត់មុន យកមុន) និងការទទួលនៅទីនេះ។ | Creates the delivery at the source pharmacy (lots picked first-expiry-first-out) and the receipt here. | home |
| ⏳ à relire | កំណត់ត្រាអតិថិជនរបស់អ្នកជំងឺ ប្រសិនបើមាន។ | Customer record of the patient, if they have one. | home |
| ⏳ à relire | ខូចខាត | Damaged | home |
| ⏳ à relire | កាលបរិច្ឆេទនៃការរាប់ចុងក្រោយដែលបានបញ្ជាក់នៃផលិតផលនេះ មុនការរាប់នេះ។ | Date of the last validated count of this product before this one. | home |
| ⏳ à relire | កាលបរិច្ឆេទនៃការរាប់ស្តុកចុងក្រោយដែលបានបញ្ជាក់ ដែលបានរាប់សារធាតុញៀន ឬចិត្តសាស្ត្រ។ | Date of the last validated stock count on which narcotics or psychotropics were counted. | home |
| ⏳ à relire | ចំនួនថ្ងៃមុនផុតកំណត់ | Days before expiry | home |
| ⏳ à relire | ចំនួនថ្ងៃរវាងការបញ្ជាទិញ និងការទទួល ៖ ស្តុកអប្បបរមាគ្របដណ្តប់ការលក់ក្នុងអំឡុងពេលនេះ។ | Days between an order and its reception: the minimum stock covers sales during this time. | home |
| ⏳ à relire | ចំនួនថ្ងៃគ្រប់គ្រាន់ | Days of cover | home |
| ⏳ à relire | ការស្លាប់ | Death | home |
| ⏳ à relire | បណ្ណដាក់ប្រាក់ | Deposit slip | home |
| ⏳ à relire | ដាក់ប្រាក់ដោយ | Deposited by | home |
| ⏳ à relire | ការពិពណ៌នាអំពីប្រតិកម្ម | Description of the reaction | home |
| ⏳ à relire | បំផ្លាញ | Destroy | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញ | Destruction report | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញ៖ ឡូត៍ | Destruction report: lot | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញ | Destruction reports | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញរបស់ %s | Destruction reports of %s | home |
| ⏳ à relire | ការបំផ្លាញ | Destructions | home |
| ⏳ à relire | ពិការភាព | Disability | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ | Discounts | home, point_of_sale |
| ⏳ à relire | ការចែកចាយ | Dispensed | home |
| ⏳ à relire | ប្រភេទនៃការចែកចាយ | Dispensing class | home |
| ⏳ à relire | កំហុសពេលចេញឱសថ | Dispensing error | home |
| ⏳ à relire | ដុល្លារដែលបានដាក់ | Dollars deposited | home |
| ⏳ à relire | ដុល្លារត្រូវដាក់ | Dollars to deposit | home |
| ⏳ à relire | រួចរាល់ | Done | base, helpdesk_mgmt, home, mail |
| ⏳ à relire | មិនមានចលនា | Dormant | home |
| ⏳ à relire | ស្តុកមិនមានចលនា | Dormant stock | home |
| ⏳ à relire | របៀបប្រើ | Dosage | home |
| ⏳ à relire | កម្រិតប្រើ និងចំនួនដង | Dose and frequency | home |
| ⏳ à relire | វគ្គម៉ាស៊ីនគិតលុយនីមួយៗដែលបានបិទ និងរាប់ជាដុល្លារ និងរៀល៖ គម្លាតក្នុងរូបិយប័ណ្ណនីមួយៗ និងតម្លៃរបស់វា បុគ្គលិកដែលបានបិទ និងអ្នកដែលបានទទួលប្រាក់។ អវិជ្ជមាន៖ បាត់ប្រាក់។ | Each closed till session counted in dollars and riels: difference in each currency and its value, the employee who closed the till and those who took payments. Negative: money is missing. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ ឱសថការីទទួលខុសត្រូវត្រូវបានរំលឹកឱ្យដាក់សាច់ប្រាក់ដែលលើសពីតម្លៃនេះ (ជាដុល្លារ)។ 0៖ គ្មានការរំលឹក។ | Each day, the responsible pharmacist is reminded to deposit the cash above this value (in dollars). 0: no reminder. | home |
| ⏳ à relire | ឱសថនីមួយៗដែលទទួល ត្រូវមានកាលបរិច្ឆេទផុតកំណត់ដែលបោះពុម្ពលើប្រអប់។ ឡូត៍ដែលផុតកំណត់លឿនជាងនេះ ត្រូវការការយល់ព្រមពីឱសថការី (0៖ គ្មានការត្រួតពិនិត្យ)។ | Each medicine received needs the expiry date printed on the box. A lot expiring sooner than this needs a pharmacist's approval (0: no check). | home |
| ⏳ à relire | រៀងរាល់ព្រឹក ការផ្ទេរត្រូវបានស្នើរវាងឱសថស្ថានដែលភ្ជាប់គ្នា (« បំពេញស្តុកដោយ »)៖ ឡូត៍ដែលនឹងផុតកំណត់ ស្តុកលើសទៅឱសថស្ថានដែលត្រូវបញ្ជាទិញ ស្តុកមិនមានចលនា។ អ្នកគ្រប់គ្រងឱសថស្ថានជាអ្នកបញ្ជាក់។ សារធាតុញៀនមិនដែលត្រូវបានស្នើទេ។ | Each morning, transfers are proposed between linked pharmacies (« Resupplied by »): lots that would expire, overstock towards a pharmacy that must order, dormant stock. A pharmacies manager validates them. Narcotics are never proposed. | home |
| ⏳ à relire | រៀងរាល់ព្រឹក ការផ្ទេររវាងឱសថស្ថានដែលភ្ជាប់គ្នា (« បំពេញស្តុកដោយ ») ត្រូវបានស្នើ៖ ឡូត៍ដែលនឹងផុតកំណត់នៅទីនេះមុនពេលលក់ ខណៈឱសថស្ថានផ្សេងលក់វាទាន់ពេល ស្តុកលើសទៅឱសថស្ថានដែលត្រូវបញ្ជាទិញ ស្តុកមិនមានចលនាទៅឱសថស្ថានដែលលក់វា។ អ្នកគ្រប់គ្រងឱសថស្ថានបញ្ជាក់ (អាចប្តូរបរិមាណបាន) ឬបដិសេធដោយមានមូលហេតុ។ ឱសថស្ថានដែលផ្ញើរៀបចំការផ្ទេរ ដោយឡូត៍ដែលផុតកំណត់មុនចេញមុន។ សារធាតុញៀនមិនដែលត្រូវបានស្នើទេ។ | Each morning, transfers between linked pharmacies (« Resupplied by ») are proposed: lots that would expire unsold here while another pharmacy sells them in time, overstock towards a pharmacy that must order, dormant stock towards a pharmacy that sells it. A pharmacies manager validates them (quantities can change) or refuses them with a reason; the sending pharmacy prepares the transfer, first-expiring lots first. Narcotics are never proposed. | home |
| ⏳ à relire | កំហុសរាប់លើកមុន | Earlier counting error | home |
| ⏳ à relire | វេចខ្ចប់ / ធ្វើឱ្យអសកម្ម | Encapsulation / inertization | home |
| ⏳ à relire | សូមបញ្ចូលបរិមាណដែលត្រូវប្រគល់វិញ។ | Enter a quantity to return. | home |
| ⏳ à relire | សូមបញ្ចូលកាលបរិច្ឆេទដែលបានផ្ញើរបាយការណ៍ទៅក្រសួង។ | Enter the date the report was sent to the Ministry. | home |
| ⏳ à relire | សូមបញ្ចូលដុល្លារ និងរៀលដែលបានដាក់។ | Enter the dollars and riels deposited. | home |
| ⏳ à relire | សូមបញ្ចូលឡូត៍នៃឱសថដែលសង្ស័យជាមុនសិន។ | Enter the lot of the suspected medicine first. | home |
| ⏳ à relire | សូមបញ្ចូលបរិមាណដែលរកឃើញលើធ្នើសម្រាប់ឡូត៍នីមួយៗ។ គូស « បានរាប់ » សម្រាប់ឡូត៍ដែល លែងមាន។ បន្ថែមជួរសម្រាប់ឡូត៍ដែលមិនមាននៅក្នុងបញ្ជី។ | Enter the quantity found on the shelf for each lot. Tick « Counted » for a lot that is no longer there. Add a line for a lot that is not in the list. | home |
| ⏳ à relire | សូមបញ្ចូលលេខយោងនៃបណ្ណដាក់ប្រាក់។ | Enter the reference of the deposit slip. | home |
| ⏳ à relire | សូមបញ្ចូលឈ្មោះសាក្សីនៃការបំផ្លាញ។ | Enter the witness of the destruction. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ ឡូត៍ផុតកំណត់ត្រូវបានផ្លាស់ពីស្តុករបស់ឱសថស្ថាននីមួយៗ ទៅទីតាំងដាក់ដាច់ដោយឡែក។ | Every day, expired lots are moved from the stock of each pharmacy to its quarantine location. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ ឡូត៍ផុតកំណត់ត្រូវបានផ្លាស់ពីស្តុករបស់ឱសថស្ថាន ទៅទីតាំងដាក់ដាច់ដោយឡែក។ | Every day, expired lots are moved from the stock of the pharmacy to its quarantine location. | home |
| ⏳ à relire | ការលើកលែង | Exceptions | home |
| ⏳ à relire | បញ្ជីការលើកលែង | Exceptions journal | home |
| ⏳ à relire | ស្តុកតាមប្រព័ន្ធ | Expected | home |
| ⏳ à relire | រំពឹងទុកក្នុងមួយថ្ងៃ | Expected per day | home |
| ⏳ à relire | ផុតកំណត់ក្នុងស្តុក | Expired in stock | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់នៅក្នុងស្តុក | Expired lots in stock | home |
| ⏳ à relire | ដាក់ឡូត៍ផុតកំណត់ដាច់ដោយឡែកដោយស្វ័យប្រវត្តិ | Expired lots to quarantine automatically | home |
| ⏳ à relire | ផុតកំណត់ មិនបានកត់ត្រា | Expired, not recorded | home |
| ⏳ à relire | ផុតកំណត់៖ %(product)s ឡូត៍ %(lot)s (%(pharmacy)s) | Expired: %(product)s, lot %(lot)s (%(pharmacy)s) | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល %(days)s ថ្ងៃ៖ %(product)s ឡូត៍ %(lot)s (%(pharmacy)s) | Expires in %(days)s days: %(product)s, lot %(lot)s (%(pharmacy)s) | home |
| ⏳ à relire | ជិតផុតកំណត់ | Expires soon | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល %(days)s ថ្ងៃ ឱសថការីត្រូវយល់ព្រមទទួល៖ %(lots)s | Expires within %(days)s days, a pharmacist must accept: %(lots)s | home |
| ⏳ à relire | ការផុតកំណត់ | Expiries | home |
| ⏳ à relire | ជិតផុតកំណត់ | Expiring soon | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល %s ថ្ងៃ | Expiring within %s days | home |
| ⏳ à relire | ការផុតកំណត់ | Expiry | home |
| ⏳ à relire | ការជូនដំណឹងផុតកំណត់មិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | Expiry alerts cannot be negative. | home |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ខ្វះ ឬកន្លងផុតហើយ (សូមបញ្ចូលកាលបរិច្ឆេទដែលបោះពុម្ពលើប្រអប់)៖ %s | Expiry date missing or past (enter the date printed on the box): %s | home |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ដែលបោះពុម្ពលើប្រអប់នៃឡូត៍ដែលរកឃើញ។ | Expiry date printed on the box of a lot found. | home |
| ⏳ à relire | ការផុតកំណត់នៃឡូត៍ដែលរកឃើញ | Expiry of the lot found | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់បានផ្ញើ | Expiry reminder sent | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់ | Expiry reminders | home |
| ⏳ à relire | ហានិភ័យផុតកំណត់ | Expiry risk | home |
| ⏳ à relire | ឱសថស្ថានដែលលក់លឿនជាង (បច្ចេកទេស) | Faster pharmacies (technical) | home |
| ⏳ à relire | ស្រី | Female | home |
| ⏳ à relire | បំពេញកំណត់ហេតុពីកន្លែងដាក់ដាច់ដោយឡែក បញ្ជាក់នៅចំពោះមុខសាក្សី រួចបោះពុម្ពសម្រាប់ចុះហត្ថលេខា។ ឡូត៍ចេញពីស្តុក និងពីតម្លៃស្តុក ៖ សារធាតុញៀនបង្ហាញក្នុងបញ្ជី។ | Fill the report from the quarantine, validate it in front of the witness, print it for signatures. The lots leave the stock and its value; narcotics appear in the register. | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់លើកទី១ (ថ្ងៃ) | First expiry alert (days) | home |
| ⏳ à relire | រកឃើញលើធ្នើ មិនមាននៅក្នុងស្តុកនៅពេលចាប់ផ្តើមរាប់។ | Found on the shelf, not in the stock when the count was started. | home |
| ⏳ à relire | ថ្ងៃសុក្រ | Friday | home, hr_homeworking |
| ⏳ à relire | ពីសាខា | From branch | home |
| ⏳ à relire | ពីឱសថស្ថាន | From pharmacy | home |
| ⏳ à relire | តាមការលក់ | From sales | home |
| ⏳ à relire | តាមតម្លៃលក់គិតតាមតម្លៃដើមក្នុងរយៈពេល 90 ថ្ងៃ នៅពេលចាប់ផ្តើមរាប់៖ A = ផលិតផលដែលបង្កើតបាន 80 % នៃតម្លៃនោះ, B = 15 % បន្ទាប់, C = ផលិតផលដែលនៅសល់ និងផលិតផលដែលមិនបានលក់។ | From the value sold at cost in 90 days when the count was started: A = the products that make 80 % of it, B = the next 15 %, C = the rest and the products not sold. | home |
| ⏳ à relire | ផលចំណេញ | Gain | home |
| ⏳ à relire | សូមដាក់បរិមាណឱ្យឱសថយ៉ាងហោចណាស់មួយនៃ %s។ | Give a quantity to at least one medicine of %s. | home |
| ⏳ à relire | សូមបញ្ចូលមូលហេតុនៃការបដិសេធជាមុនសិន (វាល « មូលហេតុនៃការបដិសេធ »)។ | Give the reason for the refusal first (field « Reason for refusal »). | home |
| ⏳ à relire | សូមផ្តល់មូលហេតុនៃគម្លាតរបស់សារធាតុញៀននីមួយៗ៖ %s។ | Give the reason for the variance of each narcotic: %s. | home |
| ⏳ à relire | ប្រគល់ឱ្យអាជ្ញាធរសុខាភិបាល | Handed to the health authority | home |
| ⏳ à relire | មានឡូត៍ដែលរកឃើញ | Has lots found | home |
| ⏳ à relire | ការសម្រាកពេទ្យ ឬបន្តការសម្រាកពេទ្យ | Hospitalisation or longer stay | home |
| ⏳ à relire | ម៉ោង | Hour | home, point_of_sale |
| ⏳ à relire | របៀបទាក់ទងអ្នកជំងឺ អ្វីដែលបានព្រមព្រៀង (យកប្រអប់មកវិញ…)។ | How the patient was reached, what was agreed (bring the box back…). | home |
| ⏳ à relire | ចូល | In | home, point_of_sale |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | In quarantine | home |
| ⏳ à relire | ក្នុងស្តុក គ្មានការលក់ក្នុងរយៈពេល 90 ថ្ងៃ។ | In stock, no sale in 90 days. | home |
| ⏳ à relire | ក្នុងស្តុករបស់ឱសថស្ថាន មិនទាន់ផុតកំណត់ (មិនរាប់កន្លែងដាច់ដោយឡែក)។ | In the stock of the pharmacy, not expired (quarantine excluded). | home |
| ⏳ à relire | ជាឯកតារបស់ឱសថ (គ្រាប់ កន្សោម…)។ | In the unit of the medicine (tablets, capsules…). | home |
| ⏳ à relire | ដុតកម្ទេច | Incineration | home |
| ⏳ à relire | កំពុងមកដល់ | Incoming | home, stock |
| ⏳ à relire | ជំនួសការទិញ | Instead of a purchase | home |
| ⏳ à relire | ការសម្រេចផ្ទៃក្នុង | Internal decision | home |
| ⏳ à relire | រក្សាទុក | Keep | home |
| ⏳ à relire | ការរាប់សារធាតុញៀនចុងក្រោយ | Last narcotics count | home |
| ⏳ à relire | ការលក់ចុងក្រោយ | Last sale | home |
| ⏳ à relire | ឆ្នាំមុន ការលក់នៃ 30 ថ្ងៃខាងមុខ ធៀបនឹង 30 ថ្ងៃកន្លងមក ៖ ការប្រែប្រួលនៃឱសថស្ថានទាំងមូល គុណនឹងការប្រែប្រួលនៃផលិតផលនេះនៅគ្រប់ឱសថស្ថាន។ រាប់តិចជាង នៅពេលការលក់ឆ្នាំមុនមានតិច ឬមិនទៀងទាត់ ៖ ចន្លោះ 0.5 និង 3 ៖ 1 ៖ គ្មានការលក់ឆ្នាំមុននៅពេលនោះ។ | Last year, sales of the coming 30 days compared with the past 30 days: change of the whole pharmacy, times the change of this product in all pharmacies. Counts less when last year's sales were few or irregular; between 0.5 and 3; 1: no sale last year at that time. | home |
| ⏳ à relire | ចាប់ផ្តើមការប្រមូលមកវិញ | Launch the recall | home |
| ⏳ à relire | ចាប់ផ្តើមដោយ | Launched by | home |
| ⏳ à relire | ចាប់ផ្តើមនៅ | Launched on | home |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូន | Lead time | home |
| ⏳ à relire | គំរាមកំហែងដល់អាយុជីវិត | Life-threatening | home |
| ⏳ à relire | ជួរ | Lines | home, sale_management |
| ⏳ à relire | ម៉ោងក្នុងស្រុករបស់ឱសថស្ថាន។ | Local time of the pharmacy. | home |
| ⏳ à relire | ទីតាំង | Location | fieldservice, fieldservice_portal, home, hr, stock |
| ⏳ à relire | ទីតាំងដែលត្រូវរាប់ | Location to count | home |
| ⏳ à relire | ការខាតបង់ | Losses | home |
| ⏳ à relire | ការខាតបង់ (ការបំផ្លាញ) | Losses (destructions) | home |
| ⏳ à relire | ឡូត៍ %s ជារបស់ឱសថស្ថានផ្សេង។ | Lot %s belongs to another pharmacy. | home |
| ⏳ à relire | ឡូត៍ %s៖ មិនអាចផ្ញើលើសពីបរិមាណដែលមានហានិភ័យបានទេ។ | Lot %s: no more than the quantity at risk can be sent. | home |
| ⏳ à relire | ឡូត៍ដែលរកឃើញ | Lot found | home |
| ⏳ à relire | ឡូត៍ដែលបោះពុម្ពលើប្រអប់ នៅពេលវាមិនមាននៅក្នុងបញ្ជី៖ បង្កើតនៅពេលបញ្ជាក់ការរាប់។ | Lot printed on the box when it is not in the list: created when the count is validated. | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ | Lot recall | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ៖ ការលក់ | Lot recall: sale | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ៖ ស្តុកដែលរកឃើញ | Lot recall: stock found | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់នៅទីនេះមុនពេលលក់៖ ឡូត៍នេះហើយដែលត្រូវផ្ញើ។ | Lot that would expire unsold here: it is the one sent. | home |
| ⏳ à relire | ឡូត៍ដែលឱសថការីយល់ព្រមទទួល ទោះជាអាយុកាលនៅសល់ខ្លី (បច្ចេកទេស៖ ផលិតផល ឡូត៍ កាលបរិច្ឆេទ)។ | Lots accepted by a pharmacist despite a short shelf life (technical: product, lot, date). | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | Lots expiring soon | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនពេលលក់អស់ តាមល្បឿនលក់បច្ចុប្បន្ន (ផុតកំណត់មុន លក់មុន) ជាមួយតម្លៃតាមតម្លៃដើម។ គណនាឡើងវិញរៀងរាល់ព្រឹក។ « Sells faster » ៖ ឱសថស្ថានផ្សេងដែលអាចលក់ឡូត៍ទាន់ពេល។ | Lots that will expire before being sold at the current pace of sales (first-expiring lots sold first), with their value at cost. Recomputed every morning. « Sells faster »: another pharmacy that could sell the lot in time (Request stock from that pharmacy). | home |
| ⏳ à relire | ឡូត៍ដែលត្រូវរាប់ | Lots to count | home |
| ⏳ à relire | ប្រុស | Male | home |
| ⏳ à relire | សម្គាល់ថាបានផ្ញើទៅក្រសួង | Mark as sent to the Ministry | home |
| ⏳ à relire | បញ្ឈប់ឱសថ កាត់បន្ថយកម្រិតប្រើ បញ្ជូនទៅវេជ្ជបណ្ឌិត… | Medicine stopped, dose reduced, sent to a doctor… | home |
| ⏳ à relire | ឱសថដែលបានផ្តល់ | Medicines dispensed | home |
| ⏳ à relire | សម្រាប់ឱសថតែប៉ុណ្ណោះ ៖ តាមវេជ្ជបញ្ជា តាមការអនុញ្ញាតពិសេសរបស់ឱសថការី ឬគ្មានវេជ្ជបញ្ជា។ | Medicines only: on prescription, on a pharmacist's exception, or without prescription. | home |
| ⏳ à relire | វិធីសាស្ត្រ | Method | home, hr_attendance |
| ⏳ à relire | ច្បាប់ស្តុកអប្បបរមា | Minimum Inventory Rule | home |
| ⏳ à relire | អប្បបរមា និងអតិបរមាគណនាតាមការលក់របស់ឱសថស្ថាន ធ្វើបច្ចុប្បន្នភាពរៀងរាល់សប្តាហ៍។ ច្បាប់ដែលធ្វើដោយដៃមិនដែលត្រូវបានកែប្រែទេ។ | Minimum and maximum computed from the sales of the pharmacy, updated every week. Rules made by hand are never changed. | home |
| ⏳ à relire | អាយុកាលនៅសល់អប្បបរមា | Minimum shelf life | home |
| ⏳ à relire | អាយុកាលនៅសល់អប្បបរមាពេលទទួល (ថ្ងៃ) | Minimum shelf life at reception (days) | home |
| ⏳ à relire | ក្រសួងសុខាភិបាល | Ministry of Health | home |
| ⏳ à relire | លេខយោងរបស់ក្រសួង | Ministry reference | home |
| ⏳ à relire | ខ្វះ | Missing | home |
| ⏳ à relire | ថ្ងៃច័ន្ទ | Monday | home, hr_homeworking |
| ⏳ à relire | ការរាប់សារធាតុញៀនប្រចាំខែ (%s) | Monthly count of narcotics (%s) | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | Move to quarantine | home |
| ⏳ à relire | ការផ្ទេរទៅកន្លែងដាក់ដាច់ដោយឡែក | Moves to quarantine | home |
| ⏳ à relire | ការរាប់របស់ខ្ញុំ | My counts | home |
| ⏳ à relire | ឈ្មោះ និងតួនាទីរបស់អ្នកដែលធ្វើជាសាក្សីនៃការបំផ្លាញ។ | Name and role of the person who witnesses the destruction. | home |
| ⏳ à relire | ឈ្មោះ ឬអក្សរកាត់ តាមការយល់ព្រមរបស់អ្នកជំងឺ។ | Name or initials, as the patient agrees. | home |
| ⏳ à relire | សារធាតុញៀន | Narcotic | home |
| ⏳ à relire | សារធាតុញៀន | Narcotics | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ | Narcotics and psychotropics | home |
| ⏳ à relire | សារធាតុញៀនត្រូវបំផ្លាញនៅចំពោះមុខតំណាងអាជ្ញាធរសុខាភិបាល៖ សូមបញ្ចូលឈ្មោះរបស់គាត់។ | Narcotics are destroyed in front of a representative of the health authority: enter their name. | home |
| ⏳ à relire | សារធាតុញៀន ឬចិត្តសាស្ត្រ៖ បំផ្លាញនៅចំពោះមុខតំណាងអាជ្ញាធរសុខាភិបាល។ | Narcotics or psychotropics: destroyed in front of a representative of the health authority. | home |
| ⏳ à relire | បញ្ជីសារធាតុញៀន | Narcotics register | home |
| ⏳ à relire | បញ្ជីសារធាតុញៀន (PDF) | Narcotics register (PDF) | home |
| ⏳ à relire | ត្រូវការតែនៅពេលបិទការប្រមូលមកវិញ ខណៈស្តុកនៃឡូត៍នៅសល់ក្នុងឱសថស្ថាន។ | Needed only to close a recall while stock of the lots is still in a pharmacy. | home |
| ⏳ à relire | មិនទាន់មានការរាយការណ៍ប្រតិកម្មមិនល្អទេ | No adverse reaction reported | home |
| ⏳ à relire | មិនទាន់មានការដាក់ប្រាក់នៅធនាគារទេ | No bank deposit yet | home |
| ⏳ à relire | មិនទាន់មានគម្លាតសាច់ប្រាក់ទេ | No cash difference yet | home |
| ⏳ à relire | មិនទាន់មានការបំផ្លាញនៅឡើយ | No destruction yet | home |
| ⏳ à relire | គ្មានការបញ្ចុះតម្លៃ ការសងប្រាក់វិញ ជួរដែលបានលុប ឬសំបុត្រដែលបានបោះបង់ | No discount, refund, deleted line or abandoned ticket | home |
| ⏳ à relire | គ្មានការលើកលែង | No dispensing exception | home |
| ⏳ à relire | គ្មានការប្រមូលឡូត៍មកវិញទេ | No lot recall | home |
| ⏳ à relire | គ្មានលេខ | No number | home |
| ⏳ à relire | មិនទាន់មានវេជ្ជបញ្ជា | No prescription yet | home |
| ⏳ à relire | គ្មានផលិតផលណាដល់ពេលត្រូវរាប់ទេ។ | No product is due for counting. | home |
| ⏳ à relire | គ្មានស្តុកដែលត្រូវប្រមូលមកវិញ ដែលកំពុងដាក់ដាច់ដោយឡែក ត្រូវបញ្ចេញនៅឱសថស្ថានរបស់អ្នកទេ។ | No recalled stock in quarantine to send out in your pharmacies. | home |
| ⏳ à relire | គ្មានការលក់ត្រូវពិនិត្យ | No sale to check | home |
| ⏳ à relire | គ្មានការរាប់ស្តុកត្រូវធ្វើទេ | No stock count to do | home |
| ⏳ à relire | គ្មានស្តុកនៅក្នុងឱសថស្ថានទេ | No stock in the pharmacies | home |
| ⏳ à relire | មិនទាន់មានការផ្ទេរស្តុកដែលបានទទួលនៅឡើយទេ | No stock transfer received yet | home |
| ⏳ à relire | មិនអាចរៀបចំការផ្ទេរពី %(source)s ទៅ %(destination)s បានទេ។ | No transfer could be prepared from %(source)s to %(destination)s. | home |
| ⏳ à relire | គ្មានការផ្ទេរដែលត្រូវស្នើទេ | No transfer to propose | home |
| ⏳ à relire | គ្មានគម្លាតក្នុងការរាប់ស្តុកដែលបានបញ្ជាក់ទេ | No variance in the validated stock counts | home |
| ⏳ à relire | គ្មានគម្លាតត្រូវរាប់ឡើងវិញទេ។ | No variance to recount. | home |
| ⏳ à relire | គ្មាននរណាត្រូវទូរស័ព្ទទៅទេ៖ សូមបិទសេចក្តីជូនដំណឹងនៅក្នុងឱសថស្ថាន។ | Nobody to call: put up a notice in the pharmacy. | home |
| ⏳ à relire | មិនបានបន្ថែម (ទុកក្នុងប្រអប់ខាងលើ)៖ | Not added (left in the box above): | home |
| ⏳ à relire | មិនទាន់ជាសះស្បើយ | Not recovered | home |
| ⏳ à relire | មិនធ្ងន់ធ្ងរ | Not serious | home |
| ⏳ à relire | កំណត់ចំណាំ | Note | base, home, mail |
| ⏳ à relire | កំណត់ចំណាំ… | Notes… | home |
| ⏳ à relire | មិនទាន់បានរាប់អ្វីនៅឡើយទេ។ | Nothing has been counted yet. | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? គ្មានឡូត៍មានហានិភ័យ ឬសូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ)។ | Nothing here? No lot at risk, or tick the pharmacies in the company switcher (top right). | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? សូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ)។ | Nothing here? Tick the pharmacies in the company switcher (top right). | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? សូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ) ៖ ការលក់របស់ពួកវាត្រូវបានកត់ត្រានៅក្នុងសាខានៃឱសថស្ថាននីមួយៗ។ | Nothing here? Tick the pharmacies in the company switcher (top right): their sales are recorded in each pharmacy's branch. | home |
| ⏳ à relire | គ្មានស្តុកក្នុងវិសាលភាពនេះទេ។ | Nothing in stock in this scope. | home |
| ⏳ à relire | កាលបរិច្ឆេទសេចក្តីជូនដំណឹង | Notice date | home |
| ⏳ à relire | លេខយោងនៃសេចក្តីជូនដំណឹង | Notice reference | home |
| ⏳ à relire | លេខ ឬលេខយោងនៃសេចក្តីជូនដំណឹងអំពីការប្រមូលមកវិញដែលបានទទួល។ | Number or reference of the recall notice received. | home |
| ⏳ à relire | ក្នុងនោះ | Of which | home |
| ⏳ à relire | តាមការអនុញ្ញាតពិសេស | On exception | home |
| ⏳ à relire | តាមវេជ្ជបញ្ជា | On prescription | home |
| ⏳ à relire | កំពុងដឹកជញ្ជូន | On the way | home |
| ⏳ à relire | នៅពេលចាប់ផ្តើម ម៉ាស៊ីនគិតលុយបដិសេធឡូត៍ទាំងនោះ ហើយស្តុករបស់វាត្រូវដាក់ដាច់ដោយឡែកនៅ គ្រប់ឱសថស្ថាន។ មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចចាប់ផ្តើមការប្រមូលមកវិញ។ | Once launched, the lots are refused by the tills and their stock is moved to quarantine in every pharmacy. Only a pharmacies manager can launch a recall. | home |
| ⏳ à relire | មួយកូដក្នុងមួយបន្ទាត់៖ ស្កេនប្រអប់នីមួយៗ ឧបករណ៍ស្កេននឹងបន្ថែមបន្ទាត់។ | One code per line: scan each box, the scanner adds the line. | home |
| ⏳ à relire | ទីតាំងមួយ | One location | home |
| ⏳ à relire | មានតែការរាប់ដែលកំពុងរង់ចាំការបញ្ជាក់ប៉ុណ្ណោះ ដែលអាចរាប់ឡើងវិញបាន។ | Only a count waiting for validation can be recounted. | home |
| ⏳ à relire | មានតែការរាប់ដែលកំពុងរង់ចាំការបញ្ជាក់ប៉ុណ្ណោះ ដែលអាចបញ្ជាក់បាន។ | Only a count waiting for validation can be validated. | home |
| ⏳ à relire | មានតែការដាក់ប្រាក់ដែលជាសេចក្តីព្រាងប៉ុណ្ណោះ ដែលអាចបញ្ជាក់បាន។ | Only a draft deposit can be validated. | home |
| ⏳ à relire | មានតែកំណត់ហេតុនៃការបំផ្លាញដែលជាសេចក្តីព្រាងប៉ុណ្ណោះ ដែលអាចបញ្ជាក់បាន។ | Only a draft destruction report can be validated. | home |
| ⏳ à relire | មានតែការរាប់ដែលជាសេចក្តីព្រាង ឬបានបោះបង់ប៉ុណ្ណោះ ដែលអាចលុបបាន។ | Only a draft or cancelled count can be deleted. | home |
| ⏳ à relire | មានតែការប្រមូលមកវិញដែលជាសេចក្តីព្រាង ឬបានបោះបង់ប៉ុណ្ណោះ ដែលអាចលុបបាន។ | Only a draft or cancelled recall can be deleted. | home |
| ⏳ à relire | មានតែជួរដែលបន្ថែមដោយដៃប៉ុណ្ណោះ ដែលអាចដកចេញបាន ខណៈការរាប់នៅបើក។ | Only a line added by hand can be removed, while the count is open. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចអនុម័តការរាប់ស្តុកបាន។ | Only a pharmacies manager can approve a stock count. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចបិទការប្រមូលមកវិញបាន។ | Only a pharmacies manager can close a recall. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចចាប់ផ្តើមការប្រមូលមកវិញបាន៖ វាពាក់ព័ន្ធនឹងគ្រប់ឱសថស្ថាន។ | Only a pharmacies manager can launch a recall: it concerns every pharmacy. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចគណនាការថ្លឹងថ្លែងស្តុកឡើងវិញ។ | Only a pharmacies manager can recompute the stock balancing. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចបញ្ជូនការរាប់ស្តុកត្រឡប់វិញបាន។ | Only a pharmacies manager can send a stock count back. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចធ្វើបច្ចុប្បន្នភាពច្បាប់បំពេញស្តុកបាន។ | Only a pharmacies manager can update the reordering rules. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលបញ្ជាក់ ឬបដិសេធការផ្ទេរស្តុក។ | Only a pharmacies manager validates or refuses a stock transfer. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចយល់ព្រមទទួលឡូត៍ជិតផុតកំណត់បាន។ | Only a pharmacist can accept short-dated lots. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចកែប្រែការរាប់ស្តុកបាន។ | Only a pharmacist can change a stock count. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចដាក់ឡូត៍ក្នុងកន្លែងដាច់ដោយឡែកបាន។ | Only a pharmacist can move lots to quarantine. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចបើក ពិនិត្យ ឬបោះបង់ការរាប់ស្តុកបាន។ | Only a pharmacist can open, review or cancel a stock count. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចរៀបចំការប្រមូលមកវិញបាន។ | Only a pharmacist can prepare a recall. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចរៀបចំ ឬបញ្ជាក់ការបំផ្លាញបាន។ | Only a pharmacist can prepare or validate a destruction. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចគណនាហានិភ័យផុតកំណត់ឡើងវិញបាន។ | Only a pharmacist can recompute the expiry risk. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចកត់ត្រាការដាក់ប្រាក់នៅធនាគារបាន។ | Only a pharmacist can record a bank deposit. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចរាយការណ៍ប្រតិកម្មមិនល្អបាន។ | Only a pharmacist can report an adverse reaction. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះដែលអាចប្រគល់ទំនិញជូនអ្នកផ្គត់ផ្គង់វិញបាន។ | Only a pharmacist can return goods to a supplier. | home |
| ⏳ à relire | មានតែអ្នកបង្កើត ឬអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចលុបការប្រមូលមកវិញបាន។ | Only its author or a pharmacies manager can delete a recall. | home |
| ⏳ à relire | អាចបញ្ចូលបានតែបរិមាណដែលរាប់បានប៉ុណ្ណោះ។ | Only the counted quantities can be entered. | home |
| ⏳ à relire | មានតែអ្នករាប់ ឬឱសថការីប៉ុណ្ណោះដែលអាចបញ្ចប់ការរាប់នេះបាន។ | Only the person counting or a pharmacist can finish this count. | home |
| ⏳ à relire | លើការលក់ដែលត្រូវប្រមូលមកវិញ អាចកែប្រែបានតែការជូនដំណឹងទៅអ្នកជំងឺប៉ុណ្ណោះ។ | Only whether the patient was told can be changed on a recalled sale. | home |
| ⏳ à relire | ឱសថផ្សេងទៀតដែលកំពុងប្រើ | Other medicines taken | home |
| ⏳ à relire | របាយការណ៍ផ្សេងទៀតលើឡូត៍នេះ | Other reports on this lot | home |
| ⏳ à relire | ព្រឹត្តិការណ៍វេជ្ជសាស្ត្រធ្ងន់ធ្ងរផ្សេងទៀត | Other serious medical event | home |
| ⏳ à relire | ចេញ | Out | home, point_of_sale |
| ⏳ à relire | លទ្ធផល | Outcome | home |
| ⏳ à relire | ក្រៅកន្លែងដាក់ដាច់ដោយឡែក | Outside quarantine | home |
| ⏳ à relire | ស្តុកលើស | Overstock | home |
| ⏳ à relire | ស្គាល់អ្នកជំងឺ | Patient known | home |
| ⏳ à relire | កំណត់ត្រាអ្នកជំងឺ | Patient record | home |
| ⏳ à relire | អ្នកជំងឺដែលត្រូវជូនដំណឹង | Patients to tell | home |
| ⏳ à relire | ឱសថស្ថានដែលពាក់ព័ន្ធ | Pharmacies concerned | home |
| ⏳ à relire | ឱសថស្ថានដែលអាចផ្ញើស្តុកមកឱសថស្ថាននេះ (ការផ្ទេរ វិធានបំពេញស្តុក)។ | Pharmacies that can send stock to this one (transfers, reordering rules). | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរំលឹកផុតកំណត់ និងការដាក់ដាច់ដោយឡែក | Pharmacies: expiry reminders and quarantine | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរាប់សារធាតុញៀនប្រចាំខែ | Pharmacies: monthly count of narcotics | home |
| ⏳ à relire | ឱសថស្ថាន៖ រំលឹកឱ្យដាក់សាច់ប្រាក់នៅធនាគារ | Pharmacies: remind to deposit the cash | home |
| ⏳ à relire | ឱសថស្ថាន ៖ ច្បាប់បំពេញស្តុកតាមការលក់ | Pharmacies: reordering rules from sales | home |
| ⏳ à relire | ឱសថស្ថាននៃសាខាដែលម៉ាស៊ីនគិតលុយនេះជាកម្មសិទ្ធិ។ | Pharmacy of the branch this till belongs to. | home |
| ⏳ à relire | ឱសថស្ថានដែលទទួលទំនិញពីអ្នកផ្គត់ផ្គង់។ | Pharmacy receiving goods from a supplier. | home |
| ⏳ à relire | ទីកន្លែង | Place | home |
| ⏳ à relire | របាយការណ៍ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Orders Report | home |
| ⏳ à relire | រៀបចំការប្រមូលមកវិញ | Prepare a recall | home |
| ⏳ à relire | រៀបចំការប្រគល់វិញ | Prepare the return | home |
| ⏳ à relire | ឱសថតាមវេជ្ជបញ្ជាដែលលក់ដោយគ្មានវេជ្ជបញ្ជា ដោយមានការអនុម័តពីឱសថការី បង្ហាញនៅទីនេះជាមួយមូលហេតុ។ | Prescription medicines sold without a prescription, approved by a pharmacist, appear here with their reason. | home |
| ⏳ à relire | វេជ្ជបញ្ជាដែលកត់ត្រានៅបញ្ជរគិតប្រាក់ បង្ហាញនៅទីនេះ ជាមួយឱសថដែលបានផ្តល់។ | Prescriptions recorded at the till appear here, with the medicines dispensed. | home |
| ⏳ à relire | ការរាប់លើកមុន | Previous count | home |
| ⏳ à relire | បោះពុម្ពសន្លឹករាប់ស្តុក | Print the count sheet | home |
| ⏳ à relire | បោះពុម្ពបញ្ជីសារធាតុញៀន | Print the narcotics register | home |
| ⏳ à relire | បោះពុម្ពកំណត់ត្រានៃការប្រមូលមកវិញ | Print the recall log | home |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍គម្លាត | Print the variance report | home |
| ⏳ à relire | ផលិតផលត្រូវចាត់ថ្នាក់តាមតម្លៃលក់ក្នុងរយៈពេល 90 ថ្ងៃ៖ A = 80 % នៃតម្លៃនោះ, B = 15 % បន្ទាប់, C = ដែលនៅសល់។ ការរាប់ផលិតផលដល់ពេលត្រូវរាប់ យកផលិតផលដែលហួសពេលយូរជាងគេមុន (0 ថ្ងៃ៖ មិនរាប់ថ្នាក់នោះ; 0 ផលិតផល៖ ផលិតផលទាំងអស់ដែលដល់ពេលរាប់)។ | Products are ranked by the value sold in 90 days: A = 80 % of it, B = the next 15 %, C = the rest. A count of the products due for counting takes the most overdue first (0 days: class not counted; 0 products: all the products due). | home |
| ⏳ à relire | ផលិតផលដល់ពេលត្រូវរាប់ | Products due for counting | home |
| ⏳ à relire | ផលិតផលដែលបង្កើតបាន 80 % នៃតម្លៃលក់ក្នុងរយៈពេល 90 ថ្ងៃ។ 0៖ មិនរាប់ដោយការរាប់វិលជុំ។ | Products that make 80 % of the value sold in 90 days. 0: not counted by the rolling count. | home |
| ⏳ à relire | ផលិតផលដែលបង្កើតបាន 15 % បន្ទាប់នៃតម្លៃលក់។ 0៖ មិនរាប់ដោយការរាប់វិលជុំ។ | Products that make the next 15 % of the value sold. 0: not counted by the rolling count. | home |
| ⏳ à relire | ផលិតផលដែលត្រូវរាប់ | Products to count | home |
| ⏳ à relire | សំណើ | Proposal | home |
| ⏳ à relire | បានស្នើ | Proposed | home |
| ⏳ à relire | ស្នើ៖ អ្នកផ្គត់ផ្គង់នៃការទទួលចុងក្រោយនៃឡូត៍ទាំងនេះ។ | Proposed: the supplier of the last reception of these lots. | home |
| ⏳ à relire | ការទិញ | Purchase | account, home |
| ⏳ à relire | ការទិញដែលបានជៀសវាង | Purchases avoided | home |
| ⏳ à relire | បរិមាណ និងការលក់ឱសថ តាមប្រភេទព្យាបាល ដែលលក់តាមវេជ្ជបញ្ជា តាមការអនុញ្ញាតពិសេសរបស់ឱសថការី ឬគ្មានវេជ្ជបញ្ជា។ តម្រង « ថ្នាំអង់ទីប៊ីយ៉ូទិក » អនុញ្ញាតឱ្យតាមដានថ្នាំអង់ទីប៊ីយ៉ូទិកដែលលក់ដោយគ្មានវេជ្ជបញ្ជា។ | Quantities and sales of medicines, by therapeutic class, sold on prescription, on a pharmacist's exception or without prescription. Use the « Antibiotics » filter to follow antibiotics sold without prescription. | home |
| ⏳ à relire | បរិមាណដែលបានបន្ថែម ឬដកចេញពីស្តុកនៅពេលបញ្ជាក់។ ការខ្វះត្រូវអនុវត្តតែមួយផ្នែក នៅពេលស្តុកត្រូវបានលក់ក្នុងពេលនោះ៖ ស្តុកមិនដែលធ្លាក់ក្រោមសូន្យទេ។ | Quantity added to or removed from the stock at validation. A shortage is applied in part when the stock was sold in the meantime: the stock never goes below zero. | home |
| ⏳ à relire | បរិមាណដែលរកឃើញ | Quantity found | home |
| ⏳ à relire | បរិមាណក្នុងស្តុករបស់ឱសថស្ថាននីមួយៗ (រួមទាំងទំនិញដាក់ដាច់ដោយឡែក) គុណនឹងថ្លៃដើមនៃផលិតផល នៅក្នុងសាខារបស់ឱសថស្ថាន។ | Quantity in the stock of each pharmacy (quarantine included) times the cost of the product in the pharmacy's branch. | home |
| ⏳ à relire | បរិមាណផលិតផលក្នុងស្តុកនេះ គិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល | Quantity of products in this quant, in the default unit of measure of the product | home, stock |
| ⏳ à relire | បរិមាណបានលក់ | Quantity sold | home |
| ⏳ à relire | បរិមាណដែលនៅសល់ក្នុងស្តុកនៅថ្ងៃផុតកំណត់ ប្រសិនបើការលក់បន្តតាមល្បឿនបច្ចុប្បន្ន (ផុតកំណត់មុន លក់មុន)។ | Quantity still in stock at the expiry date if sales go on at the current pace, first-expiring lots sold first. | home |
| ⏳ à relire | បរិមាណត្រូវផ្ញើ គិតជាឯកតារបស់ឱសថ។ 0៖ មិនផ្ញើ។ | Quantity to send, in the unit of the medicine. 0: not sent. | home |
| ⏳ à relire | បរិមាណស្តុកតាមទីតាំង | Quants | home |
| ⏳ à relire | ប្រតិកម្ម | Reaction | home |
| ⏳ à relire | ប្រតិកម្មចាប់ផ្តើមនៅ | Reaction began on | home |
| ⏳ à relire | កាលបរិច្ឆេទប្រតិកម្ម | Reaction date | home |
| ⏳ à relire | មូលហេតុនៃការបិទ ខណៈនៅសល់ស្តុក | Reason for closing with stock left | home |
| ⏳ à relire | មូលហេតុដែលមានក្នុងសេចក្តីជូនដំណឹង… | Reason given by the notice… | home |
| ⏳ à relire | ការប្រមូលមកវិញ | Recall | home |
| ⏳ à relire | ការប្រមូលមកវិញ %(recall)s (%(reference)s) | Recall %(recall)s (%(reference)s) | home |
| ⏳ à relire | ការប្រមូលមកវិញ %(recall)s៖ ដាក់ឡូត៍ %(lots)s ដោយឡែក | Recall %(recall)s: put aside lot(s) %(lots)s | home |
| ⏳ à relire | ការប្រមូលមកវិញដោយក្រុមហ៊ុនផលិត ឬក្រសួង | Recall by the manufacturer or the Ministry | home |
| ⏳ à relire | ការប្រមូលមកវិញត្រូវបានបិទដោយ %(user)s៖ នៅសល់ %(qty)s ក្នុងឱសថស្ថាន។ | Recall closed by %(user)s: %(qty)s left in the pharmacies. | home |
| ⏳ à relire | ការប្រមូលមកវិញត្រូវបានចាប់ផ្តើមដោយ %(user)s៖ ឡូត៍ %(nb)s រកឃើញ %(qty)s នៅឱសថស្ថាន %(pharmacies)s ហើយបានដាក់ដាច់ដោយឡែក។ | Recall launched by %(user)s: %(nb)s lot(s), %(qty)s found in %(pharmacies)s pharmacy(ies), moved to quarantine. | home |
| ⏳ à relire | កំណត់ត្រានៃការប្រមូលមកវិញ | Recall log | home |
| ⏳ à relire | ប្រមូលមកវិញដោយ | Recalled by | home |
| ⏳ à relire | ឡូត៍ដែលត្រូវប្រមូលមកវិញ | Recalled lots | home |
| ⏳ à relire | បានទទួលនៅ | Received on | home |
| ⏳ à relire | ការលក់/ថ្ងៃ អ្នកទទួល | Receiver sales/day | home |
| ⏳ à relire | ស្តុកអ្នកទទួល | Receiver stock | home |
| ⏳ à relire | ឱសថស្ថានទទួល | Receiving pharmacy | home |
| ⏳ à relire | ការទទួល | Reception | home |
| ⏳ à relire | ការត្រួតពិនិត្យការទទួល | Reception check | home |
| ⏳ à relire | កំហុសពេលទទួលទំនិញ | Reception error | home |
| ⏳ à relire | ការទទួលពីអ្នកផ្គត់ផ្គង់ | Reception from suppliers | home |
| ⏳ à relire | ការទទួល និងការផ្ទេរដែលនឹងមកដល់។ | Receptions and transfers to come. | home |
| ⏳ à relire | សូមកត់ត្រាការដាក់សាច់ប្រាក់នៅធនាគារនីមួយៗ ជាមួយបណ្ណរបស់វា៖ សាច់ប្រាក់ត្រូវដាក់ដែលបង្ហាញលើឱសថស្ថាន (រាប់នៅពេលបិទ ដកប្រាក់ដើមគ្រា) នឹងថយចុះ។ | Record each deposit of cash at the bank with its slip: the cash to deposit shown on the pharmacy (counted at closings, opening float deducted) goes down. | home |
| ⏳ à relire | កត់ត្រាការបំផ្លាញឱសថផុតកំណត់ ឬខូចខាត | Record the destruction of expired or damaged medicines | home |
| ⏳ à relire | រាប់គម្លាតឡើងវិញ | Recount the variances | home |
| ⏳ à relire | បានជាសះស្បើយ | Recovered | home |
| ⏳ à relire | ជាសះស្បើយ ប៉ុន្តែមានផលវិបាក | Recovered with sequelae | home |
| ⏳ à relire | កំពុងជាសះស្បើយ | Recovering | home |
| ⏳ à relire | លេខយោងដែលក្រសួងសុខាភិបាលផ្តល់ នៅពេលទទួលបានរបាយការណ៍។ | Reference given by the Ministry of Health when it received the report. | home |
| ⏳ à relire | លេខយោងដែលបោះពុម្ពលើបណ្ណដាក់ប្រាក់របស់ធនាគារ។ | Reference printed on the bank's deposit slip. | home |
| ⏳ à relire | ការសងប្រាក់វិញ | Refunds | account, home |
| ⏳ à relire | រំលឹកឱ្យដាក់ប្រាក់នៅពេលលើសពី | Remind to deposit above | home |
| ⏳ à relire | ការរំលឹកបានផ្ញើរួចហើយ។ | Reminder already sent. | home |
| ⏳ à relire | បំពេញស្តុកតាមការលក់ | Reorder from sales | home |
| ⏳ à relire | ការបំពេញស្តុកតាមការលក់ | Reordering from sales | home |
| ⏳ à relire | ច្បាប់គណនាតាមការលក់ 30 ថ្ងៃចុងក្រោយ ៖ អប្បបរមា = ការលក់ក្នុងរយៈពេលដឹកជញ្ជូន ៖ ការបញ្ជាទិញនាំស្តុកឡើងដល់អប្បបរមា បូកស្តុកដែលត្រូវរក្សាទុក។ | Reordering rules computed from the sales of the last 30 days: minimum = sales during the supplier lead time; an order brings the stock up to the minimum plus the stock to keep. | home |
| ⏳ à relire | ការបំពេញស្តុក | Replenishment | home, point_of_sale |
| ⏳ à relire | ការបំពេញស្តុករបស់ %s | Replenishment of %s | home |
| ⏳ à relire | កាលបរិច្ឆេទរបាយការណ៍ | Report date | home |
| ⏳ à relire | រាយការណ៍ដោយ | Reported by | home |
| ⏳ à relire | របាយការណ៍ | Reporting | account, home |
| ⏳ à relire | ស្នើសុំស្តុក | Request stock | home |
| ⏳ à relire | ស្នើសុំស្តុកពីឱសថស្ថានផ្សេង | Request stock from another pharmacy | home |
| ⏳ à relire | ចាំបាច់ដើម្បីបដិសេធ | Required to refuse | home |
| ⏳ à relire | ចាំបាច់ នៅពេលបំផ្លាញសារធាតុញៀន ឬចិត្តសាស្ត្រ។ | Required when narcotics or psychotropics are destroyed. | home |
| ⏳ à relire | អ្នកទទួលខុសត្រូវមិនទាន់បញ្ជាក់ | Responsible not confirmed | home |
| ⏳ à relire | លទ្ធផល | Result | home |
| ⏳ à relire | បំពេញស្តុកដោយ | Resupplied by | home |
| ⏳ à relire | ការប្រគល់វិញរៀបចំដោយ %(user)s៖ %(lots)s | Return prepared by %(user)s: %(lots)s | home |
| ⏳ à relire | មូលហេតុនៃការប្រគល់ត្រឡប់ | Return reason | home |
| ⏳ à relire | ប្រគល់ជូន | Return to | home |
| ⏳ à relire | ប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញ៖ %s | Return to supplier: %s | home |
| ⏳ à relire | ប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញ៖ ឡូត៍ | Return to supplier: lot | home |
| ⏳ à relire | ការប្រគល់វិញ | Returns | home |
| ⏳ à relire | ការប្រគល់វិញរបស់ %s | Returns of %s | home |
| ⏳ à relire | ការប្រគល់ជូន %(supplier)s វិញ ត្រូវបានរៀបចំដោយ %(user)s៖ %(returns)s។ | Returns to %(supplier)s prepared by %(user)s: %(returns)s. | home |
| ⏳ à relire | ការប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញ | Returns to supplier | home |
| ⏳ à relire | រៀលដែលបានដាក់ | Riels deposited | home |
| ⏳ à relire | រៀលត្រូវដាក់ | Riels to deposit | home |
| ⏳ à relire | ការរាប់វិលជុំ | Rolling counts | home |
| ⏳ à relire | ការរាប់ស្តុកវិលជុំ | Rolling stock count | home |
| ⏳ à relire | ចំនួនការលក់ | Sale count | home |
| ⏳ à relire | ជួរនៃការលក់ | Sale line | home |
| ⏳ à relire | ការលក់តាមម៉ោង និងតាមថ្ងៃនៃសប្តាហ៍ តាមម៉ោងក្នុងស្រុករបស់ឱសថស្ថាន ៖ ដើម្បីរៀបចំវត្តមានបុគ្គលិក និងឱសថការី។ | Sales by hour of the day and weekday, in the pharmacy's local time: plan staff and pharmacist presence. | home |
| ⏳ à relire | ការលក់តាមឱសថស្ថាន | Sales by pharmacy | home |
| ⏳ à relire | ការលក់របស់បេឡាគិតលុយនៃឱសថស្ថាននីមួយៗ ៖ តាមបេឡា វគ្គ អ្នកលក់ ខែ ៖ ចំណូល ប្រាក់ចំណេញ បរិមាណ។ | Sales of the tills of each pharmacy: by till, session, seller, month; revenue, margin, quantities. | home |
| ⏳ à relire | ការលក់ទៅអ្នកជំងឺ ឬអតិថិជនដែលស្គាល់ ដែលមិនទាន់ត្រូវបានជូនដំណឹង។ | Sales to a known patient or customer who has not been told yet. | home |
| ⏳ à relire | ការលក់ដែលមានការបញ្ចុះតម្លៃ ការសងប្រាក់វិញ ជួរដែលបានលុបមុនការទូទាត់ និងសំបុត្រដែលបានលុបនៅម៉ាស៊ីនគិតលុយ ខណៈមាន ទំនិញ (សំបុត្រដែលបានបោះបង់) តាមបុគ្គលិក។ លើសពីដែនកំណត់នៃ ការកំណត់ ឱសថការីអនុម័តនៅម៉ាស៊ីនគិតលុយ បើមិនដូច្នោះទេ ការលក់ត្រូវបានសម្គាល់ « ត្រូវពិនិត្យ »។ | Sales with a discount, refunds, lines deleted before payment and tickets deleted at the till with products on them (abandoned tickets), by employee. Above the limit of the settings, a pharmacist approves at the till; otherwise the sale is flagged « To check ». | home |
| ⏳ à relire | ការលក់ដែលគ្មានអ្នកជំងឺ | Sales without a patient | home |
| ⏳ à relire | ថ្ងៃសៅរ៍ | Saturday | home, hr_homeworking |
| ⏳ à relire | ស្កេនប្រអប់ | Scan boxes | home |
| ⏳ à relire | ស្កេនប្រអប់ចូលក្នុងការទទួល | Scan boxes into a reception | home |
| ⏳ à relire | ស្កេនប្រអប់នីមួយៗ (កូដ GS1 DataMatrix ឬ GS1-128 ដែលមានផលិតផល ឡូត៍ និងកាលបរិច្ឆេទផុតកំណត់)៖ មួយកូដក្នុងមួយបន្ទាត់។ ប្រអប់ត្រូវបានបន្ថែមទៅក្នុងការទទួល ដោយដាក់ជាក្រុមតាមផលិតផល និងឡូត៍។ | Scan each box (GS1 DataMatrix or GS1-128 code with product, lot and expiry date): one code per line. Boxes are added to the reception, grouped by product and lot. | home |
| ⏳ à relire | ស្កេនប្រអប់នៅទីនេះ… | Scan the boxes here… | home |
| ⏳ à relire | កូដដែលបានស្កេន | Scanned codes | home |
| ⏳ à relire | វិសាលភាព | Scope | base, home |
| ⏳ à relire | ទំនិញបោះចោល | Scrap | home, stock |
| ⏳ à relire | ទំនិញបោះចោល | Scraps | home, stock |
| ⏳ à relire | រដូវ | Season | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់លើកទី២ (ថ្ងៃ) | Second expiry alert (days) | home |
| ⏳ à relire | ការរំលឹកលើកទី២ ជិតកាលបរិច្ឆេទផុតកំណត់។ 0៖ គ្មានការរំលឹកលើកទី២។ | Second reminder, closer to the expiry date. 0: no second alert. | home |
| ⏳ à relire | សូមជ្រើសរើសឡូត៍ដែលមានក្នុងស្តុក។ | Select lots in stock. | home |
| ⏳ à relire | សូមជ្រើសរើសឡូត៍របស់ឱសថស្ថានតែមួយ។ | Select lots of a single pharmacy. | home |
| ⏳ à relire | ស្តុកអាចលក់បាន | Sellable stock | home |
| ⏳ à relire | ស្តុកអាចលក់បាន ចែកនឹងការលក់រំពឹងទុកក្នុងមួយថ្ងៃ។ ទទេ ៖ គ្មានការលក់ក្នុង 30 ថ្ងៃ។ | Sellable stock divided by the expected sales per day. Empty: no sale in 30 days. | home |
| ⏳ à relire | ស្តុកអាចលក់បានរបស់ឱសថស្ថាននីមួយៗ ធៀបនឹងការលក់ 30 ថ្ងៃចុងក្រោយ ៖ ចំនួនថ្ងៃគ្រប់គ្រាន់ ត្រូវបញ្ជាទិញ (ពណ៌ក្រហម) ស្តុកមិនមានចលនា (ពណ៌ប្រផេះ) ឡូត៍ផុតកំណត់ដែលនៅក្នុងស្តុក។ | Sellable stock of each pharmacy against its sales of the last 30 days: days of cover, what to order (in red), dormant stock (no sale in 90 days, in grey), expired lots still in stock. | home |
| ⏳ à relire | ស្តុកអាចលក់បានរបស់ឱសថស្ថានដែលទទួល នៅពេលគណនា។ | Sellable stock of the receiving pharmacy when computed. | home |
| ⏳ à relire | ស្តុកអាចលក់បានរបស់ឱសថស្ថានដែលផ្ញើ នៅពេលគណនា។ | Sellable stock of the sending pharmacy when computed. | home |
| ⏳ à relire | លក់លឿនជាង | Sells faster | home |
| ⏳ à relire | បញ្ជូនត្រឡប់វិញ | Send back | home |
| ⏳ à relire | ផ្ញើឱសថនៃ %s | Send the medicines of %s | home |
| ⏳ à relire | ការលក់/ថ្ងៃ អ្នកផ្ញើ | Sender sales/day | home |
| ⏳ à relire | ស្តុកអ្នកផ្ញើ | Sender stock | home |
| ⏳ à relire | បញ្ជូនត្រឡប់វិញដោយ %s៖ ត្រូវរាប់ឡើងវិញ ឬពន្យល់ មុនពេលបញ្ជាក់ម្តងទៀត។ | Sent back by %s: to recount or explain before validating again. | home |
| ⏳ à relire | ផ្ញើទៅក្រសួងសុខាភិបាល | Sent to the Ministry of Health | home |
| ⏳ à relire | ធ្ងន់ធ្ងរ | Serious | home |
| ⏳ à relire | ភេទ | Sex | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ដែលបានយល់ព្រមទទួល | Short-dated lots accepted | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់យល់ព្រមទទួលដោយ | Short-dated lots accepted by | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់យល់ព្រមទទួលដោយ %(user)s៖ %(lots)s | Short-dated lots accepted by %(user)s: %(lots)s | home |
| ⏳ à relire | ខ្វះ | Shortages | home |
| ⏳ à relire | បានលក់ (30 ថ្ងៃ) | Sold (30 days) | home |
| ⏳ à relire | បានលក់ (90 ថ្ងៃ) | Sold (90 days) | home |
| ⏳ à relire | លក់ក្នុងមួយថ្ងៃ | Sold per day | home |
| ⏳ à relire | លក់ក្នុងមួយថ្ងៃនៅទីនោះ | Sold per day there | home |
| ⏳ à relire | លក់ក្នុងមួយថ្ងៃ គុណនឹងកត្តារដូវ ៖ ប្រើសម្រាប់ការគ្របដណ្តប់ ការបញ្ជាទិញ និងវិធាន។ | Sold per day, times the season factor: used for cover, orders and rules. | home |
| ⏳ à relire | កំពុងលក់ ហើយស្តុក (រួមទាំងអ្វីដែលកំពុងមកដល់) មិនគ្រប់គ្រាន់សម្រាប់រយៈពេលដឹកជញ្ជូន។ | Sold, and the stock (with what is incoming) lasts less than the supplier lead time. | home |
| ⏳ à relire | ចាប់ផ្តើមរាប់ | Start counting | home |
| ⏳ à relire | ចាប់ផ្តើមការរាប់ រាប់ឡូត៍នីមួយៗនៃសារធាតុញៀន និងចិត្តសាស្ត្រ រួចបញ្ជាក់ការរាប់។ បញ្ជីបង្ហាញការរាប់ក្នុងខែ។ | Start the count, count each lot of narcotics and psychotropics, then validate the count. The register shows the counts of the month. | home |
| ⏳ à relire | ស្តុក និងបញ្ជី | Stock and registers | home |
| ⏳ à relire | ស្តុកនៅម៉ោងដែលជួរនេះត្រូវបានរាប់។ | Stock at the time the line was counted. | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុក | Stock balancing | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុករវាងឱសថស្ថាន | Stock balancing between pharmacies | home |
| ⏳ à relire | ផលចំណេញពីការថ្លឹងថ្លែងស្តុក | Stock balancing gains | home |
| ⏳ à relire | បន្ទាត់នៃការថ្លឹងថ្លែងស្តុកត្រូវបានគណនាដោយកម្មវិធី។ | Stock balancing lines are computed by the application. | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុកត្រូវបានបញ្ជាក់ដោយអ្នកគ្រប់គ្រង៖ សូមរៀបចំ និងផ្ញើការផ្ទេរនេះទៅ %s។ | Stock balancing validated by a manager: prepare and send this transfer to %s. | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុក៖ ចំនួនថ្ងៃនៃការលក់ដែលរក្សាទុក | Stock balancing: days of sales kept | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុក៖ ឱសថ | Stock balancing: medicine | home |
| ⏳ à relire | ការថ្លឹងថ្លែងស្តុក៖ តម្លៃអប្បបរមា | Stock balancing: minimum value | home |
| ⏳ à relire | ការរាប់ស្តុក | Stock count | home |
| ⏳ à relire | ការរាប់ស្តុកដែលត្រូវអនុម័ត | Stock count to approve | home |
| ⏳ à relire | ការរាប់ស្តុក៖ ថ្នាក់ A រៀងរាល់ (ថ្ងៃ) | Stock count: class A every (days) | home |
| ⏳ à relire | ការរាប់ស្តុក៖ ថ្នាក់ B រៀងរាល់ (ថ្ងៃ) | Stock count: class B every (days) | home |
| ⏳ à relire | ការរាប់ស្តុក៖ ថ្នាក់ C រៀងរាល់ (ថ្ងៃ) | Stock count: class C every (days) | home |
| ⏳ à relire | ការរាប់ស្តុក៖ ឡូត៍ | Stock count: lot | home |
| ⏳ à relire | ការរាប់ស្តុក៖ ផលិតផលក្នុងមួយសន្លឹក | Stock count: products per sheet | home |
| ⏳ à relire | ការរាប់ស្តុក៖ តម្លៃគម្លាតដែលត្រូវអនុម័ត | Stock count: variance value to approve | home |
| ⏳ à relire | ការរាប់ស្តុក | Stock counts | home |
| ⏳ à relire | ភាពគ្រប់គ្រាន់នៃស្តុក | Stock cover | home |
| ⏳ à relire | ភាពគ្រប់គ្រាន់នៃស្តុករបស់ឱសថស្ថាន | Stock cover of a pharmacy | home |
| ⏳ à relire | ស្តុកដែលរកឃើញ | Stock found | home |
| ⏳ à relire | ស្តុកនៅសល់ | Stock left | home |
| ⏳ à relire | ទីតាំងស្តុក | Stock location | home |
| ⏳ à relire | ចលនាស្តុក | Stock movement | home |
| ⏳ à relire | ស្តុកនៃឡូត៍ដែលត្រូវប្រមូលមកវិញ ដែលនៅសល់ក្នុងឱសថស្ថានរបស់អ្នក (ដាក់ដាច់ដោយឡែក លើធ្នើ កំពុងដឹកជញ្ជូន)។ | Stock of the recalled lots still in your pharmacies (quarantine, shelves, transit). | home |
| ⏳ à relire | ស្តុកនៃឡូត៍នេះនៅឱសថស្ថាន បន្ទាប់ពីចលនា។ | Stock of this lot in the pharmacy after the movement. | home |
| ⏳ à relire | ស្តុកបានលក់ចាប់តាំងពីការរាប់ ការខ្វះបានអនុវត្តតែមួយផ្នែក៖ %s។ | Stock sold since the count, shortage applied in part: %s. | home |
| ⏳ à relire | ស្តុកត្រូវរក្សាទុក (ចំនួនថ្ងៃនៃការលក់) | Stock to keep (days of sales) | home |
| ⏳ à relire | តម្លៃស្តុក | Stock value | home |
| ⏳ à relire | តម្លៃស្តុកតាមឱសថស្ថាន | Stock value by pharmacy | home |
| ⏳ à relire | របាយការណ៍គម្លាតស្តុក | Stock variance report | home |
| ⏳ à relire | គម្លាតស្តុក | Stock variances | home |
| ⏳ à relire | ថ្ងៃអាទិត្យ | Sunday | home, hr_homeworking |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូនរបស់អ្នកផ្គត់ផ្គង់ (ថ្ងៃ) | Supplier lead time (days) | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ដែលទទួលយកស្តុកដែលត្រូវប្រមូលមកវិញ។ ស្នើ៖ អ្នកផ្គត់ផ្គង់នៃការទទួលចុងក្រោយនៃឡូត៍ទាំងនេះ។ | Supplier who takes the recalled stock back. Proposed: the supplier of the last reception of these lots. | home |
| ⏳ à relire | លើស | Surpluses | home |
| ⏳ à relire | ឱសថដែលសង្ស័យ | Suspected medicine | home |
| ⏳ à relire | បច្ចេកទេស៖ អ្នកប្រើជាអ្នកគ្រប់គ្រងឱសថស្ថានទាំងពីរ។ | Technical: the user is a pharmacies manager of both pharmacies. | home |
| ⏳ à relire | ចុងរយៈពេលនៅមុនដើមរយៈពេល។ | The end of the period is before its start. | home |
| ⏳ à relire | ជួរនៃ %s មិនអាចកែប្រែបានទៀតទេ។ | The lines of %s can no longer be changed. | home |
| ⏳ à relire | ឡូត៍នឹងចេញពីស្តុកជាស្ថាពរ (បោះចោល)។ បញ្ជាក់នៅចំពោះមុខសាក្សី? | The lots leave the stock for good (scrap). Validate in front of the witness? | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយនឹងបដិសេធឡូត៍ទាំងនោះ ហើយស្តុករបស់វានឹងត្រូវដាក់ដាច់ដោយឡែកនៅគ្រប់ឱសថស្ថាន។ ចាប់ផ្តើមការប្រមូលមកវិញឬ? | The lots will be refused by the tills and their stock moved to quarantine in every pharmacy. Launch the recall? | home |
| ⏳ à relire | ឱសថ និងឡូត៍នៃការប្រមូលមកវិញដែលបានចាប់ផ្តើម មិនអាចកែប្រែបានទេ។ | The medicine and lots of a launched recall cannot be changed. | home |
| ⏳ à relire | សេចក្តីជូនដំណឹងប្រមូលគ្រប់ឡូត៍នៃឱសថនេះមកវិញ មិនថាលេខណាទេ។ | The notice recalls every lot of this medicine, whatever its number. | home |
| ⏳ à relire | ផលិតផលផ្សេងទៀត ទោះបានលក់ ឬមិនបានលក់។ 0៖ មិនរាប់ដោយការរាប់វិលជុំ។ | The other products, sold or not. 0: not counted by the rolling count. | home |
| ⏳ à relire | អ្នករាប់៖ ជំនួយការ ឬឱសថការី។ គាត់បញ្ចូលបរិមាណដោយមិនឃើញស្តុក។ | The person who counts: an assistant or a pharmacist. They enter the quantities without seeing the stock. | home |
| ⏳ à relire | ផលិតផល ឡូត៍ និងទីតាំងនៃជួរមួយក្នុងការរាប់ មិនអាចកែប្រែបានទេ។ | The product, lot and location of a line of the count cannot be changed. | home |
| ⏳ à relire | បរិមាណអាចប្តូរបានតែមុនពេលបញ្ជាក់ប៉ុណ្ណោះ។ | The quantities can only change before the validation. | home |
| ⏳ à relire | បរិមាណដែលបានបញ្ចូលនឹងត្រូវប្រៀបធៀបជាមួយស្តុក។ បញ្ចប់ការរាប់ឬ? | The quantities entered will be compared with the stock. Finish the count? | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលការរំលឹក ពេលឡូត៍ក្នុងស្តុកនឹងផុតកំណត់ក្នុងចំនួនថ្ងៃនេះ។ 0៖ គ្មានការរំលឹក។ | The responsible pharmacist is reminded when a lot in stock expires within this many days. 0: no alert. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលសកម្មភាពមួយ ពេលឡូត៍ក្នុងស្តុកដល់កម្រិតនីមួយៗ ហើយពេលវាផុតកំណត់។ | The responsible pharmacist receives an activity when a lot in stock reaches each threshold, then when it has expired. | home |
| ⏳ à relire | ការប្រគល់វិញត្រូវបានរៀបចំជាមួយឡូត៍ទាំងនេះ ៖ សូមបញ្ជាក់នៅពេលទំនិញចេញពីឱសថស្ថាន។ សូមស្នើសុំឥណទានប័ត្រពីអ្នកផ្គត់ផ្គង់ក្នុងកម្មវិធីទិញ។ | The return is prepared with these lots; validate it when the goods leave the pharmacy. Ask the supplier for a credit note in Purchase. | home |
| ⏳ à relire | វិសាលភាពនៃការរាប់ដែលបានចាប់ផ្តើមហើយ មិនអាចកែប្រែបានទេ។ | The scope of a count that has been started cannot be changed. | home |
| ⏳ à relire | ស្ថានភាពនៃការរាប់ស្តុកត្រូវប្តូរដោយប្រើប៊ូតុងរបស់វា។ | The status of a stock count is changed with its buttons. | home |
| ⏳ à relire | មិនអាចកែតម្រូវស្តុកបានទេ៖ សូមបញ្ជាក់ការរាប់ម្តងទៀត។ | The stock could not be adjusted: validate the count again. | home |
| ⏳ à relire | គម្លាតនឹងត្រូវអនុវត្តលើស្តុក។ អនុម័តការរាប់ឬ? | The variances will be applied to the stock. Approve the count? | home |
| ⏳ à relire | គម្លាតនឹងត្រូវអនុវត្តលើស្តុក។ បញ្ជាក់ការរាប់ឬ? | The variances will be applied to the stock. Validate the count? | home |
| ⏳ à relire | លួច ឬបាត់បង់ | Theft or loss | home |
| ⏳ à relire | ឡូត៍ទាំងនេះមិនមាននៅក្នុងស្តុករបស់ %s ទេ។ | These lots are not in the stock of %s. | home |
| ⏳ à relire | ឡូត៍ទាំងនេះនឹងចូលក្នុងស្តុករបស់ឱសថស្ថាន ទោះជាអាយុកាលនៅសល់ខ្លី។ យល់ព្រមទទួលទេ? | These lots will enter the stock of the pharmacy despite their short shelf life. Accept them? | home |
| ⏳ à relire | ការរាប់នេះមិនអាចកែប្រែបានទៀតទេ។ | This count can no longer be changed. | home |
| ⏳ à relire | ការរាប់នេះបានចាប់ផ្តើមរួចហើយ។ | This count has already been started. | home |
| ⏳ à relire | ការរាប់នេះមិនកំពុងដំណើរការទេ។ | This count is not in progress. | home |
| ⏳ à relire | ការរាប់នេះមិនកំពុងរង់ចាំការអនុម័តទេ។ | This count is not waiting for approval. | home |
| ⏳ à relire | ការប្រមូលមកវិញនេះបានចាប់ផ្តើមរួចហើយ។ | This recall has already been launched. | home |
| ⏳ à relire | ការប្រមូលមកវិញនេះមិនកំពុងដំណើរការទេ។ | This recall is not in progress. | home |
| ⏳ à relire | របាយការណ៍នេះបានផ្ញើ ឬបោះបង់រួចហើយ។ | This report has already been sent or cancelled. | home |
| ⏳ à relire | ការលក់នេះមាននៅលើការប្រមូលមកវិញរួចហើយ។ | This sale is already on the recall. | home |
| ⏳ à relire | ថ្ងៃព្រហស្បតិ៍ | Thursday | home, hr_homeworking |
| ⏳ à relire | គូសសម្រាប់ឡូត៍ដែលលែងមាននៅលើធ្នើ (បរិមាណ 0)។ | Tick it for a lot that is no longer on the shelf (quantity 0). | home |
| ⏳ à relire | ត្រូវអនុម័ត | To approve | home |
| ⏳ à relire | ទៅសាខា | To branch | home |
| ⏳ à relire | ត្រូវរាប់ | To count | home |
| ⏳ à relire | ត្រូវសម្រេច | To decide | home |
| ⏳ à relire | ត្រូវពន្យល់ | To explain | home |
| ⏳ à relire | ត្រូវបញ្ជាទិញ | To order | home |
| ⏳ à relire | ទៅឱសថស្ថាន | To pharmacy | home |
| ⏳ à relire | ត្រូវប្រគល់វិញ | To return | home |
| ⏳ à relire | បានជូនដំណឹង | Told | home |
| ⏳ à relire | ជូនដំណឹងដោយ | Told by | home |
| ⏳ à relire | ជូនដំណឹងនៅ | Told on | home |
| ⏳ à relire | ការផ្ទេរ %s | Transfer %s | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន | Transfer between pharmacies | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន៖ បន្ទាត់ | Transfer between pharmacies: line | home |
| ⏳ à relire | ការផ្ទេរបានរៀបចំ | Transfer prepared | home |
| ⏳ à relire | ការផ្ទេរនៃ %s | Transfers of %s | home |
| ⏳ à relire | ចាប់ផ្តើមព្យាបាលនៅ | Treatment started on | home |
| ⏳ à relire | ថ្ងៃអង្គារ | Tuesday | home, hr_homeworking |
| ⏳ à relire | មិនអាចពន្យល់បាន | Unexplained | home |
| ⏳ à relire | តម្លៃដើមឯកតា | Unit cost | home |
| ⏳ à relire | មិនដឹង | Unknown | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពការលក់ | Update the sales | home |
| ⏳ à relire | បញ្ជាក់ការបំផ្លាញ | Validate the destruction | home |
| ⏳ à relire | បញ្ជាក់ការផ្ទេរ | Validate the transfer | home |
| ⏳ à relire | បញ្ជាក់ដោយ %(user)s៖ ការផ្ទេរឱសថ %(count)s មុខ តម្លៃដើម %(value)s។ | Validated by %(user)s: transfer of %(count)s medicine(s), %(value)s at cost. | home |
| ⏳ à relire | តម្លៃ | Value | account, home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើម | Value at cost | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើមនៃឡូត៍ដែលឱសថស្ថានទទួលបានលក់ ក្រោយការផ្ទេរ។ | Value at cost of the lot sold by the receiving pharmacy after the transfer. | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើមនៃឱសថដែលបានបំផ្លាញ តាមឱសថស្ថាន និងតាមខែ។ | Value at cost of the medicines destroyed, by pharmacy and month. | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើមនៃឱសថដែលទទួលពីឱសថស្ថានផ្សេង៖ ឡូត៍ដែលលក់ទាន់ពេលនៅទីនោះជំនួសឱ្យការផុតកំណត់ (« បានសង្គ្រោះពីការផុតកំណត់ » តាមដានរយៈពេលប្រាំមួយខែ) និងឱសថដែលទទួលជំនួសឱ្យការទិញ (« ការទិញដែលបានជៀសវាង »)។ | Value at cost of the medicines received from another pharmacy: lots sold in time there instead of expiring (« Saved from expiry », followed for six months), and medicines received instead of being bought (« Purchases avoided »). | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើមនៃឱសថដែលទទួលជំនួសឱ្យការទិញ។ | Value at cost of the medicines received instead of being bought. | home |
| ⏳ à relire | តម្លៃមានហានិភ័យ | Value at risk | home |
| ⏳ à relire | គម្លាត | Variance | home |
| ⏳ à relire | តម្លៃគម្លាត | Variance value | home |
| ⏳ à relire | គម្លាត | Variances | home |
| ⏳ à relire | ថ្ងៃពុធ | Wednesday | home, hr_homeworking |
| ⏳ à relire | ថ្ងៃនៃសប្តាហ៍ | Weekday | home |
| ⏳ à relire | ទម្ងន់ (គីឡូក្រាម) | Weight (kg) | home |
| ⏳ à relire | អ្វីដែលបានកើតឡើង នៅពេលណា រយៈពេលប៉ុន្មាន… | What happened, when, how long it lasted… | home |
| ⏳ à relire | នៅពេលអ្នកជំងឺរាយការណ៍ពីផលប៉ះពាល់ដែលមិនរំពឹងទុកនៃឱសថ សូមកត់ត្រានៅទីនេះ បោះពុម្ពរបាយការណ៍ ហើយផ្ញើទៅក្រសួងសុខាភិបាល។ | When a patient reports an unexpected effect of a medicine, record it here, print the report and send it to the Ministry of Health. | home |
| ⏳ à relire | នៅពេលអ្នកផលិត ក្រសួង ឬអ្នកផ្គត់ផ្គង់ប្រមូលឡូត៍មកវិញ សូមកត់ត្រាសេចក្តីជូនដំណឹងនៅទីនេះ។ នៅពេលចាប់ផ្តើម ម៉ាស៊ីនគិតលុយបដិសេធឡូត៍នោះ ហើយស្តុករបស់វាត្រូវដាក់ដាច់ដោយឡែកនៅគ្រប់ឱសថស្ថាន។ | When the manufacturer, the Ministry or a supplier recalls a lot, record the notice here. Once launched, the lot is refused by the tills and its stock goes to quarantine in every pharmacy. | home |
| ⏳ à relire | មូលហេតុដែលឡូត៍ត្រូវប្រមូលមកវិញ ដូចមានសរសេរក្នុងសេចក្តីជូនដំណឹង។ | Why the lots are recalled, as written in the notice. | home |
| ⏳ à relire | មូលហេតុដែលស្តុកខុសពីការរាប់។ ទទេ៖ មិនអាចពន្យល់បាន។ | Why the stock differs from the count. Empty: unexplained. | home |
| ⏳ à relire | នឹងផុតកំណត់នៅទីនេះ | Will expire here | home |
| ⏳ à relire | នឹងផុតកំណត់មុនលក់អស់ | Will expire unsold | home |
| ⏳ à relire | មានគម្លាត | With a difference | home |
| ⏳ à relire | មានគម្លាត | With a variance | home |
| ⏳ à relire | ក្នុងរយៈពេល 90 ថ្ងៃ | Within 90 days | home |
| ⏳ à relire | គ្មានការយល់ព្រម | Without approval | home |
| ⏳ à relire | គ្មានវេជ្ជបញ្ជា | Without prescription | home |
| ⏳ à relire | សាក្សី | Witness | home |
| ⏳ à relire | អ្នកអាចបញ្ចូលបរិមាណបានតែលើការរាប់ដែលកំពុងដំណើរការ ហើយបានប្រគល់ឱ្យអ្នកប៉ុណ្ណោះ។ | You can only enter quantities on a count in progress that is assigned to you. | home |
| ⏳ à relire | អ្នកគ្រប់គ្រងតែឱសថស្ថានមួយក្នុងចំណោមឱសថស្ថាននៃ %s ប៉ុណ្ណោះ។ | You manage only one of the pharmacies of %s. | home |
| ⏳ à relire | ថ្ងៃនៃការលក់ អប្បបរមា | days of sales, minimum | home |
| ⏳ à relire | ថ្ងៃ, | days, | home |
| ⏳ à relire | ថ្ងៃ, B រៀងរាល់ | days, B every | home |
| ⏳ à relire | ថ្ងៃ, C រៀងរាល់ | days, C every | home |
| ⏳ à relire | ថ្ងៃ, ស្តុកត្រូវរក្សាទុក | days, stock to keep | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ក្នុងស្តុក | expired lot(s) in stock | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | lot(s) expiring soon | home |
| ⏳ à relire | កូដនេះគ្មានឡូត៍ ឬកាលបរិច្ឆេទផុតកំណត់ទេ (សូមបញ្ចូលដោយដៃ) | no lot or expiry date in this code (enter them by hand) | home |
| ⏳ à relire | វគ្គកំពុងបើក | open session(s) | home |
| ⏳ à relire | របាយការណ៍ផ្សេងទៀតលើឡូត៍នេះ៖ សូមពិចារណាការប្រមូលមកវិញ។ | other report(s) on this lot: consider a recall. | home |
| ⏳ à relire | ក្នុងមួយការផ្ទេរ | per transfer | home |
| ⏳ à relire | ផលិតផលក្នុងមួយសន្លឹក | products per sheet | home |
| ⏳ à relire | កូដមិនស្គាល់ | unknown code | home |
| ⏳ à relire | ផលិតផលមិនស្គាល់ %s | unknown product %s | home |
| ⏳ à relire | កាលបរិច្ឆេទ / Date | កាលបរិច្ឆេទ / Date | home |
| ⏳ à relire | លេខ / No. | លេខ / No. | home |
| ⏳ à relire | វិសាលភាព / Scope | វិសាលភាព / Scope | home |
| ⏳ à relire | អ្នករាប់ / Counted by | អ្នករាប់ / Counted by | home |
| ⏳ à relire | ការលក់ %(count)s ត្រូវពិនិត្យ ក្នុងនោះ %(late)s យឺត | %(count)s sale(s) to check, %(late)s late | home |
| ⏳ à relire | %(expiry)s បានសង្គ្រោះពីការផុតកំណត់ %(purchase)s ការទិញដែលបានជៀសវាង | %(expiry)s saved from expiry, %(purchase)s purchases avoided | home |
| ⏳ à relire | ការបិទម៉ាស៊ីនគិតលុយ %s ដែលមានគម្លាតត្រូវពន្យល់ | %s cash closing(s) with a difference to explain | home |
| ⏳ à relire | ការបិទម៉ាស៊ីនគិតលុយ %s ត្រូវពន្យល់ | %s closing(s) to explain | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ %s នៅក្នុងស្តុក ក្រៅកន្លែងដាក់ដាច់ដោយឡែក | %s expired lot(s) still in stock, outside quarantine | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ %s កំពុងដំណើរការ | %s lot recall(s) in progress | home |
| ⏳ à relire | ឱសថ %s អស់ស្តុក | %s medicine(s) out of stock | home |
| ⏳ à relire | ការលក់ %s ត្រូវពិនិត្យ | %s sale(s) to check | home |
| ⏳ à relire | ការរាប់ស្តុក %s ត្រូវអនុម័ត | %s stock count(s) to approve | home |
| ⏳ à relire | ការផ្ទេរស្តុក %s ពីឱសថស្ថានផ្សេងត្រូវសម្រេច | %s stock transfer(s) from another pharmacy to decide | home |
| ⏳ à relire | ឱសថស្ថានទាំងអស់ | All pharmacies | home |
| ⏳ à relire | មធ្យមក្នុងមួយការលក់ | Average basket | home |
| ⏳ à relire | តាមឱសថស្ថាន | By pharmacy | home |
| ⏳ à relire | សាច់ប្រាក់ត្រូវដាក់ធនាគារ៖ %s | Cash to deposit at the bank: %s | home |
| ⏳ à relire | ធៀបនឹង៖ | Compared with: | home |
| ⏳ à relire | រាប់ពេលបិទម៉ាស៊ីនគិតលុយ គិតសុទ្ធ | Counted at closing, net | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង | Dashboard | home, hr, hr_attendance |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង៖ ការលក់នៃខែមុន | Dashboard: sales of a past month | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃច័ន្ទ ម៉ោង 7:00 (ម៉ោងកម្ពុជា)៖ សប្តាហ៍មុន ធៀបនឹងសប្តាហ៍មុននោះ និងសប្តាហ៍ដូចគ្នាកាលពីឆ្នាំមុន។ អ្នកគ្រប់គ្រងទទួលបានឱសថស្ថានទាំងអស់របស់ខ្លួន ឱសថការីទទួលខុសត្រូវម្នាក់ៗទទួលបានឱសថស្ថានរបស់ខ្លួន ជាភាសារបស់ខ្លួន។ | Every Monday at 7:00 (Cambodia time): the past week compared with the week before and the same week last year. Managers receive all their pharmacies, each responsible pharmacist their own pharmacy, in their language. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃច័ន្ទ ម៉ោង 7:00 អ្នកគ្រប់គ្រងឱសថស្ថានទទួលបានសេចក្តីសង្ខេបនៃសប្តាហ៍មុនសម្រាប់ឱសថស្ថានទាំងអស់របស់ខ្លួន ហើយឱសថការីទទួលខុសត្រូវម្នាក់ៗទទួលបានសេចក្តីសង្ខេបនៃឱសថស្ថានរបស់ខ្លួន។ | Every Monday at 7:00, the pharmacy managers receive the summary of the past week for all their pharmacies, and each responsible pharmacist the one of their pharmacy. | home |
| ⏳ à relire | តួលេខគ្របដណ្តប់ឱសថស្ថានទាំងអស់របស់អ្នក។ ដើម្បីបើកព័ត៌មានលម្អិតនៃឱសថស្ថាននីមួយៗ សូមធីកវានៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន។ | Figures cover all your pharmacies. To open the details of every pharmacy, tick them in the company selector. | home |
| ⏳ à relire | សូចនាករ | Indicator | home |
| ⏳ à relire | សប្តាហ៍មុន | Last week | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ៖ %s | Licence: %s | home |
| ⏳ à relire | ការខាតបង់ដែលបានបំផ្លាញ | Losses destroyed | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនពេលលក់អស់ | Lots that will expire before they are sold | home |
| ⏳ à relire | ប្រាក់ចំណេញដុល | Margin | account, home |
| ⏳ à relire | អត្រាប្រាក់ចំណេញដុល | Margin rate | home |
| ⏳ à relire | ឱសថដែលបានលក់ក្នុងរយៈពេល 90 ថ្ងៃចុងក្រោយ គ្មានស្តុកអាចលក់បាន | Medicines sold in the last 90 days, no sellable stock | home |
| ⏳ à relire | សារធាតុញៀនមិនបានរាប់លើសពីមួយខែ | Narcotics not counted for more than a month | home |
| ⏳ à relire | រយៈពេលបន្ទាប់ | Next period | home |
| ⏳ à relire | គ្មានអ្វីត្រូវរាយការណ៍ទេ។ | Nothing to report. | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់មួយក្នុងមួយឱសថស្ថាន និងមួយខែ។ | One amount per pharmacy and month. | home |
| ⏳ à relire | បើកផ្ទាំងគ្រប់គ្រង | Open the dashboard | home |
| ⏳ à relire | អស់ស្តុក | Out of stock | home |
| ⏳ à relire | បង្កាន់ដៃដែលបានបង់ មិនរាប់ការសងប្រាក់វិញ | Paid tickets, refunds excluded | home |
| ⏳ à relire | រយៈពេលកំពុងដំណើរការ ធៀបនឹងចំនួនថ្ងៃដូចគ្នា៖ | Period in progress, compared with the same number of days: | home |
| ⏳ à relire | ឱសថស្ថាន៖ %s | Pharmacies: %s | home |
| ⏳ à relire | ឱសថស្ថាន៖ សេចក្តីសង្ខេបប្រចាំសប្តាហ៍តាមអ៊ីមែល | Pharmacies: weekly summary by email | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រងឱសថស្ថាន | Pharmacy dashboard | home |
| ⏳ à relire | រយៈពេលមុន | Previous period | home |
| ⏳ à relire | ការប្រមូលមកវិញកំពុងដំណើរការ | Recalls in progress | home |
| ⏳ à relire | ការលក់ (មិនរួមពន្ធ) | Sales (excl. tax) | home |
| ⏳ à relire | ការលក់ (មិនរួមពន្ធ) 13 ខែចុងក្រោយ | Sales (excl. tax), last 13 months | home |
| ⏳ à relire | ចំនួនការលក់ | Sales count | home |
| ⏳ à relire | ការលក់ (មិនរួមពន្ធ) | Sales excl. taxes | home |
| ⏳ à relire | ស្តុក និងទំនិញកំពុងមកដល់ មិនគ្រប់គ្រាន់ដល់រយៈពេលដឹកជញ្ជូនរបស់អ្នកផ្គត់ផ្គង់ | Stock and incoming last less than the supplier lead time | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រងនេះសម្រាប់តែអ្នកគ្រប់គ្រងឱសថស្ថាន និងឱសថការីទទួលខុសត្រូវ។ | The dashboard is for pharmacy managers and responsible pharmacists. | home |
| ⏳ à relire | ធីកឱសថស្ថានរបស់ខ្ញុំ | Tick my pharmacies | home |
| ⏳ à relire | បង្កាន់ដៃ | Tickets | home |
| ⏳ à relire | ល្វែងម៉ោង | Time zone | home |
| ⏳ à relire | ត្រូវពិនិត្យ | To look at | home |
| ⏳ à relire | ថ្ងៃនេះ | Today | account, home, mail |
| ⏳ à relire | ការរាប់ស្តុកដែលបានផ្ទៀងផ្ទាត់ គិតតាមតម្លៃដើម | Validated stock counts, at cost | home |
| ⏳ à relire | តម្លៃមានហានិភ័យផុតកំណត់ | Value at risk of expiry | home |
| ⏳ à relire | សប្តាហ៍ | Week | home, web |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំសប្តាហ៍តាមអ៊ីមែល | Weekly summary by email | home |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំសប្តាហ៍នៃឱសថស្ថាន | Weekly summary of the pharmacies | home |
| ⏳ à relire | ឆ្នាំ | Year | home, web |
| ⏳ à relire | អ្នកមិនមានសិទ្ធិមើលផ្ទាំងគ្រប់គ្រងនៃឱសថស្ថាននេះទេ។ | You do not have access to this pharmacy's dashboard. | home |
| ⏳ à relire | ធៀបនឹង | vs | home |
| ⏳ à relire | ធៀបនឹងឆ្នាំមុន | vs last year | home |
| ⏳ à relire | %(payer)s ត្រូវបានប្រើរួមគ្នាដោយឱសថស្ថានទាំងអស់៖ មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទាំងអស់ប៉ុណ្ណោះដែលអាចកែប្រែវាបាន (ខ្វះ៖ %(companies)s)។ | %(payer)s is shared by all the pharmacies: only a manager of all of them can change it (missing: %(companies)s). | home |
| ⏳ à relire | %(sale)s ត្រូវបានបដិសេធដោយ %(payer)s | %(sale)s refused by %(payer)s | home |
| ⏳ à relire | %s មិនអាចបដិសេធបានទេ៖ វគ្គរបស់វាមិនទាន់បិទ ឬវាត្រូវបានបង់ ឬបដិសេធរួចហើយ។ | %s cannot be refused: its session is not closed, or it is already paid or refused. | home |
| ⏳ à relire | %s គ្មានអ្នកជំងឺដើម្បីទទួលបន្ទុកទេ។ | %s has no patient to charge. | home |
| ⏳ à relire | %s គ្មានកាតភាគីទីបីដែលបង់ថ្លៃដែលមានសុពលភាពទេ។ សូមកត់ត្រាវានៅលើប័ណ្ណអ្នកជំងឺ។ | %s has no valid third-party payer card. Record it on the patient's form. | home |
| ⏳ à relire | %s មានការលក់ដែលបានបង់ ឬបានបដិសេធ៖ មិនអាចលុបចោលបានទេ។ | %s has paid or refused sales: it cannot be cancelled. | home |
| ⏳ à relire | តារាងទូទាត់ដែលបានលុបចោល មិនអាចផ្ញើបានទេ។ | A cancelled statement cannot be sent. | home |
| ⏳ à relire | ការលក់មួយមានការទូទាត់ដោយភាគីទីបីតែមួយ។ | A sale has one third-party claim. | home |
| ⏳ à relire | ការទូទាត់ដោយភាគីទីបី ត្រូវការអ្នកជំងឺ និងប័ណ្ណរបស់គាត់។ | A third-party payment needs the patient and their card. | home |
| ⏳ à relire | បន្ថែមក្រុមហ៊ុនធានារ៉ាប់រង និយោជក ឬអង្គការក្រៅរដ្ឋាភិបាល ដែលបង់ថ្លៃឱសថមួយផ្នែក | Add an insurer, employer or NGO that pays part of the medicines | home |
| ⏳ à relire | នៅម៉ាស៊ីនគិតលុយ សូមជ្រើសរើសអ្នកជំងឺដែលមានកាត បន្ទាប់មកវិធីទូទាត់ «ភាគីទីបីដែលបង់ថ្លៃ»៖ ចំណែកភាគីទីបី ត្រូវបានគណនា និងកត់ត្រានៅទីនេះ។ | At the till, choose a patient with a card, then the payment method « Third-party payer »: the part of the third party is computed and recorded here. | home |
| ⏳ à relire | កាត %(card)s ត្រូវបានកែប្រែ (%(fields)s) ដោយ %(user)s នៅថ្ងៃ %(date)s ខណៈពេលដែល %(pharmacies)s កំពុងប្រើវា។ | Card %(card)s changed (%(fields)s) by %(user)s on %(date)s, while %(pharmacies)s use it. | home |
| ⏳ à relire | កាត %(card)s មិនមែនជាកាតរបស់ %(patient)s ទេ។ | Card %(card)s is not the card of %(patient)s. | home |
| ⏳ à relire | កាត %(card)s របស់ %(payer)s មិនមានសុពលភាពនៅថ្ងៃ %(date)s ទេ។ | Card %(card)s of %(payer)s is not valid on %(date)s. | home |
| ⏳ à relire | កាតដែលបានជ្រើសនៅម៉ាស៊ីនគិតលុយ | Card chosen at the till | home |
| ⏳ à relire | លេខកាត | Card number | home |
| ⏳ à relire | កាត | Cards | home |
| ⏳ à relire | កាត (ម៉ាស៊ីនគិតលុយ) | Cards (till) | home |
| ⏳ à relire | បានកែប្រែនៅកន្លែងផ្សេង | Changed elsewhere | home |
| ⏳ à relire | ឱ្យអ្នកជំងឺទទួលបន្ទុក | Charge it to the patient | home |
| ⏳ à relire | អ្នកជំងឺទទួលបន្ទុក | Charged to the patient | home |
| ⏳ à relire | បានពិនិត្យដោយ %s៖ អាចចេញវិក្កយបត្របាន។ | Checked by %s: it can be billed. | home |
| ⏳ à relire | សូមជ្រើសរើសគណនីសម្រាប់ការបដិសេធដែលកត់ជាការខាតបង់ ក្នុងការកំណត់ (ឱសថស្ថាន › ការកំណត់រចនាសម្ព័ន្ធ › ការកំណត់)។ | Choose the account for third-party refusals written off in the settings (Pharmacies › Configuration › Settings). | home |
| ⏳ à relire | សូមជ្រើសរើសអ្នកជំងឺជាមុនសិន៖ កាតភាគីទីបីដែលបង់ថ្លៃរបស់គាត់មាននៅលើប័ណ្ណរបស់គាត់។ | Choose the patient first: their third-party payer card is on their form. | home |
| ⏳ à relire | សូមជ្រើសរើសការលក់ដែលត្រូវបានបដិសេធ។ | Choose the refused sales. | home |
| ⏳ à relire | លេខយោងកិច្ចសន្យា ទំនាក់ទំនង រូបរាងកាត។ | Contract reference, contact, what the cards look like. | home |
| ⏳ à relire | លេខយោងកិច្ចសន្យា ទំនាក់ទំនង រូបរាងកាត… | Contract reference, contact, what the cards look like… | home |
| ⏳ à relire | ការធានា | Coverage | home |
| ⏳ à relire | ការធានា (%) | Coverage (%) | home |
| ⏳ à relire | ជួរដែលត្រូវបានធានា | Covered lines | home |
| ⏳ à relire | ថ្ងៃផុតកំណត់ | Due date | home |
| ⏳ à relire | ថ្ងៃផុតកំណត់នៃតារាងទូទាត់ប្រចាំខែ បន្ទាប់ពីកាលបរិច្ឆេទរបស់វា។ | Due date of the monthly statement, after its date. | home |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលសម្រាប់តារាងទូទាត់ប្រចាំខែ។ ទទេ៖ អ៊ីមែលរបស់ដៃគូដែលចេញវិក្កយបត្រ។ | E-mail address for the monthly statements. Empty: the e-mail of the invoiced partner. | home |
| ⏳ à relire | និយោជក | Employer | home |
| ⏳ à relire | ទទេ៖ គ្មានថ្ងៃបញ្ចប់។ | Empty: no end date. | home |
| ⏳ à relire | ទទេ៖ គ្មានដែនកំណត់ប្រចាំឆ្នាំ។ | Empty: no yearly limit. | home |
| ⏳ à relire | សូមបញ្ចូលអាសយដ្ឋានអ៊ីមែលរបស់ %s សម្រាប់តារាងទូទាត់។ | Enter the e-mail address of %s for the statements. | home |
| ⏳ à relire | ថ្នាក់ដែលមិនរាប់បញ្ចូល | Excluded classes | home |
| ⏳ à relire | គណនីចំណាយនៃការលក់ដែលភាគីទីបីបដិសេធ ហើយកត់ជាការខាតបង់ (មិនឱ្យអ្នកជំងឺទទួលបន្ទុក)។ | Expense account of the third-party sales refused by the payer and written off (not charged to the patient). | home |
| ⏳ à relire | គណនីចំណាយនៃការលក់ដែលភាគីទីបីបដិសេធ ហើយកត់ជាការខាតបង់។ ការបដិសេធដែលអ្នកជំងឺទទួលបន្ទុក ទៅគណនីអតិថិជនរបស់អ្នកជំងឺ។ | Expense account of the third-party sales refused by the payer and written off. Refusals charged to the patient go to the patient's customer account. | home |
| ⏳ à relire | សម្រាប់អ្នកពឹងផ្អែក (ប្តីប្រពន្ធ កូន)៖ ឈ្មោះសមាជិកដែលកាត ឬកិច្ចសន្យារបស់គាត់ធានាពួកគេ។ | For a dependant (spouse, child): name of the member whose card or contract covers them. | home |
| ⏳ à relire | បានបង់គ្រប់ | Fully paid | home |
| ⏳ à relire | ក្រុមហ៊ុនធានារ៉ាប់រង | Insurer | home |
| ⏳ à relire | ដៃគូដែលចេញវិក្កយបត្រ | Invoiced partner | home |
| ⏳ à relire | ទំនិញត្រូវបានប្រគល់មកវិញដោយ %s៖ សូមកែតម្រូវការធានារ៉ាប់រង (ការបដិសេធ ឬបញ្ជីថ្មី) មុនពេលចេញវិក្កយបត្រ។ | Items returned by %s: correct the claim (refusal or new statement) before billing it. | home |
| ⏳ à relire | ច្បាប់ធានារបស់វាអនុវត្តនៅម៉ាស៊ីនគិតលុយ នៅពេលអ្នកជំងឺបង្ហាញកាត។ ចំណែករបស់វានៃការលក់នីមួយៗ ជាបំណុលលើវា ចេញវិក្កយបត្រម្តងក្នុងមួយខែ ជាមួយតារាងទូទាត់។ | Its coverage rules apply at the till when the patient shows their card; its part of each sale is a receivable on it, billed once a month with a statement. | home |
| ⏳ à relire | នៅសល់ឆ្នាំនេះ | Left this year | home |
| ⏳ à relire | ដែនកំណត់ក្នុងមួយការលក់ | Limit per sale | home |
| ⏳ à relire | ដែនកំណត់ក្នុងមួយការលក់៖ %s។ | Limit per sale: %s. | home |
| ⏳ à relire | ដែនកំណត់ និងរយៈពេលទូទាត់ មិនអាចអវិជ្ជមានបានទេ។ | Limits and payment term cannot be negative. | home |
| ⏳ à relire | ជួរនៃការកត់ត្រាបិទវគ្គ នៅលើគណនីអតិថិជនរបស់ភាគីទីបី។ | Line of the closing entry of the session, on the customer account of the payer. | home |
| ⏳ à relire | សមាជិកចម្បង | Main member | home |
| ⏳ à relire | ឱសថនៃថ្នាក់ព្យាបាលទាំងនេះ (ឬថ្នាក់រងរបស់វា) មិនត្រូវបានធានាទេ។ | Medicines of these therapeutic classes (or their sub-classes) are not covered. | home |
| ⏳ à relire | តែឱសថប៉ុណ្ណោះ | Medicines only | home |
| ⏳ à relire | ចំនួនអតិបរមាដែលភាគីទីបីបង់សម្រាប់កាតមួយក្នុងឆ្នាំប្រតិទិន។ 0៖ គ្មានដែនកំណត់។ កាតមួយអាចមានដែនកំណត់ផ្ទាល់ខ្លួន។ | Most the third party pays for one card in a calendar year. 0: no limit. A card can have its own limit. | home |
| ⏳ à relire | ចំនួនអតិបរមាដែលភាគីទីបីបង់សម្រាប់ការលក់មួយ។ 0៖ គ្មានដែនកំណត់។ | Most the third party pays for one sale. 0: no limit. | home |
| ⏳ à relire | មិនលើសពីសរុបនៃការលក់ (%s) ឡើយ។ | Never more than the sale total (%s). | home |
| ⏳ à relire | គ្មានសៀវភៅទិន្នានុប្បវត្តិផ្សេងៗសម្រាប់ %s ទេ។ | No miscellaneous journal for %s. | home |
| ⏳ à relire | រកមិនឃើញបំណុលត្រូវទារពី %(payer)s នៅក្នុងបញ្ជីបិទវគ្គ %(session)s ទេ៖ សូមពិនិត្យបញ្ជីនេះ។ | No receivable on %(payer)s found in the closing entry of %(session)s: check the entry. | home |
| ⏳ à relire | មិនទាន់មានការលក់ដែលភាគីទីបីបង់មួយផ្នែកនៅឡើយទេ | No sale paid in part by a third party yet | home |
| ⏳ à relire | មិនទាន់មានតារាងទូទាត់ភាគីទីបីនៅឡើយទេ | No third-party statement yet | home |
| ⏳ à relire | គ្មានអ្វីក្នុងការលក់នេះត្រូវបានធានាដោយ %s ទេ។ | Nothing of this sale is covered by %s. | home |
| ⏳ à relire | គ្មានអ្វីត្រូវចេញវិក្កយបត្រទេ៖ គ្មានការលក់ដែលភាគីទីបីបង់ ពីវគ្គដែលបានបិទ ដែលរង់ចាំតារាងទូទាត់ទេ។ | Nothing to bill: no third-party sale of a closed session waiting for a statement. | home |
| ⏳ à relire | ចំនួនកាត | Number of cards | home |
| ⏳ à relire | គ្មានអ៊ីនធឺណិត៖ ដែនកំណត់ប្រចាំឆ្នាំត្រូវបានពិនិត្យនៅពេលការលក់ទៅដល់ម៉ាស៊ីនមេ។ | Offline: the yearly limit is checked when the sale reaches the server. | home |
| ⏳ à relire | ក្រៅបណ្តាញ៖ ដែនកំណត់ប្រចាំឆ្នាំរបស់កាតនេះបានដល់ហើយ ម៉ាស៊ីនមេនឹងពិនិត្យម្តងទៀត។ | Offline: the yearly limit of this card is reached; the server checks it again. | home |
| ⏳ à relire | នៅលើតារាងទូទាត់ | On a statement | home |
| ⏳ à relire | នៅថ្ងៃទី 1 នៃខែនីមួយៗ តារាងទូទាត់មួយក្នុងមួយភាគីទីបី និងឱសថស្ថាន ប្រមូលការលក់ដែលភាគីទីបីបង់ នៃខែមុន (វគ្គដែលបានបិទ)។ សូមផ្ញើទៅភាគីទីបី វាត្រូវបានបង់នៅពេលបំណុលរបស់វាត្រូវបានផ្ទៀងផ្ទាត់ ជាមួយការទូទាត់របស់ភាគីទីបី។ | On the 1st of each month, one statement per third-party payer and pharmacy groups the third-party sales of the past month (closed sessions). Send it to the payer; it is paid when its receivables are reconciled with the payer's payment. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចដោះលែងការធានារ៉ាប់រងដែលត្រូវពិនិត្យបាន។ | Only a pharmacies manager can clear a claim to check. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចរៀបចំ ឬផ្ញើតារាងទូទាត់ភាគីទីបី។ | Only a pharmacies manager can prepare or send a third-party statement. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចកត់ត្រាការបដិសេធរបស់ភាគីទីបី។ | Only a pharmacies manager can record a refusal of a third-party payer. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចកំណត់ពិដានប្រចាំឆ្នាំផ្ទាល់របស់ប័ណ្ណបាន។ | Only a pharmacies manager can set the own yearly limit of a card. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះ ដែលអាចកំណត់ភាគីទីបីដែលបង់ថ្លៃ។ | Only a pharmacies manager can set up a third-party payer. | home |
| ⏳ à relire | មានតែឱសថការីប៉ុណ្ណោះ ដែលអាចកត់ត្រាកាតភាគីទីបីដែលបង់ថ្លៃ។ | Only a pharmacist can record a third-party payer card. | home |
| ⏳ à relire | មានតែជួរដែលផ្តល់តាមវេជ្ជបញ្ជាប៉ុណ្ណោះ ដែលត្រូវបានធានា (មិនមែនការលើកលែងដោយគ្មានវេជ្ជបញ្ជាទេ)។ | Only the lines dispensed on a prescription are covered (not the exceptions without prescription). | home |
| ⏳ à relire | មានតែអ្នកប្រើម៉ាស៊ីនគិតលុយប៉ុណ្ណោះ ដែលអាចគណនាចំណែកភាគីទីបី។ | Only till users can compute a third-party part. | home |
| ⏳ à relire | ពិដានផ្ទាល់របស់ប័ណ្ណនេះសម្រាប់ឆ្នាំប្រតិទិន កំណត់ដោយអ្នកគ្រប់គ្រង មិនដែលលើសពីពិដានរបស់ភាគីទីបីឡើយ។ 0៖ ពិដានរបស់ភាគីទីបី។ | Own limit of this card for the calendar year, set by a manager, never above the limit of the third party. 0: the limit of the third party. | home |
| ⏳ à relire | បានបង់ | Paid | account, account_payment, home, sale |
| ⏳ à relire | ចំណែកដែលត្រូវបានធានា | Part covered | home |
| ⏳ à relire | ចំណែកនៃការលក់ដែលក្រុមហ៊ុនធានារ៉ាប់រង និយោជក ឬអង្គការនៃកាតអ្នកជំងឺបង់៖ ជាបំណុលលើភាគីទីបី មិនមែនលើអ្នកជំងឺទេ។ | Part of the sale paid by the insurer, employer or NGO of the patient's card: a receivable on the third party, not on the patient. | home |
| ⏳ à relire | អ្នកទូទាត់ | Payer | home |
| ⏳ à relire | រយៈពេលទូទាត់ (ថ្ងៃ) | Payment term (days) | home |
| ⏳ à relire | ឱសថស្ថាន៖ តារាងទូទាត់ភាគីទីបីប្រចាំខែ | Pharmacies: monthly third-party statements | home |
| ⏳ à relire | ឱសថស្ថាន៖ តារាងទូទាត់ភាគីទីបី | Pharmacies: third-party statement | home |
| ⏳ à relire | រូបថតកាត | Photo of the card | home |
| ⏳ à relire | រៀបចំតារាងទូទាត់ឥឡូវនេះ | Prepare the statements now | home |
| ⏳ à relire | ផលិតផលដែលមិនមែនជាឱសថ មិនដែលត្រូវបានធានាទេ។ | Products that are not medicines are never covered. | home |
| ⏳ à relire | ស្ថាប័នសាធារណៈ | Public body | home |
| ⏳ à relire | មូលហេតុនៃការបដិសេធ | Reason for the refusal | home |
| ⏳ à relire | មូលហេតុដែលភាគីទីបីផ្តល់ | Reason given by the payer | home |
| ⏳ à relire | បំណុលត្រូវទារ | Receivable | home |
| ⏳ à relire | ត្រូវបានគណនាឡើងវិញដោយម៉ាស៊ីនមេ នៅពេលការលក់មកដល់។ | Recomputed by the server when the sale arrived. | home |
| ⏳ à relire | កត់ត្រាការបដិសេធ | Record the refusal | home |
| ⏳ à relire | ការសងប្រាក់វិញនៃការលក់ដោយភាគីទីបី %s៖ ការធានារ៉ាប់រងរបស់វាត្រូវបានផ្អាករហូតដល់ត្រូវបានកែតម្រូវ។ | Refund of third-party sale %s: its claim is held until it is corrected. | home |
| ⏳ à relire | ការបដិសេធ | Refusal | home |
| ⏳ à relire | ការកត់ត្រាការបដិសេធ | Refusal entry | home |
| ⏳ à relire | ការបដិសេធកត់ត្រាដោយ | Refusal recorded by | home |
| ⏳ à relire | ការបដិសេធដែលកត់ជាការខាតបង់ | Refusals written off | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ %(payer)s អ្នកជំងឺទទួលបន្ទុក៖ %(reason)s | Refused by %(payer)s, charged to the patient: %(reason)s | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ %(payer)s កត់ជាការខាតបង់៖ %(reason)s | Refused by %(payer)s, written off: %(reason)s | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយភាគីទីបីដែលបង់ថ្លៃ | Refused by the third-party payer | home |
| ⏳ à relire | ការលក់ដែលត្រូវបានបដិសេធ | Refused sales | home |
| ⏳ à relire | បានបដិសេធ អ្នកជំងឺទទួលបន្ទុក | Refused, charged to the patient | home |
| ⏳ à relire | បានបដិសេធ កត់ជាការខាតបង់ | Refused, written off | home |
| ⏳ à relire | សរុបការលក់ | Sale total | home |
| ⏳ à relire | ផ្ញើម្តងទៀត | Send again | home |
| ⏳ à relire | បំពេញនៅពេលឱសថស្ថានមួយកែប្រែកាត ខណៈពេលដែលឱសថស្ថានមួយទៀតកំពុងប្រើវា៖ ការលក់បន្ទាប់ជាមួយកាតនេះត្រូវពិនិត្យ បន្ទាប់មកវាលនេះត្រូវបានសម្អាត។ | Set when a pharmacy changes the card while another pharmacy uses it: the next sale with the card is flagged for checking, then this is cleared. | home |
| ⏳ à relire | មានការលក់ដោយភាគីទីបីច្រើននៅថ្ងៃ %(date)s សម្រាប់ប័ណ្ណ %(card)s៖ សរុប %(amount)s លើសពីពិដានក្នុងមួយការលក់ (%(limit)s)។ | Several third-party sales on %(date)s for card %(card)s: %(amount)s in all, above the limit per sale (%(limit)s). | home |
| ⏳ à relire | ចំណែកនៃជួរដែលត្រូវបានធានា ដែលភាគីទីបីបង់។ | Share of the covered lines paid by the third party. | home |
| ⏳ à relire | តារាងទូទាត់ | Statement | account, home |
| ⏳ à relire | តារាងទូទាត់ត្រូវបានផ្ញើទៅ %s។ | Statement sent to %s. | home |
| ⏳ à relire | តារាងទូទាត់ | Statements | account, home |
| ⏳ à relire | តារាងទូទាត់ផ្ញើទៅ | Statements sent to | home |
| ⏳ à relire | កាតផុតកំណត់មុនពេលចាប់ផ្តើម។ | The card ends before it starts. | home |
| ⏳ à relire | ការធានារ៉ាប់រងនឹងត្រូវដាក់ក្នុងបញ្ជីបន្ទាប់។ បានពិនិត្យហើយឬ? | The claim will go on the next statement. Checked? | home |
| ⏳ à relire | ក្រុមហ៊ុនដែលបង់៖ គណនីអតិថិជនរបស់វាទទួលចំណែកភាគីទីបីនៃការលក់នីមួយៗ។ | The company that pays: its customer account receives the third-party part of each sale. | home |
| ⏳ à relire | ការធានាគឺនៅចន្លោះ 0 និង 100 %។ | The coverage is between 0 and 100 %. | home |
| ⏳ à relire | កាលបរិច្ឆេទនៃការលក់ (%s) នៅក្រៅវគ្គរបស់វា៖ ប័ណ្ណត្រូវបានពិនិត្យតាមកាលបរិច្ឆេទដែលបានទទួល។ | The date of the sale (%s) is outside its session: the card was checked at the date it was received. | home |
| ⏳ à relire | ភាគីទីបីនឹងមិនបង់ការលក់ទាំងនេះទេ។ អ្នកជំងឺទទួលបន្ទុក៖ គាត់ជំពាក់ចំនួននេះ (គណនីអតិថិជន)។ កត់ជាការខាតបង់៖ ចំនួននេះក្លាយជាការខាតបង់ (គណនីក្នុងការកំណត់)។ | The payer will not pay these sales. Charged to the patient: they owe the amount (customer account). Written off: the amount becomes a loss (account of the settings). | home |
| ⏳ à relire | ការលក់នៃតារាងទូទាត់នេះ នឹងត្រូវចេញវិក្កយបត្រម្តងទៀត។ | The sales of this statement will be to bill again. | home |
| ⏳ à relire | ចំណែកភាគីទីបីមានរួចហើយក្នុងការទូទាត់។ | The third-party part is already in the payments. | home |
| ⏳ à relire | ប័ណ្ណភាគីទីបីនៃការលក់ ត្រូវបានកំណត់ដោយម៉ាស៊ីនគិតលុយតែប៉ុណ្ណោះ។ | The third-party payer card of a sale is set by the till only. | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយបានគិតលើសពីអ្វីដែលកាតធានា ឬកាតមិនមានសុពលភាព។ | The till charged more than the card covers, or the card was not valid. | home |
| ⏳ à relire | ដែនកំណត់ប្រចាំឆ្នាំមិនអាចអវិជ្ជមានបានទេ។ | The yearly limit cannot be negative. | home |
| ⏳ à relire | ពិដានប្រចាំឆ្នាំរបស់ប័ណ្ណ មិនអាចលើសពីពិដានរបស់ %(payer)s (%(limit)s) បានទេ។ | The yearly limit of a card cannot be above the limit of %(payer)s (%(limit)s). | home |
| ⏳ à relire | កាតភាគីទីបីដែលបង់ថ្លៃត្រូវបានកែប្រែដោយឱសថស្ថានមួយទៀត | Third-party card changed by another pharmacy | home |
| ⏳ à relire | ការទូទាត់ដោយភាគីទីបី | Third-party claim | home |
| ⏳ à relire | ការទូទាត់ដោយភាគីទីបី | Third-party claims | home |
| ⏳ à relire | ចំណែកភាគីទីបី | Third-party part | home |
| ⏳ à relire | ចំណែកភាគីទីបី %(paid)s ច្រើនជាង %(covered)s ដែល %(payer)s ធានា។ %(reasons)s | Third-party part of %(paid)s, more than the %(covered)s covered by %(payer)s. %(reasons)s | home |
| ⏳ à relire | ចំណែកភាគីទីបីនៃការលក់ក្នុងឆ្នាំប្រតិទិននេះ មិនរាប់ការបដិសេធ។ | Third-party part of the sales of this calendar year, refusals excluded. | home |
| ⏳ à relire | កាតភាគីទីបីដែលបង់ថ្លៃ | Third-party payer card | home |
| ⏳ à relire | កាតភាគីទីបីដែលបង់ថ្លៃ | Third-party payer cards | home |
| ⏳ à relire | តារាងទូទាត់ភាគីទីបី | Third-party payer statement | home |
| ⏳ à relire | ភាគីទីបីដែលបង់ថ្លៃ | Third-party payers | home |
| ⏳ à relire | ការបង់ដោយភាគីទីបី %s ដោយគ្មានកាត។ | Third-party payment of %s without a card. | home |
| ⏳ à relire | ការបដិសេធរបស់ភាគីទីបី | Third-party refusal | home |
| ⏳ à relire | ការបដិសេធរបស់ភាគីទីបី កត់ជាការខាតបង់ទៅ | Third-party refusals written off to | home |
| ⏳ à relire | ការលក់ដែលភាគីទីបីបង់ | Third-party sales | home |
| ⏳ à relire | តារាងទូទាត់ភាគីទីបី | Third-party statement | home |
| ⏳ à relire | កាតនេះត្រូវបានកត់ត្រារួចហើយសម្រាប់អ្នកជំងឺនេះ។ | This card is already recorded for this patient. | home |
| ⏳ à relire | ប័ណ្ណនេះត្រូវបានប្រើសម្រាប់ការលក់រួចហើយ៖ សូមដាក់វាក្នុងបណ្ណសារជំនួសឱ្យការលុប។ | This card was used for sales: archive it instead of deleting it. | home |
| ⏳ à relire | ត្រូវចេញវិក្កយបត្រ | To bill | home |
| ⏳ à relire | មិនទាន់បង់ | Unpaid | account, home |
| ⏳ à relire | បានប្រើឆ្នាំនេះ | Used this year | home |
| ⏳ à relire | កាតដែលមានសុពលភាពរបស់អ្នកជំងឺ សម្រាប់ម៉ាស៊ីនគិតលុយ។ | Valid cards of the patient, for the till. | home |
| ⏳ à relire | មានសុពលភាពពី | Valid from | home |
| ⏳ à relire | ត្រូវធ្វើអ្វី | What to do | home |
| ⏳ à relire | កាតណា? | Which card? | home |
| ⏳ à relire | កត់ជាការខាតបង់ | Write it off | home |
| ⏳ à relire | ដែនកំណត់ប្រចាំឆ្នាំ | Yearly limit | home |
| ⏳ à relire | ដែនកំណត់ប្រចាំឆ្នាំក្នុងមួយសមាជិក | Yearly limit per member | home |
| ⏳ à relire | ដល់ដែនកំណត់ប្រចាំឆ្នាំ៖ នៅសល់ %s។ | Yearly limit reached: %s left. | home |
| ⏳ à relire | ឧ. Angkor Health Insurance | e.g. Angkor Health Insurance | home |
| ⏳ à relire | ឧ. កាតផុតកំណត់ ឱសថមិនត្រូវបានធានាដោយកិច្ចសន្យា | e.g. card expired, medicine not covered by the contract | home |
| ⏳ à relire | សួស្តី Dara , យើងបានទទួលសំណើរបស់លោកអ្នក Printer out of order ក្រោមលេខ HT00001 ហើយ។ អ្នកបច្ចេកទេសនឹងឆ្លើយតបទៅលោកអ្នកឆាប់ៗនេះ។ លោកអ្នកអាចតាមដានសំណើនេះ និងឆ្លើយតបនៅក្នុងតំបន់អតិថិជនរបស់លោកអ្នក។ មើលសំណើរបស់ខ្ញុំ Chantrea Systems | Hello Dara , We have received your request Printer out of order under number HT00001 . A technician will get back to you as soon as possible. You can follow this request and reply to it in your customer area. View my request Chantrea Systems | home |
| ⏳ à relire | ការបម្រុងទុក និងទិន្នន័យ | Backup and data | home |
| ⏳ à relire | ផ្នែកជំនួយ Chantrea Systems | Chantrea Systems support | home |
| ⏳ à relire | អ៊ីមែល និងគណនីអ្នកប្រើប្រាស់ | Email and user accounts | home |
| ⏳ à relire | ផ្នែករឹង និងឧបករណ៍ | Hardware and devices | home |
| ⏳ à relire | កញ្ចប់ថែទាំព័ត៌មានវិទ្យាប្រចាំខែ | Monthly IT maintenance plan | home |
| ⏳ à relire | បណ្ដាញ អ៊ីនធឺណិត និង Wi-Fi | Network, Internet and Wi-Fi | home |
| ⏳ à relire | សំណើផ្សេងទៀត | Other request | home |
| ⏳ à relire | សុវត្ថិភាព និងមេរោគ | Security and viruses | home |
| ⏳ à relire | កម្មវិធី និងសូហ្វវែរ | Software and applications | home |
| ⏳ à relire | សំណើរបស់លោកអ្នក {{ object.number }} ត្រូវបានទទួលហើយ | Your request {{ object.number }} has been received | home |
| ⏳ à relire | ស្នើសុំជំនួយ | Ask for help | home |
| ⏳ à relire | យល់ព្រម និងចុះហត្ថលេខាតាមអនឡាញ | Accept and sign online | home |
| ⏳ à relire | កិច្ចសន្យាកំពុងមានសុពលភាព | Active contracts | home |
| ⏳ à relire | ការចុះជួសជុលទាំងអស់ ព្រមទាំងរបាយការណ៍ដែលបានចុះហត្ថលេខា៖ | All interventions, with their signed reports: | home |
| ⏳ à relire | ចំនួនត្រូវបង់៖ | Amount due: | home |
| ⏳ à relire | តាមដាន និងឆ្លើយតបសំណើជំនួយរបស់លោកអ្នក | Follow and answer your support tickets | home |
| ⏳ à relire | សួស្តី | Hello | home |
| ⏳ à relire | ការចុះជួសជុលកំពុងដំណើរការ | Interventions in progress | home |
| ⏳ à relire | វិក្កយបត្រត្រូវបង់ | Invoices to pay | account_payment, home |
| ⏳ à relire | ការថែទាំ និងសេវាកម្ម | Maintenance and services | home |
| ⏳ à relire | គ្មានអ្វីត្រូវបង់ទេ | Nothing to pay | home |
| ⏳ à relire | សំណើជំនួយកំពុងបើក | Open requests | home |
| ⏳ à relire | សម្រង់តម្លៃត្រូវពិនិត្យ | Quotations to review | home, sale |
| ⏳ à relire | ម៉ាស៊ីនមេ បណ្តាញ កុំព្យូទ័រ អាជ្ញាប័ណ្ណ | Servers, network, workstations, licences | home |
| ⏳ à relire | ការធានាដែលនឹងផុតកំណត់ក្នុងរយៈពេល 60 ថ្ងៃ៖ | Warranties ending within 60 days: | home |
| ⏳ à relire | ទិដ្ឋភាពរួមនៃប្រព័ន្ធព័ត៌មានវិទ្យារបស់លោកអ្នក៖ សំណើជំនួយ ការចុះជួសជុល ឧបករណ៍ និងវិក្កយបត្រ។ | Your IT at a glance: requests, interventions, equipment and invoices. | home |
| ⏳ à relire | គណនីរបស់លោកអ្នក | Your account | home |

## 3. Textes d'Odoo et de l'OCA vus par les clients

Pages standard de l'espace client, fenêtres et courriels d'Odoo et des modules OCA. À corriger dans `addons/chantrea_portail/i18n_clients/km.po` (la colonne indique le module d'origine).

0 / 531 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | ជូនចំពោះ Brandon Freeman ( Azure Interior ), Azure Interior , Brandon Freeman , នេះជា វិក្កយបត្រ INV/2021/05/0005 វិក្កយបត្រ (ឯកសារយោង៖ SUB003 ) ចំនួនទឹកប្រាក់ $ 143,750.00 ពី YourCompany . វិក្កយបត្រនេះត្រូវបានបង់រួចហើយ។ សូមទូទាត់ប្រាក់ឱ្យបានឆាប់តាមដែលអាចធ្វើបាន។ សូមប្រើសេចក្តីយោងខាងក្រោមនៅពេលទូទាត់៖ INV/2021/05/0005 ទៅគណនី . បន្ថែម៖ លោកអ្នកអាចពិនិត្យតារាងម៉ោងធ្វើការ នៅក្នុងតំបន់អតិថិជន។ ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ -- Mitchell Admin | Dear Brandon Freeman ( Azure Interior ), Azure Interior , Brandon Freeman , Here is your invoice INV/2021/05/0005 invoice (with reference: SUB003 ) amounting in $ 143,750.00 from YourCompany . This invoice is already paid. Please remit payment at your earliest convenience. Please use the following communication for your payment: INV/2021/05/0005 on the account . PS: you can review your timesheets from the portal. Do not hesitate to contact us if you have any questions. -- Mitchell Admin | account |
| ⏳ à relire | ជូនចំពោះ Brandon Freeman ( Azure Interior ), Brandon Freeman , នេះជា លិខិតឥណទាន RINV/2021/05/0001 លិខិតឥណទាន (ឯកសារយោង៖ SUB003 ) ចំនួនទឹកប្រាក់ $ 143,750.00 ពី YourCompany . ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ -- Mitchell Admin | Dear Brandon Freeman ( Azure Interior ), Brandon Freeman , Here is your credit note RINV/2021/05/0001 credit note (with reference: SUB003 ) amounting in $ 143,750.00 from YourCompany . Do not hesitate to contact us if you have any questions. -- Mitchell Admin | account |
| ⏳ à relire | ជូនចំពោះ Azure Interior សូមអរគុណសម្រាប់ការទូទាត់។ នេះជាបង្កាន់ដៃទូទាត់របស់លោកអ្នក BNK1-2021-05-0002 ចំនួនទឹកប្រាក់ $ 10.00 ពី YourCompany . ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ ដោយក្តីគោរព, -- Mitchell Admin | Dear Azure Interior Thank you for your payment. Here is your payment receipt BNK1-2021-05-0002 amounting to $ 10.00 from YourCompany . Do not hesitate to contact us if you have any questions. Best regards, -- Mitchell Admin | account |
| ⏳ à relire | ទាញយក | Download | account, mail |
| ⏳ à relire | កំពុងរង់ចាំការទូទាត់ | Waiting for Payment | account |
| ⏳ à relire | បានលុបចោល | Cancelled | account, fieldservice, helpdesk_mgmt, sale, sale_stock |
| ⏳ à relire | ឬ | or | account, portal |
| ⏳ à relire | ពន្ធ | Taxes | account, sale |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រ | Invoice Date | account |
| ⏳ à relire | តម្លៃឯកតា | Unit Price | account, contract, sale |
| ⏳ à relire | ថ្ងៃផុតកំណត់៖ | Due Date: | account |
| ⏳ à relire | ថ្ងៃផុតកំណត់ | Due Date | account |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រ៖ | Invoice Date: | account |
| ⏳ à relire | ប្រភេទ៖ | Type: | account, base, mail, web |
| ⏳ à relire | អ្នកគ្រប់គ្រង | Administrator | account |
| ⏳ à relire | ចំនួនត្រូវបង់ | Amount Due | account |
| ⏳ à relire | វិក្កយបត្រទិញ | Bills | account |
| ⏳ à relire | ទីក្រុង | City | account, portal |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនង | Communication history | account, helpdesk_mgmt, sale |
| ⏳ à relire | កិច្ចសន្យា | Contracts | account, contract |
| ⏳ à relire | អតិថិជន៖ | Customer: | account, contract |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់យើង | Follow, download or pay our invoices | account |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់លោកអ្នក | Follow, download or pay your invoices | account |
| ⏳ à relire | ដាក់ជាក្រុមតាម | Group By | account, web |
| ⏳ à relire | វិក្កយបត្រលេខ | Invoice # | account |
| ⏳ à relire | វិក្កយបត្រ | Invoices & Bills | account, account_payment |
| ⏳ à relire | ស្លាកសញ្ញា | Logo | account, point_of_sale, web |
| ⏳ à relire | គ្មាន | None | account, fieldservice_portal, helpdesk_mgmt, mail |
| ⏳ à relire | បើក | Open | account, fieldservice_portal, mail, portal |
| ⏳ à relire | វិក្កយបត្ររបស់យើង | Our Invoices | account |
| ⏳ à relire | បង់ប្រាក់ | Pay | account, account_payment |
| ⏳ à relire | ផលិតផល | Products | account, product, sale |
| ⏳ à relire | បរិមាណ៖ | Quantity: | account |
| ⏳ à relire | បដិសេធ | Reject | account, sale |
| ⏳ à relire | បានបដិសេធ | Rejected | account, helpdesk_mgmt |
| ⏳ à relire | អ្នកលក់ | Salesperson | account, sale |
| ⏳ à relire | ប្រធានបទ | Subject | account, helpdesk_mgmt |
| ⏳ à relire | តម្លៃឯកតា៖ | Unit Price: | account |
| ⏳ à relire | ឯកតា | Units | account, product, uom |
| ⏳ à relire | អាករលើតម្លៃបន្ថែម ១០% | VAT 10% | account |
| ⏳ à relire | វិក្កយបត្ររបស់លោកអ្នក | Your Invoices | account |
| ⏳ à relire | {{ object.company_id.name }} លិខិតឥណទាន (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} Credit Note (Ref {{ object.name or 'n/a' }}) | account |
| ⏳ à relire | {{ object.company_id.name }} វិក្កយបត្រ (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} Invoice (Ref {{ object.name or 'n/a' }}) | account |
| ⏳ à relire | {{ object.company_id.name }} បង្កាន់ដៃទូទាត់ (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} Payment Receipt (Ref {{ object.name or 'n/a' }}) | account |
| ⏳ à relire | សេចក្តីយោង៖ | Communication: | account_payment |
| ⏳ à relire | បង់ប្រាក់ឥឡូវនេះ | Pay Now | account_payment, sale |
| ⏳ à relire | បង់ប្រាក់ឥឡូវនេះ | Pay now | account_payment |
| ⏳ à relire | បន្ថែម Passkey | Add Passkey | auth_passkey, auth_passkey_portal |
| ⏳ à relire | កូនសោ Passkey | Passkeys | auth_passkey, auth_passkey_portal |
| ⏳ à relire | ប្រើ Passkey | Use a Passkey | auth_passkey |
| ⏳ à relire | គណនីរបស់លោកអ្នក Marc Demo ជូនចំពោះ Marc Demo , សូមស្វាគមន៍មកកាន់ YourCompany – តំបន់អតិថិជន! គណនីមួយត្រូវបានបង្កើតសម្រាប់លោកអ្នក ដោយប្រើឈ្មោះចូលខាងក្រោម៖ demo សូមចុចប៊ូតុងខាងក្រោម ដើម្បីជ្រើសរើសពាក្យសម្ងាត់ និងបើកដំណើរការគណនីរបស់លោកអ្នក។ បើកដំណើរការគណនី សូមស្វាគមន៍មកកាន់តំបន់អតិថិជនរបស់យើង។ YourCompany +1 650-123-4567 / info@yourcompany.com / http://www.example.com ដំណើរការដោយ Odoo | Your Account Marc Demo Dear Marc Demo , Welcome to YourCompany 's Portal! An account has been created for you with the following login: demo Click on the button below to pick a password and activate your account. Activate Account Welcome to our company's portal. YourCompany +1 650-123-4567 / info@yourcompany.com / http://www.example.com Powered by Odoo | auth_signup |
| ⏳ à relire | គណនីរបស់លោកអ្នក Marc Demo ជូនចំពោះ Marc Demo , គណនីរបស់លោកអ្នកត្រូវបានបង្កើតដោយជោគជ័យ! ឈ្មោះចូលរបស់លោកអ្នកគឺ mark.brown23@example.com ដើម្បីចូលប្រើគណនីរបស់លោកអ្នក សូមប្រើតំណខាងក្រោម៖ ចូលទៅគណនីរបស់ខ្ញុំ សូមអរគុណ, -- Mitchell Admin YourCompany +1 650-123-4567 / info@yourcompany.com / http://www.example.com ដំណើរការដោយ Odoo | Your Account Marc Demo Dear Marc Demo , Your account has been successfully created! Your login is mark.brown23@example.com To gain access to your account, you can use the following link: Go to My Account Thanks, -- Mitchell Admin YourCompany +1 650-123-4567 / info@yourcompany.com / http://www.example.com Powered by Odoo | auth_signup |
| ⏳ à relire | ត្រឡប់ទៅការចូលគណនី | Back to Login | auth_signup |
| ⏳ à relire | ពាក្យសម្ងាត់ | Password | auth_signup, portal, web |
| ⏳ à relire | ដំណើរការដោយ | Powered by | auth_signup, mail, portal |
| ⏳ à relire | កំណត់ពាក្យសម្ងាត់ឡើងវិញ | Reset Password | auth_signup |
| ⏳ à relire | សូមស្វាគមន៍មកកាន់ {{ object.company_id.name }}! | Welcome to {{ object.company_id.name }}! | auth_signup |
| ⏳ à relire | គណនីរបស់លោកអ្នកនៅ {{ object.company_id.name }} | Your account at {{ object.company_id.name }} | auth_signup |
| ⏳ à relire | មិនទាន់បើកការផ្ទៀងផ្ទាត់ពីរជំហាន | Two-factor authentication not enabled | auth_totp_portal |
| ⏳ à relire | បើកការផ្ទៀងផ្ទាត់ពីរជំហាន | Enable two-factor authentication | auth_totp_portal |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់ពីរជំហាន | Two-factor authentication | auth_totp_portal |
| ⏳ à relire | អ៊ីមែល៖ | Email: | base |
| ⏳ à relire | ទាំងអស់ | All | account, base, contract, fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | ដោយ | By | base, helpdesk_mgmt |
| ⏳ à relire | ប្តូរពាក្យសម្ងាត់ | Change Password | base, portal |
| ⏳ à relire | កាលបរិច្ឆេទបង្កើត | Create Date | base, helpdesk_mgmt |
| ⏳ à relire | បញ្ចូលពាក្យសម្ងាត់របស់លោកអ្នក | Enter your password | base, web |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ | Expiration Date | base, portal |
| ⏳ à relire | ចាកចេញពីឧបករណ៍ទាំងអស់ | Log out from all devices | base, portal |
| ⏳ à relire | ឈ្មោះ៖ | Name: | base, web |
| ⏳ à relire | ពាក្យសម្ងាត់ថ្មី | New Password | base |
| ⏳ à relire | ស្វែងរក | Search | base, mail, portal |
| ⏳ à relire | តារាងម៉ោងធ្វើការ | Timesheets | base, helpdesk_mgmt_timesheet |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប | VAT | base, portal |
| ⏳ à relire | សួស្តី , កិច្ចសន្យាថ្មីមួយត្រូវបានបង្កើត៖ &nbsp;&nbsp; ឯកសារយោង &nbsp;&nbsp;កិច្ចសន្យា៖ &nbsp;&nbsp;ថ្ងៃចាប់ផ្តើមកិច្ចសន្យា៖ &nbsp;&nbsp;អ្នកទំនាក់ទំនងរបស់លោកអ្នក៖ &nbsp;&nbsp;អ្នកទំនាក់ទំនងរបស់លោកអ្នក៖ ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ សូមអរគុណដែលបានជ្រើសរើស ! ទូរស័ព្ទ៖ គេហទំព័រ៖ មើលកិច្ចសន្យា | Hello , A new contract has been created: &nbsp;&nbsp; REFERENCES &nbsp;&nbsp;Contract: &nbsp;&nbsp;Contract Start Date: &nbsp;&nbsp;Your Contact: &nbsp;&nbsp;Your Contact: If you have any questions, do not hesitate to contact us. Thank you for choosing ! Phone: Web: View contract | contract |
| ⏳ à relire | មើលព័ត៌មានលម្អិត | View Details | contract, sale |
| ⏳ à relire | កិច្ចសន្យា៖ | Contract: | contract |
| ⏳ à relire | ថ្ងៃបញ្ចប់ | Date end | contract |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្របន្ទាប់ | Date of Next Invoice | contract |
| ⏳ à relire | អ្នកទទួលខុសត្រូវ៖ | Responsible: | contract, sign_oca |
| ⏳ à relire | សេចក្តីយោង | Communication | contract |
| ⏳ à relire | កិច្ចសន្យាលេខ | Contract # | contract |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្របន្ទាប់ | Date of next invoice | contract |
| ⏳ à relire | តាមដានសេវាកម្មដែលយើងចេញវិក្កយបត្រជូនលោកអ្នក | Follow the services we invoice you for | contract |
| ⏳ à relire | តាមដានសេវាកម្មដែលលោកអ្នកចេញវិក្កយបត្រជូនយើង | Follow the services you invoice us for | contract |
| ⏳ à relire | ខែ | Month(s) | contract |
| ⏳ à relire | កិច្ចសន្យារបស់យើង | Our Contracts | contract |
| ⏳ à relire | តម្លៃឯកតា | Price unit | contract |
| ⏳ à relire | ភាពញឹកញាប់ | Recurrence | contract |
| ⏳ à relire | អ្នកទទួលខុសត្រូវ | Responsible | contract, stock |
| ⏳ à relire | សរុបរង | Sub Total | contract |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប៖ | VAT: | contract |
| ⏳ à relire | កិច្ចសន្យារបស់លោកអ្នក | Your Contracts | contract |
| ⏳ à relire | {{ object.company_id.name }} កិច្ចសន្យា (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} Contract (Ref {{ object.name or 'n/a' }}) | contract |
| ⏳ à relire | បានបញ្ចប់ | Completed | fieldservice |
| ⏳ à relire | ការចុះជួសជុល | FSM Orders | fieldservice, fieldservice_portal |
| ⏳ à relire | ដំណាក់កាល | Stage | fieldservice, fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | មកដល់ទីតាំង៖ | Arrival On Site: | fieldservice_portal |
| ⏳ à relire | ទីក្រុង៖ | City: | fieldservice_portal |
| ⏳ à relire | ប្រទេស៖ | Country: | fieldservice_portal |
| ⏳ à relire | ប្រភេទការងារ៖ | Work Type: | fieldservice_portal |
| ⏳ à relire | ទីតាំង៖ | Location: | fieldservice_portal, mail |
| ⏳ à relire | ដំណាក់កាល៖ | Stage: | fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | មិនទាន់ចាប់ផ្តើម | Not started yet | fieldservice_portal |
| ⏳ à relire | មិនមានការចុះជួសជុលក្នុងគណនីរបស់លោកអ្នកទេ។ | There are no Work Orders in your account. | fieldservice_portal |
| ⏳ à relire | មើលការចុះជួសជុលរបស់លោកអ្នក | View your fieldservice orders | fieldservice_portal |
| ⏳ à relire | ការចុះជួសជុល | Work Orders | fieldservice_portal |
| ⏳ à relire | សួស្តី , សំណើជំនួយ បានប្តូរដំណាក់កាលទៅ . | Hello , The ticket stage has changed to . | helpdesk_mgmt |
| ⏳ à relire | សួស្តី , សំណើជំនួយ ត្រូវបានបិទហើយ។ | Hello , The ticket has been closed. | helpdesk_mgmt |
| ⏳ à relire | អ្នកទទួលបន្ទុក | Assignee | helpdesk_mgmt |
| ⏳ à relire | ប្រភេទ៖ | Category: | helpdesk_mgmt |
| ⏳ à relire | កាលបរិច្ឆេទបង្កើត៖ | Create Date: | helpdesk_mgmt |
| ⏳ à relire | បច្ចុប្បន្នភាពចុងក្រោយ៖ | Last Stage Update: | helpdesk_mgmt |
| ⏳ à relire | ភ្ជាប់ឯកសារ | Add Attachments | helpdesk_mgmt |
| ⏳ à relire | កំពុងរង់ចាំ | Awaiting | helpdesk_mgmt |
| ⏳ à relire | កាលបរិច្ឆេទបិទ | Close Date | helpdesk_mgmt |
| ⏳ à relire | ដំណាក់កាលបច្ចុប្បន្នរបស់សំណើ | Current stage of the ticket | helpdesk_mgmt |
| ⏳ à relire | ដំណាក់កាលបច្ចុប្បន្នរបស់សំណើនេះ | Current stage of this ticket | helpdesk_mgmt |
| ⏳ à relire | តាមដាន និងផ្តល់មតិលើសំណើជំនួយរបស់លោកអ្នក | Follow and comment your helpdesk tickets | helpdesk_mgmt |
| ⏳ à relire | កំពុងដំណើរការ | In Progress | helpdesk_mgmt, point_of_sale |
| ⏳ à relire | បច្ចុប្បន្នភាពចុងក្រោយ | Last Stage Update | helpdesk_mgmt |
| ⏳ à relire | ផ្ញើសំណើជំនួយថ្មី | Send a new ticket | helpdesk_mgmt |
| ⏳ à relire | ផ្ញើសំណើ | Submit Ticket | helpdesk_mgmt |
| ⏳ à relire | សំណើជំនួយ {{object.number}} ត្រូវបានបិទហើយ។ | The ticket {{object.number}} has been closed. | helpdesk_mgmt |
| ⏳ à relire | សំណើជំនួយ {{object.number}} បានប្តូរដំណាក់កាល។ | The ticket {{object.number}} stage has changed. | helpdesk_mgmt |
| ⏳ à relire | ចំណងជើង | Title | digest, helpdesk_mgmt |
| ⏳ à relire | កាលបរិច្ឆេទ៖ | Date: | account, mail, sale, sale_stock |
| ⏳ à relire | មតិ | Feedback | mail, sale |
| ⏳ à relire | មតិ៖ | Feedback: | mail |
| ⏳ à relire | ប្រើចុងក្រោយ | Last Used | auth_passkey_portal, mail |
| ⏳ à relire | មិនមានវិធីទូទាត់ទេ | No payment method available | payment |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ | Zip Code | payment, portal |
| ⏳ à relire | ១. បញ្ចូលពាក្យសម្ងាត់ ដើម្បីបញ្ជាក់ថាលោកអ្នកជាម្ចាស់គណនីនេះ | 1. Enter your password to confirm you own this account | portal |
| ⏳ à relire | គណនីរបស់ខ្ញុំ | My Account | portal |
| ⏳ à relire | ចាកចេញ | Logout | portal |
| ⏳ à relire | កែប្រែព័ត៌មាន | Edit information | portal |
| ⏳ à relire | ប្រទេស... | Country... | portal |
| ⏳ à relire | ខេត្ត / រដ្ឋ... | State / Province... | portal |
| ⏳ à relire | ច្រោះតាម៖ | Filter By: | portal |
| ⏳ à relire | ដាក់ជាក្រុមតាម៖ | Group By: | portal |
| ⏳ à relire | តម្រៀបតាម៖ | Sort By: | portal |
| ⏳ à relire | បន្ថែម លុប ឬកែប្រែអាសយដ្ឋានរបស់លោកអ្នក | Add, remove or modify your addresses | portal |
| ⏳ à relire | អាសយដ្ឋាន | Addresses | portal |
| ⏳ à relire | ផ្ទះលេខ បន្ទប់ ។ល។ | Apartment, suite, etc. | portal |
| ⏳ à relire | តើលោកអ្នកប្រាកដថាចង់ធ្វើដូច្នេះមែនទេ? | Are you sure you want to do this? | portal |
| ⏳ à relire | កំណត់ការចូលគណនី និងសុវត្ថិភាព | Configure your connection parameters | portal |
| ⏳ à relire | ការចូលគណនី និងសុវត្ថិភាព | Connection & Security | portal |
| ⏳ à relire | លុបគណនី | Delete Account | portal |
| ⏳ à relire | ព័ត៌មានលម្អិត | Details | hr, portal |
| ⏳ à relire | បិទគណនីរបស់លោកអ្នក ដោយមិនអាចចូលបានទៀតឡើយ។ សកម្មភាពនេះមិនអាចត្រឡប់វិញបានទេ។ | Disable your account, preventing any further login. This action cannot be undone. | portal |
| ⏳ à relire | ត្រឡប់ក្រោយ | Go Back | point_of_sale, portal |
| ⏳ à relire | ទំព័រដើម | Home | http_routing, portal |
| ⏳ à relire | គណនីរបស់ខ្ញុំ | My account | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ថ្មី៖ | New Password: | portal |
| ⏳ à relire | ពាក្យសម្ងាត់៖ | Password: | portal |
| ⏳ à relire | បិទវគ្គទាំងអស់ | Revoke All Sessions | portal |
| ⏳ à relire | រក្សាទុកអាសយដ្ឋាន | Save Address | portal |
| ⏳ à relire | ផ្ញើសារ | Send message | mail, portal |
| ⏳ à relire | រំលងទៅមាតិកា | Skip to Content | portal |
| ⏳ à relire | ផ្លូវ និងលេខផ្ទះ | Street and Number | portal |
| ⏳ à relire | បង្ហាញ ឬលាក់តម្រង | Toggle filters | portal |
| ⏳ à relire | បញ្ជាក់ពាក្យសម្ងាត់ថ្មី៖ | Verify New Password: | portal |
| ⏳ à relire | អ្នកទំនាក់ទំនងរបស់លោកអ្នក | Your contact | portal, sale |
| ⏳ à relire | ឈ្មោះរបស់លោកអ្នក | Your name | portal |
| ⏳ à relire | សួស្តី, ការទូទាត់ដែលមានឯកសារយោង SOOO49 ចំនួនទឹកប្រាក់ $ 10.00 សម្រាប់ការបញ្ជាទិញរបស់លោកអ្នក S00049 កំពុងរង់ចាំ។ ការបញ្ជាទិញរបស់លោកអ្នកនឹងត្រូវបញ្ជាក់ នៅពេលការទូទាត់ត្រូវបានបញ្ជាក់។ នៅពេលបញ្ជាក់រួច $ 10.00 នឹងនៅសល់ត្រូវបង់។ ត្រូវបានបញ្ជាក់ហើយ។ $ 10.00 នៅសល់ត្រូវបង់។ សូមអរគុណចំពោះការទុកចិត្តរបស់លោកអ្នក! ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ -- Mitchell Admin | Hello, A payment with reference SOOO49 amounting $ 10.00 for your order S00049 is pending. Your order will be confirmed once the payment is confirmed. Once confirmed, $ 10.00 will remain to be paid. has been confirmed. $ 10.00 remains to be paid. Thank you for your trust! Do not hesitate to contact us if you have any questions. -- Mitchell Admin | sale |
| ⏳ à relire | សួស្តី, ការបញ្ជាទិញរបស់លោកអ្នក S00049 ចំនួនទឹកប្រាក់ $ 10.00 ត្រូវបានបញ្ជាក់ហើយ។ សូមអរគុណចំពោះការទុកចិត្តរបស់លោកអ្នក! កំពុងរង់ចាំ។ វានឹងត្រូវបញ្ជាក់ នៅពេលទទួលបានការទូទាត់។ ឯកសារយោងការទូទាត់របស់លោកអ្នកគឺ . នេះជាឯកសារបន្ថែមមួយចំនួនដែលលោកអ្នកប្រហែលជាចាប់អារម្មណ៍៖ នេះជាឯកសារបន្ថែមដែលលោកអ្នកប្រហែលជាចាប់អារម្មណ៍៖ ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ -- Mitchell Admin ផលិតផល បរិមាណ មិនរួមពន្ធ រួមពន្ធ Taking care of Trees Course Taking care of Trees Course \tTaking care of Trees Course 1 $ 10.00 $ 10.00 សរុបរង៖ $ 10.00 ការដឹកជញ្ជូន៖ $ 0.00 ចំនួនមិនរួមពន្ធ៖ $ 10.00 ចំនួនមិនរួមពន្ធ៖ $ 10.00 ពន្ធ៖ $ 0.00 សរុប៖ $ 10.00 ចេញវិក្កយបត្រជូន៖ 1201 S Figueroa St Los Angeles California 90015 សហរដ្ឋអាមេរិក វិធីទូទាត់៖ ( $ 10.00 ) ដឹកជញ្ជូនទៅ៖ 1201 S Figueroa St Los Angeles California 90015 សហរដ្ឋអាមេរិក វិធីដឹកជញ្ជូន៖ (ឥតគិតថ្លៃ) ( $ 10.00 ) ការពិពណ៌នាការដឹកជញ្ជូន៖ | Hello, Your order S00049 amounting in $ 10.00 has been confirmed. Thank you for your trust! is pending. It will be confirmed when the payment is received. Your payment reference is . Here are some additional documents that may interest you: Here is an additional document that may interest you: Do not hesitate to contact us if you have any questions. -- Mitchell Admin Products Quantity Tax Excl. Tax Incl. Taking care of Trees Course Taking care of Trees Course \tTaking care of Trees Course 1 $ 10.00 $ 10.00 Subtotal: $ 10.00 Delivery: $ 0.00 Untaxed Amount: $ 10.00 Untaxed Amount: $ 10.00 Taxes: $ 0.00 Total: $ 10.00 Bill to: 1201 S Figueroa St Los Angeles California 90015 United States Payment Method: ( $ 10.00 ) Ship to: 1201 S Figueroa St Los Angeles California 90015 United States Shipping Method: (Free) ( $ 10.00 ) Shipping Description: | sale |
| ⏳ à relire | សួស្តី, សម្រង់តម្លៃរបស់លោកអ្នក (ឯកសារយោង៖ S00052 ) ចំនួនទឹកប្រាក់ $ 10.00 រួចរាល់សម្រាប់ការពិនិត្យ។ ការបញ្ជាទិញរបស់លោកអ្នក (ឯកសារយោង៖ S00052 ) ចំនួនទឹកប្រាក់ $ 10.00 រួចរាល់សម្រាប់ការពិនិត្យ។ នេះជាឯកសារបន្ថែមមួយចំនួនដែលលោកអ្នកប្រហែលជាចាប់អារម្មណ៍៖ នេះជាឯកសារបន្ថែមដែលលោកអ្នកប្រហែលជាចាប់អារម្មណ៍៖ ប្រសិនបើមានសំណួរ សូមកុំស្ទាក់ស្ទើរក្នុងការទាក់ទងមកយើង។ -- Mitchell Admin | Hello, Your quotation (with reference: S00052 ) amounting in $ 10.00 is ready for review. Your order (with reference: S00052 ) amounting in $ 10.00 is ready for review. Here are some additional documents that may interest you: Here is an additional document that may interest you: Do not hesitate to contact us if you have any questions. -- Mitchell Admin | sale |
| ⏳ à relire | អាសយដ្ឋានចេញវិក្កយបត្រ និងដឹកជញ្ជូន | Invoicing and Shipping Address | sale |
| ⏳ à relire | ឯកសារយោងរបស់លោកអ្នក | Your Reference | sale |
| ⏳ à relire | យល់ព្រម និងចុះហត្ថលេខា | Accept & Sign | portal, sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់៖ | Amount: | account, sale |
| ⏳ à relire | ដោយចុះហត្ថលេខា លោកអ្នកបញ្ជាក់ការយល់ព្រមក្នុងនាម | By signing, you confirm acceptance on behalf of | sale |
| ⏳ à relire | ឯកសារណែនាំ | Documentation | sale |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់៖ | Expiration Date: | sale |
| ⏳ à relire | តាមដាន មើល ឬបង់ការបញ្ជាទិញរបស់លោកអ្នក | Follow, view or pay your orders | sale |
| ⏳ à relire | សម្រង់តម្លៃ | Quotation | sale |
| ⏳ à relire | សម្រង់តម្លៃ | Quotations | sale |
| ⏳ à relire | បដិសេធសម្រង់តម្លៃនេះ | Reject This Quotation | sale |
| ⏳ à relire | ព័ត៌មានការលក់ | Sale Information | sale |
| ⏳ à relire | ការបញ្ជាទិញ | Sales Orders | sale |
| ⏳ à relire | បច្ចុប្បន្នមិនមានសម្រង់តម្លៃសម្រាប់គណនីរបស់លោកអ្នកទេ។ | There are currently no quotations for your account. | sale |
| ⏳ à relire | បញ្ជាក់ការបញ្ជាទិញ | Validate Order | sale |
| ⏳ à relire | ការបញ្ជាទិញរបស់លោកអ្នក | Your Orders | sale |
| ⏳ à relire | ឯកសារយោងរបស់លោកអ្នក៖ | Your Reference: | sale |
| ⏳ à relire | មតិរបស់លោកអ្នក... | Your feedback... | sale |
| ⏳ à relire | សម្រាប់ | for the | sale |
| ⏳ à relire | សម្រង់តម្លៃនេះ។ | quote. | sale |
| ⏳ à relire | {{ object.company_id.name }} {{ (object.get_portal_last_transaction().state == 'pending') and 'Pending Order' or 'Order' }} (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} {{ (object.get_portal_last_transaction().state == 'pending') and 'Pending Order' or 'Order' }} (Ref {{ object.name or 'n/a' }}) | sale |
| ⏳ à relire | {{ object.company_id.name }} {{ object.state in ('draft', 'sent') and 'Quotation' or 'Order' }} (យោង {{ object.name or 'n/a' }}) | {{ object.company_id.name }} {{ object.state in ('draft', 'sent') and 'Quotation' or 'Order' }} (Ref {{ object.name or 'n/a' }}) | sale |
| ⏳ à relire | សំណើចុះហត្ថលេខា | Signature Requests | sign_oca |
| ⏳ à relire | មើល ឬចុះហត្ថលេខាលើឯកសារ | View, or sign documents | sign_oca |
| ⏳ à relire | - ឬ - | - or - | web |
| ⏳ à relire | បញ្ចូលអ៊ីមែលរបស់លោកអ្នក | Enter your email | web |
| ⏳ à relire | ចូលគណនី | Log in | auth_totp, web |
| ⏳ à relire | វិក្កយបត្រព្រាង | Draft Invoice | account |
| ⏳ à relire | បានកែបញ្ច្រាស | Reversed | account, sale |
| ⏳ à relire | កំពុងដំណើរការការទូទាត់ | Processing Payment | account, account_payment |
| ⏳ à relire | បានបង់រួច៖ | Already Paid: | account |
| ⏳ à relire | បានផ្អាក | Blocked | account |
| ⏳ à relire | លិខិតឥណទានអតិថិជន | Customer Credit Note | account |
| ⏳ à relire | វិក្កយបត្រអតិថិជន | Customer Invoice | account |
| ⏳ à relire | ព្រាង | Draft | account |
| ⏳ à relire | កំពុងទូទាត់ | In Payment | account |
| ⏳ à relire | សញ្ញាសម្គាល់មិនត្រឹមត្រូវ | Invalid token | account |
| ⏳ à relire | ប្រតិបត្តិការគណនេយ្យ | Journal Entry | account |
| ⏳ à relire | នៅសល់ត្រូវបង់៖ | Left to Pay: | account |
| ⏳ à relire | ការបង់រំលស់បន្ទាប់ | Next Installment | account |
| ⏳ à relire | មិនទាន់បង់ | Not Paid | account |
| ⏳ à relire | ហួសកំណត់ | Overdue | account |
| ⏳ à relire | វិក្កយបត្រហួសកំណត់ | Overdue invoices | account |
| ⏳ à relire | បានបង់មួយផ្នែក | Partially Paid | account |
| ⏳ à relire | បានចុះបញ្ជី | Posted | account |
| ⏳ à relire | បង្កាន់ដៃទិញ | Purchase Receipt | account |
| ⏳ à relire | បង្កាន់ដៃលក់ | Sales Receipt | account |
| ⏳ à relire | បច្ចុប្បន្នមិនមានវិក្កយបត្រ ឬការទូទាត់សម្រាប់គណនីរបស់លោកអ្នកទេ។ | There are currently no invoices and payments for your account. | account |
| ⏳ à relire | មានកំហុសកើតឡើងពេលដំណើរការទំព័រនេះ។ | There was an error processing this page. | account |
| ⏳ à relire | វិក្កយបត្រអ្នកផ្គត់ផ្គង់ | Vendor Bill | account |
| ⏳ à relire | លិខិតឥណទានអ្នកផ្គត់ផ្គង់ | Vendor Credit Note | account |
| ⏳ à relire | បិទ | close | account, sale |
| ⏳ à relire | ហួសកំណត់ %s ថ្ងៃ | %s day(s) overdue | account_payment |
| ⏳ à relire | បានអនុញ្ញាត | Authorized | account_payment, sale |
| ⏳ à relire | កំពុងរង់ចាំ | Pending | account_payment |
| ⏳ à relire | ចំនួនពេញ | Full Amount | account_payment |
| ⏳ à relire | ការបង់រំលស់ | Installment | account_payment |
| ⏳ à relire | មានការទូទាត់មួយរួចហើយលើវិក្កយបត្រនេះ សូមប្រយ័ត្នកុំបង់ពីរដង។ | A payment has already been made on this invoice, please make sure to not pay twice. | account_payment |
| ⏳ à relire | រួចរាល់ ការទូទាត់តាមអនឡាញរបស់លោកអ្នកបានជោគជ័យ។ សូមអរគុណសម្រាប់ការបញ្ជាទិញ។ | Done, your online payment has been successfully processed. Thank you for your order. | account_payment |
| ⏳ à relire | បញ្ចុះតម្លៃសម្រាប់ការបង់ប្រាក់មុនកំណត់ ចំនួន | Early Payment Discount of | account_payment |
| ⏳ à relire | បង់វិក្កយបត្រ | Pay Invoice | account_payment |
| ⏳ à relire | បង់វិក្កយបត្រហួសកំណត់ | Pay overdue | account_payment |
| ⏳ à relire | សូមចូលគណនី ដើម្បីបង់វិក្កយបត្រហួសកំណត់របស់លោកអ្នក | Please log in to pay your overdue invoices | account_payment |
| ⏳ à relire | សញ្ញាសម្គាល់ចូលប្រើមិនត្រឹមត្រូវ។ | The access token is invalid. | account_payment, sale |
| ⏳ à relire | ផុតកំណត់ក្នុង %s ថ្ងៃ | due in %s day(s) | account_payment |
| ⏳ à relire | ផុតកំណត់ថ្ងៃនេះ | due today | account_payment |
| ⏳ à relire | ត្រូវបានអនុវត្តហើយ។ | has been applied. | account_payment |
| ⏳ à relire | ហួសកំណត់ | overdue | account_payment |
| ⏳ à relire | បង្កើត | Create | account, auth_passkey, auth_passkey_portal |
| ⏳ à relire | បង្កើត Passkey | Create Passkey | auth_passkey_portal |
| ⏳ à relire | បានបង្កើត | Created | auth_passkey_portal, mail |
| ⏳ à relire | ដាក់ឈ្មោះកូនសោរបស់លោកអ្នក | Name your key | auth_passkey_portal, portal |
| ⏳ à relire | ប្តូរឈ្មោះ | Rename | auth_passkey, auth_passkey_portal |
| ⏳ à relire | ប្តូរឈ្មោះកូនសោរបស់លោកអ្នក | Rename your key | auth_passkey_portal |
| ⏳ à relire | , មានការស្នើសុំកំណត់ពាក្យសម្ងាត់ឡើងវិញសម្រាប់គណនីដែលភ្ជាប់នឹងអ៊ីមែលនេះ។ លោកអ្នកអាចប្តូរពាក្យសម្ងាត់ដោយចុចតំណខាងក្រោម ដែលមានសុពលភាពក្នុងរយៈពេល | , A password reset was requested for the account linked to this email. You may change your password by following this link which will remain valid during | auth_signup |
| ⏳ à relire | គណនីរបស់លោកអ្នក | Your Account | auth_signup |
| ⏳ à relire | មានគណនីរួចហើយ? | Already have an account? | auth_signup |
| ⏳ à relire | មានអ្នកប្រើម្នាក់ទៀតបានចុះឈ្មោះដោយប្រើអាសយដ្ឋានអ៊ីមែលនេះរួចហើយ។ | Another user is already registered using this email address. | auth_signup |
| ⏳ à relire | ប្តូរពាក្យសម្ងាត់ | Change password | auth_signup |
| ⏳ à relire | បញ្ជាក់ពាក្យសម្ងាត់ | Confirm Password | auth_signup, portal |
| ⏳ à relire | មិនអាចបង្កើតគណនីថ្មីបានទេ។ | Could not create a new account. | auth_signup |
| ⏳ à relire | មិនអាចកំណត់ពាក្យសម្ងាត់របស់លោកអ្នកឡើងវិញបានទេ | Could not reset your password | auth_signup |
| ⏳ à relire | ជូនចំពោះ | Dear | auth_signup, portal |
| ⏳ à relire | មិនទាន់មានគណនី? | Don't have an account? | auth_signup |
| ⏳ à relire | ប្រសិនបើលោកអ្នកមិនបានស្នើសុំទេ សូមមិនអើពើនឹងអ៊ីមែលនេះ។ សូមអរគុណ, | If you do not expect this, you can safely ignore this email. Thanks, | auth_signup |
| ⏳ à relire | សញ្ញាសម្គាល់ចុះឈ្មោះមិនត្រឹមត្រូវ | Invalid signup token | auth_signup |
| ⏳ à relire | មិនបានបញ្ចូលឈ្មោះចូលទេ។ | No login provided. | auth_signup |
| ⏳ à relire | ការណែនាំអំពីការកំណត់ពាក្យសម្ងាត់ឡើងវិញ ត្រូវបានផ្ញើទៅអ៊ីមែលរបស់លោកអ្នកហើយ។ | Password reset instructions sent to your email address. | auth_signup |
| ⏳ à relire | ពាក្យសម្ងាត់មិនដូចគ្នាទេ សូមវាយបញ្ចូលម្តងទៀត។ | Passwords do not match; please retype them. | auth_signup |
| ⏳ à relire | ការចុះឈ្មោះបានជោគជ័យ។ | Registration successful. | auth_signup |
| ⏳ à relire | ចុះឈ្មោះ | Sign Up | auth_signup |
| ⏳ à relire | ចុះឈ្មោះ | Sign up | auth_signup |
| ⏳ à relire | ទម្រង់បែបបទមិនបានបំពេញត្រឹមត្រូវទេ។ | The form was not properly filled in. | auth_signup |
| ⏳ à relire | ពាក្យសម្ងាត់របស់លោកអ្នកត្រូវបានកំណត់ឡើងវិញដោយជោគជ័យ។ | Your password has been reset successfully. | auth_signup |
| ⏳ à relire | ម៉ោង៖ | hours: | auth_signup |
| ⏳ à relire | %(browser)s លើ %(platform)s | %(browser)s on %(platform)s | auth_totp |
| ⏳ à relire | បញ្ចូលកូនសោនេះទៅក្នុងកម្មវិធី Authenticator របស់លោកអ្នក | Add this key in your Authenticator app | auth_totp |
| ⏳ à relire | កូដផ្ទៀងផ្ទាត់ | Authentication Code | auth_totp |
| ⏳ à relire | ស្កេនមិនបាន? | Cannot scan it? | auth_totp |
| ⏳ à relire | កុំសួរម្តងទៀតលើឧបករណ៍នេះ | Don't ask again on this device | auth_totp |
| ⏳ à relire | បើកការផ្ទៀងផ្ទាត់ពីរជំហាន | Enable Two-Factor Authentication | auth_totp |
| ⏳ à relire | ទម្រង់កូដផ្ទៀងផ្ទាត់មិនត្រឹមត្រូវ។ | Invalid authentication code format. | auth_totp |
| ⏳ à relire | ស្វែងយល់បន្ថែម | Learn More | auth_totp, auth_totp_mail |
| ⏳ à relire | ស្កេនបាកូដនេះដោយកម្មវិធី Authenticator របស់លោកអ្នក | Scan this barcode in your Authenticator app | auth_totp |
| ⏳ à relire | ដើម្បីចូលគណនី សូមបញ្ចូលខាងក្រោមនូវកូដផ្ទៀងផ្ទាត់ 6 ខ្ទង់ ដែលកម្មវិធី Authenticator របស់លោកអ្នកផ្តល់ឱ្យ។ | To login, enter below the six-digit authentication code provided by your Authenticator app. | auth_totp |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់ពីរជំហាន | Two-factor Authentication | auth_totp |
| ⏳ à relire | កូដផ្ទៀងផ្ទាត់ | Verification code | auth_totp |
| ⏳ à relire | បញ្ចូលកូដដែលកម្មវិធីរបស់លោកអ្នកផ្តល់ឱ្យ | Write the code given by your app | auth_totp |
| ⏳ à relire | ដើម្បីចូលគណនី សូមបញ្ចូលខាងក្រោមនូវកូដផ្ទៀងផ្ទាត់ 6 ខ្ទង់ ដែលទើបផ្ញើតាមអ៊ីមែលទៅ | To login, enter below the six-digit authentication code just sent via email to | auth_totp_mail |
| ⏳ à relire | ផ្ញើអ៊ីមែលម្តងទៀត | Re-send email | auth_totp_mail |
| ⏳ à relire | យើងសូមណែនាំឱ្យបើកការផ្ទៀងផ្ទាត់ពីរជំហានដោយប្រើកម្មវិធី Authenticator ដើម្បីជួយការពារគណនីរបស់លោកអ្នក។ | We strongly recommend enabling the two-factor authentication using an authenticator app to help secure your account. | auth_totp_mail |
| ⏳ à relire | (បិទការផ្ទៀងផ្ទាត់ពីរជំហាន) | (Disable two-factor authentication) | auth_totp_portal |
| ⏳ à relire | បានបើកការផ្ទៀងផ្ទាត់ពីរជំហាន | Two-factor authentication enabled | auth_totp_portal |
| ⏳ à relire | បន្ថែមនៅថ្ងៃ | Added On | auth_totp_portal, portal |
| ⏳ à relire | ឧបករណ៍ដែលទុកចិត្ត | Trusted Device | auth_totp_portal |
| ⏳ à relire | បើកដំណើរការ | Activate | auth_totp_portal, base |
| ⏳ à relire | បានចម្លង! | Copied! | auth_totp_portal |
| ⏳ à relire | ប្រតិបត្តិការបរាជ័យដោយមិនដឹងមូលហេតុ។ | Operation failed for unknown reason. | auth_totp_portal |
| ⏳ à relire | ដកហូតទាំងអស់ | Revoke All | auth_totp_portal |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់ | Payment Terms | account, contract |
| ⏳ à relire | ថ្ងៃ | Day(s) | contract |
| ⏳ à relire | ថ្ងៃចុងខែ | Month(s) last day | contract |
| ⏳ à relire | បង់ក្រោយ | Post-paid | contract |
| ⏳ à relire | បង់មុន | Pre-paid | contract |
| ⏳ à relire | ត្រីមាស | Quarter(s) | contract |
| ⏳ à relire | ឆមាស | Semester(s) | contract |
| ⏳ à relire | បច្ចុប្បន្នមិនមានកិច្ចសន្យាសម្រាប់គណនីរបស់លោកអ្នកទេ។ | There are currently no contracts for your account. | contract |
| ⏳ à relire | សប្តាហ៍ | Week(s) | contract |
| ⏳ à relire | ឆ្នាំ | Year(s) | contract |
| ⏳ à relire | ខ្ពស់ | High | fieldservice |
| ⏳ à relire | ទាប | Low | fieldservice |
| ⏳ à relire | ធម្មតា | Normal | fieldservice, purchase |
| ⏳ à relire | បន្ទាន់ | Urgent | fieldservice, purchase |
| ⏳ à relire | ថ្មីបំផុត | Newest | fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | ស្វែងរកក្នុងទាំងអស់ | Search in All | fieldservice_portal, helpdesk_mgmt |
| ⏳ à relire | ស្វែងរកក្នុងការពិពណ៌នា | Search in Description | fieldservice_portal |
| ⏳ à relire | ស្វែងរកក្នុងលេខទីតាំង | Search in Location Numbers | fieldservice_portal |
| ⏳ à relire | ស្វែងរកក្នុងលេខការចុះជួសជុល | Search in WO Number | fieldservice_portal |
| ⏳ à relire | ការចុះជួសជុលសម្រាប់ | Work Orders for | fieldservice_portal |
| ⏳ à relire | សំណើជំនួយក្នុងប្រភេទ៖ | Tickets in category: | helpdesk_mgmt |
| ⏳ à relire | សំណើជំនួយក្នុងដំណាក់កាល៖ | Tickets in stage: | helpdesk_mgmt |
| ⏳ à relire | កាលបរិច្ឆេទបិទ៖ | Closed Date: | helpdesk_mgmt |
| ⏳ à relire | ឯកសារភ្ជាប់ | Attachments | helpdesk_mgmt |
| ⏳ à relire | រកមិនឃើញសំណើជំនួយទេ។ | No tickets found. | helpdesk_mgmt |
| ⏳ à relire | ស្វែងរកក្នុងលេខ | Search in Number | helpdesk_mgmt |
| ⏳ à relire | ស្វែងរកក្នុងចំណងជើង | Search in Title | helpdesk_mgmt |
| ⏳ à relire | ក្រុម | Team | helpdesk_mgmt |
| ⏳ à relire | ឯកសារដែលបានជ្រើសរើស (%sB) ធំជាងទំហំអតិបរមាដែលអនុញ្ញាត (%sB)។ | The selected file (%sB) is over the maximum allowed file size (%sB). | helpdesk_mgmt |
| ⏳ à relire | ពេលវេលាដែលបានចំណាយ | Spent Time | helpdesk_mgmt_timesheet |
| ⏳ à relire | ពេលវេលាដែលបានចំណាយ | Time Spent | helpdesk_mgmt_timesheet |
| ⏳ à relire | 403៖ មិនអនុញ្ញាត | 403: Forbidden | http_routing |
| ⏳ à relire | សូមកុំបារម្ភ។ ប្រសិនបើលោកអ្នកគិតថាជាកំហុសរបស់យើង សូមផ្ញើសារមកយើងតាម | Don't panic. If you think it's our mistake, please send us a message on | http_routing |
| ⏳ à relire | សារកំហុស៖ | Error message: | http_routing |
| ⏳ à relire | កំហុស 404 | Error 404 | http_routing |
| ⏳ à relire | ប្រហែលជាលោកអ្នកកំពុងរក ទំព័រដែលគេចូលមើលច្រើនទាំងនេះ? | Maybe you were looking for one of these popular pages? | http_routing |
| ⏳ à relire | លោកអ្នកមិនមានសិទ្ធិចូលមើលទំព័រនេះទេ។ | The page you were looking for could not be authorized. | http_routing |
| ⏳ à relire | យើងរកមិនឃើញទំព័រដែលលោកអ្នកកំពុងរកទេ! | We couldn't find the page you're looking for! | http_routing |
| ⏳ à relire | ទំព័រនេះ | this page | http_routing |
| ⏳ à relire | %(file1)s និងឯកសារភ្ជាប់ %(count)s ផ្សេងទៀត | %(file1)s and %(count)s other attachments | mail |
| ⏳ à relire | %(file1)s និង %(file2)s | %(file1)s and %(file2)s | mail |
| ⏳ à relire | (បានកែប្រែ) | (edited) | mail |
| ⏳ à relire | បន្ថែមរូបអារម្មណ៍ | Add Emojis | mail |
| ⏳ à relire | បន្ថែមប្រតិកម្ម | Add a Reaction | mail |
| ⏳ à relire | មានកំហុសកើតឡើងពេលទាញយកសារ។ | An error occurred while fetching messages. | mail |
| ⏳ à relire | ភ្ជាប់ឯកសារ | Attach Files | mail |
| ⏳ à relire | ភ្ជាប់ឯកសារ | Attach files | mail |
| ⏳ à relire | រូបតំណាង | Avatar | mail, portal |
| ⏳ à relire | រូបតំណាងអ្នកប្រើ | Avatar of user | mail |
| ⏳ à relire | ចុចទីនេះដើម្បីព្យាយាមម្តងទៀត | Click here to retry | mail |
| ⏳ à relire | ការបញ្ជាក់ | Confirmation | mail, web |
| ⏳ à relire | ចម្លងតំណ | Copy Link | mail |
| ⏳ à relire | ជូនចំពោះអ្នកផ្ញើ, | Dear Sender, | mail |
| ⏳ à relire | លុប | Delete | account, mail, portal |
| ⏳ à relire | តើលោកអ្នកពិតជាចង់លុប "%s" មែនទេ? | Do you really want to delete "%s"? | mail |
| ⏳ à relire | ទាញយកឯកសារ | Download Files | mail |
| ⏳ à relire | កែប្រែ | Edit | mail |
| ⏳ à relire | រូបអារម្មណ៍ | Emoji | mail |
| ⏳ à relire | ពង្រីក | Expand | mail, web |
| ⏳ à relire | ផ្ញើសារមិនបានទេ។ ចុចដើម្បីព្យាយាមម្តងទៀត | Failed to post the message. Click to retry | mail |
| ⏳ à relire | ឯកសារធំពេក | File too large | mail |
| ⏳ à relire | ដោយក្តីគោរព | Kind Regards | mail |
| ⏳ à relire | បង្ហាញបន្ថែម | Load More | mail |
| ⏳ à relire | បានចម្លងតំណសារ! | Message Link Copied! | mail |
| ⏳ à relire | បើកតំណ | Open Link | mail |
| ⏳ à relire | សូមរង់ចាំ ឯកសារកំពុងផ្ទុកឡើង។ | Please wait while the file is uploading. | mail |
| ⏳ à relire | មើលជាមុន | Preview | account, mail |
| ⏳ à relire | ដកចេញ | Remove | mail |
| ⏳ à relire | ឆ្លើយតប | Reply | mail |
| ⏳ à relire | កំពុងឆ្លើយតបទៅ | Replying to | mail |
| ⏳ à relire | កំហុសម៉ាស៊ីនមេ | Server error | mail |
| ⏳ à relire | ប្រធានបទ៖ | Subject: | mail |
| ⏳ à relire | មិនទាន់មានសារនៅឡើយទេ។ | The conversation is empty. | mail |
| ⏳ à relire | សារខាងក្រោមមិនអាចទទួលបានដោយអាសយដ្ឋាន | The message below could not be accepted by the address | mail |
| ⏳ à relire | សារនេះត្រូវបានលុបចេញហើយ | This message has been removed | mail |
| ⏳ à relire | ឈប់តាមដាន | Unfollow | mail |
| ⏳ à relire | បានផ្ទុកឡើង | Uploaded | mail |
| ⏳ à relire | កំពុងផ្ទុកឡើង | Uploading | mail |
| ⏳ à relire | មើលប្រតិកម្ម | View Reactions | mail |
| ⏳ à relire | ម្សិលមិញ ម៉ោង %(time)s | Yesterday at %(time)s | mail |
| ⏳ à relire | ដោយសារលោកអ្នកបានទាក់ទងច្រើនដងពេកក្នុងរយៈពេលប៉ុន្មាននាទីចុងក្រោយនេះ។ សូមព្យាយាមម្តងទៀតនៅពេលក្រោយ។ | because you have contacted it too many times in the last few minutes. Please try again later. | mail |
| ⏳ à relire | ឬចុច %(send_keybind)s | or press %(send_keybind)s | mail |
| ⏳ à relire | " ដើម្បីបញ្ជាក់សកម្មភាពនេះ។ | " to validate your action. | portal |
| ⏳ à relire | ហួសកំណត់ %s ថ្ងៃ | %s days overdue | mail, portal |
| ⏳ à relire | ២. បញ្ជាក់ថាលោកអ្នកចង់លុបគណនី ដោយវាយបញ្ចូលឈ្មោះចូលរបស់លោកអ្នក ( | 2. Confirm you want to delete your account by copying down your login ( | portal |
| ⏳ à relire | បន្ថែមអាសយដ្ឋាន | Add Address | portal |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យប្តូរលេខអត្តសញ្ញាណកម្ម អតប ទេ នៅពេលមានឯកសារចេញសម្រាប់គណនីរបស់លោកអ្នករួចហើយ។ សូមទាក់ទងមកយើងផ្ទាល់សម្រាប់ប្រតិបត្តិការនេះ។ | Changing VAT number is not allowed once document(s) have been issued for your account. Please contact us directly for this operation. | portal |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប អាចកែប្រែបានតែលើគណនីក្រុមហ៊ុនប៉ុណ្ណោះ។ | The VAT number can only be updated on the company account. | portal |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យប្តូរប្រទេសទេ នៅពេលមានឯកសារចេញសម្រាប់គណនីរបស់លោកអ្នករួចហើយ។ សូមទាក់ទងមកយើងផ្ទាល់សម្រាប់ប្រតិបត្តិការនេះ។ | Changing country is not allowed once document(s) have been issued for your account. Please contact us directly for this operation. | portal |
| ⏳ à relire | គណនីត្រូវបានលុបហើយ! | Account deleted! | portal |
| ⏳ à relire | បន្ថែមអាសយដ្ឋាន | Add an address | portal |
| ⏳ à relire | បន្ថែមឯកសារភ្ជាប់ | Add attachment | portal |
| ⏳ à relire | អាសយដ្ឋានចេញវិក្កយបត្រ | Billing Address | portal |
| ⏳ à relire | អាសយដ្ឋានចេញវិក្កយបត្រ | Billing address | portal |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យប្តូរប្រទេសទេ នៅពេលមានឯកសារចេញសម្រាប់គណនីរបស់លោកអ្នករួចហើយ។ សូមទាក់ទងមកយើងផ្ទាល់សម្រាប់ប្រតិបត្តិការនេះ។ | Changing your country is not allowed once document(s) have been issued for your account. Please contact us directly for this operation. | portal |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់បរាជ័យ | Check failed | portal |
| ⏳ à relire | ចុចទីនេះដើម្បីមើលឯកសាររបស់លោកអ្នក។ | Click here to see your document. | portal |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន | Company Name | portal |
| ⏳ à relire | ព័ត៌មានទំនាក់ទំនង | Contact Details | portal |
| ⏳ à relire | មិនអាចរក្សាទុកឯកសារ %s បានទេ | Could not save file %s | portal |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូន | Delivery Address | portal |
| ⏳ à relire | ផុតកំណត់ក្នុង %s ថ្ងៃ | Due in %s days | portal |
| ⏳ à relire | ផុតកំណត់ថ្ងៃនេះ | Due today | portal |
| ⏳ à relire | កែប្រែអាសយដ្ឋាននេះ | Edit this address | portal |
| ⏳ à relire | ភ្លេចពាក្យសម្ងាត់? | Forgot password? | portal |
| ⏳ à relire | ប្រសិនបើចង់កែប្រែ សូមធ្វើបច្ចុប្បន្នភាព | If you want to modify it, update | portal |
| ⏳ à relire | អ៊ីមែលមិនត្រឹមត្រូវ! សូមបញ្ចូលអាសយដ្ឋានអ៊ីមែលដែលត្រឹមត្រូវ។ | Invalid Email! Please enter a valid email address. | portal |
| ⏳ à relire | ផ្តល់មតិ | Leave a comment | portal |
| ⏳ à relire | អាសយដ្ឋានចម្បង | Main Address | portal |
| ⏳ à relire | អាសយដ្ឋានរបស់ខ្ញុំ | My addresses | portal |
| ⏳ à relire | បន្ទាប់ | Next | portal, web |
| ⏳ à relire | ស្លាកសញ្ញា Odoo | Odoo Logo | hr_attendance, portal |
| ⏳ à relire | មានបញ្ហាកើតឡើង។ សូមផ្ទុកទំព័រឡើងវិញ ហើយចូលគណនីម្តងទៀត។ | Oops! Something went wrong. Try to reload the page and log in. | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ត្រូវបានប្តូរហើយ! | Password Updated! | portal |
| ⏳ à relire | សូមបញ្ចូលពាក្យសម្ងាត់ ដើម្បីបញ្ជាក់ថាលោកអ្នកជាម្ចាស់គណនីនេះ | Please enter your password to confirm you own this account | portal |
| ⏳ à relire | មុន | Previous | portal, web |
| ⏳ à relire | ដាក់អ៊ីមែល និងលេខទូរស័ព្ទរបស់ខ្ញុំក្នុងបញ្ជីហាមទាក់ទង ដើម្បីកុំឱ្យមានការទាក់ទងមកខ្ញុំទៀត | Put my email and phone in a block list to make sure I'm never contacted again | portal |
| ⏳ à relire | លុបអាសយដ្ឋាននេះ | Remove this address | portal |
| ⏳ à relire | ដូចអាសយដ្ឋានដឹកជញ្ជូន | Same as delivery address | portal |
| ⏳ à relire | សុវត្ថិភាព | Security | portal |
| ⏳ à relire | ការត្រួតពិនិត្យសុវត្ថិភាព | Security Control | portal |
| ⏳ à relire | ចូលគណនី | Sign in | portal |
| ⏳ à relire | ត្រូវបំពេញព័ត៌មានខ្លះ។ សូមសរសេរសារ ឬភ្ជាប់ឯកសារ | Some fields are required. Please make sure to write a message or attach a document | portal |
| ⏳ à relire | ព័ត៌មានចាំបាច់ខ្លះមិនទាន់បានបំពេញ។ | Some required fields are empty. | portal |
| ⏳ à relire | ខេត្ត / រដ្ឋ | State / Province | portal |
| ⏳ à relire | សូមអរគុណ! | Thank You! | portal, sale |
| ⏳ à relire | %(field_name)s ត្រូវបានគ្រប់គ្រងលើគណនីក្រុមហ៊ុនរបស់លោកអ្នក។ | The %(field_name)s is managed on your company account. | portal |
| ⏳ à relire | %(field_name)s ត្រូវបានគ្រប់គ្រងលើអាសយដ្ឋានចម្បងនៃគណនីរបស់លោកអ្នក។ | The %(field_name)s is managed on your main account address. | portal |
| ⏳ à relire | មិនអាចដកឯកសារភ្ជាប់ %s ចេញបានទេ ព្រោះវាភ្ជាប់ជាមួយសារមួយ។ | The attachment %s cannot be removed because it is linked to a message. | portal |
| ⏳ à relire | ឯកសារភ្ជាប់មិនមានទេ ឬលោកអ្នកគ្មានសិទ្ធិចូលមើលវា។ | The attachment does not exist or you do not have the rights to access it. | portal |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន និងលេខអត្តសញ្ញាណកម្ម អតប អាចកែប្រែបានតែលើគណនីចម្បងរបស់លោកអ្នកប៉ុណ្ណោះ។ | The company name and VAT number can only be updated on your main account. | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ថ្មី និងការបញ្ជាក់ត្រូវតែដូចគ្នា។ | The new password and its confirmation must be identical. | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ចាស់ដែលលោកអ្នកបញ្ចូលមិនត្រឹមត្រូវ ពាក្យសម្ងាត់មិនត្រូវបានប្តូរទេ។ | The old password you provided is incorrect, your password was not changed. | portal |
| ⏳ à relire | ឯកសារនេះមិនមានទេ។ | This document does not exist. | portal |
| ⏳ à relire | សរសេរសារ... | Write a message... | portal |
| ⏳ à relire | សរសេរសារ… | Write a message… | portal |
| ⏳ à relire | ពាក្យសម្ងាត់មិនត្រឹមត្រូវ។ | Wrong password. | portal |
| ⏳ à relire | លោកអ្នកមិនអាចលុបអាសយដ្ឋានចម្បងរបស់លោកអ្នកបានទេ | You cannot archive your main address | portal |
| ⏳ à relire | មិនអាចទុកប្រអប់ពាក្យសម្ងាត់ណាមួយឱ្យទទេបានទេ។ | You cannot leave any password empty. | portal |
| ⏳ à relire | លោកអ្នកត្រូវ | You must be | portal |
| ⏳ à relire | លោកអ្នកត្រូវបញ្ចូល " | You should enter " | portal |
| ⏳ à relire | បានអញ្ជើញលោកអ្នកឱ្យចូលមើល | has invited you to access the following | portal |
| ⏳ à relire | ចូលគណនី | logged in | portal |
| ⏳ à relire | ដើម្បីផ្តល់មតិ។ | to post a comment. | portal |
| ⏳ à relire | ព័ត៌មានគណនីរបស់លោកអ្នក | your account details | portal |
| ⏳ à relire | សូមទាក់ទងមកយើង ដើម្បីទទួលបានសម្រង់តម្លៃថ្មី។ | Contact us to get a new quotation. | sale |
| ⏳ à relire | កំពុងរង់ចាំការទូទាត់ | Waiting Payment | sale |
| ⏳ à relire | អត្ថប្រយោជន៍របស់លោកអ្នក | Your advantage | sale |
| ⏳ à relire | ការបញ្ជាទិញលេខ យោង | Sales Order # Ref. | sale |
| ⏳ à relire | ដោយបង់ប្រាក់ | By paying, | sale |
| ⏳ à relire | បញ្ចុះ% | Disc.% | account, sale |
| ⏳ à relire | សម្រង់តម្លៃនេះផុតកំណត់ហើយ! | This offer expired! | sale |
| ⏳ à relire | សម្រង់តម្លៃនេះត្រូវបានលុបចោលហើយ។ | This quotation has been cancelled. | sale |
| ⏳ à relire | យល់ព្រម និងបង់ប្រាក់ | Accept & Pay | sale |
| ⏳ à relire | ចំនួនបានបង់៖ | Amount paid: | sale |
| ⏳ à relire | កាលបរិច្ឆេទដឹកជញ្ជូន៖ | Delivery Date: | sale |
| ⏳ à relire | ប្រាក់កក់ | Down payment | sale |
| ⏳ à relire | ចំនួនពេញ | Full amount | sale |
| ⏳ à relire | រួមពន្ធ) | Incl. tax) | sale |
| ⏳ à relire | ការបញ្ជាទិញមិនត្រឹមត្រូវ។ | Invalid order. | sale |
| ⏳ à relire | ទិន្នន័យហត្ថលេខាមិនត្រឹមត្រូវ។ | Invalid signature data. | sale |
| ⏳ à relire | អាសយដ្ឋានចេញវិក្កយបត្រ | Invoicing Address | sale |
| ⏳ à relire | វិក្កយបត្រចុងក្រោយ | Last Invoices | sale |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាទិញ | Order Date | point_of_sale, sale |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាទិញ៖ | Order Date: | sale |
| ⏳ à relire | ការបញ្ជាទិញចុះហត្ថលេខាដោយ %s | Order signed by %s | sale |
| ⏳ à relire | បង់ការបញ្ជាទិញ | Pay Order | sale |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់ | Payment terms | account, sale |
| ⏳ à relire | សម្រង់តម្លៃលេខ | Quotation # | sale |
| ⏳ à relire | កាលបរិច្ឆេទសម្រង់តម្លៃ | Quotation Date | sale |
| ⏳ à relire | សម្រង់តម្លៃបានផ្ញើ | Quotation Sent | sale |
| ⏳ à relire | ការបញ្ជាទិញ | Sales Order | sale, sale_stock |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូន | Shipping Address | sale |
| ⏳ à relire | ចុះហត្ថលេខា និងបង់ប្រាក់ | Sign & Pay | sale |
| ⏳ à relire | ខ្វះហត្ថលេខា។ | Signature is missing. | sale |
| ⏳ à relire | ចាប់ផ្តើមប្រើ Odoo | Start on Odoo | sale |
| ⏳ à relire | សូមប្រាប់យើងពីមូលហេតុដែលលោកអ្នកបដិសេធសម្រង់តម្លៃនេះ ដើម្បីជួយយើងកែលម្អសេវាកម្ម។ | Tell us why you are refusing this quotation, this will help us improve our services. | sale |
| ⏳ à relire | លក្ខខណ្ឌទូទៅ | Terms & Conditions | sale |
| ⏳ à relire | ការបញ្ជាទិញនេះមិនស្ថិតក្នុងស្ថានភាពដែលត្រូវការការទូទាត់ពីអតិថិជនទេ។ | The order is not in a state requiring customer payment. | sale |
| ⏳ à relire | ការបញ្ជាទិញនេះមិនស្ថិតក្នុងស្ថានភាពដែលត្រូវការហត្ថលេខាអតិថិជនទេ។ | The order is not in a state requiring customer signature. | sale |
| ⏳ à relire | បច្ចុប្បន្នមិនមានការបញ្ជាទិញសម្រាប់គណនីរបស់លោកអ្នកទេ។ | There are currently no sales orders for your account. | sale |
| ⏳ à relire | មានសុពលភាពដល់ | Valid Until | sale |
| ⏳ à relire | ការបញ្ជាទិញរបស់លោកអ្នកត្រូវបានបញ្ជាក់ហើយ។ | Your order has been confirmed. | sale |
| ⏳ à relire | ការបញ្ជាទិញរបស់លោកអ្នកបានចុះហត្ថលេខាហើយ ប៉ុន្តែត្រូវបង់ប្រាក់សិន ទើបត្រូវបានបញ្ជាក់។ | Your order has been signed but still needs to be paid to be confirmed. | sale |
| ⏳ à relire | ការបញ្ជាទិញរបស់លោកអ្នកបានចុះហត្ថលេខាហើយ។ | Your order has been signed. | sale |
| ⏳ à relire | ការបញ្ជាទិញរបស់លោកអ្នកមិនស្ថិតក្នុងស្ថានភាពដែលអាចបដិសេធបានទេ។ | Your order is not in a state to be rejected. | sale |
| ⏳ à relire | លោកអ្នកបញ្ជាក់ការយល់ព្រមក្នុងនាម | you confirm acceptance on behalf of | sale |
| ⏳ à relire | បន្ថែមមួយ | Add one | point_of_sale, sale_management |
| ⏳ à relire | ដកមួយ | Remove one | sale_management |
| ⏳ à relire | កំពុងរង់ចាំមកដល់ | Awaiting arrival | sale_stock |
| ⏳ à relire | កំពុងរៀបចំ | Preparation | sale_stock |
| ⏳ à relire | បានដឹកចេញ | Shipped | sale_stock |
| ⏳ à relire | បានដឹកជញ្ជូន | Delivered | sale, sale_stock |
| ⏳ à relire | ការដឹកជញ្ជូនចុងក្រោយ | Last Delivery Orders | sale_stock |
| ⏳ à relire | មិនទាន់ដឹកជញ្ជូន | Not Delivered | sale_stock |
| ⏳ à relire | បានដឹកជញ្ជូនមួយផ្នែក | Partially Delivered | sale_stock |
| ⏳ à relire | ការបង្វិលត្រឡប់ | RETURN | sale_stock |
| ⏳ à relire | ការបង្វិលត្រឡប់ | Returns | sale_stock |
| ⏳ à relire | ស្ថានភាពដឹកជញ្ជូន | Shipping Status | sale_stock |
| ⏳ à relire | បានចាប់ផ្តើម | Started | sale_stock |
| ⏳ à relire | ថ្ងៃ | Days | account, uom |
| ⏳ à relire | ឡូ | Dozens | uom |
| ⏳ à relire | %s ឯកសារ | %s Files | web |
| ⏳ à relire | ទទួលយក និងចុះហត្ថលេខា | Adopt & Sign | web |
| ⏳ à relire | កំណត់ហត្ថលេខារបស់លោកអ្នក | Adopt Your Signature | web |
| ⏳ à relire | មានកំហុសកើតឡើងពេលផ្ទុកឡើង។ | An error occured while uploading. | web |
| ⏳ à relire | ស្វ័យប្រវត្តិ | Auto | stock, web |
| ⏳ à relire | ដោយចុច «ទទួលយក និងចុះហត្ថលេខា» ខ្ញុំយល់ព្រមថា ហត្ថលេខា ឬអក្សរកាត់ដែលបានជ្រើសរើស គឺជាតំណាងអេឡិចត្រូនិកដែលមានសុពលភាព នៃហត្ថលេខា ឬអក្សរកាត់សរសេរដោយដៃរបស់ខ្ញុំ សម្រាប់គ្រប់គោលបំណង នៅពេលប្រើលើឯកសារ រួមទាំងកិច្ចសន្យាដែលមានកាតព្វកិច្ចផ្លូវច្បាប់។ | By clicking Adopt & Sign, I agree that the chosen signature/initials will be a valid electronic representation of my hand-written signature/initials for all purposes when it is used on documents, including legally binding contracts. | web |
| ⏳ à relire | បោះបង់ការផ្ទុកឡើង | Cancel Upload | web |
| ⏳ à relire | Caps Lock កំពុងបើក! | Caps Lock is on! | web |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន | Company name | web |
| ⏳ à relire | រក្សាសិទ្ធិ &copy; | Copyright &copy; | web |
| ⏳ à relire | តើលោកអ្នកពិតជាចង់បោះបង់ការផ្ទុកឡើង %s មែនទេ? | Do you really want to cancel the upload of %s? | web |
| ⏳ à relire | គូរ | Draw | web |
| ⏳ à relire | ឈ្មោះពេញ | Full Name | web |
| ⏳ à relire | ផ្ទុករូបភាព | Load | web |
| ⏳ à relire | ចាកចេញ | Log out | base, web |
| ⏳ à relire | ចូលគណនី | Login | web |
| ⏳ à relire | វគ្គប្រើប្រាស់ផុតកំណត់ | Odoo Session Expired | web |
| ⏳ à relire | យល់ព្រម | Ok | web |
| ⏳ à relire | ដំណើរការដោយ %s%s | Powered by %s%s | web |
| ⏳ à relire | ដំណើរការដោយ Odoo | Powered by Odoo | web |
| ⏳ à relire | កំពុងដំណើរការ... | Processing... | point_of_sale, web |
| ⏳ à relire | សំណើអស់ពេល | Request timeout | web |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានរំខាន។ ជាធម្មតា នេះមានន័យថាប្រតិបត្តិការបច្ចុប្បន្នចំណាយពេលយូរពេក។ | The operation was interrupted. This usually means that the current operation is taking too much time. | web |
| ⏳ à relire | ឯកសារនេះមិនត្រឹមត្រូវ។ សូមជ្រើសរើសរូបភាព។ | This file is invalid. Please select an image. | web |
| ⏳ à relire | វាយឈ្មោះរបស់លោកអ្នកដើម្បីចុះហត្ថលេខា | Type your name to sign | web |
| ⏳ à relire | កំពុងផ្ទុកឡើង... (%s%) | Uploading... (%s%) | web |
| ⏳ à relire | ឈ្មោះចូល ឬពាក្យសម្ងាត់មិនត្រឹមត្រូវ | Wrong login/password | web |
| ⏳ à relire | លោកអ្នកបានចូលគណនីហើយ។ | You are logged in. | web |
| ⏳ à relire | វគ្គប្រើប្រាស់របស់លោកអ្នកផុតកំណត់ហើយ។ ទំព័រនេះនឹងត្រូវផ្ទុកឡើងវិញ។ | Your Odoo session expired. The current page is about to be refreshed. | web |
| ⏳ à relire | កំពុងទាញយក... | downloading... | web |
| ⏳ à relire | លិខិតឥណទាន | Credit Note | account |
| ⏳ à relire | លិខិតឥណទានព្រាង | Draft Credit Note | account |
| ⏳ à relire | ប្រសិនបើលោកអ្នកគិតថានេះជាកំហុស សូមទាក់ទងអ្នកគ្រប់គ្រងគេហទំព័រ។ | If you believe that it is an error, please contact the website administrator. | payment |
| ⏳ à relire | មើល %s | View %s | mail |
| ⏳ à relire | មើល | View | account, mail |
| ⏳ à relire | ឯកសាររបស់លោកអ្នក៖ | Your | mail |
| ⏳ à relire | មើលសម្រង់តម្លៃ | View Quotation | sale |
| ⏳ à relire | យល់ព្រម និងចុះហត្ថលេខាលើសម្រង់តម្លៃ | Accept & Sign Quotation | sale |
| ⏳ à relire | ចុះហត្ថលេខា និងបង់ប្រាក់សម្រង់តម្លៃ | Sign & Pay Quotation | sale |
| ⏳ à relire | យល់ព្រម និងបង់ប្រាក់សម្រង់តម្លៃ | Accept & Pay Quotation | sale |
| ⏳ à relire | សំណើជំនួយ | Helpdesk Ticket | helpdesk_mgmt |
| ⏳ à relire | ការចុះជួសជុល | Field Service Order | fieldservice |
| ⏳ à relire | ឧបករណ៍ | Field Service Equipment | fieldservice |

## 4. Textes d'Odoo vus par le personnel des pharmacies

Caisse, listes, formulaires, recherche, messagerie, stock, achats, employés et présences, connexion. À corriger dans `addons/chantrea_pharmacie/i18n_clients/km.po` ou `km_contexte.po` (même texte anglais traduit autrement sur certains écrans) ; la colonne indique le module d'origine. Liste refaite par `scripts/lib/textes_odoo_pharmacie.py` après une mise à jour d'Odoo.

0 / 4193 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | ជ្រើសរើស 'លក់' សម្រាប់ទិន្នានុប្បវត្តិវិក្កយបត្រអតិថិជន។ ជ្រើសរើស 'ទិញ' សម្រាប់ទិន្នានុប្បវត្តិវិក្កយបត្រអ្នកផ្គត់ផ្គង់។ ជ្រើសរើស 'សាច់ប្រាក់' 'ធនាគារ' ឬ 'កាតឥណទាន' សម្រាប់ទិន្នានុប្បវត្តិដែលប្រើសម្រាប់ការទូទាត់របស់អតិថិជន ឬអ្នកផ្គត់ផ្គង់។ ជ្រើសរើស 'ផ្សេងៗ' សម្រាប់ទិន្នានុប្បវត្តិប្រតិបត្តិការផ្សេងៗ។ | Select 'Sale' for customer invoices journals. Select 'Purchase' for vendor bills journals. Select 'Cash', 'Bank' or 'Credit Card' for journals that are used in customer or vendor payments. Select 'General' for miscellaneous operations journals. | account |
| ⏳ à relire | - ក្រុមពន្ធ៖ ពន្ធនេះជាសំណុំនៃពន្ធរង។ - ថេរ៖ ចំនួនពន្ធនៅដដែល មិនថាតម្លៃប៉ុន្មានទេ។ - ភាគរយ៖ ចំនួនពន្ធជា % នៃតម្លៃ៖ ឧ. 100 * (1 + 10%) = 110 (តម្លៃមិនរួមពន្ធ) ឧ. 110 / (1 + 10%) = 100 (តម្លៃរួមពន្ធ) - ភាគរយរួមក្នុងតម្លៃ៖ ចំនួនពន្ធគណនាដោយការចែកតម្លៃ៖ ឧ. 180 / (1 - 10%) = 200 (តម្លៃមិនរួមពន្ធ) ឧ. 200 * (1 - 10%) = 180 (តម្លៃរួមពន្ធ) | - Group of Taxes: The tax is a set of sub taxes. - Fixed: The tax amount stays the same whatever the price. - Percentage: The tax amount is a % of the price: e.g 100 * (1 + 10%) = 110 (not price included) e.g 110 / (1 + 10%) = 100 (price included) - Percentage Tax Included: The tax amount is a division of the price: e.g 180 / (1 - 10%) = 200 (not price included) e.g 200 * (1 - 10%) = 180 (price included) | account |
| ⏳ à relire | # វិក្កយបត្រទិញដែលបានផ្ទៀងផ្ទាត់ | # Reconciled Bills | account |
| ⏳ à relire | # វិក្កយបត្រដែលបានផ្ទៀងផ្ទាត់ | # Reconciled Invoices | account |
| ⏳ à relire | # ជួររបាយការណ៍ធនាគារដែលបានផ្ទៀងផ្ទាត់ | # Reconciled Statement Lines | account |
| ⏳ à relire | # វិក្កយបត្រអ្នកផ្គត់ផ្គង់ | # Vendor Bills | account |
| ⏳ à relire | ទប់ស្កាត់/ឈប់ទប់ស្កាត់ការទូទាត់ | (Un)Block Payment | account |
| ⏳ à relire | + បន្ថែមផ្នែក | + Add Section | account |
| ⏳ à relire | ។ ការចុះទិន្នានុប្បវត្តិត្រូវតែគណនាដោយ Odoo ជាមុនសិន ទើបអាចចុះបញ្ជីជារូបិយប័ណ្ណរបស់ក្រុមហ៊ុនអ្នកបាន។ | . The journal entries need to be computed by Odoo before being posted in your company's currency. | account |
| ⏳ à relire | ។ អ្នកប្រហែលជាគួរដាក់លេខធំជាងនេះនៅទីនេះ។ | . You might want to put a higher number here. | account |
| ⏳ à relire | ... (មើលទាំងអស់) | ... (View all) | account |
| ⏳ à relire | លុបច្បាប់ស្ទួនទាំងអស់ លុបច្បាប់ស្ទួន | Delete all duplicates Delete duplicate | account |
| ⏳ à relire | កំណត់ដូមែនអ៊ីមែល | Configure Alias Domain | account |
| ⏳ à relire | ការទូទាត់ 1 | 1 Payment | account |
| ⏳ à relire | ការចុះបញ្ជីតាមមូលដ្ឋានសាច់ប្រាក់ | Cash Basis Entries | account |
| ⏳ à relire | បានចេញវិក្កយបត្រ | Invoiced | account |
| ⏳ à relire | បន្ទាត់ទិន្នានុប្បវត្តិ | Journal Items | account |
| ⏳ à relire | ជួរដែលបានផ្ទៀងផ្ទាត់ | Reconciled Items | account |
| ⏳ à relire | ប្រតិបត្តិការ | Transaction | account |
| ⏳ à relire | % ប្រសិនបើបង់ក្នុងរយៈពេល | % if paid within | account |
| ⏳ à relire | វិក្កយបត្រ លិខិតឥណទាន | Invoice Credit Note | account |
| ⏳ à relire | វិក្កយបត្រទិញ | Bill | account |
| ⏳ à relire | គណនីធនាគារមួយ ឬច្រើនរបស់ដៃគូនេះ ក៏ត្រូវបានប្រើដោយដៃគូផ្សេងទៀតដែរ៖ | One or more Bank Accounts set on this partner are also used by others: | account |
| ⏳ à relire | ឯកសារនេះប្រហែលជាស្ទួននឹង | This document might be a duplicate of | account |
| ⏳ à relire | ការទូទាត់នេះមានដៃគូ ចំនួនទឹកប្រាក់ និងកាលបរិច្ឆេទដូចគ្នានឹង | This payment has the same partner, amount and date as | account |
| ⏳ à relire | ប្រយ័ត្ន - ការផ្លាស់ប្តូរនេះមិនអាចត្រឡប់វិញបានទេ | WARNING - This change is irreversible | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិប្រើសម្រាប់កត់ត្រាប្រតិបត្តិការគណនេយ្យទាំងអស់ ដែលទាក់ទងនឹងអាជីវកម្មប្រចាំថ្ងៃ។ | A journal is used to record transactions of all accounting data related to the day-to-day business. | account |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិ | Account Entry | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិគណនេយ្យ | Account Journal | account |
| ⏳ à relire | ពន្ធ | Account Tax | account |
| ⏳ à relire | គណនីសម្រាប់ចុះបញ្ជីចំនួនពន្ធ | Account on which to post the tax amount | account |
| ⏳ à relire | គណនីអន្តរកាលសម្រាប់ចំនួនពន្ធ ចំពោះពន្ធតាមមូលដ្ឋានសាច់ប្រាក់។ វារក្សាទុកចំនួនពន្ធ ដរាបណាវិក្កយបត្រដើមមិនទាន់បានផ្ទៀងផ្ទាត់។ ពេលផ្ទៀងផ្ទាត់ ចំនួននេះត្រូវដកចេញពីគណនីនេះ ហើយដាក់ទៅគណនីពន្ធធម្មតា។ | Account used to transition the tax amount for cash basis taxes. It will contain the tax amount as long as the original invoice has not been reconciled ; at reconciliation, this amount cancelled on this account and put on the regular tax account. | account |
| ⏳ à relire | គណនេយ្យ | Accounting | account |
| ⏳ à relire | កាលបរិច្ឆេទគណនេយ្យ | Accounting Date | account |
| ⏳ à relire | ការកំណត់ទាក់ទងនឹងគណនេយ្យ ត្រូវបានគ្រប់គ្រងនៅលើ | Accounting-related settings are managed on | account |
| ⏳ à relire | សកម្មភាពរបស់ | Activities of | account |
| ⏳ à relire | ប្រភេទសកម្មភាព | Activity type | account |
| ⏳ à relire | បន្ថែមទិន្នានុប្បវត្តិ | Add a journal | account |
| ⏳ à relire | បន្ថែមជួរ | Add a line | account |
| ⏳ à relire | បន្ថែមកំណត់ចំណាំ | Add a note | account |
| ⏳ à relire | បន្ថែមផ្នែក | Add a section | account |
| ⏳ à relire | បន្ថែមផ្នែករង | Add a subsection | account |
| ⏳ à relire | ការចុះបញ្ជីកែតម្រូវ | Adjusting Entries | account |
| ⏳ à relire | ចំនួនការចុះបញ្ជីកែតម្រូវ | Adjusting Entries Count | account |
| ⏳ à relire | ការពិពណ៌នាដើមនៃការចុះបញ្ជីកែតម្រូវ | Adjusting Entry Origin Label | account |
| ⏳ à relire | ចំនួនការចុះបញ្ជីដើមនៃការកែតម្រូវ | Adjusting Entry Origin Moves Count | account |
| ⏳ à relire | ជម្រើសកម្រិតខ្ពស់ | Advanced Options | account |
| ⏳ à relire | ការកំណត់កម្រិតខ្ពស់ | Advanced Settings | account |
| ⏳ à relire | ប៉ះពាល់មូលដ្ឋាននៃពន្ធបន្ទាប់ | Affect Base of Subsequent Taxes | account |
| ⏳ à relire | បន្ទាប់ពី | After | account |
| ⏳ à relire | ដូមែនអ៊ីមែល | Alias Domain | account |
| ⏳ à relire | ឈ្មោះអាសយដ្ឋានអ៊ីមែល | Alias Name | account |
| ⏳ à relire | អនុញ្ញាតការទូទាត់ចេញ | Allows out payments | account |
| ⏳ à relire | ជានិច្ច (ពេលចេញវិក្កយបត្រ) | Always (upon invoice) | account |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជារូបិយប័ណ្ណក្រុមហ៊ុន (មានសញ្ញា) | Amount Company Currency Signed | account |
| ⏳ à relire | ចំនួនត្រូវបង់ (មានសញ្ញា) | Amount Due Signed | account |
| ⏳ à relire | ចំនួនទឹកប្រាក់ (មានសញ្ញា) | Amount Signed | account |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជារូបិយប័ណ្ណ | Amount in Currency | account |
| ⏳ à relire | អនុវត្ត | Apply | account |
| ⏳ à relire | អនុវត្តតែនៅពេលប្រទេសដឹកជញ្ជូនស្ថិតក្នុងក្រុមនេះប៉ុណ្ណោះ។ | Apply only if delivery country matches the group. | account |
| ⏳ à relire | អនុវត្តតែនៅពេលប្រទេសដឹកជញ្ជូនត្រូវគ្នាប៉ុណ្ណោះ។ | Apply only if delivery country matches. | account |
| ⏳ à relire | អនុវត្តតែនៅពេលដៃគូមានលេខ អតប ប៉ុណ្ណោះ។ | Apply only if partner has a VAT number. | account |
| ⏳ à relire | អនុវត្តការប្តូរពន្ធ និងគណនីលើវិក្កយបត្រដោយស្វ័យប្រវត្តិ នៅពេលលក្ខខណ្ឌ (អតប/ប្រទេស) ត្រូវគ្នា។ | Apply tax & account mappings on invoices automatically if the matching criterias (VAT/Country) are met. | account |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបកំណត់ត្រាទាំងនេះមែនទេ? | Are you sure you want to delete these records? | account |
| ⏳ à relire | ទ្រព្យសកម្ម | Assets | account |
| ⏳ à relire | នៅកាលបរិច្ឆេទ | At Date | account |
| ⏳ à relire | បំពេញស្វ័យប្រវត្តិ | Auto-Complete | account |
| ⏳ à relire | ចុះបញ្ជីស្វ័យប្រវត្តិ | Auto-post | account |
| ⏳ à relire | ចុះបញ្ជីស្វ័យប្រវត្តិរហូតដល់ | Auto-post until | account |
| ⏳ à relire | ធ្វើស្វ័យប្រវត្តិ | Automate | account |
| ⏳ à relire | ស្វ័យប្រវត្តិកម្ម | Automation | account |
| ⏳ à relire | តម្លៃមធ្យម | Average Price | account |
| ⏳ à relire | ត្រឡប់ទៅវិក្កយបត្រទិញ | Back to Bill | account |
| ⏳ à relire | ត្រឡប់ទៅលិខិតឥណទាន | Back to Credit Note | account |
| ⏳ à relire | ត្រឡប់ទៅវិក្កយបត្រ | Back to Invoice | account |
| ⏳ à relire | ត្រឡប់ទៅការសងប្រាក់វិញ | Back to Refund | account |
| ⏳ à relire | តារាងតុល្យការ | Balance Sheet | account |
| ⏳ à relire | លេខគណនីធនាគារដែលវិក្កយបត្រនឹងត្រូវបង់ចូល។ ជាគណនីធនាគាររបស់ក្រុមហ៊ុន ប្រសិនបើជាវិក្កយបត្រអតិថិជន ឬលិខិតឥណទានអ្នកផ្គត់ផ្គង់ បើមិនដូច្នោះទេ ជាគណនីធនាគាររបស់ដៃគូ។ | Bank Account Number to which the invoice will be paid. A Company bank account if this is a Customer Invoice or Vendor Credit Note, otherwise a Partner bank account number. | account |
| ⏳ à relire | គណនីធនាគារ | Bank accounts | account |
| ⏳ à relire | ធនាគារ | Banks | account |
| ⏳ à relire | មូលដ្ឋាន | Base | account |
| ⏳ à relire | មូលដ្ឋានដែលមេគុណនឹងត្រូវអនុវត្តលើ។ | Base on which the factor will be applied. | account |
| ⏳ à relire | ផ្អែកលើ | Based On | account |
| ⏳ à relire | ផ្អែកលើអតិថិជន | Based on Customer | account |
| ⏳ à relire | ផ្អែកលើវិក្កយបត្រ | Based on Invoice | account |
| ⏳ à relire | ផ្អែកលើវិក្កយបត្រ៖ ពន្ធត្រូវបង់ភ្លាមៗនៅពេលវិក្កយបត្រត្រូវបានបញ្ជាក់។ ផ្អែកលើការទូទាត់៖ ពន្ធត្រូវបង់ភ្លាមៗនៅពេលទទួលបានការទូទាត់វិក្កយបត្រ។ | Based on Invoice: the tax is due as soon as the invoice is validated. Based on Payment: the tax is due as soon as the payment of the invoice is received. | account |
| ⏳ à relire | ផ្អែកលើការទូទាត់ | Based on Payment | account |
| ⏳ à relire | រូបិយប័ណ្ណវិក្កយបត្រទិញ | Bill Currency | account |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រទិញ | Bill Date | account |
| ⏳ à relire | ឯកសារយោងវិក្កយបត្រទិញ | Bill Reference | account |
| ⏳ à relire | សាខា៖ | Branch: | account |
| ⏳ à relire | បោះបង់ការចុះបញ្ជី | Cancel Entry | account |
| ⏳ à relire | បានបោះបង់ | Canceled | account |
| ⏳ à relire | បញ្ចូលវិក្កយបត្រ កត់ត្រាការទូទាត់ និងតាមដានការពិភាក្សាជាមួយអ្នកផ្គត់ផ្គង់របស់អ្នក។ | Capture invoices, register payments and keep track of the discussions with your vendors. | account |
| ⏳ à relire | ឯកសារដើម (មូលដ្ឋានសាច់ប្រាក់) | Cash Basis Origin | account |
| ⏳ à relire | គណនីអន្តរកាលមូលដ្ឋានសាច់ប្រាក់ | Cash Basis Transition Account | account |
| ⏳ à relire | ការកាត់បន្ថយពន្ធលើបញ្ចុះតម្លៃបង់មុន | Cash Discount Tax Reduction | account |
| ⏳ à relire | ការបង្គត់សាច់ប្រាក់ | Cash Roundings | account |
| ⏳ à relire | កាតាឡុក | Catalog | account |
| ⏳ à relire | ធីកប្រអប់នេះ ប្រសិនបើអ្នកមិនចង់ប្រើលំដាប់លេខតែមួយសម្រាប់វិក្កយបត្រ និងលិខិតឥណទានដែលបង្កើតពីទិន្នានុប្បវត្តិនេះ | Check this box if you don't want to share the same sequence for invoices and credit notes made from this journal | account |
| ⏳ à relire | ធីកប្រអប់នេះ ប្រសិនបើអ្នកមិនចង់ប្រើលំដាប់លេខតែមួយសម្រាប់ការទូទាត់ និងប្រតិបត្តិការធនាគារដែលបានចុះបញ្ជីក្នុងទិន្នានុប្បវត្តិនេះ | Check this box if you don't want to share the same sequence on payments and bank transactions posted on this journal | account |
| ⏳ à relire | ពន្ធរង | Children Taxes | account |
| ⏳ à relire | ចុច | Click | account |
| ⏳ à relire | ចុច ឬចុចគ្រាប់ចុច Enter ដើម្បីបន្ថែមការពិពណ៌នា | Click or press enter to add a description | account |
| ⏳ à relire | អង្គភាពពាណិជ្ជកម្ម | Commercial Entity | account |
| ⏳ à relire | ស្តង់ដារសេចក្តីយោង | Communication Standard | account |
| ⏳ à relire | ប្រភេទសេចក្តីយោង | Communication Type | account |
| ⏳ à relire | គណនីធនាគាររបស់ក្រុមហ៊ុន | Company Bank Account | account |
| ⏳ à relire | ក្រុមហ៊ុនដែលពាក់ព័ន្ធនឹងទិន្នានុប្បវត្តិនេះ | Company related to this journal | account |
| ⏳ à relire | បញ្ជាក់ការចុះបញ្ជី | Confirm Entries | account |
| ⏳ à relire | ការព្រមានឱ្យបញ្ជាក់ | Confirmation Warning | account |
| ⏳ à relire | ថ្លៃដើមទំនិញលក់ | Cost of Goods Sold | account |
| ⏳ à relire | មិនអាចផ្ទុកឯកសារឡើងបានទេ | Could not upload files | account |
| ⏳ à relire | ក្រុមប្រទេស | Country Group | account |
| ⏳ à relire | បង្កើតវិក្កយបត្រទិញដោយដៃ | Create a bill manually | account |
| ⏳ à relire | បង្កើតលិខិតឥណទាន | Create a credit note | account |
| ⏳ à relire | បង្កើតវិក្កយបត្រអតិថិជន | Create a customer invoice | account |
| ⏳ à relire | បង្កើតអតិថិជនថ្មីក្នុងសៀវភៅអាសយដ្ឋានរបស់អ្នក | Create a new customer in your address book | account |
| ⏳ à relire | បង្កើតរបបសារពើពន្ធថ្មី | Create a new fiscal position | account |
| ⏳ à relire | បង្កើតផលិតផលថ្មីដែលអាចទិញបាន | Create a new purchasable product | account |
| ⏳ à relire | បង្កើតផលិតផលថ្មីដែលអាចលក់បាន | Create a new sellable product | account |
| ⏳ à relire | បង្កើតអ្នកផ្គត់ផ្គង់ថ្មីក្នុងសៀវភៅអាសយដ្ឋានរបស់អ្នក | Create a new supplier in your address book | account |
| ⏳ à relire | បង្កើតពន្ធថ្មី | Create a new tax | account |
| ⏳ à relire | បង្កើតវិក្កយបត្រអ្នកផ្គត់ផ្គង់ | Create a vendor bill | account |
| ⏳ à relire | បង្កើតលិខិតឥណទានអ្នកផ្គត់ផ្គង់ | Create a vendor credit note | account |
| ⏳ à relire | បង្កើតវិក្កយបត្រទិញដោយដៃ | Create bill manually | account |
| ⏳ à relire | បង្កើតវិក្កយបត្រ កត់ត្រាការទូទាត់ និងតាមដានការពិភាក្សាជាមួយអតិថិជនរបស់អ្នក។ | Create invoices, register payments and keep track of the discussions with your customers. | account |
| ⏳ à relire | បង្កើតដោយដៃ | Create manually | account |
| ⏳ à relire | កាតឥណទាន | Credit Card | account |
| ⏳ à relire | ដែនកំណត់ឥណទាន | Credit Limit | account |
| ⏳ à relire | ដែនកំណត់ឥណទាន | Credit Limits | account |
| ⏳ à relire | រូបិយប័ណ្ណលិខិតឥណទាន | Credit Note Currency | account |
| ⏳ à relire | លិខិតឥណទាន | Credit Notes | account |
| ⏳ à relire | ដែនកំណត់ឥណទានជាក់លាក់សម្រាប់ដៃគូនេះ។ | Credit limit specific to this partner. | account |
| ⏳ à relire | រូបិយប័ណ្ណ | Currencies | account |
| ⏳ à relire | អត្រាប្តូរប្រាក់ពីរូបិយប័ណ្ណក្រុមហ៊ុន ទៅរូបិយប័ណ្ណឯកសារ។ | Currency rate from company currency to document currency. | account |
| ⏳ à relire | គណនីធនាគាររបស់អតិថិជន | Customer Bank Account | account |
| ⏳ à relire | វិក្កយបត្រអតិថិជន | Customer Invoices | account |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់របស់អតិថិជន | Customer Payment Terms | account |
| ⏳ à relire | ការទូទាត់ពីអតិថិជន | Customer Payments | account |
| ⏳ à relire | ឯកសារយោងអតិថិជន | Customer Reference | account |
| ⏳ à relire | អតិថិជន/អ្នកផ្គត់ផ្គង់ | Customer/Vendor | account |
| ⏳ à relire | អតិថិជន | Customers | account |
| ⏳ à relire | កាលបរិច្ឆេទឧទាហរណ៍ | Date example | account |
| ⏳ à relire | កាលបរិច្ឆេទ | Dates | account |
| ⏳ à relire | ចំនួនថ្ងៃប្រមូលបំណុលជាមធ្យម (DSO) | Days Sales Outstanding (DSO) | account |
| ⏳ à relire | ចំនួនថ្ងៃបន្ទាប់ពីចុងខែ | Days after end of month | account |
| ⏳ à relire | ចំនួនថ្ងៃបន្ទាប់ពីចុងខែបន្ទាប់ | Days after end of next month | account |
| ⏳ à relire | ចំនួនថ្ងៃបន្ទាប់ពីកាលបរិច្ឆេទវិក្កយបត្រ | Days after invoice date | account |
| ⏳ à relire | ចំនួនថ្ងៃ បន្ទាប់មកចុងខែ នៅថ្ងៃទី | Days end of month on the | account |
| ⏳ à relire | ថ្ងៃទីនៃខែបន្ទាប់ | Days on the next month | account |
| ⏳ à relire | លំដាប់លេខដាច់ដោយឡែកសម្រាប់លិខិតឥណទាន | Dedicated Credit Note Sequence | account |
| ⏳ à relire | លំដាប់លេខដាច់ដោយឡែកសម្រាប់ការទូទាត់ | Dedicated Payment Sequence | account |
| ⏳ à relire | ភាគដែលអាចកាត់កង | Deductibility | account |
| ⏳ à relire | លំនាំដើម | Default | account |
| ⏳ à relire | គណនីលំនាំដើម | Default Account | account |
| ⏳ à relire | ពន្ធលក់លំនាំដើម | Default Sale Tax | account |
| ⏳ à relire | ពន្ធលំនាំដើមដែលប្រើពេលទិញផលិតផលនេះ | Default taxes used when buying the product | account |
| ⏳ à relire | ពន្ធលំនាំដើមដែលប្រើពេលលក់ផលិតផលនេះ | Default taxes used when selling the product | account |
| ⏳ à relire | កំណត់ក្រដាសប្រាក់ ឬកាក់តូចបំផុតនៃរូបិយប័ណ្ណ ដែលប្រើសម្រាប់ការបង់ជាសាច់ប្រាក់ | Define the smallest coinage of the currency used to pay by cash | account |
| ⏳ à relire | និយមន័យ | Definition | account |
| ⏳ à relire | ប្រភេទរយៈពេល | Delay Type | account |
| ⏳ à relire | កាលបរិច្ឆេទដឹកជញ្ជូន | Delivery Date | account |
| ⏳ à relire | ការពិពណ៌នានៅលើវិក្កយបត្រ (ឧ. លក្ខខណ្ឌទូទាត់៖ 30 ថ្ងៃបន្ទាប់ពីកាលបរិច្ឆេទវិក្កយបត្រ) | Description on invoice (e.g. Payment terms: 30 days after invoice date) | account |
| ⏳ à relire | ការពិពណ៌នានៅលើវិក្កយបត្រ | Description on the Invoice | account |
| ⏳ à relire | រកឃើញដោយស្វ័យប្រវត្តិ | Detect Automatically | account |
| ⏳ à relire | កំណត់ថាពន្ធនេះអាចជ្រើសរើសបាននៅកន្លែងណា។ ចំណាំ៖ 'គ្មាន' មានន័យថាពន្ធមិនអាចប្រើតែឯងបានទេ ប៉ុន្តែនៅតែអាចប្រើក្នុងក្រុមពន្ធបាន។ 'កែតម្រូវ' ប្រើសម្រាប់ការកែតម្រូវពន្ធ។ | Determines where the tax is selectable. Note: 'None' means a tax can't be used by itself, however it can still be used in a group. 'adjustment' is used to perform tax adjustment. | account |
| ⏳ à relire | បានបិទ | Disabled | account, auth_totp |
| ⏳ à relire | ចំនួនថ្ងៃបញ្ចុះតម្លៃ | Discount Days | account |
| ⏳ à relire | ប្រភេទបង្ហាញ | Display Type | account |
| ⏳ à relire | ការបែងចែកសម្រាប់វិក្កយបត្រ | Distribution for Invoices | account |
| ⏳ à relire | ការបែងចែកសម្រាប់វិក្កយបត្រសងប្រាក់វិញ | Distribution for Refund Invoices | account |
| ⏳ à relire | ការបែងចែកសម្រាប់ការសងប្រាក់វិញ | Distribution for Refunds | account |
| ⏳ à relire | ការបែងចែកនៅពេលពន្ធត្រូវបានប្រើលើការសងប្រាក់វិញ | Distribution when the tax is used on a refund | account |
| ⏳ à relire | ការបែងចែកនៅពេលពន្ធត្រូវបានប្រើលើវិក្កយបត្រ | Distribution when the tax is used on an invoice | account |
| ⏳ à relire | ក្នុងស្រុក | Domestic | account |
| ⏳ à relire | វិក្កយបត្រព្រាង | Draft Invoices | account |
| ⏳ à relire | អូស និងទម្លាក់ | Drag & drop | account |
| ⏳ à relire | ទម្លាក់ឯកសារ ហើយឱ្យ AI ដំណើរការវិក្កយបត្រទិញរបស់អ្នកដោយស្វ័យប្រវត្តិ។ | Drop and let the AI process your bills automatically. | account |
| ⏳ à relire | ត្រូវបង់ | Due | account |
| ⏳ à relire | កាលកំណត់ទូទាត់ | Due Terms | account |
| ⏳ à relire | ចម្លង | Duplicate | account |
| ⏳ à relire | ដៃគូដែលមានគណនីធនាគារស្ទួន | Duplicate Bank Partner | account |
| ⏳ à relire | ការទូទាត់ស្ទួន | Duplicate Payment | account |
| ⏳ à relire | ឯកសារស្ទួន | Duplicated Documents | account |
| ⏳ à relire | ការទូទាត់ស្ទួន | Duplicated Payments | account |
| ⏳ à relire | ឯកសារយោងស្ទួន | Duplicated Ref | account |
| ⏳ à relire | ទម្រង់ EDI | EDI Format | account |
| ⏳ à relire | បញ្ចុះតម្លៃបង់មុន | Early Discount | account |
| ⏳ à relire | បញ្ចុះតម្លៃសម្រាប់ការបង់មុន | Early Payment Discount | account |
| ⏳ à relire | បញ្ចុះតម្លៃសម្រាប់ការបង់មុន ដែលផ្តល់ជូនសម្រាប់លក្ខខណ្ឌទូទាត់នេះ | Early Payment Discount granted for this payment term | account |
| ⏳ à relire | កែប្រែចំនួនពន្ធ ប្រសិនបើអ្នកជួបបញ្ហាការបង្គត់។ | Edit Tax amounts if you encounter rounding issues. | account |
| ⏳ à relire | ការផ្លាស់ប្តូរទិន្នន័យអេឡិចត្រូនិក | Electronic Data Interchange | account |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលទទួល | Email Alias | account |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលដែលត្រូវទទួលច្បាប់ចម្លងវិក្កយបត្រ/ការរំលឹកការបញ្ជូនត្រឡប់។ បំបែកអាសយដ្ឋាននីមួយៗដោយ ';'។ | Email addresses that should receive invoices copy/return reminders. Separate entries with ';'. | account |
| ⏳ à relire | ផ្ញើវិក្កយបត្រទិញតាមអ៊ីមែល | Email bills | account |
| ⏳ à relire | អ៊ីមែល | Emails | account |
| ⏳ à relire | បញ្ចូលការពិពណ៌នា | Enter a description | account |
| ⏳ à relire | ឈ្មោះការចុះបញ្ជី | Entry Name | account |
| ⏳ à relire | មូលធន | Equity | account |
| ⏳ à relire | អឺរ៉ុប (RF83INV202400001) | European (RF83INV202400001) | account |
| ⏳ à relire | ចំនួនទឹកប្រាក់ឧទាហរណ៍ | Example Amount | account |
| ⏳ à relire | មើលឧទាហរណ៍ជាមុន | Example Preview | account |
| ⏳ à relire | មើលឧទាហរណ៍បញ្ចុះតម្លៃជាមុន | Example Preview Discount | account |
| ⏳ à relire | ឧទាហរណ៍៖ | Example: | account |
| ⏳ à relire | លម្អៀងអត្រាប្តូរប្រាក់ | Exchange Difference | account |
| ⏳ à relire | ចំណាយ | Expense | account |
| ⏳ à relire | មេគុណ (ជាភាគរយ) ដែលត្រូវអនុវត្តលើបន្ទាត់ទិន្នានុប្បវត្តិដែលបង្កើតចេញពីជួរបែងចែកនេះ | Factor to apply on the account move lines generated from this distribution line, in percents | account |
| ⏳ à relire | ចំណូលចិត្ត | Favorites | account |
| ⏳ à relire | ខេត្ត | Federal States | account |
| ⏳ à relire | ទាញយកវិក្កយបត្រអេឡិចត្រូនិក | Fetch e-Invoices | account |
| ⏳ à relire | តម្រង | Filter | account |
| ⏳ à relire | ព័ត៌មានសារពើពន្ធ | Fiscal Information | account |
| ⏳ à relire | របបសារពើពន្ធ | Fiscal Position | account |
| ⏳ à relire | របបសារពើពន្ធ | Fiscal Positions | account |
| ⏳ à relire | របបសារពើពន្ធប្រើដើម្បីសម្រួលពន្ធ និងគណនីសម្រាប់អតិថិជនជាក់លាក់ ឬការបញ្ជាលក់/វិក្កយបត្រ។ តម្លៃលំនាំដើមយកពីអតិថិជន។ | Fiscal positions are used to adapt taxes and accounts for particular customers or sales orders/invoices. The default value comes from the customer. | account |
| ⏳ à relire | ថេរ | Fixed | account |
| ⏳ à relire | សម្រាប់ភាគរយ បញ្ចូលអត្រាចន្លោះពី 0-100។ | For percent enter a ratio between 0-100. | account |
| ⏳ à relire | លេខសម្គាល់ពន្ធបរទេស | Foreign Tax ID | account |
| ⏳ à relire | តាមរយៈរបាយការណ៍នេះ អ្នកអាចមើលទិដ្ឋភាពទូទៅនៃចំនួនទឹកប្រាក់ដែលបានចេញវិក្កយបត្រឱ្យអតិថិជនរបស់អ្នក។ អ្នកក៏អាចប្រើឧបករណ៍ស្វែងរក ដើម្បីកែសម្រួលរបាយការណ៍វិក្កយបត្រតាមតម្រូវការរបស់អ្នក។ | From this report, you can have an overview of the amount invoiced to your customers. The search tool can also be used to personalise your Invoices reports and so, match this analysis to your needs. | account |
| ⏳ à relire | ឯកសារយោងពេញលេញ (INV/2024/00001) | Full Reference (INV/2024/00001) | account |
| ⏳ à relire | សកម្មភាពនាពេលខាងមុខ | Future Activities | account |
| ⏳ à relire | ទូទៅ | General | account |
| ⏳ à relire | បង្កើត | Generate | account |
| ⏳ à relire | ទំនិញ | Goods | account |
| ⏳ à relire | ក្រុមពន្ធ | Group of Taxes | account |
| ⏳ à relire | លាក់សមាសភាព | Hide Composition | account |
| ⏳ à relire | លាក់តម្លៃ | Hide Prices | account |
| ⏳ à relire | លេខឯកសារធំបំផុត | Highest Name | account |
| ⏳ à relire | ប្រសិនបើធីក ពន្ធដែលមានលំដាប់ខ្ពស់ជាងពន្ធនេះ នឹងរងឥទ្ធិពលពីវា ប្រសិនបើពន្ធទាំងនោះអនុញ្ញាត។ | If set, taxes with a higher sequence than this one will be affected by it, provided they accept it. | account |
| ⏳ à relire | ប្រសិនបើវាល active ត្រូវបានកំណត់ជា False អ្នកអាចលាក់លក្ខខណ្ឌទូទាត់នេះ ដោយមិនចាំបាច់លុបវាចោល។ | If the active field is set to False, it will allow you to hide the payment terms without removing it. | account |
| ⏳ à relire | កំពុងដំណើរការ | In Process | account |
| ⏳ à relire | ដើម្បីបញ្ជាក់វិក្កយបត្រទិញនេះ អ្នកត្រូវ | In order to validate this bill, you must | account |
| ⏳ à relire | ដើម្បីបញ្ជាក់វិក្កយបត្រនេះ អ្នកត្រូវ | In order to validate this invoice, you must | account |
| ⏳ à relire | កំពុងទូទាត់ | In payment | account |
| ⏳ à relire | អសកម្ម | Inactive | account |
| ⏳ à relire | វិធីទូទាត់សម្រាប់ប្រាក់ចូល | Inbound Payment Methods | account |
| ⏳ à relire | រួមក្នុងតម្លៃ | Included in Price | account |
| ⏳ à relire | ចំណូល | Income | account |
| ⏳ à relire | ការទូទាត់ចូល | Incoming Payments | account |
| ⏳ à relire | ទីតាំង Incoterm | Incoterm Location | account |
| ⏳ à relire | ព័ត៌មាន | Info | account |
| ⏳ à relire | ព័ត៌មាន | Information | account |
| ⏳ à relire | តំណខាងក្នុង | Internal link | account |
| ⏳ à relire | លក្ខខណ្ឌពាណិជ្ជកម្មអន្តរជាតិ (Incoterms) គឺជាលក្ខខណ្ឌពាណិជ្ជកម្មដែលបានកំណត់ជាមុន ប្រើក្នុងប្រតិបត្តិការអន្តរជាតិ។ | International Commercial Terms are a series of predefined commercial terms used in international transactions. | account |
| ⏳ à relire | តម្លៃស្តុក | Inventory Value | account |
| ⏳ à relire | ការវិភាគវិក្កយបត្រ | Invoice Analysis | account |
| ⏳ à relire | រូបិយប័ណ្ណវិក្កយបត្រ | Invoice Currency | account |
| ⏳ à relire | ជួរវិក្កយបត្រ | Invoice Line | account |
| ⏳ à relire | ជួរវិក្កយបត្រ | Invoice Lines | account |
| ⏳ à relire | ធាតុក្រាហ្វិកឥណទាន/ឥណពន្ធមិនទាន់ទូទាត់នៃវិក្កយបត្រ | Invoice Outstanding Credits Debits Widget | account |
| ⏳ à relire | វិក្កយបត្រ PDF | Invoice PDF | account |
| ⏳ à relire | ឈ្មោះដៃគូដែលបង្ហាញលើវិក្កយបត្រ | Invoice Partner Display Name | account |
| ⏳ à relire | ធាតុក្រាហ្វិកការទូទាត់វិក្កយបត្រ | Invoice Payments Widget | account |
| ⏳ à relire | ស្ថានភាពវិក្កយបត្រ | Invoice Status | account |
| ⏳ à relire | សរុបវិក្កយបត្រ | Invoice Totals | account |
| ⏳ à relire | ជួរវិក្កយបត្រ | Invoice lines | account |
| ⏳ à relire | របាយការណ៍វិក្កយបត្រ | Invoice report | account |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រ/វិក្កយបត្រទិញ | Invoice/Bill Date | account |
| ⏳ à relire | វិភាគវិក្កយបត្រ | Invoices Analysis | account |
| ⏳ à relire | វិក្កយបត្រ | Invoicing | account |
| ⏳ à relire | ទិន្នន័យចាស់ពីកម្មវិធីវិក្កយបត្រ | Invoicing App Legacy | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិ | Journal | account |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិ | Journal Entries | account |
| ⏳ à relire | ព័ត៌មានការចុះទិន្នានុប្បវត្តិ | Journal Entry Info | account |
| ⏳ à relire | ឈ្មោះទិន្នានុប្បវត្តិ | Journal Name | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិ៖ | Journal: | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិ | Journals | account |
| ⏳ à relire | ការពិពណ៌នា | Label | account |
| ⏳ à relire | ឈ្មោះបង្ហាញលើវិក្កយបត្រ | Label on Invoices | account |
| ⏳ à relire | សកម្មភាពយឺត | Late Activities | account |
| ⏳ à relire | សៀវភៅបញ្ជី | Ledger | account |
| ⏳ à relire | ក្រុមសៀវភៅបញ្ជី | Ledger Group | account |
| ⏳ à relire | កំណត់សម្គាល់ផ្លូវច្បាប់ | Legal Notes | account |
| ⏳ à relire | កំណត់សម្គាល់ផ្លូវច្បាប់... | Legal Notes... | account |
| ⏳ à relire | ព័ត៌មានផ្លូវច្បាប់ដែលត្រូវបោះពុម្ពលើវិក្កយបត្រ។ | Legal mentions that have to be printed on the invoices. | account |
| ⏳ à relire | បំណុល | Liabilities | account |
| ⏳ à relire | សាច់ប្រាក់ និងធនាគារ | Liquidity | account |
| ⏳ à relire | បញ្ជីពន្ធដែលត្រូវជំនួស នៅពេលអនុវត្តរបបសារពើពន្ធណាមួយដែលបានកំណត់។ | List of taxes to replace when applying any of the stipulated fiscal positions. | account |
| ⏳ à relire | ចាក់សោ | Lock | account |
| ⏳ à relire | ដៃគូមេ | Main Partner | account |
| ⏳ à relire | ការគ្រប់គ្រង | Management | account |
| ⏳ à relire | ដោយដៃ | Manual | account |
| ⏳ à relire | ដោយដៃ៖ ទទួលប្រាក់តាមវិធីណាមួយក្រៅ Odoo។ អ្នកផ្តល់សេវាទូទាត់៖ អ្នកផ្តល់សេវាទូទាត់នីមួយៗមានវិធីទូទាត់ផ្ទាល់ខ្លួន។ ស្នើប្រតិបត្តិការលើកាត ដោយប្រើសញ្ញាសម្គាល់ការទូទាត់ដែលដៃគូបានរក្សាទុក ពេលទិញ ឬជាវតាមអ៊ីនធឺណិត។ ការដាក់ប្រាក់ជាបាច់៖ ប្រមូលមូលប្បទានប័ត្ររបស់អតិថិជនច្រើនក្នុងពេលតែមួយ ដោយបង្កើត និងដាក់ប្រាក់ជាបាច់នៅធនាគាររបស់អ្នក។ ត្រូវការម៉ូឌុល account_batch_payment។ ការដកប្រាក់ផ្ទាល់ SEPA៖ ទទួលប្រាក់ក្នុងតំបន់ SEPA តាមរយៈអាណត្តិដែលដៃគូរបស់អ្នកបានផ្តល់ឱ្យ។ ត្រូវការម៉ូឌុល account_sepa។ | Manual: Get paid by any method outside of Odoo. Payment Providers: Each payment provider has its own Payment Method. Request a transaction on/to a card thanks to a payment token saved by the partner when buying or subscribing online. Batch Deposit: Collect several customer checks at once generating and submitting a batch deposit to your bank. Module account_batch_payment is necessary. SEPA Direct Debit: Get paid in the SEPA zone thanks to a mandate your partner will have granted to you. Module account_sepa is necessary. | account |
| ⏳ à relire | ដោយដៃ៖ បង់ប្រាក់តាមវិធីណាមួយក្រៅ Odoo។ មូលប្បទានប័ត្រ៖ បង់វិក្កយបត្រទិញដោយមូលប្បទានប័ត្រ ហើយបោះពុម្ពវាពី Odoo។ ការផ្ទេរឥណទាន SEPA៖ បង់ប្រាក់ក្នុងតំបន់ SEPA ដោយដាក់ឯកសារផ្ទេរឥណទាន SEPA ទៅធនាគាររបស់អ្នក។ ត្រូវការម៉ូឌុល account_sepa។ | Manual: Pay by any method outside of Odoo. Check: Pay bills by check and print it from Odoo. SEPA Credit Transfer: Pay in the SEPA zone by submitting a SEPA Credit Transfer file to your bank. Module account_sepa is necessary. | account |
| ⏳ à relire | ដោយដៃ៖ បង់ ឬទទួលប្រាក់តាមវិធីណាមួយក្រៅ Odoo។ អ្នកផ្តល់សេវាទូទាត់៖ អ្នកផ្តល់សេវាទូទាត់នីមួយៗមានវិធីទូទាត់ផ្ទាល់ខ្លួន។ ស្នើប្រតិបត្តិការលើកាត ដោយប្រើសញ្ញាសម្គាល់ការទូទាត់ដែលដៃគូបានរក្សាទុក ពេលទិញ ឬជាវតាមអ៊ីនធឺណិត។ មូលប្បទានប័ត្រ៖ បង់វិក្កយបត្រទិញដោយមូលប្បទានប័ត្រ ហើយបោះពុម្ពវាពី Odoo។ ការដាក់ប្រាក់ជាបាច់៖ ប្រមូលមូលប្បទានប័ត្ររបស់អតិថិជនច្រើនក្នុងពេលតែមួយ ដោយបង្កើត និងដាក់ប្រាក់ជាបាច់នៅធនាគាររបស់អ្នក។ ត្រូវការម៉ូឌុល account_batch_payment។ ការផ្ទេរឥណទាន SEPA៖ បង់ប្រាក់ក្នុងតំបន់ SEPA ដោយដាក់ឯកសារផ្ទេរឥណទាន SEPA ទៅធនាគាររបស់អ្នក។ ត្រូវការម៉ូឌុល account_iso20022។ ការដកប្រាក់ផ្ទាល់ SEPA៖ ទទួលប្រាក់ក្នុងតំបន់ SEPA តាមរយៈអាណត្តិដែលដៃគូរបស់អ្នកបានផ្តល់ឱ្យ។ ត្រូវការម៉ូឌុល account_iso20022។ U.S. ISO20022៖ បង់ប្រាក់នៅសហរដ្ឋអាមេរិក ដោយដាក់ឯកសារ ISO20022 ទៅធនាគាររបស់អ្នក។ ត្រូវការម៉ូឌុល account_iso20022។ | Manual: Pay or Get paid by any method outside of Odoo. Payment Providers: Each payment provider has its own Payment Method. Request a transaction on/to a card thanks to a payment token saved by the partner when buying or subscribing online. Check: Pay bills by check and print it from Odoo. Batch Deposit: Collect several customer checks at once generating and submitting a batch deposit to your bank. Module account_batch_payment is necessary. SEPA Credit Transfer: Pay in the SEPA zone by submitting a SEPA Credit Transfer file to your bank. Module account_iso20022 is necessary. SEPA Direct Debit: Get paid in the SEPA zone thanks to a mandate your partner will have granted to you. Module account_iso20022 is necessary. U.S. ISO20022: Pay in the US by submitting an ISO20022 file to your bank. Module account_iso20022 is necessary. | account |
| ⏳ à relire | សម្គាល់ថាបានផ្ញើ | Mark as Sent | account |
| ⏳ à relire | កំណត់សម្គាល់៖ | Memo: | account |
| ⏳ à relire | ផ្សេងៗ | Miscellaneous | account |
| ⏳ à relire | ប្រចាំខែ | Monthly | account |
| ⏳ à relire | ភាពច្បាស់លាស់បន្ថែមលើតម្លៃផលិតផល | More precision on Product Prices | account |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិ | Move | account |
| ⏳ à relire | ផ្លាស់ចុះក្រោម | Move Down | account |
| ⏳ à relire | ប្រភេទឯកសារគណនេយ្យ | Move Type | account |
| ⏳ à relire | ផ្លាស់ឡើងលើ | Move Up | account |
| ⏳ à relire | សកម្មភាពរបស់ខ្ញុំ | My Activities | account |
| ⏳ à relire | វិក្កយបត្ររបស់ខ្ញុំ | My Invoices | account |
| ⏳ à relire | តម្លៃអវិជ្ជមាននៃវាល amount ប្រសិនបើ payment_type ជា outbound | Negative value of amount field if payment_type is outbound | account |
| ⏳ à relire | មិនដែល | Never | account |
| ⏳ à relire | កាលបរិច្ឆេទទូទាត់បន្ទាប់ | Next Payment Date | account |
| ⏳ à relire | គ្មានការផ្គូផ្គងធនាគារ | No Bank Matching | account |
| ⏳ à relire | ផលិតផលមិនអាចកាត់កងពន្ធ | Non Deductible Products | account |
| ⏳ à relire | សរុបផលិតផលមិនអាចកាត់កងពន្ធ | Non Deductible Products Total | account |
| ⏳ à relire | ពន្ធមិនអាចកាត់កង | Non Deductible Tax | account |
| ⏳ à relire | មិនទាន់ផ្ញើ | Not Sent | account |
| ⏳ à relire | ចំណាំ៖ វិធីងាយស្រួលបំផុតក្នុងការបង្កើតលិខិតឥណទាន គឺបង្កើតវាដោយផ្ទាល់ ពីវិក្កយបត្រអតិថិជន។ | Note that the easiest way to create a credit note is to do it directly from the customer invoice. | account |
| ⏳ à relire | ចំណាំ៖ វិធីងាយស្រួលបំផុតក្នុងការបង្កើតលិខិតឥណទានអ្នកផ្គត់ផ្គង់ គឺបង្កើតវាដោយផ្ទាល់ពីវិក្កយបត្រអ្នកផ្គត់ផ្គង់។ | Note that the easiest way to create a vendor credit note is to do it directly from the vendor bill. | account |
| ⏳ à relire | ចំនួនថ្ងៃមុនពេលការផ្តល់ជូនបញ្ចុះតម្លៃបង់មុនផុតកំណត់ | Number of days before the early payment proposition expires | account |
| ⏳ à relire | លេខតែប៉ុណ្ណោះ (202400001) | Numbers only (202400001) | account |
| ⏳ à relire | Odoo ជួយអ្នកតាមដានសកម្មភាពទាំងអស់ដែលទាក់ទងនឹងអតិថិជនបានយ៉ាងងាយស្រួល។ | Odoo helps you easily track all activities related to a customer. | account |
| ⏳ à relire | Odoo ជួយអ្នកតាមដានសកម្មភាពទាំងអស់ដែលទាក់ទងនឹងអ្នកផ្គត់ផ្គង់បានយ៉ាងងាយស្រួល។ | Odoo helps you easily track all activities related to a supplier. | account |
| ⏳ à relire | ពេលបង់មុន | On early payment | account |
| ⏳ à relire | ការទូទាត់អនឡាញ | Online Payments | account |
| ⏳ à relire | វិក្កយបត្រទិញដើម | Original Bills | account |
| ⏳ à relire | ព័ត៌មានផ្សេងទៀត | Other Info | account |
| ⏳ à relire | វិធីទូទាត់សម្រាប់ប្រាក់ចេញ | Outbound Payment Methods | account |
| ⏳ à relire | ការទូទាត់ចេញ | Outgoing Payments | account |
| ⏳ à relire | គណនីរង់ចាំទូទាត់ | Outstanding Account | account |
| ⏳ à relire | វិក្កយបត្រហួសកំណត់ ដែលផុតកាលបរិច្ឆេទបង់ហើយ | Overdue invoices, maturity date passed | account |
| ⏳ à relire | ជំនួសការកំណត់លំនាំដើមរបស់ក្រុមហ៊ុន ថាតើតម្លៃដែលអ្នកប្រើលើផលិតផល និងវិក្កយបត្រ រួមបញ្ចូលពន្ធនេះឬអត់។ | Overrides the Company's default on whether the price you use on the product and invoices includes this tax. | account |
| ⏳ à relire | PDF គ្មានការទូទាត់ | PDF without Payment | account |
| ⏳ à relire | មួយផ្នែក | Partial | account |
| ⏳ à relire | ដែនកំណត់ដៃគូ | Partner Limit | account |
| ⏳ à relire | ដៃគូ | Partners | account |
| ⏳ à relire | ដៃគូដែលមានធនាគារដូចគ្នា | Partners with same bank | account |
| ⏳ à relire | សេចក្តីយោងការទូទាត់ | Payment Communications | account |
| ⏳ à relire | ចំនួនការទូទាត់ | Payment Count | account |
| ⏳ à relire | រូបិយប័ណ្ណការទូទាត់ | Payment Currency | account |
| ⏳ à relire | កាលបរិច្ឆេទទូទាត់ | Payment Date | account |
| ⏳ à relire | វិធីទូទាត់ | Payment Method | account |
| ⏳ à relire | ជួរវិធីទូទាត់ | Payment Method Line | account |
| ⏳ à relire | វិធីទូទាត់ | Payment Methods | account |
| ⏳ à relire | កូដ QR ទូទាត់ | Payment QR-code | account |
| ⏳ à relire | បង្កាន់ដៃទូទាត់ | Payment Receipt | account |
| ⏳ à relire | ឯកសារយោងការទូទាត់ | Payment Reference | account |
| ⏳ à relire | ស្ថានភាពការទូទាត់ | Payment Status | account |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់ | Payment Term | account |
| ⏳ à relire | ប្រភេទការទូទាត់ | Payment Type | account |
| ⏳ à relire | ការទូទាត់ | Payments | account |
| ⏳ à relire | ការទូទាត់ប្រើសម្រាប់កត់ត្រាចលនាសាច់ប្រាក់។ អ្នកអាចដំណើរការការទូទាត់ទាំងនោះដោយខ្លួនឯង ឬដោយប្រើមធ្យោបាយដែលបានដំឡើង។ | Payments are used to register liquidity movements. You can process those payments by your own means or by using installed facilities. | account |
| ⏳ à relire | ភាគរយ | Percent | account |
| ⏳ à relire | ភាគរយ | Percentage | account |
| ⏳ à relire | ភាគរយរួមក្នុងតម្លៃ | Percentage Tax Included | account |
| ⏳ à relire | ជ្រើសអត្រានៅកាលបរិច្ឆេទជាក់លាក់មួយ | Pick the rate on a certain date | account |
| ⏳ à relire | ចុះបញ្ជី | Post | account |
| ⏳ à relire | ចុះបញ្ជីការទូទាត់ | Post Payments | account |
| ⏳ à relire | ជួរវិធីទូទាត់ដែលពេញចិត្ត | Preferred Payment Method Line | account |
| ⏳ à relire | មើលវិក្កយបត្រជាមុន | Preview invoice | account |
| ⏳ à relire | តម្លៃ | Prices | account |
| ⏳ à relire | ប្រភេទផលិតផល | Product Categories | account |
| ⏳ à relire | បរិមាណផលិតផល | Product Quantity | account |
| ⏳ à relire | % ប្រើសម្រាប់អាជីវកម្ម | Professional % | account |
| ⏳ à relire | ចំណេញ និងខាត | Profit & Loss | account |
| ⏳ à relire | ជួរវិធីទូទាត់ចូលលំនាំដើម | Property Inbound Payment Method Line | account |
| ⏳ à relire | ជួរវិធីទូទាត់ចេញលំនាំដើម | Property Outbound Payment Method Line | account |
| ⏳ à relire | ពន្ធទិញ | Purchase Taxes | account |
| ⏳ à relire | URL កូដ QR | QR Code URL | account |
| ⏳ à relire | ប្រចាំត្រីមាស | Quarterly | account |
| ⏳ à relire | ការទទួលទំនិញ | Receipts | account |
| ⏳ à relire | ទទួល | Receive | account |
| ⏳ à relire | ធនាគារអ្នកទទួល | Recipient Bank | account |
| ⏳ à relire | គណនីធនាគារអ្នកទទួល | Recipient Bank Account | account |
| ⏳ à relire | គណនាពន្ធ និងគណនីទាំងអស់ឡើងវិញ ដោយផ្អែកលើរបបសារពើពន្ធនេះ | Recompute all taxes and accounts based on this fiscal position | account |
| ⏳ à relire | បានផ្ទៀងផ្ទាត់ | Reconciled | account |
| ⏳ à relire | កំណត់ត្រា | Records | account |
| ⏳ à relire | ពន្ធកាត់បន្ថយ៖ | Reduced tax: | account |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពស្ថានភាពវិក្កយបត្រអេឡិចត្រូនិក | Refresh e-Invoices Status | account |
| ⏳ à relire | រូបិយប័ណ្ណការសងប្រាក់វិញ | Refund Currency | account |
| ⏳ à relire | កត់ត្រាការទូទាត់ | Register a payment | account |
| ⏳ à relire | ជំនួស | Replaces | account |
| ⏳ à relire | ស្នើសុំបោះបង់ | Request Cancel | account |
| ⏳ à relire | កំណត់អត្រាប្តូរប្រាក់ឡើងវិញទៅតាមលំនាំដើម យោងតាមកាលបរិច្ឆេទវិក្កយបត្រ | Reset the currency rate to the default accordingly to the invoice date | account |
| ⏳ à relire | ដាក់ជាសេចក្ដីព្រាងវិញ | Reset to Draft | account |
| ⏳ à relire | គណនីចំណូល/ចំណាយ | Revenue/Expense Account | account |
| ⏳ à relire | ការបញ្ច្រាសនៃ | Reversal of | account |
| ⏳ à relire | បង្វិលវិញ | Reverse | account |
| ⏳ à relire | បញ្ច្រាសការចុះបញ្ជី | Reverse Entry | account |
| ⏳ à relire | បានបញ្ច្រាសនៅ | Reversed on | account |
| ⏳ à relire | បានពិនិត្យ | Reviewed | account |
| ⏳ à relire | វិធីបង្គត់ | Rounding Method | account |
| ⏳ à relire | ពន្ធលក់ | Sales Taxes | account |
| ⏳ à relire | សូមរក្សាទុកទំព័រនេះ ហើយត្រឡប់មកទីនេះវិញ ដើម្បីរៀបចំមុខងារនេះ។ | Save this page and come back here to set up the feature. | account |
| ⏳ à relire | ស្វែងរកទិន្នានុប្បវត្តិ | Search Account Journal | account |
| ⏳ à relire | ស្វែងរករបបសារពើពន្ធ | Search Fiscal Positions | account |
| ⏳ à relire | ស្វែងរកវិក្កយបត្រ | Search Invoice | account |
| ⏳ à relire | ស្វែងរកពន្ធ | Search Taxes | account |
| ⏳ à relire | ស្វែងរកឈ្មោះ ឬលេខសម្គាល់ពន្ធ... | Search a name or Tax ID... | account |
| ⏳ à relire | ស្វែងរក៖ %s | Search: %s | account |
| ⏳ à relire | ផ្នែក | Section | account |
| ⏳ à relire | ផ្នែក | Sections | account |
| ⏳ à relire | ជ្រើសរើសប្រភេទតម្លៃសម្រាប់ជួរលក្ខខណ្ឌទូទាត់នេះ។ | Select here the kind of valuation related to this payment terms line. | account |
| ⏳ à relire | វិក្កយបត្រចេញដោយអ្នកទិញ | Self Billing | account |
| ⏳ à relire | ផ្ញើច្បាប់ចម្លងទៅ | Send Copy To | account |
| ⏳ à relire | ផ្ញើវិក្កយបត្រទិញទៅ | Send a bill to | account |
| ⏳ à relire | ផ្ញើអ៊ីមែលដាច់ដោយឡែកមួយសម្រាប់វិក្កយបត្រនីមួយៗ។ ទទួលយកឯកសារគ្រប់ប្រភេទ។ Odoo អានតែឯកសារ PDF និង XML ប៉ុណ្ណោះ | Send one separate email for each invoice. Any file extension will be accepted. Only PDF and XML files will be interpreted by Odoo | account |
| ⏳ à relire | ផ្ញើបង្កាន់ដៃតាមអ៊ីមែល | Send receipt by email | account |
| ⏳ à relire | ផ្ញើបង្កាន់ដៃតាមអ៊ីមែល | Send receipts by email | account |
| ⏳ à relire | បុព្វបទលំដាប់លេខ | Sequence Prefix | account |
| ⏳ à relire | សេវាកម្ម | Services | account |
| ⏳ à relire | កំណត់តម្លៃធំជាង 0.0 ដើម្បីបើកការពិនិត្យដែនកំណត់ឥណទាន | Set a value greater than 0.0 to activate a credit limit check | account |
| ⏳ à relire | ដាក់ active ជា false ដើម្បីលាក់ទិន្នានុប្បវត្តិនេះ ដោយមិនចាំបាច់លុបវាចោល។ | Set active to false to hide the Journal without removing it. | account |
| ⏳ à relire | ដាក់ active ជា false ដើម្បីលាក់ពន្ធនេះ ដោយមិនចាំបាច់លុបវាចោល។ | Set active to false to hide the tax without removing it. | account |
| ⏳ à relire | ចែករំលែក | Share | account |
| ⏳ à relire | ឈ្មោះខ្លីសម្រាប់បង្ហាញ។ ការចុះទិន្នានុប្បវត្តិនៃទិន្នានុប្បវត្តិនេះ ក៏នឹងត្រូវដាក់ឈ្មោះដោយប្រើបុព្វបទនេះតាមលំនាំដើមដែរ។ | Shorter name used for display. The journal entries of this journal will also be named using this prefix by default. | account |
| ⏳ à relire | បង្ហាញសមាសភាព | Show Composition | account |
| ⏳ à relire | បង្ហាញការព្រមានលើស្លាក | Show Label Warning | account |
| ⏳ à relire | បង្ហាញតម្លៃ | Show Prices | account |
| ⏳ à relire | បង្ហាញពន្ធសកម្ម | Show active taxes | account |
| ⏳ à relire | បង្ហាញជួរទាំងអស់ | Show all lines | account |
| ⏳ à relire | បង្ហាញកំណត់ត្រាទាំងអស់ដែលកាលបរិច្ឆេទសកម្មភាពបន្ទាប់បានកន្លងផុតហើយ | Show all records whose next activity date is past | account |
| ⏳ à relire | បង្ហាញពន្ធអសកម្ម | Show inactive taxes | account |
| ⏳ à relire | បង្ហាញកាលបរិច្ឆេទបង់រំលស់ | Show installment dates | account |
| ⏳ à relire | ជួរខ្លះអាចនៅទំព័របន្ទាប់ សូមបង្ហាញវា ដើម្បីអាចប្រើសកម្មភាពលើផ្នែកនេះ។ | Some lines can be on the next page, display them to unlock actions on section. | account |
| ⏳ à relire | ជួរខ្លះនៃផ្នែកបន្ទាប់អាចនៅទំព័របន្ទាប់ សូមបង្ហាញវា ដើម្បីអាចប្រើសកម្មភាពនេះ។ | Some lines of the next section can be on the next page, display them to unlock the action. | account |
| ⏳ à relire | ឯកសារប្រភព | Source Document | account |
| ⏳ à relire | អ៊ីមែលប្រភព | Source Email | account |
| ⏳ à relire | បញ្ជាក់ថាតើការចុះបញ្ជីនេះ និងវិក្កយបត្រប្រចាំស្រដៀងគ្នា ត្រូវចុះបញ្ជីដោយស្វ័យប្រវត្តិនៅកាលបរិច្ឆេទគណនេយ្យរបស់វាឬទេ។ | Specify whether this entry is posted automatically on its accounting date, and any similar recurring invoices. | account |
| ⏳ à relire | សេចក្តីយោងស្តង់ដារ | Standard communication | account |
| ⏳ à relire | ខេត្ត | State | account |
| ⏳ à relire | ស្ថានភាពការទូទាត់ | Status In Payment | account |
| ⏳ à relire | ស្ថានភាពដែលមានសញ្ញាសុវត្ថិភាពសម្រាប់ការចុះទិន្នានុប្បវត្តិ | Status with secured indicator for Journal Entries | account |
| ⏳ à relire | ផ្លូវ 2... | Street 2... | account |
| ⏳ à relire | ផ្លូវ... | Street... | account |
| ⏳ à relire | ផ្នែករង | Subsection | account |
| ⏳ à relire | សរុបរង | Subtotal | account |
| ⏳ à relire | ប្តូរទៅជាវិក្កយបត្រ/លិខិតឥណទាន | Switch into invoice/credit note | account |
| ⏳ à relire | ស្លាក | Tags | account |
| ⏳ à relire | ពន្ធ | Tax | account |
| ⏳ à relire | ការចុះបញ្ជីបិទពន្ធ | Tax Closing Entry | account |
| ⏳ à relire | ការគណនាពន្ធ | Tax Computation | account |
| ⏳ à relire | មិនរួមពន្ធ | Tax Excluded | account |
| ⏳ à relire | ពេលពន្ធត្រូវបង់ | Tax Exigibility | account |
| ⏳ à relire | ក្រឡាពន្ធ | Tax Grids | account |
| ⏳ à relire | រួមពន្ធ | Tax Included | account |
| ⏳ à relire | ឈ្មោះពន្ធ | Tax Name | account |
| ⏳ à relire | វិសាលភាពពន្ធ | Tax Scope | account |
| ⏳ à relire | ពន្ធ (មានសញ្ញា) | Tax Signed | account |
| ⏳ à relire | អត្ថបទពន្ធ | Tax String | account |
| ⏳ à relire | ប្រភេទពន្ធ | Tax Type | account |
| ⏳ à relire | វិធីបង្គត់ក្នុងការគណនាពន្ធ | Tax calculation rounding method | account |
| ⏳ à relire | កាលបរិច្ឆេទផ្គត់ផ្គង់ជាប់ពន្ធ | Taxable Supply Date | account |
| ⏳ à relire | លក្ខខណ្ឌ | Terms | account |
| ⏳ à relire | លក្ខខណ្ឌ និងបទបញ្ញត្តិ | Terms and Conditions | account |
| ⏳ à relire | សាកល្បង | Test | account |
| ⏳ à relire | បានចម្លងអត្ថបទ | Text copied | account |
| ⏳ à relire | ប្រទេសដែលពន្ធនេះអាចអនុវត្តបាន។ | The country for which this tax is applicable. | account |
| ⏳ à relire | រូបិយប័ណ្ណដែលប្រើសម្រាប់បញ្ចូលរបាយការណ៍ធនាគារ | The currency used to enter statement | account |
| ⏳ à relire | លេខធំបំផុតបច្ចុប្បន្នគឺ | The current highest number is | account |
| ⏳ à relire | ឯកសារដែលបានបង្កើតវិក្កយបត្រនេះ។ | The document(s) that generated the invoice. | account |
| ⏳ à relire | របបសារពើពន្ធកំណត់ពន្ធ/គណនីដែលប្រើសម្រាប់ទំនាក់ទំនងនេះ។ | The fiscal position determines the taxes/accounts used for this contact. | account |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិដើម ដែលបង្កើតការចុះទិន្នានុប្បវត្តិពន្ធតាមមូលដ្ឋានសាច់ប្រាក់នេះ។ | The journal entry from which this tax cash basis journal entry has been created. | account |
| ⏳ à relire | បរិមាណស្រេចចិត្តនៃជួរនេះ ឧ. ចំនួនផលិតផលដែលបានលក់។ បរិមាណមិនមែនជាតម្រូវការផ្លូវច្បាប់ទេ ប៉ុន្តែមានប្រយោជន៍ខ្លាំងសម្រាប់របាយការណ៍មួយចំនួន។ | The optional quantity expressed by this line, eg: number of product sold. The quantity is not a legal requirement but is very useful for some reports. | account |
| ⏳ à relire | លំដាប់ដែលជួរបែងចែកត្រូវបង្ហាញ និងផ្គូផ្គង។ ដើម្បីឱ្យការសងប្រាក់វិញដំណើរការត្រឹមត្រូវ ជួរបែងចែកនៃវិក្កយបត្រគួរតែរៀបតាមលំដាប់ដូចគ្នានឹងជួរបែងចែកនៃលិខិតឥណទានដែលត្រូវគ្នា។ | The order in which distribution lines are displayed and matched. For refunds to work properly, invoice distribution lines should be arranged in the same order as the credit note distribution lines they correspond to. | account |
| ⏳ à relire | ឯកសារយោងការទូទាត់ ដែលត្រូវដាក់លើបន្ទាត់ទិន្នានុប្បវត្តិ។ | The payment reference to set on journal items. | account |
| ⏳ à relire | រូបិយប័ណ្ណនៃការទូទាត់។ | The payment's currency. | account |
| ⏳ à relire | វាលលំដាប់ប្រើដើម្បីកំណត់លំដាប់ដែលជួរពន្ធត្រូវបានអនុវត្ត។ | The sequence field is used to define order in which the tax lines are applied. | account |
| ⏳ à relire | លេខសម្គាល់ពន្ធរបស់ក្រុមហ៊ុនអ្នក នៅក្នុងតំបន់ដែលរបបសារពើពន្ធនេះគ្របដណ្តប់។ | The tax ID of your company in the region mapped by this fiscal position. | account |
| ⏳ à relire | ទិន្នានុប្បវត្តិនេះសម្រាប់វិក្កយបត្រចេញដោយអ្នកទិញ។ វិក្កយបត្រនឹងត្រូវបង្កើតដោយប្រើលំដាប់លេខផ្សេងគ្នាសម្រាប់ដៃគូនីមួយៗ។ | This journal is for self-billing invoices. Invoices will be created using a different sequence per partner. | account |
| ⏳ à relire | ការចុះបញ្ជីប្រចាំនេះនឹងត្រូវចុះបញ្ជីរហូតដល់ និងរួមទាំងកាលបរិច្ឆេទនេះ។ | This recurring move will be posted up to and including this date. | account |
| ⏳ à relire | ត្រូវចេញវិក្កយបត្រ | To Invoice | account |
| ⏳ à relire | ត្រូវពិនិត្យ | To Review | account |
| ⏳ à relire | ត្រូវពិនិត្យ | To review | account |
| ⏳ à relire | សកម្មភាពថ្ងៃនេះ | Today Activities | account |
| ⏳ à relire | សរុប (រួមពន្ធ) | Total (Tax inc.) | account |
| ⏳ à relire | សរុបបានចេញវិក្កយបត្រ | Total Invoiced | account |
| ⏳ à relire | សរុបបំណុលត្រូវទារ | Total Receivable | account |
| ⏳ à relire | ចំនួនទឹកប្រាក់សរុបដែលអតិថិជននេះជំពាក់អ្នក។ | Total amount this customer owes you. | account |
| ⏳ à relire | សរុបជារូបិយប័ណ្ណ | Total in Currency | account |
| ⏳ à relire | សរុបជារូបិយប័ណ្ណ (មានសញ្ញា) | Total in Currency Signed | account |
| ⏳ à relire | ទុកចិត្ត | Trusted | account |
| ⏳ à relire | ប្រភេទកូដ QR ដែលត្រូវបង្កើតសម្រាប់ការទូទាត់វិក្កយបត្រនេះ ពេលបោះពុម្ព។ ប្រសិនបើទុកទទេ វិធីដំបូងដែលមាន និងអាចប្រើបាន នឹងត្រូវប្រើ។ | Type of QR-code to be generated for the payment of this invoice, when printing it. If left blank, the first available and usable method will be used. | account |
| ⏳ à relire | ឯកតា និងការវេចខ្ចប់ | Units & Packagings | account |
| ⏳ à relire | ដកការសម្គាល់ថាបានផ្ញើ | Unmark as Sent | account |
| ⏳ à relire | បោះបង់ការផ្ទៀងផ្ទាត់ | Unreconcile | account |
| ⏳ à relire | ចំនួនមិនរួមពន្ធ | Untaxed Amount | account |
| ⏳ à relire | ចំនួនមិនរួមពន្ធ (មានសញ្ញា) | Untaxed Amount Signed | account |
| ⏳ à relire | ចំនួនមិនរួមពន្ធជារូបិយប័ណ្ណ (មានសញ្ញា) | Untaxed Amount Signed Currency | account |
| ⏳ à relire | ចំនួនមិនរួមពន្ធជារូបិយប័ណ្ណ | Untaxed Amount in Currency | account |
| ⏳ à relire | មិនទុកចិត្ត | Untrusted | account |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាព | Update | account |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពពន្ធ និងគណនី | Update Taxes and Accounts | account |
| ⏳ à relire | ផ្ទុកឡើង | Upload | account |
| ⏳ à relire | ប្រើឯកសារយោងវិក្កយបត្រទិញ | Use Bill Reference | account |
| ⏳ à relire | ប្រើវាលនេះដើម្បីបញ្ចូលចំនួនទឹកប្រាក់សរុបនៃវិក្កយបត្រ។ Odoo នឹងបង្កើតជួរវិក្កយបត្រមួយដោយស្វ័យប្រវត្តិ ជាមួយតម្លៃលំនាំដើម ដើម្បីឱ្យត្រូវនឹងចំនួននេះ។ | Use this field to encode the total amount of the invoice. Odoo will automatically create one invoice line with default values to match it. | account |
| ⏳ à relire | ប្រើសម្រាប់តម្រៀបទិន្នានុប្បវត្តិនៅក្នុងផ្ទាំងគ្រប់គ្រង | Used to order Journals in the dashboard view | account |
| ⏳ à relire | តម្រូវឱ្យមានលេខ អតប | VAT required | account |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ | Vendor | account |
| ⏳ à relire | គណនីធនាគាររបស់អ្នកផ្គត់ផ្គង់ | Vendor Bank Account | account |
| ⏳ à relire | វិក្កយបត្រអ្នកផ្គត់ផ្គង់ | Vendor Bills | account |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់របស់អ្នកផ្គត់ផ្គង់ | Vendor Payment Terms | account |
| ⏳ à relire | ការទូទាត់ឱ្យអ្នកផ្គត់ផ្គង់ | Vendor Payments | account |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ | Vendors | account |
| ⏳ à relire | អាចមើលឃើញដោយអ្នកទាំងអស់ | Visible to all | account |
| ⏳ à relire | គេហទំព័រ | Website | account |
| ⏳ à relire | ទម្រង់ XML | XML format | account |
| ⏳ à relire | ប្រចាំឆ្នាំ | Yearly | account |
| ⏳ à relire | អ្នកហៀបនឹងផ្ញើ | You are about to send | account |
| ⏳ à relire | អ្នកកំពុងប្តូរខ្ទង់ទសភាគក្នុងមូលដ្ឋានទិន្នន័យទាំងមូល រួមទាំងវិក្កយបត្រ ចំនួនពន្ធ ចំនួនគណនេយ្យ និងរបាយការណ៍។ នេះប្រហែលជាមិនមែនជាអ្វីដែលអ្នកចង់បានទេ។ | You are changing decimals in your entire database, including invoices, tax amounts, accounting amounts, reports. This is probably not intended. | account |
| ⏳ à relire | អ្នកអាចជ្រើសរើសគំរូផ្សេងៗសម្រាប់ប្រភេទឯកសារយោងនីមួយៗ។ គំរូលំនាំដើមគឺឯកសារយោង Odoo។ | You can choose different models for each type of reference. The default one is the Odoo reference. | account |
| ⏳ à relire | នៅទីនេះ អ្នកអាចកំណត់សេចក្តីយោងលំនាំដើមដែលនឹងបង្ហាញលើវិក្កយបត្រអតិថិជន បន្ទាប់ពីបញ្ជាក់ ដើម្បីជួយអតិថិជនយោងទៅវិក្កយបត្រនោះនៅពេលបង់ប្រាក់។ | You can set here the default communication that will appear on customer invoices, once validated, to help the customer to refer to that particular invoice when making the payment. | account |
| ⏳ à relire | អ្នកមាន | You have | account |
| ⏳ à relire | អ្នកហៀបនឹងប្តូរចំនួនខ្ទង់ទសភាគនៃតម្លៃទាំងអស់ក្នុងមូលដ្ឋានទិន្នន័យរបស់អ្នកជាអចិន្ត្រៃយ៍។ ការប្តូរនេះមិនអាចត្រឡប់វិញបានទេ បើគ្មានជំនួយបច្ចេកទេស។ | You're about to permanently change the decimals for all prices in your database. This change cannot be undone without technical support. | account |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ | ZIP | account |
| ⏳ à relire | ចន្លោះលេខកូដប្រៃសណីយ៍ | Zip Range | account |
| ⏳ à relire | ចន្លោះលេខកូដប្រៃសណីយ៍ ពី | Zip Range From | account |
| ⏳ à relire | ចន្លោះលេខកូដប្រៃសណីយ៍ ដល់ | Zip Range To | account |
| ⏳ à relire | [(សរុបបំណុលត្រូវទារ/សរុបចំណូល) * ចំនួនថ្ងៃចាប់តាំងពីវិក្កយបត្រដំបូង] សម្រាប់អតិថិជននេះ | [(Total Receivable/Total Revenue) * number of days since the first invoice] for this customer | account |
| ⏳ à relire | បើកដំណើរការរូបិយប័ណ្ណនៃវិក្កយបត្រទិញ | activate the currency of the bill | account |
| ⏳ à relire | បើកដំណើរការរូបិយប័ណ្ណនៃវិក្កយបត្រ | activate the currency of the invoice | account |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែល | alias | account |
| ⏳ à relire | ទាំងអស់ | all | account |
| ⏳ à relire | មិនត្រូវបានបង្ហាញក្នុងការមើលជាមុនទេ | are not shown in the preview | account |
| ⏳ à relire | ភ្ជាប់ទៅវិក្កយបត្រ | assign to invoice | account |
| ⏳ à relire | វិក្កយបត្រអេឡិចត្រូនិក និងអ៊ីមែល | e-Invoicing & Email | account |
| ⏳ à relire | ឧ. 30 ថ្ងៃ | e.g. 30 days | account |
| ⏳ à relire | ឧ. INV | e.g. INV | account |
| ⏳ à relire | ឧ. finance@example.com; accountant@example.com | e.g. finance@example.com; accountant@example.com | account |
| ⏳ à relire | ឧ. https://www.odoo.com | e.g. https://www.odoo.com | account |
| ⏳ à relire | ឧ. mycompany.com | e.g. mycompany.com | account |
| ⏳ à relire | ទីនេះ | here | account |
| ⏳ à relire | ក្នុង | in | account |
| ⏳ à relire | វិក្កយបត្រ | invoice(s) | account |
| ⏳ à relire | ដែលមានរាយខាងក្រោមសម្រាប់អតិថិជននេះ។ | listed below for this customer. | account |
| ⏳ à relire | ដែលមានរាយខាងក្រោមសម្រាប់អ្នកផ្គត់ផ្គង់នេះ។ | listed below for this vendor. | account |
| ⏳ à relire | នៃពន្ធ | of tax | account |
| ⏳ à relire | លើ | on | account |
| ⏳ à relire | ឥណទានមិនទាន់ទូទាត់ | outstanding credits | account |
| ⏳ à relire | ឥណពន្ធមិនទាន់ទូទាត់ | outstanding debits | account |
| ⏳ à relire | ក្រុមហ៊ុនមេ | the parent company | account |
| ⏳ à relire | ទៅ | to | account |
| ⏳ à relire | ដើម្បីបង្កើតពន្ធសម្រាប់ប្រទេសនេះ។ | to create the taxes for this country. | account |
| ⏳ à relire | សាកល្បងគំរូរបស់យើង | try our sample | account |
| ⏳ à relire | លេខទីតាំងសកល | Global Location Number | account_add_gln |
| ⏳ à relire | ដាក់/ឈប់ដាក់ជួរជាក្រុមតាមពន្ធ | (Un)Group lines by tax | account_edi_ubl_cii |
| ⏳ à relire | AE - អតប តាមយន្តការគិតបញ្ច្រាស | AE - Vat Reverse Charge | account_edi_ubl_cii |
| ⏳ à relire | ការផ្លាស់ប្តូរទិន្នន័យ AS2 | AS2 exchange | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អាល់បានី | Albania VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អង់ដូរ៉ា | Andorra VAT | account_edi_ubl_cii |
| ⏳ à relire | ABN អូស្ត្រាលី | Australia ABN | account_edi_ubl_cii |
| ⏳ à relire | UID អូទ្រីស | Austria UID | account_edi_ubl_cii |
| ⏳ à relire | VOKZ អូទ្រីស | Austria VOKZ | account_edi_ubl_cii |
| ⏳ à relire | B - អតប ដែលបានផ្ទេរ នៅប្រទេសអ៊ីតាលី | B - Transferred (VAT), In Italy | account_edi_ubl_cii |
| ⏳ à relire | លេខចុះបញ្ជីក្រុមហ៊ុន បែលហ្ស៊ិក | Belgian Company Registry | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប បែលហ្ស៊ិក | Belgian VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប បូស្នី និងហឺហ្ស៊ីហ្គូវីណា | Bosnia and Herzegovina VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ប៊ុលហ្គារី | Bulgaria VAT | account_edi_ubl_cii |
| ⏳ à relire | បណ្តាញបញ្ជីពាណិជ្ជកម្ម | Business Registers Network | account_edi_ubl_cii |
| ⏳ à relire | កូដសម្រាប់កំណត់អត្តសញ្ញាណចំណុចទទួល (Endpoint) សម្រាប់ BIS Billing 3.0 និងទម្រង់ដែលបង្កើតចេញពីវា។ មើលបញ្ជីនៅ https://docs.peppol.eu/poacc/billing/3.0/codelist/eas/ | Code used to identify the Endpoint for BIS Billing 3.0 and its derivatives. List available at https://docs.peppol.eu/poacc/billing/3.0/codelist/eas/ | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ក្រូអាស៊ី | Croatia VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស៊ីប | Cyprus VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប សាធារណរដ្ឋឆេក | Czech Republic VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ DUNS | DUNS Number | account_edi_ubl_cii |
| ⏳ à relire | CVR ដាណឺម៉ាក | Denmark CVR | account_edi_ubl_cii |
| ⏳ à relire | P ដាណឺម៉ាក | Denmark P | account_edi_ubl_cii |
| ⏳ à relire | SE ដាណឺម៉ាក | Denmark SE | account_edi_ubl_cii |
| ⏳ à relire | អគ្គនាយកដ្ឋាននៃគណៈកម្មការអឺរ៉ុប | Directorates of the European Commission | account_edi_ubl_cii |
| ⏳ à relire | E - លើកលែងពន្ធ | E - Exempt from Tax | account_edi_ubl_cii |
| ⏳ à relire | កូដទីតាំង EAN | EAN Location Code | account_edi_ubl_cii |
| ⏳ à relire | អ៊ីមែល | Electronic mail | account_edi_ubl_cii |
| ⏳ à relire | កូដក្រុមហ៊ុន អេស្តូនី | Estonia Company code | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អេស្តូនី | Estonia VAT | account_edi_ubl_cii |
| ⏳ à relire | ពិធីការផ្ទេរឯកសារ | File Transfer Protocol | account_edi_ubl_cii |
| ⏳ à relire | LY-tunnus ហ្វាំងឡង់ | Finland LY-tunnus | account_edi_ubl_cii |
| ⏳ à relire | កូដ OVT ហ្វាំងឡង់ | Finland OVT code | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ហ្វាំងឡង់ | Finland VAT | account_edi_ubl_cii |
| ⏳ à relire | អាសយដ្ឋានអេឡិចត្រូនិក FRCTC បារាំង | France FRCTC Electronic Address | account_edi_ubl_cii |
| ⏳ à relire | បញ្ជីនីតិបុគ្គល បារាំង | France Register of legal persons | account_edi_ubl_cii |
| ⏳ à relire | SIRENE បារាំង | France SIRENE | account_edi_ubl_cii |
| ⏳ à relire | SIRET បារាំង | France SIRET | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប បារាំង | France VAT | account_edi_ubl_cii |
| ⏳ à relire | G - ទំនិញនាំចេញ មិនគិត អតប | G - Free export item, VAT not charged | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់ GS1 | GS1 identification keys | account_edi_ubl_cii |
| ⏳ à relire | អាសយដ្ឋានអាជីវកម្មអេឡិចត្រូនិក អាល្លឺម៉ង់ | German Electronic Business Address | account_edi_ubl_cii |
| ⏳ à relire | Leitweg-ID អាល្លឺម៉ង់ | Germany Leitweg-ID | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អាល្លឺម៉ង់ | Germany VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ក្រិក | Greece VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ហុងគ្រី | Hungary VAT | account_edi_ubl_cii |
| ⏳ à relire | Kennitala អ៊ីស្លង់ | Iceland Kennitala | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អៀរឡង់ | Ireland VAT | account_edi_ubl_cii |
| ⏳ à relire | FTI អ៊ីតាលី | Italia FTI | account_edi_ubl_cii |
| ⏳ à relire | Partita IVA អ៊ីតាលី | Italia Partita IVA | account_edi_ubl_cii |
| ⏳ à relire | IIN ជប៉ុន | Japan IIN | account_edi_ubl_cii |
| ⏳ à relire | SST ជប៉ុន | Japan SST | account_edi_ubl_cii |
| ⏳ à relire | K - លើកលែង អតប សម្រាប់ការផ្គត់ផ្គង់ទំនិញ និងសេវាកម្មក្នុងតំបន់ EEA | K - VAT exempt for EEA intra-community supply of goods and services | account_edi_ubl_cii |
| ⏳ à relire | L - ពន្ធប្រយោលទូទៅនៃកោះកាណារី | L - Canary Islands general indirect tax | account_edi_ubl_cii |
| ⏳ à relire | លេខចុះបញ្ជីឯកភាព ឡាតវី | Latvia Unified registration number | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ឡាតវី | Latvia VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់នីតិបុគ្គល (LEI) | Legal Entity Identifier (LEI) | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប លិចតិនស្ដាញ | Liechtenstein VAT | account_edi_ubl_cii |
| ⏳ à relire | JAK លីទុយអានី | Lithuania JAK | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប លីទុយអានី | Lithuania VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប លុចសំបួ | Luxembourg VAT | account_edi_ubl_cii |
| ⏳ à relire | M - ពន្ធលើផលិតកម្ម សេវាកម្ម និងការនាំចូលនៅ Ceuta និង Melilla | M - Tax for production, services and importation in Ceuta and Melilla | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ម៉ាសេដ្វាន | Macedonia VAT | account_edi_ubl_cii |
| ⏳ à relire | ម៉ាឡេស៊ី | Malaysia | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ម៉ាល់ត៍ | Malta VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ម៉ូណាកូ | Monaco VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ម៉ុងតេណេហ្គ្រោ | Montenegro VAT | account_edi_ubl_cii |
| ⏳ à relire | KvK ហូឡង់ | Netherlands KvK | account_edi_ubl_cii |
| ⏳ à relire | OIN ហូឡង់ | Netherlands OIN | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ហូឡង់ | Netherlands VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ នីហ្សេរីយ៉ា | Nigeria Tax Identification | account_edi_ubl_cii |
| ⏳ à relire | Org.nr. ន័រវែស | Norway Org.nr. | account_edi_ubl_cii |
| ⏳ à relire | O - សេវាកម្មក្រៅវិសាលភាពពន្ធ | O - Services outside scope of tax | account_edi_ubl_cii |
| ⏳ à relire | O.F.T.P. (ពិធីការផ្ទេរឯកសារ ODETTE) | O.F.T.P. (ODETTE File Transfer Protocol) | account_edi_ubl_cii |
| ⏳ à relire | អាសយដ្ឋាន Peppol | Peppol Address | account_edi_ubl_cii |
| ⏳ à relire | ចំណុចទទួល Peppol | Peppol Endpoint | account_edi_ubl_cii |
| ⏳ à relire | អាសយដ្ឋានអេឡិចត្រូនិក Peppol (EAS) | Peppol e-address (EAS) | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ប៉ូឡូញ | Poland VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ព័រទុយហ្គាល់ | Portugal VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប រូម៉ានី | Romania VAT | account_edi_ubl_cii |
| ⏳ à relire | S - អត្រាស្តង់ដារ | S - Standard rate | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់វត្ថុ SECETI | SECETI Object Identifiers | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់វត្ថុ SIA | SIA Object Identifiers | account_edi_ubl_cii |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ SK (DIČ) | SK Tax identification number (DIČ) | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប សាន់ម៉ារីណូ | San Marino VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស៊ែប៊ី | Serbia VAT | account_edi_ubl_cii |
| ⏳ à relire | UEN សិង្ហបុរី | Singapore UEN | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស្លូវ៉ាគី | Slovakia VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស្លូវេនី | Slovenia VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប អេស្ប៉ាញ | Spain VAT | account_edi_ubl_cii |
| ⏳ à relire | Org.nr. ស៊ុយអែត | Sweden Org.nr. | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស៊ុយអែត | Sweden VAT | account_edi_ubl_cii |
| ⏳ à relire | UIDB ស្វីស | Swiss UIDB | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ស្វីស | Swiss VAT | account_edi_ubl_cii |
| ⏳ à relire | កូដប្រភេទពន្ធ | Tax Category Code | account_edi_ubl_cii |
| ⏳ à relire | កូដមូលហេតុលើកលែងពន្ធ | Tax Exemption Reason Code | account_edi_ubl_cii |
| ⏳ à relire | កូដប្រភេទ អតប ដែលប្រើសម្រាប់វិក្កយបត្រអេឡិចត្រូនិក។ | The VAT category code used for electronic invoicing purposes. | account_edi_ubl_cii |
| ⏳ à relire | មូលហេតុដែលចំនួនទឹកប្រាក់ត្រូវបានលើកលែង អតប ឬមូលហេតុដែលមិនគិត អតប ដែលប្រើសម្រាប់វិក្កយបត្រអេឡិចត្រូនិក។ | The reason why the amount is exempted from VAT or why no VAT is being charged, used for electronic invoicing purposes. | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប តួកគី | Turkey VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ អេមីរ៉ាតអារ៉ាប់រួម (TIN) | UAE Tax Identification Number (TIN) | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់ភាគី UBL.BE | UBL.BE party identifier | account_edi_ubl_cii |
| ⏳ à relire | EIN សហរដ្ឋអាមេរិក | USA EIN | account_edi_ubl_cii |
| ⏳ à relire | លេខសម្គាល់តែមួយគត់ដែលប្រើដោយ BIS Billing 3.0 និងទម្រង់ដែលបង្កើតចេញពីវា ហៅផងដែរថា 'Endpoint ID'។ | Unique identifier used by the BIS Billing 3.0 and its derivatives, also known as 'Endpoint ID'. | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប ចក្រភពអង់គ្លេស | United Kingdom VAT | account_edi_ubl_cii |
| ⏳ à relire | លេខ អតប វ៉ាទីកង់ | Vatican VAT | account_edi_ubl_cii |
| ⏳ à relire | អាសយដ្ឋាន X.400 សម្រាប់អត្ថបទសារ | X.400 address for mail text | account_edi_ubl_cii |
| ⏳ à relire | Z - ទំនិញអត្រាសូន្យ | Z - Zero rated goods | account_edi_ubl_cii |
| ⏳ à relire | តើអ្នកប្រាកដថាចង់លុបចោលប្រតិបត្តិការដែលបានអនុញ្ញាតឬ? សកម្មភាពនេះមិនអាចត្រឡប់វិញបានទេ។ | Are you sure you want to void the authorized transaction? This action can't be undone. | account_payment |
| ⏳ à relire | ប្រមូលប្រាក់ពីប្រតិបត្តិការ | Capture Transaction | account_payment |
| ⏳ à relire | បង្កើតតំណទូទាត់ | Generate a Payment Link | account_payment |
| ⏳ à relire | សូមចំណាំថា មានតែសញ្ញាសម្គាល់ពីអ្នកផ្តល់សេវាដែលអនុញ្ញាតឱ្យប្រមូលប្រាក់ប៉ុណ្ណោះ ដែលអាចប្រើបាន។ | Note that only tokens from providers allowing to capture the amount are available. | account_payment |
| ⏳ à relire | ទិន្នានុប្បវត្តិទូទាត់ | Payment Journal | account_payment |
| ⏳ à relire | អ្នកផ្តល់សេវាទូទាត់ | Payment Provider | account_payment |
| ⏳ à relire | អ្នកផ្តល់សេវាទូទាត់ | Payment Providers | account_payment |
| ⏳ à relire | ប្រតិបត្តិការទូទាត់ | Payment Transaction | account_payment |
| ⏳ à relire | ចំនួនការសងប្រាក់វិញ | Refunds Count | account_payment |
| ⏳ à relire | សញ្ញាសម្គាល់ទូទាត់ដែលបានរក្សាទុក | Saved Payment Token | account_payment |
| ⏳ à relire | ការទូទាត់ដើម | Source Payment | account_payment |
| ⏳ à relire | ទិន្នានុប្បវត្តិដែលប្រតិបត្តិការជោគជ័យត្រូវបានកត់ត្រាចូល។ | The journal in which the successful transactions are posted. | account_payment |
| ⏳ à relire | ការទូទាត់ដើមនៃការសងប្រាក់វិញដែលពាក់ព័ន្ធ | The source payment of related refund payments | account_payment |
| ⏳ à relire | ចំនួនប្រតិបត្តិការ | Transaction Count | account_payment |
| ⏳ à relire | លុបចោលប្រតិបត្តិការ | Void Transaction | account_payment |
| ⏳ à relire | ណែនាំសម្រាប់សុវត្ថិភាពបន្ថែម។ | Recommended for extra security. | auth_passkey |
| ⏳ à relire | កូនសោ Passkey សម្រាប់ផ្ទៀងផ្ទាត់ | Auth Passkey Key | auth_passkey |
| ⏳ à relire | ប្រើចុងក្រោយ៖ | Last used: | auth_passkey |
| ⏳ à relire | បានអញ្ជើញ | Invited | auth_signup |
| ⏳ à relire | ផ្ញើតំណកំណត់ពាក្យសម្ងាត់ឡើងវិញ | Send Password Reset | auth_signup |
| ⏳ à relire | ផ្ញើអ៊ីមែលអញ្ជើញ | Send an Invitation Email | auth_signup |
| ⏳ à relire | ក្រុមហ៊ុនរបស់អ្នក | YourCompany | auth_signup |
| ⏳ à relire | បានបើក | Enabled | auth_totp, payment |
| ⏳ à relire | បិទ | Disable | auth_totp |
| ⏳ à relire | បើក 2FA | Enable 2FA | auth_totp |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់ពីរជំហាន បានបិទ | Two-factor authentication Disabled | auth_totp |
| ⏳ à relire | ការផ្ទៀងផ្ទាត់ពីរជំហាន បានបើក | Two-factor authentication Enabled | auth_totp |
| ⏳ à relire | ឧ. 123456 | e.g. 123456 | auth_totp |
| ⏳ à relire | ។ | . | auth_totp_mail |
| ⏳ à relire | សូមពិចារណាផងដែរ | Consider also | auth_totp_mail |
| ⏳ à relire | ចុចដើម្បីបើក 2FA។ | Click to enable 2FA. | auth_totp_mail |
| ⏳ à relire | តម្រូវឱ្យប្រើការផ្ទៀងផ្ទាត់ពីរជំហានតាមអ៊ីមែល សម្រាប់បុគ្គលិក ឬសម្រាប់អ្នកប្រើទាំងអស់ (រួមទាំងអ្នកប្រើវិបផតថល) ប្រសិនបើពួកគេមិនបានបើកវិធីផ្ទៀងផ្ទាត់ពីរជំហានផ្សេងទៀត។ | Enforce the two-factor authentication by email for employees or for all users (including portal users) if they didn't enable any other two-factor authentication method. | auth_totp_mail |
| ⏳ à relire | អញ្ជើញឱ្យប្រើ 2FA | Invite to use 2FA | auth_totp_mail |
| ⏳ à relire | ការបើកការផ្ទៀងផ្ទាត់ពីរជំហាន | activating Two-factor Authentication | auth_totp_mail |
| ⏳ à relire | បាកូដ | Barcode | barcodes |
| ⏳ à relire | នាមវលីបាកូដ | Barcode Nomenclature | barcodes |
| ⏳ à relire | បាកូដ៖ %(barcode)s | Barcode: %(barcode)s | barcodes |
| ⏳ à relire | បញ្ចូលបាកូដ... | Enter a barcode... | barcodes |
| ⏳ à relire | សូមស្កេនម្តងទៀត! | Please, Scan again! | barcodes |
| ⏳ à relire | ចុចដើម្បីស្កេន | Tap to scan | barcodes |
| ⏳ à relire | ពាក្យបញ្ជាបាកូដមិនស្គាល់ | Unknown barcode command | barcodes |
| ⏳ à relire | បាកូដមិនត្រឹមត្រូវ៖ មិនអាចបំប្លែងជាកាលបរិច្ឆេទបានទេ | Invalid barcode: can't be formated as date | barcodes_gs1_nomenclature |
| ⏳ à relire | បាកូដមិនត្រឹមត្រូវ៖ លេខផ្ទៀងផ្ទាត់មិនត្រឹមត្រូវ | Invalid barcode: the check digit is incorrect | barcodes_gs1_nomenclature |
| ⏳ à relire | បាកូដនេះមិនអាចអានដោយច្បាប់បាកូដណាមួយបានទេ។ | This barcode can't be parsed by any barcode rules. | barcodes_gs1_nomenclature |
| ⏳ à relire | បាកូដនេះមិនអាចអានបានដោយផ្នែក ឬទាំងស្រុងទេ។ | This barcode can't be partially or fully parsed. | barcodes_gs1_nomenclature |
| ⏳ à relire | (ដូចគ្នាត្រង់ | (Same | base |
| ⏳ à relire | ) និង | ) and | base |
| ⏳ à relire | អសកម្ម | inactive | base |
| ⏳ à relire | ប្តូរពាក្យសម្ងាត់ ប្តូរ បើមានគេដឹង។ | Change Password Update if compromised. | base |
| ⏳ à relire | ពិនិត្យថាជារបស់អ្នក។ | Check if they are yours. | base |
| ⏳ à relire | ភ្ជាប់សេវាខាងក្រៅ។ | Connect external services. | base |
| ⏳ à relire | ទំនាក់ទំនងដែលភ្ជាប់នឹងអ្នកប្រើនេះ នៅតែសកម្ម | The contact linked to this user is still active | base |
| ⏳ à relire | កូនសោ API | API Keys | base |
| ⏳ à relire | សិទ្ធិចូលប្រើ | Access Rights | base |
| ⏳ à relire | បន្ថែមកូនសោ API | Add API Key | base |
| ⏳ à relire | បន្ថែមភាសា | Add a language | base |
| ⏳ à relire | ប្រភេទអាសយដ្ឋាន | Address Type | base |
| ⏳ à relire | ការពិពណ៌នាប្រភេទអាសយដ្ឋាន | Address Type Description | base |
| ⏳ à relire | នៅក្រោយចំនួនទឹកប្រាក់ | After Amount | base |
| ⏳ à relire | អ៊ីមែល និងឯកសារទាំងអស់ដែលផ្ញើទៅទំនាក់ទំនងនេះ នឹងត្រូវបកប្រែជាភាសានេះ។ | All the emails and documents sent to this contact will be translated in this language. | base |
| ⏳ à relire | កម្មវិធី | Apps | base |
| ⏳ à relire | ទុកក្នុងបណ្ណសារ | Archive | base |
| ⏳ à relire | ឈ្មោះអ្នកបង្កើត | Author Name | base |
| ⏳ à relire | រូបតំណាង 128 | Avatar 128 | base |
| ⏳ à relire | នៅមុខចំនួនទឹកប្រាក់ | Before Amount | base |
| ⏳ à relire | ប្រតិទិន | Calendar | base |
| ⏳ à relire | ប្រភេទ | Categories | base |
| ⏳ à relire | ធីកប្រសិនបើទំនាក់ទំនងនេះជាក្រុមហ៊ុន បើមិនដូច្នោះទេ គឺជាបុគ្គល។ | Check if the contact is a company, otherwise it is a person | base |
| ⏳ à relire | ពណ៌ | Color | base |
| ⏳ à relire | លេខពណ៌ | Color Index | base |
| ⏳ à relire | លេខចុះបញ្ជីក្រុមហ៊ុន | Company ID | base |
| ⏳ à relire | ស្លាកលេខចុះបញ្ជីក្រុមហ៊ុន | Company ID Label | base |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន... | Company Name... | base |
| ⏳ à relire | អត្រាក្រុមហ៊ុន | Company Rate | base |
| ⏳ à relire | ប្រភេទក្រុមហ៊ុន | Company Type | base |
| ⏳ à relire | ឈ្មោះពេញ | Complete Name | base |
| ⏳ à relire | កុំព្យូទ័រ | Computer | base |
| ⏳ à relire | ទំនាក់ទំនង / អាសយដ្ឋាន | Contact / Address | base |
| ⏳ à relire | រូបភាពទំនាក់ទំនង | Contact image | base |
| ⏳ à relire | មានការទិញក្នុងកម្មវិធី | Contains In-App Purchases | base |
| ⏳ à relire | ម៉ឺនុយដែលបានបង្កើត | Created Menus | base |
| ⏳ à relire | ទិដ្ឋភាពដែលបានបង្កើត | Created Views | base |
| ⏳ à relire | លេខកូដរូបិយប័ណ្ណ (ISO 4217) | Currency Code (ISO 4217) | base |
| ⏳ à relire | អត្រាប្តូរប្រាក់ | Currency Rates | base |
| ⏳ à relire | ឯកតារងរូបិយប័ណ្ណ | Currency Subunit | base |
| ⏳ à relire | ឯកតារូបិយប័ណ្ណ | Currency Unit | base |
| ⏳ à relire | និមិត្តសញ្ញារូបិយប័ណ្ណ ប្រើពេលបោះពុម្ពចំនួនទឹកប្រាក់។ | Currency sign, to be used when printing amounts. | base |
| ⏳ à relire | ឧបករណ៍បច្ចុប្បន្ន | Current Device | base |
| ⏳ à relire | អត្រាបច្ចុប្បន្ន | Current Rate | base |
| ⏳ à relire | ក្រុមហ៊ុនលំនាំដើម | Default Company | base |
| ⏳ à relire | របាយការណ៍ដែលបានកំណត់ | Defined Reports | base |
| ⏳ à relire | ភាពអាស្រ័យ | Dependencies | base |
| ⏳ à relire | ការពិពណ៌នា HTML | Description HTML | base |
| ⏳ à relire | កំណត់ថាត្រូវដាក់និមិត្តសញ្ញារូបិយប័ណ្ណនៅក្រោយ ឬនៅមុខចំនួនទឹកប្រាក់។ | Determines where the currency symbol should be placed after or before the amount. | base |
| ⏳ à relire | ប្រភេទឧបករណ៍ | Device Type | base |
| ⏳ à relire | ឧបករណ៍ | Devices | base |
| ⏳ à relire | ហត្ថលេខាអ៊ីមែល | Email Signature | base |
| ⏳ à relire | ការដកចេញ | Exclusions | base |
| ⏳ à relire | ផុតកំណត់នៅ៖ | Expires on: | base |
| ⏳ à relire | អ្នកប្រើខាងក្រៅ | External user | base |
| ⏳ à relire | បន្ថែម | Extra | base |
| ⏳ à relire | ទង់ | Flag | base |
| ⏳ à relire | ព័ត៌មានទូទៅ | General Information | base |
| ⏳ à relire | រយៈទទឹង | Geo Latitude | base |
| ⏳ à relire | រយៈបណ្តោយ | Geo Longitude | base |
| ⏳ à relire | ឈ្មោះក្រុម | Group Name | base |
| ⏳ à relire | ក្រុម | Groups | base |
| ⏳ à relire | ក្រុមដែលបានកំណត់ឱ្យអ្នកប្រើដោយផ្ទាល់ | Groups explicitly assigned to the user | base |
| ⏳ à relire | ក្រុមដែលអនុវត្តចំពោះអ្នកប្រើបច្ចុប្បន្ន | Groups that apply to the current user | base |
| ⏳ à relire | អាសយដ្ឋាន IP | IP Address | base |
| ⏳ à relire | URL រូបតំណាង | Icon URL | base |
| ⏳ à relire | រូបភាព | Image | base |
| ⏳ à relire | វិស័យ | Industry | base |
| ⏳ à relire | បានដំឡើង | Installed | base |
| ⏳ à relire | មុខងារដែលបានដំឡើង | Installed Features | base |
| ⏳ à relire | កំណត់ចំណាំផ្ទៃក្នុង... | Internal notes... | base |
| ⏳ à relire | អត្រាក្រុមហ៊ុនបញ្ច្រាស | Inverse Company Rate | base |
| ⏳ à relire | អត្រាបញ្ច្រាស | Inverse Rate | base |
| ⏳ à relire | ជាក្រុមហ៊ុន | Is a Company | base |
| ⏳ à relire | មុខតំណែង | Job title | base |
| ⏳ à relire | ភាសា | Languages | base |
| ⏳ à relire | សកម្មភាពចុងក្រោយ | Last Activity | base |
| ⏳ à relire | បច្ចុប្បន្នភាពចុងក្រោយ | Last Update | base |
| ⏳ à relire | បច្ចុប្បន្នភាពចុងក្រោយ៖ | Last update: | base |
| ⏳ à relire | កំណែចុងក្រោយ | Latest Version | base |
| ⏳ à relire | ឈ្មោះចូល | Login | base |
| ⏳ à relire | កម្មវិធីសំខាន់ៗ | Main Apps | base |
| ⏳ à relire | ផ្សេងៗ | Misc | base |
| ⏳ à relire | ទូរស័ព្ទដៃ | Mobile | base |
| ⏳ à relire | ព័ត៌មានម៉ូឌុល | Module Info | base |
| ⏳ à relire | ឈ្មោះម៉ូឌុល | Module Name | base |
| ⏳ à relire | រកមិនឃើញម៉ូឌុលទេ! | No module found! | base |
| ⏳ à relire | មិនទាន់ដំឡើង | Not Installed | base |
| ⏳ à relire | ម៉ូឌុល Odoo Enterprise | Odoo Enterprise Module | base |
| ⏳ à relire | ម៉ាស៊ីនមេផ្ញើអ៊ីមែល | Outgoing Mail Server | base, mail |
| ⏳ à relire | ដៃគូដែលមានលេខចុះបញ្ជីក្រុមហ៊ុនដូចគ្នា | Partner with same Company Registry | base |
| ⏳ à relire | ដៃគូដែលមានលេខអត្តសញ្ញាណកម្មសារពើពន្ធដូចគ្នា | Partner with same Tax ID | base |
| ⏳ à relire | ទិន្នន័យដៃគូដែលពាក់ព័ន្ធនឹងអ្នកប្រើ | Partner-related data of the user | base |
| ⏳ à relire | បុគ្គល | Person | base |
| ⏳ à relire | បុគ្គល | Persons | base |
| ⏳ à relire | អាចស្ទួនគ្នា៖ | Potential duplicates: | base |
| ⏳ à relire | ការកំណត់ផ្ទាល់ខ្លួន | Preferences | base |
| ⏳ à relire | ភាពសុក្រឹតនៃតម្លៃ | Price Accuracy | base |
| ⏳ à relire | លក្ខណៈសម្បត្តិ | Properties | base |
| ⏳ à relire | អត្រា (អត្ថបទ) | Rate String | base |
| ⏳ à relire | អត្រា | Rates | base |
| ⏳ à relire | ច្បាប់កំណត់ត្រា | Record Rules | base |
| ⏳ à relire | ក្រុមហ៊ុនពាក់ព័ន្ធ | Related Company | base |
| ⏳ à relire | ដៃគូពាក់ព័ន្ធ | Related Partner | base |
| ⏳ à relire | តួនាទី | Role | base |
| ⏳ à relire | តួនាទី | Roles | base |
| ⏳ à relire | ការលក់ និងការទិញ | Sales & Purchase | base |
| ⏳ à relire | វិសាលភាព៖ | Scope: | base |
| ⏳ à relire | ស្វែងរកដៃគូ | Search Partner | base |
| ⏳ à relire | ស្វែងរកម៉ូឌុល | Search modules | base |
| ⏳ à relire | បង្ហាញអត្រាប្តូរប្រាក់ | Show Currency Rates | base |
| ⏳ à relire | បង្ហាញរូបិយប័ណ្ណសកម្ម | Show active currencies | base |
| ⏳ à relire | បង្ហាញរូបិយប័ណ្ណអសកម្ម | Show inactive currencies | base |
| ⏳ à relire | ស្ថិតិ | Stats | base |
| ⏳ à relire | សេចក្តីសង្ខេប | Summary | base |
| ⏳ à relire | និមិត្តសញ្ញា | Symbol | base |
| ⏳ à relire | ទីតាំងនិមិត្តសញ្ញា | Symbol Position | base |
| ⏳ à relire | ស្លាក | Tag | base |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ | Tax ID | base |
| ⏳ à relire | ស្លាកលេខអត្តសញ្ញាណកម្មសារពើពន្ធ | Tax ID Label | base |
| ⏳ à relire | ទិន្នន័យបច្ចេកទេស | Technical Data | base |
| ⏳ à relire | ឈ្មោះបច្ចេកទេស | Technical Name | base |
| ⏳ à relire | អត្រាបច្ចេកទេស | Technical Rate | base |
| ⏳ à relire | ឯកសារណែនាំបច្ចេកទេស | Technical guide | base |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ។ តម្លៃនៅទីនេះនឹងត្រូវផ្ទៀងផ្ទាត់តាមទម្រង់របស់ប្រទេស។ អ្នកអាចប្រើ '/' ដើម្បីបញ្ជាក់ថាដៃគូនេះមិនជាប់ពន្ធ។ | The Tax Identification Number. Values here will be validated based on the country format. You can use '/' to indicate that the partner is not subject to tax. | base |
| ⏳ à relire | រូបិយប័ណ្ណដែលមានអត្រា 1 ធៀបនឹងអត្រារបស់រូបិយប័ណ្ណនេះ។ | The currency of rate 1 to the rate of the currency. | base |
| ⏳ à relire | ក្រុមហ៊ុនលំនាំដើមរបស់អ្នកប្រើនេះ។ | The default company for this user. | base |
| ⏳ à relire | អ្នកប្រើផ្ទៃក្នុងដែលទទួលខុសត្រូវលើទំនាក់ទំនងនេះ។ | The internal user in charge of this contact. | base |
| ⏳ à relire | អត្រារបស់រូបិយប័ណ្ណនេះធៀបនឹងរូបិយប័ណ្ណដែលមានអត្រា 1 | The rate of the currency to the currency of rate 1 | base |
| ⏳ à relire | អត្រារបស់រូបិយប័ណ្ណនេះធៀបនឹងរូបិយប័ណ្ណដែលមានអត្រា 1។ | The rate of the currency to the currency of rate 1. | base |
| ⏳ à relire | លេខចុះបញ្ជីរបស់ក្រុមហ៊ុន។ ប្រើវាប្រសិនបើខុសពីលេខអត្តសញ្ញាណកម្មសារពើពន្ធ។ លេខនេះត្រូវតែមិនស្ទួនក្នុងចំណោមដៃគូទាំងអស់នៃប្រទេសតែមួយ។ | The registry number of the company. Use it if it is different from the Tax ID. It must be unique across all partners of a same country | base |
| ⏳ à relire | ហាងរចនាប័ទ្ម | Theme Store | base |
| ⏳ à relire | កម្មវិធីភាគីទីបី | Third-Party Apps | base |
| ⏳ à relire | នេះជារូបិយប័ណ្ណរបស់ក្រុមហ៊ុនអ្នក។ | This is your company's currency. | base |
| ⏳ à relire | ល្វែងម៉ោង | Timezone | base |
| ⏳ à relire | ត្រូវធ្វើ | To Do | base |
| ⏳ à relire | ការបកប្រែ | Translations | base |
| ⏳ à relire | មិនអាចដំឡើងបាន | Uninstallable | base |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាព | Upgrade | base |
| ⏳ à relire | ប្រើបាកូដដើម្បីសម្គាល់ទំនាក់ទំនងនេះ។ | Use a barcode to identify this contact. | base |
| ⏳ à relire | ប្រើដើម្បីចូលប្រព័ន្ធ | Used to log into the system | base |
| ⏳ à relire | អ្នកប្រើ | User | base |
| ⏳ à relire | ឧបករណ៍របស់អ្នកប្រើ | User devices | base |
| ⏳ à relire | អ្នកប្រើ និងក្រុមហ៊ុន | Users & Companies | base |
| ⏳ à relire | តំណវែបសាយ | Website Link | base |
| ⏳ à relire | ពេលបោះពុម្ពឯកសារ និងនាំចេញ/នាំចូលទិន្នន័យ ម៉ោងត្រូវបានគណនាតាមល្វែងម៉ោងនេះ។ ប្រសិនបើមិនបានកំណត់ល្វែងម៉ោងទេ ប្រព័ន្ធប្រើ UTC (ម៉ោងសកលសម្របសម្រួល)។ នៅកន្លែងផ្សេងទៀត ម៉ោងត្រូវបានគណនាតាមគម្លាតម៉ោងនៃកម្មវិធីរុករករបស់អ្នក។ | When printing documents and exporting/importing data, time values are computed according to this timezone. If the timezone is not set, UTC (Coordinated Universal Time) is used. Anywhere else, time values are computed according to the time offset of your web client. | base |
| ⏳ à relire | អ្នកអាចទុកទំនាក់ទំនងនេះក្នុងបណ្ណសារ | You can archive the contact | base |
| ⏳ à relire | សូមសាកល្បងលក្ខខណ្ឌស្វែងរកផ្សេងទៀត។ | You should try other search criteria. | base |
| ⏳ à relire | ឧ. "B2B", "VIP", "ប្រឹក្សា", ... | e.g. "B2B", "VIP", "Consulting", ... | base |
| ⏳ à relire | ឧ. សុខ ដារ៉ា | e.g. Brandon Freeman | base |
| ⏳ à relire | ឧ. សុខ ដារា | e.g. John Doe | base |
| ⏳ à relire | ឧ. ឱសថស្ថាន សុខភាព | e.g. Lumber Inc | base |
| ⏳ à relire | ឧ. នាយកផ្នែកលក់ | e.g. Sales Director | base |
| ⏳ à relire | គណនាទីតាំងភូមិសាស្ត្រ | Compute Localization | base_geolocalize |
| ⏳ à relire | គណនាតាមអាសយដ្ឋាន | Compute based on address | base_geolocalize |
| ⏳ à relire | ទីតាំងភូមិសាស្ត្រ | Geo Location | base_geolocalize |
| ⏳ à relire | ទីតាំងភូមិសាស្ត្រ | Geolocation | base_geolocalize |
| ⏳ à relire | កាលបរិច្ឆេទកំណត់ទីតាំងភូមិសាស្ត្រ | Geolocation Date | base_geolocalize |
| ⏳ à relire | រយៈទទឹង៖ | Lat : | base_geolocalize |
| ⏳ à relire | រយៈបណ្តោយ៖ | Long: | base_geolocalize |
| ⏳ à relire | ការចាត់តាំងដៃគូ | Partner Assignment | base_geolocalize |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពទីតាំងភូមិសាស្ត្រ | Refresh Localization | base_geolocalize |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពនៅ៖ | Updated on: | base_geolocalize |
| ⏳ à relire | បានជ្រើសរើសឯកសារ %(number)s | %(number)s file(s) selected | base_import |
| ⏳ à relire | %s នៅច្រើនជួរ | %s at multiple rows | base_import |
| ⏳ à relire | បាននាំចូលកំណត់ត្រា %s ដោយជោគជ័យ | %s records successfully imported | base_import |
| ⏳ à relire | រកឃើញតែជួរឈរមួយក្នុងឯកសារ ដែលជាធម្មតាមានន័យថាសញ្ញាបំបែកមិនត្រឹមត្រូវ។ | A single column was found in the file, this often means the file separator is incorrect. | base_import |
| ⏳ à relire | វាលបន្ថែម | Additional Fields | base_import |
| ⏳ à relire | កម្រិតខ្ពស់ | Advanced | base_import |
| ⏳ à relire | បន្ទាប់ពីនាំចូលបាច់នីមួយៗ រយៈពេលរង់ចាំនេះត្រូវបានអនុវត្ត ដើម្បីកុំឱ្យមានការហៅច្រើនពេក | After each batch import, this delay is applied to avoid unthrottled calls | base_import |
| ⏳ à relire | អនុញ្ញាតឱ្យផ្គូផ្គងជាមួយវាលរង | Allow matching with subfields | base_import |
| ⏳ à relire | មានបញ្ហាមិនស្គាល់កើតឡើងពេលនាំចូល (ប្រហែលជាដាច់ការតភ្ជាប់ ឬលើសដែនកំណត់ទិន្នន័យ ឬអង្គចងចាំ)។ សូមព្យាយាមម្តងទៀត ក្នុងករណីបញ្ហានេះកើតឡើងតែមួយភ្លែត។ ប្រសិនបើបញ្ហានៅតែកើតឡើង សូមបំបែកឯកសារជាច្រើនផ្នែក ជំនួសឱ្យការនាំចូលទាំងអស់ក្នុងពេលតែមួយ។ | An unknown issue occurred during import (possibly lost connection, data limit exceeded or memory limits exceeded). Please retry in case the issue is transient. If the issue still occurs, try to split the file rather than import it at once. | base_import |
| ⏳ à relire | បាច់ | Batch | base_import |
| ⏳ à relire | នាំចូលជាបាច់ | Batch Import | base_import |
| ⏳ à relire | ដែនកំណត់បាច់ | Batch limit | base_import |
| ⏳ à relire | ប៉ុន្តែ អ្នកក៏អាចប្រើឯកសារ .csv បានដែរ | But, you can also use .csv files | base_import |
| ⏳ à relire | ចុច 'បន្ត' ដើម្បីបន្តការនាំចូល ដោយចាប់ផ្តើមពីជួរទី %s។ | Click 'Resume' to proceed with the import, resuming at line %s. | base_import |
| ⏳ à relire | មតិយោបល់ | Comments | base_import |
| ⏳ à relire | បង្កើតតម្លៃថ្មី | Create new values | base_import |
| ⏳ à relire | ទិន្នន័យដែលត្រូវនាំចូល | Data to import | base_import |
| ⏳ à relire | ទម្រង់កាលបរិច្ឆេទ៖ | Date Format: | base_import |
| ⏳ à relire | ទម្រង់កាលបរិច្ឆេទ និងម៉ោង៖ | Datetime Format: | base_import |
| ⏳ à relire | សញ្ញាបំបែកទសភាគ៖ | Decimals Separator: | base_import |
| ⏳ à relire | កំណត់ចំនួនមេកាបៃអតិបរមាដែលអាចនាំចូលក្នុងបាច់នីមួយៗ | Defines how many megabytes can be imported in each batch import | base_import |
| ⏳ à relire | រយៈពេលរង់ចាំក្រោយបាច់នីមួយៗ | Delay after each batch | base_import |
| ⏳ à relire | សញ្ញាចុច | Dot | base_import |
| ⏳ à relire | ទម្លាក់ ឬផ្ទុកឡើងឯកសារដើម្បីនាំចូល | Drop or upload a file to import | base_import |
| ⏳ à relire | ការអ៊ិនកូដ៖ | Encoding: | base_import |
| ⏳ à relire | កំហុសនៅជួរទី %(row)s៖ "%(error)s" | Error at row %(row)s: "%(error)s" | base_import |
| ⏳ à relire | ពេលវេលានៅសល់ប្រហាក់ប្រហែល៖ | Estimated time left: | base_import |
| ⏳ à relire | អ្វីៗទាំងអស់ហាក់ដូចជាត្រឹមត្រូវ។ | Everything seems valid. | base_import |
| ⏳ à relire | យើងណែនាំឱ្យប្រើឯកសារ Excel ព្រោះទម្រង់ត្រូវបានរៀបចំដោយស្វ័យប្រវត្តិ។ | Excel files are recommended as formatting is automatic. | base_import |
| ⏳ à relire | ជួរឈរក្នុងឯកសារ | File Column | base_import |
| ⏳ à relire | ឯកសារដែលត្រូវនាំចូល | Files to import | base_import |
| ⏳ à relire | កំពុងបញ្ចប់បាច់បច្ចុប្បន្ន មុនពេលបញ្ឈប់... | Finalizing current batch before interrupting... | base_import |
| ⏳ à relire | សម្រាប់ឯកសារ CSV អ្នកប្រហែលជាត្រូវជ្រើសរើសសញ្ញាបំបែកឱ្យត្រឹមត្រូវ។ | For CSV files, you may need to select the correct separator. | base_import |
| ⏳ à relire | ទម្រង់ | Formatting | base_import |
| ⏳ à relire | ទៅកាន់សំណួរញឹកញាប់អំពីការនាំចូល | Go to Import FAQ | base_import |
| ⏳ à relire | ជំនួយ | Help | base_import |
| ⏳ à relire | នេះជាផ្នែកដើមនៃឯកសារដែលយើងមិនអាចនាំចូលបាន៖ | Here is the start of the file we could not import: | base_import |
| ⏳ à relire | ប្រសិនបើឯកសារមាន ឈ្មោះជួរឈរ Odoo អាចព្យាយាមរកដោយស្វ័យប្រវត្តិនូវ វាលដែលត្រូវនឹងជួរឈរនីមួយៗ។ វាធ្វើឱ្យការនាំចូល ងាយស្រួលជាងមុន ជាពិសេសពេលឯកសារមានជួរឈរច្រើន។ | If the file contains the column names, Odoo can try auto-detecting the field corresponding to the column. This makes imports simpler especially when the file has many columns. | base_import |
| ⏳ à relire | ប្រសិនបើម៉ូដែលប្រើប្រព័ន្ធសារ ការតាមដានប្រវត្តិនឹងចុះឈ្មោះអ្នកតាមដាន និងផ្ញើការជូនដំណឹងពេលនាំចូល ប៉ុន្តែធ្វើឱ្យការនាំចូលយឺតជាងមុន។ | If the model uses openchatter, history tracking will set up subscriptions and send notifications during the import, but lead to a slower import. | base_import |
| ⏳ à relire | នាំចូល | Import | base_import |
| ⏳ à relire | សំណួរញឹកញាប់អំពីការនាំចូល | Import FAQ | base_import |
| ⏳ à relire | នាំចូលឯកសារ | Import a File | base_import |
| ⏳ à relire | ការមើលជាមុនការនាំចូលបរាជ័យដោយសារ៖ " | Import preview failed due to: " | base_import |
| ⏳ à relire | នាំចូលកំណត់ត្រា | Import records | base_import |
| ⏳ à relire | កំណត់ត្រាដែលបាននាំចូល | Imported records | base_import |
| ⏳ à relire | កំពុងនាំចូល | Importing | base_import |
| ⏳ à relire | ផ្ទុកឯកសារទិន្នន័យ | Load Data File | base_import |
| ⏳ à relire | កំពុងផ្ទុកឯកសារ... | Loading file... | base_import |
| ⏳ à relire | កំពុងផ្ទុក... | Loading... | base_import |
| ⏳ à relire | ទំហំអតិបរមាក្នុងមួយបាច់ | Max size per batch | base_import |
| ⏳ à relire | មានកំហុសច្រើនកើតឡើង | Multiple errors occurred | base_import |
| ⏳ à relire | ត្រូវការជំនួយ? | Need Help? | base_import |
| ⏳ à relire | គ្មានសញ្ញាបំបែក | No Separator | base_import |
| ⏳ à relire | មិនទាន់ជ្រើសរើសឯកសារ | No file selected | base_import |
| ⏳ à relire | រកមិនឃើញកំណត់ត្រាដែលត្រូវនឹងឈ្មោះខាងក្រោម | No matching records found for the following name | base_import |
| ⏳ à relire | វាល Odoo | Odoo Field | base_import |
| ⏳ à relire | សូមផ្ទុកឡើងតែឯកសារមួយ។ | Please upload a single file. | base_import |
| ⏳ à relire | សូមផ្ទុកឡើងឯកសារ Excel (.xls ឬ .xlsx) ឬ .csv ដើម្បីនាំចូល។ | Please upload an Excel (.xls or .xlsx) or .csv file to import. | base_import |
| ⏳ à relire | រារាំងការនាំចូល | Prevent import | base_import |
| ⏳ à relire | របារវឌ្ឍនភាព | Progress bar | base_import |
| ⏳ à relire | នាំចូលម្តងទៀត | Reimport | base_import |
| ⏳ à relire | វាលទំនាក់ទំនង | Relation Fields | base_import |
| ⏳ à relire | ប្រវត្តិរូបសង្ខេប | Resume | base_import |
| ⏳ à relire | ស្វែងរកវាល... | Search a field... | base_import |
| ⏳ à relire | មើលតម្លៃដែលអាចប្រើបាន | See possible values | base_import |
| ⏳ à relire | សន្លឹកដែលបានជ្រើសរើស៖ | Selected Sheet: | base_import |
| ⏳ à relire | សញ្ញាបំបែក៖ | Separator: | base_import |
| ⏳ à relire | កំណត់ជា៖ %s | Set to: %s | base_import |
| ⏳ à relire | កំណត់ជា៖ មិនពិត | Set to: False | base_import |
| ⏳ à relire | កំណត់ជា៖ ពិត | Set to: True | base_import |
| ⏳ à relire | កំណត់តម្លៃជាទទេ | Set value as empty | base_import |
| ⏳ à relire | សន្លឹក៖ | Sheet: | base_import |
| ⏳ à relire | រំលងកំណត់ត្រា | Skip record | base_import |
| ⏳ à relire | ដកឃ្លា | Space | base_import |
| ⏳ à relire | វាលស្តង់ដារ | Standard Fields | base_import |
| ⏳ à relire | ចាប់ផ្តើមពីជួរទី | Start at line | base_import |
| ⏳ à relire | បញ្ឈប់ការនាំចូល | Stop Import | base_import |
| ⏳ à relire | វាលដែលបានណែនាំ | Suggested Fields | base_import |
| ⏳ à relire | សញ្ញា Tab | Tab | base_import |
| ⏳ à relire | កំពុងសាកល្បង | Testing | base_import |
| ⏳ à relire | សញ្ញាព័ទ្ធអត្ថបទ៖ | Text Delimiter: | base_import |
| ⏳ à relire | ឯកសារមានកំហុសដែលរារាំង (មើលខាងក្រោម) | The file contains blocking errors (see below) | base_import |
| ⏳ à relire | ឯកសារនឹងត្រូវនាំចូលជាបាច់ៗ | The file will be imported by batches | base_import |
| ⏳ à relire | ជួរឈរនេះនឹងត្រូវភ្ជាប់បញ្ចូលក្នុងវាល | This column will be concatenated in field | base_import |
| ⏳ à relire | សញ្ញាបំបែកខ្ទង់ពាន់៖ | Thousands Separator: | base_import |
| ⏳ à relire | ដើម្បីនាំចូលតម្លៃច្រើន សូមបំបែកវាដោយសញ្ញាក្បៀស។ | To import multiple values, separate them by a comma. | base_import |
| ⏳ à relire | ដើម្បីនាំចូល សូមជ្រើសរើសវាល... | To import, select a field... | base_import |
| ⏳ à relire | តាមដានប្រវត្តិពេលនាំចូល | Track history during import | base_import |
| ⏳ à relire | គ្មានចំណងជើង | Untitled | base_import |
| ⏳ à relire | ផ្ទុកឡើងឯកសារទិន្នន័យ | Upload Data File | base_import |
| ⏳ à relire | ផ្ទុកឡើងឯកសាររបស់អ្នក | Upload your files | base_import |
| ⏳ à relire | ប្រើ HH សម្រាប់ម៉ោងក្នុងប្រព័ន្ធ 24 ម៉ោង ប្រើ II រួមជាមួយ 'p' សម្រាប់ប្រព័ន្ធ 12 ម៉ោង។ អ្នកអាចប្រើទម្រង់ផ្ទាល់ខ្លួន បន្ថែមលើទម្រង់ដែលបានណែនាំ។ ទុកទទេដើម្បីឱ្យ Odoo ទាយទម្រង់ដោយខ្លួនឯង (ណែនាំ) | Use HH for hours in a 24h system, use II in conjonction with 'p' for a 12h system. You can use a custom format in addition to the suggestions provided. Leave empty to let Odoo guess the format (recommended) | base_import |
| ⏳ à relire | ប្រើ YYYY សម្រាប់ឆ្នាំ MM សម្រាប់ខែ និង DD សម្រាប់ថ្ងៃ។ ដាក់សញ្ញាបំបែកដូចជា សញ្ញាចុច សញ្ញា / ឬសញ្ញា -។ អ្នកអាចប្រើទម្រង់ផ្ទាល់ខ្លួន បន្ថែមលើទម្រង់ដែលបានណែនាំ។ ទុកទទេដើម្បីឱ្យ Odoo ទាយទម្រង់ដោយខ្លួនឯង (ណែនាំ) | Use YYYY to represent the year, MM for the month and DD for the day. Include separators such as a dot, forward slash or dash. You can use a custom format in addition to the suggestions provided. Leave empty to let Odoo guess the format (recommended) | base_import |
| ⏳ à relire | ប្រើជួរទីមួយជាក្បាលតារាង | Use first row as header | base_import |
| ⏳ à relire | ប្រយ័ត្ន៖ រំលងជួរស្លាក ជួរទទេ និងជួរដែលមានតែក្រឡាទទេ | Warning: ignores the labels line, empty lines and lines composed only of empty cells | base_import |
| ⏳ à relire | ពេលតម្លៃមិនអាចផ្គូផ្គងបាន៖ | When a value cannot be matched: | base_import |
| ⏳ à relire | អ្នកអាចសាកល្បង ឬផ្ទុកឯកសាររបស់អ្នកឡើងវិញ មុនពេលបន្តការនាំចូល។ | You can test or reload your file before resuming the import. | base_import |
| ⏳ à relire | នៅច្រើនជួរ | at multiple rows | base_import |
| ⏳ à relire | នៅជួរទី | at row | base_import |
| ⏳ à relire | ក្នុងវាល | in field | base_import |
| ⏳ à relire | នាទី | minutes | base_import |
| ⏳ à relire | ទៀត | more | base_import |
| ⏳ à relire | ក្នុងចំណោម | out of | base_import |
| ⏳ à relire | វិនាទី | seconds | base_import |
| ⏳ à relire | ឧស្សាហកម្ម | Industries | base_import_module |
| ⏳ à relire | ដំឡើង | Install | base_import_module |
| ⏳ à relire | ប្រភេទម៉ូឌុល | Module Type | base_import_module |
| ⏳ à relire | កម្មវិធីផ្លូវការ | Official Apps | base_import_module |
| ⏳ à relire | ស្នើសុំសិទ្ធិចូលប្រើ | Request Access | base_install_request |
| ⏳ à relire | ទំនាក់ទំនង | Contacts | base_setup, hr |
| ⏳ à relire | ការភ្ជាប់ប្រព័ន្ធ | Integrations | base_setup |
| ⏳ à relire | បង្កើតទំនាក់ទំនងក្នុងសៀវភៅអាសយដ្ឋានរបស់អ្នក | Create a Contact in your address book | contacts |
| ⏳ à relire | Odoo ជួយអ្នកតាមដានសកម្មភាពទាំងអស់ដែលពាក់ព័ន្ធនឹងទំនាក់ទំនងរបស់អ្នក។ | Odoo helps you track all activities related to your contacts. | contacts |
| ⏳ à relire | ប្រភេទម៉ាស៊ីនមេផ្ញើអ៊ីមែល | Outgoing Mail Server Type | google_gmail |
| ⏳ à relire | យានយន្ត | Fleet | hr |
| ⏳ à relire | ការជ្រើសរើសបុគ្គលិក | Hiring | hr |
| ⏳ à relire | ការឈប់សម្រាក | Leaves | hr |
| ⏳ à relire | អាហារថ្ងៃត្រង់ | Lunch | hr |
| ⏳ à relire | បើកប្រាក់ខែ | Payroll | hr |
| ⏳ à relire | ការវាយតម្លៃការងារ | Performance | hr |
| ⏳ à relire | ផែនការការងារ | Planning | hr |
| ⏳ à relire | ការណែនាំបុគ្គលិក | Referral | hr |
| ⏳ à relire | ចុះហត្ថលេខា | Sign | hr |
| ⏳ à relire | ទេពកោសល្យ | Talent | hr |
| ⏳ à relire | វគ្គបណ្តុះបណ្តាល | Trainings | hr |
| ⏳ à relire | ការរៀនតាមអនឡាញ | eLearning | hr |
| ⏳ à relire | មិនទាន់ទុកចិត្ត បានទុកចិត្ត | Untrusted Trusted | hr |
| ⏳ à relire | ដល់ | to | hr |
| ⏳ à relire | (អ្នកប្រើមិនសកម្ម) | (User is Inactive) | hr |
| ⏳ à relire | ទិដ្ឋភាពទូទៅនៃកិច្ចសន្យា | Contract Overview | hr |
| ⏳ à relire | អវត្តមាន | Absent | hr |
| ⏳ à relire | សកម្មភាពដោយ | Activity by | hr |
| ⏳ à relire | ព័ត៌មានបន្ថែម | Additional Information | hr |
| ⏳ à relire | កំណត់ចំណាំបន្ថែម | Additional Note | hr |
| ⏳ à relire | ឈ្មោះធាតុមេនៃប៊ូតុងជ្រើសរើស (radio) ដែលត្រូវតាមដានការផ្លាស់ប្តូរ | An element name parent of the radio to observe updates | hr |
| ⏳ à relire | វត្ថុ (object) សម្រាប់ភ្ជាប់ជម្រើស និង ID នៃធាតុដែលត្រូវផ្លាស់ទី | An object to link select options and element id to move | hr |
| ⏳ à relire | ការកំណត់កម្មវិធី | Application Settings | hr |
| ⏳ à relire | អ្នកអនុម័ត | Approvers | hr |
| ⏳ à relire | វត្តមាន/ចំណុចលក់ | Attendance/Point of Sale | hr |
| ⏳ à relire | ចុះឈ្មោះផ្នែកដោយស្វ័យប្រវត្តិ | Auto Subscribe Departments | hr |
| ⏳ à relire | ចុះឈ្មោះសមាជិកនៃផ្នែកទាំងនោះក្នុងឆានែលដោយស្វ័យប្រវត្តិ។ | Automatically subscribe members of those departments to the channel. | hr |
| ⏳ à relire | លេខកាតបុគ្គលិក | Badge ID | hr |
| ⏳ à relire | ឯកសារប្រព័ន្ធគោលពីរ | Binary file | hr |
| ⏳ à relire | ថ្ងៃខែឆ្នាំកំណើត | Birthday | hr |
| ⏳ à relire | បង្ហាញតម្លៃ Boolean ជាប៊ូតុងជ្រើសរើស (radio) ដែលមានស្លាកអាចបកប្រែបាន | Boolean display as radio field with translatable labels | hr |
| ⏳ à relire | កម្រិតសញ្ញាបត្រ | Certificate Level | hr |
| ⏳ à relire | ជជែក | Chat | hr |
| ⏳ à relire | ផ្នែករង | Child departments | hr |
| ⏳ à relire | សញ្ជាតិ | Citizenship | hr |
| ⏳ à relire | អ្នកណែនាំ | Coach | hr |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់កិច្ចសន្យា | Contract End Date | hr |
| ⏳ à relire | កាលបរិច្ឆេទចាប់ផ្តើមកិច្ចសន្យា | Contract Start Date | hr |
| ⏳ à relire | ប្រភេទកិច្ចសន្យា | Contract Type | hr |
| ⏳ à relire | ប្រទេសកំណើត | Country of Birth | hr |
| ⏳ à relire | បង្កើតអ្នកប្រើ | Create User | hr |
| ⏳ à relire | បង្កើតផ្នែកថ្មី | Create a new department | hr |
| ⏳ à relire | បង្កើតបុគ្គលិក | Create employee | hr |
| ⏳ à relire | ផ្នែក | Department | hr |
| ⏳ à relire | ឈ្មោះផ្នែក | Department Name | hr |
| ⏳ à relire | រចនាសម្ព័ន្ធផ្នែក | Department Organization | hr |
| ⏳ à relire | ផ្នែក | Departments | hr |
| ⏳ à relire | ការឈប់ពីការងារ | Departure | hr |
| ⏳ à relire | កាលបរិច្ឆេទឈប់ពីការងារ | Departure Date | hr |
| ⏳ à relire | មូលហេតុឈប់ពីការងារ | Departure Reason | hr |
| ⏳ à relire | ចំនួនកូនក្នុងបន្ទុក | Dependent Children | hr |
| ⏳ à relire | ការអភិវឌ្ឍ | Development | hr |
| ⏳ à relire | អ្នកក្រោមបង្គាប់ផ្ទាល់ | Direct subordinates | hr |
| ⏳ à relire | បញ្ជីបុគ្គលិក | Directory | hr |
| ⏳ à relire | បង្ហាញឈ្មោះជាមួយរូបតំណាង | Display avatar name | hr |
| ⏳ à relire | ប័ណ្ណបើកបរ | Driving License | hr |
| ⏳ à relire | ការសិក្សា | Education | hr |
| ⏳ à relire | កាលបរិច្ឆេទមានប្រសិទ្ធភាព | Effective Date | hr |
| ⏳ à relire | ការភ្ជាប់ធាតុ | Element association | hr |
| ⏳ à relire | ធាតុដែលត្រូវតាមដាន | Element to observe | hr |
| ⏳ à relire | អ្នកទំនាក់ទំនងពេលអាសន្ន | Emergency Contact | hr |
| ⏳ à relire | ទូរស័ព្ទពេលអាសន្ន | Emergency Phone | hr |
| ⏳ à relire | ចំនួនបុគ្គលិក | Employee Count | hr |
| ⏳ à relire | ឈ្មោះបុគ្គលិក | Employee Name | hr |
| ⏳ à relire | ការបញ្ចប់ការងាររបស់បុគ្គលិក | Employee Termination | hr |
| ⏳ à relire | ប្រភេទបុគ្គលិក | Employee Type | hr |
| ⏳ à relire | គណនីធនាគាររបស់បុគ្គលិកសម្រាប់បើកប្រាក់ខែ | Employee bank accounts to pay salaries | hr |
| ⏳ à relire | បុគ្គលិកនឹងមិនត្រូវបានដាក់បញ្ចូលក្នុងការបើកប្រាក់ខែទេ | Employee will be excluded from Pay Runs | hr |
| ⏳ à relire | ឈ្មោះបុគ្គលិក | Employee's Name | hr |
| ⏳ à relire | ប្រាក់ឈ្នួលសរុបប្រចាំខែរបស់បុគ្គលិក។ | Employee's monthly gross wage. | hr |
| ⏳ à relire | ចំនួនបុគ្គលិក | Employees Count | hr |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់ | End Date | hr |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់កិច្ចសន្យា (ប្រសិនបើជាកិច្ចសន្យាមានថិរវេលាកំណត់)។ | End date of the contract (if it's a fixed-term contract). | hr |
| ⏳ à relire | បញ្ចូលលេខអត្តសញ្ញាណជាតិរបស់បុគ្គលិកដែលចេញដោយរដ្ឋាភិបាល (ឧ. Aadhaar, SIN, NIN)។ លេខនេះប្រើសម្រាប់កំណត់ត្រាផ្លូវការ និងការអនុវត្តតាមច្បាប់។ | Enter the employee's National Identification Number issued by the government (e.g., Aadhaar, SIN, NIN). This is used for official records and statutory compliance. | hr |
| ⏳ à relire | បទពិសោធន៍ | Experience | hr |
| ⏳ à relire | ការភ្ជាប់តម្លៃ False | False association | hr |
| ⏳ à relire | គ្រួសារ | Family | hr |
| ⏳ à relire | ជំនាញសិក្សា | Field of Study | hr |
| ⏳ à relire | ផ្នែកធនធានមនុស្ស | HR Departments | hr |
| ⏳ à relire | ស្ថានភាពវត្តមាន (ធនធានមនុស្ស) | HR Presence Status | hr |
| ⏳ à relire | អ្នកទទួលខុសត្រូវធនធានមនុស្ស | HR Responsible | hr |
| ⏳ à relire | ចម្ងាយពីផ្ទះទៅកន្លែងធ្វើការ | Home-Work Distance | hr |
| ⏳ à relire | ឯកតាចម្ងាយពីផ្ទះទៅកន្លែងធ្វើការ | Home-Work Distance unit | hr |
| ⏳ à relire | ការបង្ហាញរូបតំណាងវត្តមាន | Hr Icon Display | hr |
| ⏳ à relire | ស្ថានភាពវត្តមាន HR | Hr Presence State | hr |
| ⏳ à relire | ច្បាប់ចម្លងអត្តសញ្ញាណប័ណ្ណ | ID Card Copy | hr |
| ⏳ à relire | លេខប្រើសម្រាប់សម្គាល់បុគ្គលិក។ | ID used for employee identification. | hr |
| ⏳ à relire | លេខអត្តសញ្ញាណប័ណ្ណ | Identification No | hr |
| ⏳ à relire | ប្រសិនបើអ្នកមានរថយន្តច្រើនជាងមួយ សូមបំបែកផ្លាកលេខដោយដកឃ្លា។ | If you have more than one car, just separate the plates by a space. | hr |
| ⏳ à relire | រូបភាព 1024 | Image 1024 | hr |
| ⏳ à relire | រូបភាព 128 | Image 128 | hr |
| ⏳ à relire | គ្មានកំណត់ | Indefinite | hr |
| ⏳ à relire | មុខតំណែង | Job Title | hr |
| ⏳ à relire | មុខតំណែង | Jobs | hr |
| ⏳ à relire | ចាប់ផ្តើមផែនការ | Launch Plan | hr |
| ⏳ à relire | ឈ្មោះស្របច្បាប់ | Legal Name | hr |
| ⏳ à relire | ភ្ជាប់ធាតុមួយជាមួយតម្លៃ boolean False។ | Link an element with the boolean False value. | hr |
| ⏳ à relire | ភ្ជាប់ធាតុមួយជាមួយតម្លៃ boolean True។ | Link an element with the boolean True value. | hr |
| ⏳ à relire | ផ្ទុកគំរូ | Load a Template | hr |
| ⏳ à relire | ផ្ទុកទិន្នន័យគំរូ។ | Load sample data. | hr |
| ⏳ à relire | ទីតាំងធ្វើការចម្បង | Main Work Location | hr |
| ⏳ à relire | អ្នកគ្រប់គ្រង | Manager | hr |
| ⏳ à relire | ស្ថានភាពគ្រួសារ | Marital Status | hr |
| ⏳ à relire | ទូរស័ព្ទដៃ | Mobile Phone | hr |
| ⏳ à relire | ច្រើនទៀត... | More... | hr |
| ⏳ à relire | ផ្នែករបស់ខ្ញុំ | My Department | hr |
| ⏳ à relire | ក្រុមរបស់ខ្ញុំ | My Team | hr |
| ⏳ à relire | ទេ | NO | hr |
| ⏳ à relire | កិច្ចសន្យាថ្មី | New Contract | hr |
| ⏳ à relire | កំណត់ត្រាបុគ្គលិកថ្មី | New Employee Record | hr |
| ⏳ à relire | បុគ្គលិកថ្មីតាមពេលវេលា | New Employees Over Time | hr |
| ⏳ à relire | ទើបជ្រើសរើសថ្មី | Newly Hired | hr |
| ⏳ à relire | គ្មានកិច្ចសន្យា | No contract | hr |
| ⏳ à relire | មិនបានភ្ជាប់អ្នកប្រើ | No user linked | hr |
| ⏳ à relire | មិនបានធ្វើការ | Not Employed | hr |
| ⏳ à relire | ក្រៅម៉ោងធ្វើការ | Off-Hours | hr |
| ⏳ à relire | បើកប្រវត្តិរូបទំនាក់ទំនង | Open Contact Profile | hr |
| ⏳ à relire | បើកប្រវត្តិរូបបុគ្គលិក (ប្តូរទៅក្រុមហ៊ុនរបស់បុគ្គលិក) | Open Employee Profile (activates company) | hr |
| ⏳ à relire | បើកប្រវត្តិរូប | Open Profile | hr |
| ⏳ à relire | លេខកូដ PIN | PIN Code | hr |
| ⏳ à relire | លេខ PIN សម្រាប់ចុះវត្តមានចូល/ចេញនៅម៉ាស៊ីនចុះវត្តមាន (បើបានបើកក្នុងការកំណត់) និងសម្រាប់ប្តូរអ្នកគិតលុយនៅកម្មវិធីលក់ (Point of Sale)។ | PIN used to Check In/Out in the Kiosk Mode of the Attendance application (if enabled in Configuration) and to change the cashier in the Point of Sale application. | hr |
| ⏳ à relire | ផ្នែកមេ | Parent Department | hr |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់លិខិតឆ្លងដែន | Passport Expiration Date | hr |
| ⏳ à relire | ប្រភេទប្រាក់ឈ្នួល | Pay Category | hr |
| ⏳ à relire | ប្រាក់បៀវត្ស | Payroll | hr |
| ⏳ à relire | អ្នកទទួលខុសត្រូវក្នុងការបញ្ជាក់កិច្ចសន្យារបស់បុគ្គលិក។ | Person responsible for validating the employee's contracts. | hr |
| ⏳ à relire | ផ្ទាល់ខ្លួន | Personal | hr |
| ⏳ à relire | ព័ត៌មានផ្ទាល់ខ្លួន | Personal Information | hr |
| ⏳ à relire | ទីកន្លែងកំណើត | Place of Birth | hr |
| ⏳ à relire | ផែនការ | Plans | hr |
| ⏳ à relire | ចំនួនផែនការ | Plans Count | hr |
| ⏳ à relire | វត្តមាន | Presence | hr |
| ⏳ à relire | មានវត្តមាន | Present | hr |
| ⏳ à relire | បោះពុម្ពកាតបុគ្គលិក | Print Badge | hr |
| ⏳ à relire | ឯកជន | Private | hr |
| ⏳ à relire | អាសយដ្ឋានផ្ទាល់ខ្លួន | Private Address | hr |
| ⏳ à relire | ផ្លាកលេខរថយន្តផ្ទាល់ខ្លួន | Private Car Plate | hr |
| ⏳ à relire | ក្រុង (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private City | hr |
| ⏳ à relire | ទំនាក់ទំនងផ្ទាល់ខ្លួន | Private Contact | hr |
| ⏳ à relire | ប្រទេស (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private Country | hr |
| ⏳ à relire | អ៊ីមែលផ្ទាល់ខ្លួន | Private Email | hr |
| ⏳ à relire | ទូរស័ព្ទផ្ទាល់ខ្លួន | Private Phone | hr |
| ⏳ à relire | ខេត្ត (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private State | hr |
| ⏳ à relire | ផ្លូវ (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private Street | hr |
| ⏳ à relire | ផ្លូវ 2 (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private Street2 | hr |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ (អាសយដ្ឋានផ្ទាល់ខ្លួន) | Private Zip | hr |
| ⏳ à relire | ផ្តល់ព័ត៌មានបន្ថែមអំពីកំណែនេះ... | Provide additional information about this version... | hr |
| ⏳ à relire | បង្ហាញថ្ងៃខែឆ្នាំកំណើតជាសាធារណៈ | Public Date of Birth | hr |
| ⏳ à relire | ប៊ូតុងជ្រើសរើស (radio) អមដោយធាតុ | Radio followed by element | hr |
| ⏳ à relire | ត្រៀមខ្លួនចាប់ផ្តើមហើយឬនៅ? | Ready to start your experience? | hr |
| ⏳ à relire | ទំនាក់ទំនងពាក់ព័ន្ធ | Related Contact | hr |
| ⏳ à relire | ទំនាក់ទំនងពាក់ព័ន្ធ | Related Contacts | hr |
| ⏳ à relire | អ្នកប្រើពាក់ព័ន្ធ | Related User | hr |
| ⏳ à relire | អ្នកប្រើដែលភ្ជាប់ជាមួយធនធាននេះ ដើម្បីគ្រប់គ្រងសិទ្ធិចូលប្រើ។ | Related user name for the resource to manage its access. | hr |
| ⏳ à relire | លេខសន្តិសុខសង្គម | SSN No | hr |
| ⏳ à relire | ការបែងចែកប្រាក់ខែ | Salary Allocation | hr |
| ⏳ à relire | ប្រភេទរចនាសម្ព័ន្ធប្រាក់ខែ | Salary Structure Type | hr |
| ⏳ à relire | កាលវិភាគ | Schedule | hr |
| ⏳ à relire | ជ្រើសរើស "បុគ្គលិក" ដែលជាអ្នកណែនាំរបស់បុគ្គលិកនេះ។ "អ្នកណែនាំ" មិនមានសិទ្ធិ ឬការទទួលខុសត្រូវពិសេសណាមួយតាមលំនាំដើមទេ។ | Select the "Employee" who is the coach of this employee. The "Coach" has no specific rights or responsibilities by default. | hr |
| ⏳ à relire | បង្ហាញរូបតំណាង HR | Show Hr Icon Display | hr |
| ⏳ à relire | បង្ហាញដល់បុគ្គលិកទាំងអស់ | Show to all employees | hr |
| ⏳ à relire | លេខសន្តិសុខសង្គម | Social Security Number | hr |
| ⏳ à relire | ថ្ងៃខែឆ្នាំកំណើតប្តី/ប្រពន្ធ | Spouse Birthdate | hr |
| ⏳ à relire | ឈ្មោះស្របច្បាប់របស់ប្តី/ប្រពន្ធ | Spouse Legal Name | hr |
| ⏳ à relire | កាលបរិច្ឆេទចាប់ផ្តើម | Start Date | hr |
| ⏳ à relire | រៀបចំបុគ្គលិកតាមផ្នែក ហើយមើលទិដ្ឋភាពទូទៅ ដូចជា ចំណាយ តារាងម៉ោងធ្វើការ ការឈប់សម្រាក ការជ្រើសរើសបុគ្គលិក ជាដើម។ | Structure Employees per department and have an overview of e.g. expenses, timesheets, time off, recruitment, etc. | hr |
| ⏳ à relire | ម៉ោងធ្វើការលំនាំដើមត្រូវបានកំណត់ក្នុងការកំណត់។ | The default working hours are set in configuration. | hr |
| ⏳ à relire | វាលនេះប្រើដើម្បីកំណត់ល្វែងម៉ោងដែលធនធាននឹងធ្វើការ។ | This field is used in order to define in which timezone the resources will work. | hr |
| ⏳ à relire | នេះជាភេទស្របច្បាប់ដែលរដ្ឋទទួលស្គាល់។ | This is the legal sex recognized by the state. | hr |
| ⏳ à relire | ការភ្ជាប់តម្លៃ True | True association | hr |
| ⏳ à relire | ទុកចិត្តគណនីធនាគារ | Trust Bank Account | hr |
| ⏳ à relire | យកចេញពីបណ្ណសារ | Unarchive | hr |
| ⏳ à relire | មិនទាន់កំណត់ | Undetermined | hr |
| ⏳ à relire | ឈប់ទុកចិត្តគណនីធនាគារ | Untrust Bank Account | hr |
| ⏳ à relire | កំណែ | Version | hr |
| ⏳ à relire | ចំនួនកំណែ | Versions Count | hr |
| ⏳ à relire | មើលប្រវត្តិរូប | View Profile | hr |
| ⏳ à relire | ទិដ្ឋាការ & ប័ណ្ណការងារ | Visa & Work Permit | hr |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ទិដ្ឋាការ | Visa Expiration Date | hr |
| ⏳ à relire | លេខទិដ្ឋាការ | Visa No | hr |
| ⏳ à relire | ប្រាក់ឈ្នួល | Wage | hr |
| ⏳ à relire | ការងារ | Work | hr |
| ⏳ à relire | អាសយដ្ឋានការងារ | Work Address | hr |
| ⏳ à relire | អ៊ីមែលការងារ | Work Email | hr |
| ⏳ à relire | ទីតាំងធ្វើការ | Work Location | hr |
| ⏳ à relire | ទូរស័ព្ទចល័តការងារ | Work Mobile | hr |
| ⏳ à relire | ប័ណ្ណការងារ | Work Permit | hr |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ប័ណ្ណការងារ | Work Permit Expiration Date | hr |
| ⏳ à relire | លេខប័ណ្ណការងារ | Work Permit No | hr |
| ⏳ à relire | ទូរស័ព្ទការងារ | Work Phone | hr |
| ⏳ à relire | ម៉ោងធ្វើការ | Working Hours | hr |
| ⏳ à relire | បាទ/ចាស | YES | hr |
| ⏳ à relire | អ្នកអាចជជែកបានតែជាមួយបុគ្គលិកដែលមានគណនីអ្នកប្រើផ្ទាល់ខ្លួនប៉ុណ្ណោះ។ | You can only chat with employees that have a dedicated user. | hr |
| ⏳ à relire | ផ្នែក | department | hr |
| ⏳ à relire | ឧ. អគារ 2, ធ្វើការពីចម្ងាយ ។ល។ | e.g. Building 2, Remote, etc. | hr |
| ⏳ à relire | ឧ. ស្ថាបនិក, មានម៉ូតូ, អគារ B, ... | e.g. Founder, Motorized, Building B, ... | hr |
| ⏳ à relire | ឧ. អ្នកគ្រប់គ្រងផ្នែកលក់ | e.g. Sales Manager | hr |
| ⏳ à relire | ឧ. johndoe@example.com | e.g. johndoe@example.com | hr |
| ⏳ à relire | ឧ. myprivateemail@example.com | e.g. myprivateemail@example.com | hr |
| ⏳ à relire | ការងារ | work | hr |
| ⏳ à relire | 'ទិញឧបករណ៍ RFID' | 'Buy an RFID Device' | hr_attendance |
| ⏳ à relire | 'អានឯកសារណែនាំ' | 'Read the Documentation' | hr_attendance |
| ⏳ à relire | ម៉ោងប្រចាំខែ | Monthly Hours | hr_attendance |
| ⏳ à relire | បុគ្គលិកសកម្ម | Active Employees | hr_attendance |
| ⏳ à relire | បន្ថែមបុគ្គលិកខ្លះ ដើម្បីអាចជ្រើសរើសបុគ្គលិកនៅទីនេះ ហើយចុះវត្តមានចូល / ចុះវត្តមានចេញឱ្យគាត់។ ដើម្បីបង្កើតបុគ្គលិក សូមចូលទៅម៉ឺនុយ បុគ្គលិក។ | Add a few employees to be able to select an employee here and perform his check in / check out. To create employees go to the Employees menu. | hr_attendance |
| ⏳ à relire | ផ្នែកទាំងអស់ | All departments | hr_attendance |
| ⏳ à relire | ច្បាប់ដែលបានអនុវត្ត | Applied Rules | hr_attendance |
| ⏳ à relire | អនុម័តម៉ោងបន្ថែម | Approve Extra Hours | hr_attendance |
| ⏳ à relire | អនុម័តម៉ោងបន្ថែមទាំងអស់សម្រាប់បុគ្គលិក និងកាលបរិច្ឆេទដូចគ្នា | Approve all overtimes for the same employee and date | hr_attendance |
| ⏳ à relire | បានអនុម័ត | Approved | hr_attendance |
| ⏳ à relire | បុគ្គលិកដែលបានទុកក្នុងបណ្ណសារ | Archived Employees | hr_attendance |
| ⏳ à relire | កំពុងធ្វើការ | At Work | hr_attendance |
| ⏳ à relire | អ្នកអនុម័តវត្តមាន | Attendance Approver | hr_attendance |
| ⏳ à relire | កំហុសវត្តមាន | Attendance Error | hr_attendance |
| ⏳ à relire | ស្ថានភាពវត្តមាន | Attendance Status | hr_attendance |
| ⏳ à relire | ចុះវត្តមានដោយបាកូដ | Attendance with barcode | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចេញស្វ័យប្រវត្តិ | Automatic Check-Out | hr_attendance |
| ⏳ à relire | បានចុះវត្តមានចេញដោយស្វ័យប្រវត្តិ | Automatically Checked-Out | hr_attendance |
| ⏳ à relire | ត្រឡប់ក្រោយ | Back | hr_attendance |
| ⏳ à relire | បានកំណត់កាតបុគ្គលិកដោយជោគជ័យ! | Badge assigned successfully! | hr_attendance |
| ⏳ à relire | បានធ្វើបច្ចុប្បន្នភាពកាតបុគ្គលិក៖ | Badge updated: | hr_attendance |
| ⏳ à relire | កាតបុគ្គលិកមានបាកូដ | Badge with Barcode | hr_attendance |
| ⏳ à relire | កាតបុគ្គលិកមានបាកូដ លើថេប្លេត | Badge with Barcode on Tablet | hr_attendance |
| ⏳ à relire | ផ្អែកលើកូអរដោនេ GPS ប្រសិនបើមាន ឬលើអាសយដ្ឋាន IP | Based on GPS-Coordinates if available or on IP Address | hr_attendance |
| ⏳ à relire | កម្មវិធីរុករក | Browser | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចូល | Check IN | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចូល | Check In | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចេញ | Check OUT | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចេញ | Check Out | hr_attendance |
| ⏳ à relire | បានចុះវត្តមានចូលនៅម៉ោង | Checked in at | hr_attendance |
| ⏳ à relire | បានចុះវត្តមានចេញនៅម៉ោង | Checked out at | hr_attendance |
| ⏳ à relire | ជ្រើសរើសរបៀបកត់ត្រាវត្តមាន | Choose how to record attendances | hr_attendance |
| ⏳ à relire | ស្លាកសញ្ញាក្រុមហ៊ុន | Company Logo | hr_attendance |
| ⏳ à relire | ភ្ជាប់ឧបករណ៍អាន RFID ហើយស្កេនកាត។ | Connect an RFID reader, and scan a token. | hr_attendance |
| ⏳ à relire | បាត់ការតភ្ជាប់។ មិនអាចកត់ត្រាការចុះវត្តមានចូល/ចេញបានទេ។ | Connection lost. Check in/out could not be recorded. | hr_attendance |
| ⏳ à relire | បង្កើតបុគ្គលិកថ្មី | Create a new employee | hr_attendance |
| ⏳ à relire | បញ្ចូលឈ្មោះបុគ្គលិកថ្មីខាងក្រោម | Create the name of the new employee below | hr_attendance |
| ⏳ à relire | កំពុងធ្វើការ | Currently Working | hr_attendance |
| ⏳ à relire | រូបតំណាងបុគ្គលិក | Employee Avatar | hr_attendance |
| ⏳ à relire | វត្តមានបុគ្គលិក | Employee attendances | hr_attendance |
| ⏳ à relire | បានបង្កើតបុគ្គលិកដោយជោគជ័យ! | Employee created successfully! | hr_attendance |
| ⏳ à relire | ត្រូវបញ្ចូលឈ្មោះបុគ្គលិក។ | Employee name is required. | hr_attendance |
| ⏳ à relire | បញ្ចូលលេខកាតបុគ្គលិក | Enter Badge Number | hr_attendance |
| ⏳ à relire | កំហុសពេលបង្កើតបុគ្គលិក៖ | Error creating employee: | hr_attendance |
| ⏳ à relire | កំហុស៖ | Error: | hr_attendance |
| ⏳ à relire | កំហុស៖ រកមិនឃើញបុគ្គលិកដែលត្រូវគ្នាទេ។ | Error: could not find corresponding employee. | hr_attendance |
| ⏳ à relire | ម៉ោងបន្ថែម | Extra Hours | hr_attendance |
| ⏳ à relire | មិនអាចបង្កើតបុគ្គលិកបានទេ។ | Failed to create employee. | hr_attendance |
| ⏳ à relire | មិនអាចធ្វើបច្ចុប្បន្នភាពកាតបុគ្គលិកបានទេ៖ | Failed to update badge: | hr_attendance |
| ⏳ à relire | សម្រាប់ | For | hr_attendance |
| ⏳ à relire | កូអរដោនេ GPS | GPS Coordinates | hr_attendance |
| ⏳ à relire | ត្រឡប់ក្រោយ | Go back | hr_attendance |
| ⏳ à relire | លាហើយ | Goodbye | hr_attendance |
| ⏳ à relire | ម៉ោងខែមុន | Hours Last Month | hr_attendance |
| ⏳ à relire | ម៉ោងបន្ថែមខែមុន | Hours Last Month Overtime | hr_attendance |
| ⏳ à relire | ម៉ោងមុននេះនៅថ្ងៃនេះ៖ | Hours Previously Today: | hr_attendance |
| ⏳ à relire | ម៉ោងថ្ងៃនេះ៖ | Hours Today: | hr_attendance |
| ⏳ à relire | ស្វែងរកវត្តមាន | Hr Attendance Search | hr_attendance |
| ⏳ à relire | កំណត់អត្តសញ្ញាណដោយដៃ | Identify Manually | hr_attendance |
| ⏳ à relire | ទីតាំងចូល | In Location | hr_attendance |
| ⏳ à relire | របៀបចុះវត្តមាន (ចូល) | Input Mode (In) | hr_attendance |
| ⏳ à relire | របៀបចុះវត្តមាន (ចេញ) | Input Mode (Out) | hr_attendance |
| ⏳ à relire | សំណើមិនត្រឹមត្រូវ | Invalid request | hr_attendance |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាន | Kiosk | hr_attendance |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាន | Kiosk Mode | hr_attendance |
| ⏳ à relire | 3 ខែចុងក្រោយ | Last 3 Months | hr_attendance |
| ⏳ à relire | រយៈទទឹង | Latitude | hr_attendance |
| ⏳ à relire | រយៈទទឹង (ចូល) | Latitude (In) | hr_attendance |
| ⏳ à relire | រយៈទទឹង (ចេញ) | Latitude (Out) | hr_attendance |
| ⏳ à relire | ម៉ោងបន្ថែមដែលភ្ជាប់ | Linked Overtime | hr_attendance |
| ⏳ à relire | ផ្ទុកទិន្នន័យគំរូ | Load sample data | hr_attendance |
| ⏳ à relire | ទីតាំង (ចូល) | Location (In) | hr_attendance |
| ⏳ à relire | ទីតាំង (ចេញ) | Location (Out) | hr_attendance |
| ⏳ à relire | រយៈបណ្តោយ | Longitude | hr_attendance |
| ⏳ à relire | រយៈបណ្តោយ (ចូល) | Longitude (In) | hr_attendance |
| ⏳ à relire | រយៈបណ្តោយ (ចេញ) | Longitude (Out) | hr_attendance |
| ⏳ à relire | ចុះវត្តមានដោយដៃ | Manual Attendance | hr_attendance |
| ⏳ à relire | ចុះវត្តមានដោយដៃ ឬដោយបាកូដ | Manual Attendance or with barcode | hr_attendance |
| ⏳ à relire | ដោយដៃ (PIN ស្រេចចិត្ត) | Manually (optional PIN) | hr_attendance |
| ⏳ à relire | ខ្វះទិន្នន័យ | Missing Data | hr_attendance |
| ⏳ à relire | ខ្វះ ID បុគ្គលិក | Missing Employee ID | hr_attendance |
| ⏳ à relire | របៀប | Mode | hr_attendance |
| ⏳ à relire | វត្តមានរបស់ខ្ញុំ | My Attendances | hr_attendance |
| ⏳ à relire | រៀបចំថ្មី (បុគ្គលិក/កាតបុគ្គលិក) | New Set-up (Employee/Badge) | hr_attendance |
| ⏳ à relire | រកមិនឃើញកំណត់ត្រាវត្តមានទេ | No attendance records found | hr_attendance |
| ⏳ à relire | មិនបានទទួលបាកូដទេ | No barcode received | hr_attendance |
| ⏳ à relire | គ្មានបុគ្គលិកដែលត្រូវនឹងលេខកាតបុគ្គលិក '%(barcode)s' ទេ។ | No employee corresponding to Badge ID '%(barcode)s.' | hr_attendance |
| ⏳ à relire | យល់ព្រម | OK | hr_attendance |
| ⏳ à relire | នៅកន្លែងធ្វើការ | On site | hr_attendance |
| ⏳ à relire | តាមអនឡាញ | Online | hr_attendance |
| ⏳ à relire | បើក URL ម៉ាស៊ីនចុះវត្តមាន | Open Kiosk Url | hr_attendance |
| ⏳ à relire | កម្មវិធីរុករក (ចេញ) | Out Browser | hr_attendance |
| ⏳ à relire | អាសយដ្ឋាន IP (ចេញ) | Out Ip Address | hr_attendance |
| ⏳ à relire | រយៈទទឹង (ចេញ) | Out Latitude | hr_attendance |
| ⏳ à relire | ទីតាំង (ចេញ) | Out Location | hr_attendance |
| ⏳ à relire | រយៈបណ្តោយ (ចេញ) | Out Longitude | hr_attendance |
| ⏳ à relire | របៀបចុះវត្តមាន (ចេញ) | Out Mode | hr_attendance |
| ⏳ à relire | ព័ត៌មានលម្អិតម៉ោងបន្ថែម | Overtime Details | hr_attendance |
| ⏳ à relire | សំណុំច្បាប់ម៉ោងបន្ថែម | Overtime Ruleset | hr_attendance |
| ⏳ à relire | ស្ថានភាពម៉ោងបន្ថែម | Overtime Status | hr_attendance |
| ⏳ à relire | អត្រាប្រាក់ម៉ោងបន្ថែម | Overtime pay rate | hr_attendance |
| ⏳ à relire | ទិដ្ឋភាពទូទៅ | Overview | hr_attendance |
| ⏳ à relire | សូមបញ្ចូលលេខ PIN របស់អ្នក ដើម្បី | Please enter your PIN to | hr_attendance |
| ⏳ à relire | សូមត្រឡប់ទៅម៉ឺនុយដើម។ | Please return to the main menu. | hr_attendance |
| ⏳ à relire | សូមជ្រើសរើសបុគ្គលិក ហើយបញ្ចូលលេខកាតបុគ្គលិក។ | Please select an employee and enter a badge number. | hr_attendance |
| ⏳ à relire | នៅតែបន្ត | Proceed Anyway | hr_attendance |
| ⏳ à relire | កាត RFID ជាមួយឧបករណ៍អាន | RFID Token with reader | hr_attendance |
| ⏳ à relire | កាត RFID ជាមួយឧបករណ៍អាន លើថេប្លេត | RFID Token with reader on tablet | hr_attendance |
| ⏳ à relire | លេខ RFID/កាតបុគ្គលិក | RFID/Badge Number | hr_attendance |
| ⏳ à relire | អានកាតបុគ្គលិក | Read a badge | hr_attendance |
| ⏳ à relire | ត្រៀមខ្លួនតាមដានវត្តមានហើយឬនៅ? | Ready to track attendances ? | hr_attendance |
| ⏳ à relire | បដិសេធម៉ោងបន្ថែម | Refuse Extra Hours | hr_attendance |
| ⏳ à relire | បដិសេធម៉ោងបន្ថែមទាំងអស់សម្រាប់បុគ្គលិក និងកាលបរិច្ឆេទដូចគ្នា | Refuse all overtimes for the same employee and date | hr_attendance |
| ⏳ à relire | ម៉ោងធម្មតា | Regular Hours | hr_attendance |
| ⏳ à relire | សំណុំច្បាប់ | Ruleset | hr_attendance |
| ⏳ à relire | ស្កេនកាតបុគ្គលិក | Scan Badge | hr_attendance |
| ⏳ à relire | ស្កេន ឬប៉ះកាតបុគ្គលិករបស់អ្នក | Scan or Tap your badge | hr_attendance |
| ⏳ à relire | ស្កេនកាតបុគ្គលិករបស់អ្នក | Scan your badge | hr_attendance |
| ⏳ à relire | ស្វែងរក... | Search... | hr_attendance |
| ⏳ à relire | ជ្រើសរើសបុគ្គលិកដែលគ្មានកាត | Select Employee Without Badge | hr_attendance |
| ⏳ à relire | ជ្រើសរើសសំណុំច្បាប់ ដើម្បីគ្រប់គ្រងម៉ោងបន្ថែម។ | Select a ruleset to manage overtime. | hr_attendance |
| ⏳ à relire | ជ្រើសរើសលើថេប្លេត | Select on Tablet | hr_attendance |
| ⏳ à relire | កំណត់កាតបុគ្គលិក | Set the Badge | hr_attendance |
| ⏳ à relire | ការរៀបចំ | Set-up | hr_attendance |
| ⏳ à relire | ចាកចេញ | Sign out | hr_attendance |
| ⏳ à relire | ចាប់តាំងពី | Since | hr_attendance |
| ⏳ à relire | របារប្រព័ន្ធ | Systray | hr_attendance |
| ⏳ à relire | បច្ចេកទេស | Technical | hr_attendance |
| ⏳ à relire | កំណត់ត្រាវត្តមានរបស់បុគ្គលិកនឹងបង្ហាញនៅទីនេះ។ | The attendance records of your employees will be displayed here. | hr_attendance |
| ⏳ à relire | របាយការណ៍វត្តមានរបស់បុគ្គលិករបស់អ្នកនឹងបង្ហាញនៅទីនេះ។ | The attendance reporting of your employees will be displayed here. | hr_attendance |
| ⏳ à relire | អ្នកប្រើដែលបានកំណត់ក្នុងវត្តមាន នឹងចូលមើលវត្តមានរបស់បុគ្គលិកតាមរយៈកម្មវិធីវត្តមាន ហើយអាចកែប្រែវាបាន។ | The user set in Attendance will access the attendance of the employee through the dedicated app and will be able to edit them. | hr_attendance |
| ⏳ à relire | ត្រូវអនុម័ត | To Approve | hr_attendance |
| ⏳ à relire | សរុបថ្ងៃនេះ | Total today | hr_attendance |
| ⏳ à relire | សាកល្បងផ្នែកគ្រប់គ្រង និងរបាយការណ៍៖ | Try the backend and reporting: | hr_attendance |
| ⏳ à relire | សាកល្បងម៉ាស៊ីនចុះវត្តមាន | Try the kiosk | hr_attendance |
| ⏳ à relire | សាកល្បងចុចរូបតំណាង | Try the top | hr_attendance |
| ⏳ à relire | មិនអាចទទួលបានទីតាំងត្រឹមត្រូវទេ។ តើអ្នកនៅតែចង់ចុះវត្តមានចូល/ចេញដែរឬទេ? | Unable to get a valid location. Do you want to proceed with your check-in/out anyway? | hr_attendance |
| ⏳ à relire | ម៉ោងបន្ថែមដែលបានបញ្ជាក់ | Validated Extra Hours | hr_attendance |
| ⏳ à relire | កំហុសផ្ទៀងផ្ទាត់ | Validation Error | hr_attendance |
| ⏳ à relire | មើលលើផែនទី | View on Maps | hr_attendance |
| ⏳ à relire | សូមស្វាគមន៍ | Welcome | hr_attendance |
| ⏳ à relire | ម៉ោងបន្ថែមដែលបានធ្វើ | Worked Extra Hours | hr_attendance |
| ⏳ à relire | ម៉ោងធ្វើការ | Worked Hours | hr_attendance |
| ⏳ à relire | ពេលវេលាធ្វើការ | Worked Time | hr_attendance |
| ⏳ à relire | ម៉ោងធ្វើការខែនេះ | Worked hours this month | hr_attendance |
| ⏳ à relire | លេខ PIN មិនត្រឹមត្រូវ | Wrong Pin | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចូល | check in | hr_attendance |
| ⏳ à relire | ចុះវត្តមានចេញ | check out | hr_attendance |
| ⏳ à relire | ម៉ោង | hours | hr_attendance |
| ⏳ à relire | នៅខាងលើ (ឧ. សម្រាប់ធ្វើការពីផ្ទះ) | icon (e.g for work from home) | hr_attendance |
| ⏳ à relire | ជាមួយលេខកូដ PIN (ស្រេចចិត្ត) | with optional PIN code | hr_attendance |
| ⏳ à relire | នៅផ្ទះ | At Home | hr_homeworking |
| ⏳ à relire | នៅការិយាល័យ | At Office | hr_homeworking |
| ⏳ à relire | នៅកន្លែងផ្សេង | At Other | hr_homeworking |
| ⏳ à relire | ថ្ងៃសុក្រ | Fridays | hr_homeworking |
| ⏳ à relire | ថ្ងៃច័ន្ទ | Mondays | hr_homeworking |
| ⏳ à relire | ថ្ងៃសៅរ៍ | Saturdays | hr_homeworking |
| ⏳ à relire | ថ្ងៃអាទិត្យ | Sundays | hr_homeworking |
| ⏳ à relire | ថ្ងៃព្រហស្បតិ៍ | Thursdays | hr_homeworking |
| ⏳ à relire | ថ្ងៃអង្គារ | Tuesdays | hr_homeworking |
| ⏳ à relire | មិនបានបញ្ជាក់ | Unspecified | hr_homeworking |
| ⏳ à relire | ទីតាំងធ្វើការធម្មតា | Usual Work Location | hr_homeworking |
| ⏳ à relire | ថ្ងៃពុធ | Wednesdays | hr_homeworking |
| ⏳ à relire | ទីតាំងធ្វើការ | Work location | hr_homeworking |
| ⏳ à relire | តារាងពេញ | Full Chart | hr_org_chart |
| ⏳ à relire | ពង្រីក | Zoom | hr_org_chart |
| ⏳ à relire | តារាងរចនាសម្ព័ន្ធ | Organization Chart | hr_org_chart |
| ⏳ à relire | ពណ៌ផ្នែក | Department Color | hr_org_chart |
| ⏳ à relire | វិញ្ញាបនបត្រ | Certificate | hr_skills |
| ⏳ à relire | វិញ្ញាបនបត្រ | Certification | hr_skills |
| ⏳ à relire | កម្រិតវិញ្ញាបនបត្រ | Certification Level | hr_skills |
| ⏳ à relire | ប្រភេទវិញ្ញាបនបត្រ | Certification Type | hr_skills |
| ⏳ à relire | វិញ្ញាបនបត្រ | Certifications | hr_skills |
| ⏳ à relire | វគ្គសិក្សា | Course | hr_skills |
| ⏳ à relire | ប្រភេទវគ្គសិក្សា | Course Type | hr_skills |
| ⏳ à relire | ជំនាញបច្ចុប្បន្នរបស់បុគ្គលិក | Current Employee Skill | hr_skills |
| ⏳ à relire | កម្រិតបច្ចុប្បន្ន | Current Level | hr_skills |
| ⏳ à relire | ថ្ងៃបញ្ចប់ | Date End | hr_skills |
| ⏳ à relire | ថ្ងៃចាប់ផ្តើម | Date Start | hr_skills |
| ⏳ à relire | រយៈពេល | Duration | hr_skills |
| ⏳ à relire | វិញ្ញាបនបត្រផុតសុពលភាព | Expired Certification | hr_skills |
| ⏳ à relire | ខាងក្រៅ | External | hr_skills |
| ⏳ à relire | URL ខាងក្រៅ | External URL | hr_skills |
| ⏳ à relire | ជារៀងរហូត | Forever | hr_skills |
| ⏳ à relire | មានសិទ្ធិជាអ្នកគ្រប់គ្រងផ្នែក | Has Department Manager Access | hr_skills |
| ⏳ à relire | ប្រសិនបើវាល សកម្ម ត្រូវបានកំណត់ជា មិនពិត វានឹងអនុញ្ញាតឱ្យអ្នកលាក់កំណត់ត្រាធនធាននេះដោយមិនចាំបាច់លុប។ | If the active field is set to False, it will allow you to hide the resource record without removing it. | hr_skills |
| ⏳ à relire | មុខតំណែង | Job | hr_skills |
| ⏳ à relire | ការរៀនសូត្រ | Learning | hr_skills |
| ⏳ à relire | វឌ្ឍនភាពកម្រិត | Level Progress | hr_skills |
| ⏳ à relire | ចំនួនម៉ោង | Number of Hours | hr_skills |
| ⏳ à relire | បោះពុម្ពប្រវត្តិរូបសង្ខេប | Print Resume | hr_skills |
| ⏳ à relire | វឌ្ឍនភាព | Progress | hr_skills |
| ⏳ à relire | វឌ្ឍនភាពពីមិនចេះសោះ (0%) ដល់ស្ទាត់ជំនាញពេញលេញ (100%)។ | Progress from zero knowledge (0%) to fully mastered (100%). | hr_skills |
| ⏳ à relire | ជួរប្រវត្តិរូបសង្ខេប | Resume Lines | hr_skills |
| ⏳ à relire | ផ្នែកប្រវត្តិរូបសង្ខេប | Resume Section | hr_skills |
| ⏳ à relire | បន្ទាត់ប្រវត្តិរូបសង្ខេប | Resume lines | hr_skills |
| ⏳ à relire | ជំនាញ | Skill | hr_skills |
| ⏳ à relire | របាយការណ៍ប្រវត្តិជំនាញ | Skill History Report | hr_skills |
| ⏳ à relire | កម្រិតជំនាញ | Skill Level | hr_skills |
| ⏳ à relire | ប្រភេទជំនាញ | Skill Type | hr_skills |
| ⏳ à relire | ជំនាញ | Skills | hr_skills |
| ⏳ à relire | ប្រវត្តិជំនាញ | Skills History | hr_skills |
| ⏳ à relire | បញ្ជីជំនាញ | Skills Inventory | hr_skills |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់ត្រូវតែនៅក្រោយកាលបរិច្ឆេទចាប់ផ្តើម។ | The end date must be after the start date. | hr_skills |
| ⏳ à relire | របាយការណ៍នេះផ្តល់ទិដ្ឋភាពទូទៅនៃវិញ្ញាបនបត្ររបស់បុគ្គលិកម្នាក់ៗ។ បង្កើតវានៅក្នុង កំណត់ផ្លាស់ប្តូរ ហើយបន្ថែមវាទៅលើបុគ្គលិក។ | This report will give you an overview of the certification per Employee. Create them in configuration and add them on the Employee. | hr_skills |
| ⏳ à relire | របាយការណ៍នេះផ្តល់ទិដ្ឋភាពទូទៅនៃជំនាញរបស់បុគ្គលិកម្នាក់ៗ។ បង្កើតវានៅក្នុង កំណត់ផ្លាស់ប្តូរ ហើយបន្ថែមវាទៅលើបុគ្គលិក។ | This report will give you an overview of the skills per Employee. Create them in configuration and add them on the Employee. | hr_skills |
| ⏳ à relire | ការចូលរួមវគ្គបណ្តុះបណ្តាល | Training Attendances | hr_skills |
| ⏳ à relire | ចំណងជើងវគ្គបណ្តុះបណ្តាល | Training Title | hr_skills |
| ⏳ à relire | វិញ្ញាបនបត្រមានសុពលភាព | Valid certification | hr_skills |
| ⏳ à relire | សុពលភាព | Validity | hr_skills |
| ⏳ à relire | សុពលភាពចាប់ពី | Validity Start | hr_skills |
| ⏳ à relire | សុពលភាពរហូតដល់ | Validity Stop | hr_skills |
| ⏳ à relire | ឧ. ក្រុមហ៊ុន Odoo | e.g. Odoo Inc. | hr_skills |
| ⏳ à relire | ឧ. https://duolingo.com/course/xyz | e.g. https://duolingo.com/course/xyz | hr_skills |
| ⏳ à relire | គ្មានកំណត់ | indefinite | hr_skills |
| ⏳ à relire | គណនី | Account | l10n_account_withholding_tax |
| ⏳ à relire | ប្រសិនបើបើក ពន្ធនេះនឹងមិនប៉ះពាល់ដល់គណនីរបស់អ្នកទេ រហូតដល់ការកត់ត្រាការទូទាត់។ | If enabled, this tax will not affect your accounts until the registration of payments. | l10n_account_withholding_tax |
| ⏳ à relire | លេខលំដាប់ | Sequence Number | l10n_account_withholding_tax |
| ⏳ à relire | លំដាប់នេះនឹងត្រូវប្រើដើម្បីបង្កើតលេខលំនាំដើមលើជួរពន្ធកាត់ទុកនៃការទូទាត់។ | This sequence will be used to generate default numbers on payment withholding lines. | l10n_account_withholding_tax |
| ⏳ à relire | ចំនួនទឹកប្រាក់កាត់ទុកសរុប | Total Withheld Amount | l10n_account_withholding_tax |
| ⏳ à relire | ចំនួនទឹកប្រាក់កាត់ទុក | Withheld Amount | l10n_account_withholding_tax |
| ⏳ à relire | កាត់ពន្ធទុកពេលទូទាត់ | Withhold On Payment | l10n_account_withholding_tax |
| ⏳ à relire | កាត់ពន្ធទុក | Withhold Tax Amounts | l10n_account_withholding_tax |
| ⏳ à relire | កាត់ចំនួនពន្ធទុកពីចំនួនទឹកប្រាក់ទូទាត់។ | Withhold tax amounts from the payment amount. | l10n_account_withholding_tax |
| ⏳ à relire | ពន្ធកាត់ទុក | Withholding | l10n_account_withholding_tax |
| ⏳ à relire | ជួរពន្ធកាត់ទុក | Withholding Lines | l10n_account_withholding_tax |
| ⏳ à relire | លំដាប់ពន្ធកាត់ទុក | Withholding Sequence | l10n_account_withholding_tax |
| ⏳ à relire | ចំនួនពន្ធកាត់ទុក | Withholding amount | l10n_account_withholding_tax |
| ⏳ à relire | មូលដ្ឋានគិតពន្ធកាត់ទុក | Withholding base | l10n_account_withholding_tax |
| ⏳ à relire | គូប៉ុង កាតភក្ដីភាព ប្រូម៉ូសិន បញ្ចុះតម្លៃ កាតអំណោយ កាបូបអេឡិចត្រូនិក | Coupons Loyalty Cards Promos Discount Gift Cards eWallets | loyalty |
| ⏳ à relire | កាតភក្ដីភាពសកម្ម | Active loyalty cards | loyalty |
| ⏳ à relire | បន្ថែមរង្វាន់ | Add a reward | loyalty |
| ⏳ à relire | បន្ថែមច្បាប់ | Add a rule | loyalty |
| ⏳ à relire | ពេលបង្កើត | At Creation | loyalty |
| ⏳ à relire | អាចប្រើនៅ | Available On | loyalty |
| ⏳ à relire | ទិញ X ថែម Y | Buy X Get Y | loyalty |
| ⏳ à relire | ផែនការទំនាក់ទំនង | Communication Plan | loyalty |
| ⏳ à relire | ការទំនាក់ទំនង | Communications | loyalty |
| ⏳ à relire | ច្បាប់តាមលក្ខខណ្ឌ | Conditional rules | loyalty |
| ⏳ à relire | ចំនួនគូប៉ុង | Coupon Count | loyalty |
| ⏳ à relire | គូប៉ុង | Coupons | loyalty |
| ⏳ à relire | បង្កើតថ្មីពីដំបូង ឬប្រើគំរូណាមួយខាងក្រោម។ | Create a new one from scratch, or use one of the templates below. | loyalty |
| ⏳ à relire | បង្កើតថ្មីពីដំបូង ឬប្រើគំរូណាមួយខាងក្រោម៖ | Create one from scratch, or use a templates below: | loyalty |
| ⏳ à relire | កំណត់កូដបញ្ចុះតម្លៃលើច្បាប់តាមលក្ខខណ្ឌ រួចចែករំលែកវាជាមួយអតិថិជនរបស់អ្នក ដើម្បីទទួលបានរង្វាន់។ | Define Discount codes on conditional rules then share it with your customers for rewards. | loyalty |
| ⏳ à relire | បញ្ចុះតម្លៃ និងភក្ដីភាព | Discount & Loyalty | loyalty |
| ⏳ à relire | កូដបញ្ចុះតម្លៃ | Discount Code | loyalty |
| ⏳ à relire | បង្ហាញជា | Displayed as | loyalty |
| ⏳ à relire | ជំរុញឱ្យអតិថិជនត្រឡប់មកទិញម្តងទៀត ដោយផ្ញើកូដគូប៉ុងតែមួយគត់ ប្រើបានតែម្តង សម្រាប់ការទិញលើកក្រោយ នៅពេលអតិថិជនទិញអ្វីមួយនៅហាងរបស់អ្នក។ | Drive repeat purchases by sending a unique, single-use coupon code for the next purchase when a customer buys something in your store. | loyalty |
| ⏳ à relire | ច្បាប់នីមួយៗអាចផ្តល់ពិន្ទុដល់អតិថិជន ដែលគាត់អាចប្តូរយករង្វាន់បាន | Each rule can grant points to the customer he will be able to exchange against rewards | loyalty |
| ⏳ à relire | គំរូអ៊ីមែល | Email Template | loyalty |
| ⏳ à relire | គំរូអ៊ីមែល | Email template | loyalty |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់ | End date | loyalty |
| ⏳ à relire | បង្កើត និងចែករំលែកកូដគូប៉ុងដោយដៃ។ វាអាចប្រើក្នុង eCommerce ចំណុចលក់ ឬការបញ្ជាទិញធម្មតា ដើម្បីទទួលយករង្វាន់។ អ្នកអាចកំណត់លក្ខខណ្ឌនៃការប្រើប្រាស់វា តាមរយៈច្បាប់តាមលក្ខខណ្ឌ។ | Generate & share coupon codes manually. It can be used in eCommerce, Point of Sale or regular orders to claim the Reward. You can define constraints on its usage through conditional rule. | loyalty |
| ⏳ à relire | បង្កើតគូប៉ុង | Generate Coupons | loyalty |
| ⏳ à relire | បង្កើតកាតអំណោយ | Generate Gift Cards | loyalty |
| ⏳ à relire | បង្កើតកាបូបអេឡិចត្រូនិក | Generate eWallet | loyalty |
| ⏳ à relire | កាតអំណោយ | Gift Card | loyalty |
| ⏳ à relire | ផលិតផលកាតអំណោយ | Gift Card Products | loyalty |
| ⏳ à relire | កាតអំណោយត្រូវបានបង្កើតដោយដៃ ឬផ្ញើតាមអ៊ីមែលដោយស្វ័យប្រវត្តិ នៅពេលអតិថិជនបញ្ជាទិញផលិតផលកាតអំណោយ។ បន្ទាប់មក កាតអំណោយអាចប្រើដើម្បីទូទាត់ការបញ្ជាទិញ។ | Gift Cards are created manually or automatically sent by email when the customer orders a gift card product. Then, Gift Cards can be used to pay orders. | loyalty |
| ⏳ à relire | កាតអំណោយ និងកាបូបអេឡិចត្រូនិក | Gift cards & eWallet | loyalty |
| ⏳ à relire | ផ្តល់ 1 ក្រេឌីតសម្រាប់ទំនិញនីមួយៗដែលបានទិញ រួចផ្តល់រង្វាន់ជាទំនិញ Y មុខដល់អតិថិជន ជាថ្នូរនឹង X ក្រេឌីត។ | Grant 1 credit for each item bought then reward the customer with Y items in exchange of X credits. | loyalty |
| ⏳ à relire | មុខ | Items | loyalty |
| ⏳ à relire | កម្រិត | Limit | loyalty |
| ⏳ à relire | កំណត់ការប្រើប្រាស់ | Limit Usage | loyalty |
| ⏳ à relire | កាតភក្ដីភាព | Loyalty Cards | loyalty |
| ⏳ à relire | ការប្រើប្រាស់អតិបរមា | Max Usage | loyalty |
| ⏳ à relire | គូប៉ុងសម្រាប់ការបញ្ជាទិញលើកក្រោយ | Next Order Coupons | loyalty |
| ⏳ à relire | រកមិនឃើញកម្មវិធីភក្ដីភាពទេ។ | No loyalty program found. | loyalty |
| ⏳ à relire | រកមិនឃើញកម្មវិធីទេ។ | No program found. | loyalty |
| ⏳ à relire | ពិន្ទុ | Points | loyalty |
| ⏳ à relire | ឯកតាពិន្ទុ | Points Unit | loyalty |
| ⏳ à relire | ឈ្មោះពិន្ទុនៅលើវិបផតថល | Portal Point Name | loyalty |
| ⏳ à relire | ឈ្មោះកម្មវិធី | Program Name | loyalty |
| ⏳ à relire | ប្រភេទកម្មវិធី | Program Type | loyalty |
| ⏳ à relire | លក្ខខណ្ឌចាប់ផ្តើមកម្មវិធី | Program trigger | loyalty |
| ⏳ à relire | ប្រូម៉ូសិន | Promotions | loyalty |
| ⏳ à relire | រង្វាន់ | Rewards | loyalty |
| ⏳ à relire | ច្បាប់ និងរង្វាន់ | Rules & Rewards | loyalty |
| ⏳ à relire | កំណត់ច្បាប់តាមលក្ខខណ្ឌលើការបញ្ជាទិញ ដែលនឹងផ្តល់សិទ្ធិទទួលរង្វាន់ដល់អតិថិជន | Set up conditional rules on the order that will give access to rewards for customers | loyalty |
| ⏳ à relire | បង្ហាញឯកតាពិន្ទុ | Show points Unit | loyalty |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់ត្រូវបានរាប់បញ្ចូលក្នុងរយៈពេលសុពលភាពនៃកម្មវិធីនេះ | The end date is included in the validity period of this program | loyalty |
| ⏳ à relire | កាលបរិច្ឆេទចាប់ផ្តើមត្រូវបានរាប់បញ្ចូលក្នុងរយៈពេលសុពលភាពនៃកម្មវិធីនេះ | The start date is included in the validity period of this program | loyalty |
| ⏳ à relire | កម្មវិធីនេះប្រើសម្រាប់តែតារាងតម្លៃទាំងនេះប៉ុណ្ណោះ។ | This program is specific to this pricelist set. | loyalty |
| ⏳ à relire | ចំនួនការបញ្ជាទិញសរុប | Total Order Count | loyalty |
| ⏳ à relire | ប្រើពិន្ទុលើ | Use points on | loyalty |
| ⏳ à relire | ពេល | When | loyalty |
| ⏳ à relire | ពេលឈានដល់ | When Reaching | loyalty |
| ⏳ à relire | នៅពេលអតិថិជនបញ្ជាទិញ ពួកគេប្រមូលពិន្ទុ ដែលអាចប្តូរយករង្វាន់លើការបញ្ជាទិញបច្ចុប្បន្ន ឬលើការបញ្ជាទិញលើកក្រោយ។ | When customers make an order, they accumulate points they can exchange for rewards on the current order or on a future one. | loyalty |
| ⏳ à relire | នៅពេលបង្កើតគូប៉ុង អ្នកអាចកំណត់ចំនួនពិន្ទុជាក់លាក់ ដែលអាចប្តូរយករង្វាន់បាន។ | When generating coupon, you can define a specific points value that can be exchanged for rewards. | loyalty |
| ⏳ à relire | ឧ. បញ្ចុះតម្លៃ 10% លើកុំព្យូទ័រយួរដៃ | e.g. 10% discount on laptops | loyalty |
| ⏳ à relire | កាបូបអេឡិចត្រូនិក | eWallet | loyalty |
| ⏳ à relire | ផលិតផលកាបូបអេឡិចត្រូនិក | eWallet Products | loyalty |
| ⏳ à relire | កាបូបអេឡិចត្រូនិកត្រូវបានបង្កើតដោយដៃ ឬដោយស្វ័យប្រវត្តិ នៅពេលអតិថិជនបញ្ជាទិញផលិតផលកាបូបអេឡិចត្រូនិក។ បន្ទាប់មក កាបូបអេឡិចត្រូនិកត្រូវបានស្នើឱ្យប្រើពេលទូទាត់ ដើម្បីបង់ការបញ្ជាទិញ។ | eWallets are created manually or automatically when the customer orders a eWallet product. Then, eWallets are proposed during the checkout, to pay orders. | loyalty |
| ⏳ à relire | ដង | usages | loyalty |
| ⏳ à relire | ដងបានប្រើ) | used) | loyalty |
| ⏳ à relire | %(author name)s ពី %(channel name)s | %(author name)s from %(channel name)s | mail |
| ⏳ à relire | %(author)s បានចាប់ផ្ដើមការហៅ។ | %(author)s started a call. | mail |
| ⏳ à relire | %(caller)s បានចាប់ផ្ដើមការហៅ | %(caller)s started a call | mail |
| ⏳ à relire | %(date)s នៅម៉ោង %(time)s | %(date)s at %(time)s | mail |
| ⏳ à relire | %(emoji)s ប្រតិកម្មដោយ %(person)s | %(emoji)s reacted by %(person)s | mail |
| ⏳ à relire | %(emoji)s ប្រតិកម្មដោយ %(person1)s និង %(person2)s | %(emoji)s reacted by %(person1)s and %(person2)s | mail |
| ⏳ à relire | %(emoji)s ប្រតិកម្មដោយ %(person1)s, %(person2)s, %(person3)s និង %(count)s នាក់ផ្សេងទៀត | %(emoji)s reacted by %(person1)s, %(person2)s, %(person3)s, and %(count)s others | mail |
| ⏳ à relire | %(emoji)s ប្រតិកម្មដោយ %(person1)s, %(person2)s, %(person3)s និង 1 នាក់ផ្សេងទៀត | %(emoji)s reacted by %(person1)s, %(person2)s, %(person3)s, and 1 other | mail |
| ⏳ à relire | %(emoji)s ប្រតិកម្មដោយ %(person1)s, %(person2)s និង %(person3)s | %(emoji)s reacted by %(person1)s, %(person2)s, and %(person3)s | mail |
| ⏳ à relire | %(extraCount)s ទៀត | %(extraCount)s more | mail |
| ⏳ à relire | %(open_samp)sEscape%(close_samp)s %(open_em)sដើម្បី%(open_cancel)sបោះបង់%(close_cancel)s%(close_em)s, %(open_samp)sCTRL-Enter%(close_samp)s %(open_em)sដើម្បី%(open_save)sរក្សាទុក%(close_save)s%(close_em)s | %(open_samp)sEscape%(close_samp)s %(open_em)sto %(open_cancel)scancel%(close_cancel)s%(close_em)s, %(open_samp)sCTRL-Enter%(close_samp)s %(open_em)sto %(open_save)ssave%(close_save)s%(close_em)s | mail |
| ⏳ à relire | %(open_samp)sEscape%(close_samp)s %(open_em)sដើម្បី%(open_cancel)sបោះបង់%(close_cancel)s%(close_em)s, %(open_samp)sEnter%(close_samp)s %(open_em)sដើម្បី%(open_save)sរក្សាទុក%(close_save)s%(close_em)s | %(open_samp)sEscape%(close_samp)s %(open_em)sto %(open_cancel)scancel%(close_cancel)s%(close_em)s, %(open_samp)sEnter%(close_samp)s %(open_em)sto %(open_save)ssave%(close_save)s%(close_em)s | mail |
| ⏳ à relire | %(user)s បានប្ដូរឈ្មោះឆានែលទៅជា %(name)s | %(user)s changed the channel name to %(name)s | mail |
| ⏳ à relire | %(user)s បានប្ដូរឈ្មោះខ្សែសារទៅជា %(name)s | %(user)s changed the thread name to %(name)s | mail |
| ⏳ à relire | %(user)s បានលុបខ្សែសារ "%(thread_name)s" | %(user)s deleted the thread "%(thread_name)s" | mail |
| ⏳ à relire | រកឃើញសារ %s | %s messages found | mail |
| ⏳ à relire | (រក្សាទម្រង់អក្សរ) | (Keep formatting) | mail |
| ⏳ à relire | (លុបទម្រង់អក្សរ) | (Remove formatting) | mail |
| ⏳ à relire | (បកប្រែពី៖ %(language)s) | (Translated from: %(language)s) | mail |
| ⏳ à relire | (ការបកប្រែបរាជ័យ៖ %(error)s) | (Translation Failure: %(error)s) | mail |
| ⏳ à relire | (ពី | (from | mail |
| ⏳ à relire | ---------- សារដែលបានបញ្ជូនបន្ត ---------- | ---------- Forwarded message ---------- | mail |
| ⏳ à relire | រកឃើញសារ 1 | 1 message found | mail |
| ⏳ à relire | សម្រាប់តែក្រុម "%(groupFullName)s" | Access restricted to group "%(groupFullName)s" | mail |
| ⏳ à relire | សកម្មភាព | Actions | mail |
| ⏳ à relire | បន្ថែមឯកសារភ្ជាប់ | Add Attachment | mail |
| ⏳ à relire | បន្ថែមអ្នកតាមដាន | Add Followers | mail |
| ⏳ à relire | ដាក់ផ្កាយ | Add Star | mail |
| ⏳ à relire | បន្ថែមអ្នកតាមដានឯកសារនេះ | Add followers to this document | mail |
| ⏳ à relire | មានបញ្ហាពេលផ្ញើអ៊ីមែល | An error occurred when sending an email | mail |
| ⏳ à relire | មានបញ្ហាពេលផ្ញើអ៊ីមែលលើ “%(record_name)s” | An error occurred when sending an email on “%(record_name)s” | mail |
| ⏳ à relire | មានបញ្ហាមិនរំពឹងទុក ពេលបង្កើតការជជែក។ | An unexpected error occurred during the creation of the chat. | mail |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបសារនេះជារៀងរហូតមែនទេ? | Are you sure you want to bid farewell to this message forever? | mail |
| ⏳ à relire | តើអ្នកពិតជាចង់បោះបង់សារដែលបានកំណត់ពេលមែនទេ? | Are you sure you want to cancel the scheduled message? | mail |
| ⏳ à relire | ចាត់ឱ្យ ... | Assign to ... | mail |
| ⏳ à relire | ចាត់ឱ្យខ្ញុំ | Assign to me | mail |
| ⏳ à relire | ចាត់ឱ្យ | Assigned to | mail |
| ⏳ à relire | កំពុងផ្ទុកចំនួនឯកសារភ្ជាប់... | Attachment counter loading... | mail |
| ⏳ à relire | ក្រុមដែលមានសិទ្ធិ | Authorized Group | mail |
| ⏳ à relire | ក្រុមដែលមានសិទ្ធិ | Authorized Groups | mail |
| ⏳ à relire | ចុះឈ្មោះក្រុមដោយស្វ័យប្រវត្តិ | Auto Subscribe Groups | mail |
| ⏳ à relire | ការចុះឈ្មោះដោយស្វ័យប្រវត្តិ | Auto Subscription | mail |
| ⏳ à relire | សារស្វ័យប្រវត្តិ | Automated message | mail |
| ⏳ à relire | អាសយដ្ឋានក្នុងបញ្ជីខ្មៅ | Blacklisted Address | mail |
| ⏳ à relire | អ៊ីមែលត្រឡប់ | Bounce | mail |
| ⏳ à relire | បានត្រឡប់មកវិញ | Bounced | mail |
| ⏳ à relire | តាមអ៊ីមែល | By Emails | mail |
| ⏳ à relire | ការហៅមានរយៈពេល %(duration)s។ | Call lasted %(duration)s. | mail |
| ⏳ à relire | បោះបង់សារ | Cancel Message | mail |
| ⏳ à relire | ចម្លើយគំរូ | Canned Responses | mail |
| ⏳ à relire | ស្វែងរកចម្លើយគំរូ | Canned Responses Search | mail |
| ⏳ à relire | ចម្លើយគំរូ | Canned response | mail |
| ⏳ à relire | ចម្លើយគំរូដែលនឹងត្រូវជំនួសដោយស្វ័យប្រវត្តិដោយខ្លឹមសារវែងជាងក្នុងសាររបស់អ្នក។ វាយ '::' តាមពីក្រោយដោយឈ្មោះផ្លូវកាត់របស់អ្នក (ឧ. ::hello) ដើម្បីប្រើក្នុងសាររបស់អ្នក។ | Canned response that will automatically be substituted with longer content in your messages. Type '::' followed by the name of your shortcut (e.g. ::hello) to use in your messages. | mail |
| ⏳ à relire | ចម្លើយគំរូ | Canned responses | mail |
| ⏳ à relire | ជម្រើសជជែក | Chat Options | mail |
| ⏳ à relire | ការជជែក | Chats | mail |
| ⏳ à relire | លុបម៉ោង | Clear Time | mail |
| ⏳ à relire | ចុចដើម្បីមើលឯកសារភ្ជាប់ | Click to see the attachments | mail |
| ⏳ à relire | បិទពពុះជជែក | Close Chat Bubble | mail |
| ⏳ à relire | បិទផ្ទាំងជជែក (ESC) | Close Chat Window (ESC) | mail |
| ⏳ à relire | បិទការស្វែងរក | Close Search | mail |
| ⏳ à relire | បិទការសន្ទនាទាំងអស់ | Close all conversations | mail |
| ⏳ à relire | ប៊ូតុងបិទ | Close button | mail |
| ⏳ à relire | បិទការស្វែងរក | Close search | mail |
| ⏳ à relire | ប្រើញឹកញាប់មែនទេ? ដំឡើងកម្មវិធីនេះ ដើម្បីបើកបានរហ័ស និងងាយស្រួល! | Come here often? Install the app for quick and easy access! | mail |
| ⏳ à relire | អបអរសាទរ អ្នកបានបញ្ចប់សកម្មភាពទាំងអស់ហើយ។ | Congratulations, you're done with your activities. | mail |
| ⏳ à relire | អបអរសាទរ ប្រអប់សាររបស់អ្នកទទេ | Congratulations, your inbox is empty | mail |
| ⏳ à relire | ការភ្ជាប់បរាជ័យ | Connection failed | mail |
| ⏳ à relire | ខ្លឹមសារដែលនឹងជំនួសផ្លូវកាត់ដែលអ្នកបានជ្រើសរើសដោយស្វ័យប្រវត្តិ។ អ្នកនៅតែអាចកែខ្លឹមសារនេះបាន មុនពេលផ្ញើសារ។ | Content that will automatically replace the shortcut of your choosing. This content can still be adapted before sending your message. | mail |
| ⏳ à relire | បន្តជាមួយផ្ទាំងសរសេរសារពេញ? | Continue with Full Composer? | mail |
| ⏳ à relire | ការសន្ទនា | Conversations | mail |
| ⏳ à relire | ចម្លងទៅក្ដារតម្បៀតខ្ទាស់ | Copy to Clipboard | mail |
| ⏳ à relire | បង្កើត %s | Create %s | mail |
| ⏳ à relire | កំពុងបង្កើតកំណត់ត្រាថ្មី... | Creating a new record... | mail |
| ⏳ à relire | ថ្ងៃផុតកំណត់ | Deadline | mail |
| ⏳ à relire | លុបការមើលជាមុនទាំងអស់ | Delete all previews | mail |
| ⏳ à relire | ឯកសារដែលបានលុប | Deleted document | mail |
| ⏳ à relire | ការផ្ញើបរាជ័យ | Delivery failure | mail |
| ⏳ à relire | ត្រូវបានចាត់ទុកជាសារឥតបានការ | Detected As Spam | mail |
| ⏳ à relire | បោះបង់ការកែប្រែ | Discard editing | mail |
| ⏳ à relire | ពិភាក្សា | Discuss | mail |
| ⏳ à relire | បិទ | Dismiss | mail |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបការមើលជាមុននេះមែនទេ? | Do you really want to delete this preview? | mail |
| ⏳ à relire | រួចរាល់ & កំណត់សកម្មភាពបន្ទាប់ | Done & Schedule Next | mail |
| ⏳ à relire | រួចរាល់ និងកំណត់សកម្មភាពបន្ទាប់ | Done and Schedule Next | mail |
| ⏳ à relire | ទម្លាក់ឯកសារនៅទីនេះ | Drop Files here | mail |
| ⏳ à relire | ដល់កំណត់ក្នុងរយៈពេល | Due in | mail |
| ⏳ à relire | ដល់កំណត់ក្នុងរយៈពេល %s ថ្ងៃ | Due in %s days | mail |
| ⏳ à relire | ដល់កំណត់នៅថ្ងៃ | Due on | mail |
| ⏳ à relire | អ៊ីមែលស្ទួន | Duplicated Email | mail |
| ⏳ à relire | កែប្រែការជាវរបស់ %(name)s | Edit Subscription of %(name)s | mail |
| ⏳ à relire | កែប្រែស្លាក | Edit Tags | mail |
| ⏳ à relire | កែប្រែការជាវ | Edit subscription | mail |
| ⏳ à relire | ផ្ញើអ៊ីមែលបរាជ័យ៖ %(modelName)s | Email Failure: %(modelName)s | mail |
| ⏳ à relire | រូបអារម្មណ៍ | Emojis | mail |
| ⏳ à relire | បើក | Enable | mail |
| ⏳ à relire | ព័ត៌មានបន្ថែម | Extra info | mail |
| ⏳ à relire | បរាជ័យ៖ %(modelName)s | Failure: %(modelName)s | mail |
| ⏳ à relire | ឯកសារ | Files | mail |
| ⏳ à relire | ត្រងសារ | Filter Messages | mail |
| ⏳ à relire | បង្រួម | Fold | mail |
| ⏳ à relire | តាមដាន | Follow | mail |
| ⏳ à relire | សម្រាប់តែអ្នកតាមដាន | Followers only | mail |
| ⏳ à relire | កំពុងតាមដាន | Following | mail |
| ⏳ à relire | ទម្រង់អក្សរអាចស្ដារវិញបាន តែក្នុងផ្ទាំងសរសេរសារពេញប៉ុណ្ណោះ។ | Formatting can only be restored in Full Composer. | mail |
| ⏳ à relire | បញ្ជូនបន្ត | Forward | mail |
| ⏳ à relire | បញ្ជូនសារបន្ត | Forward Message | mail |
| ⏳ à relire | ពី៖ | From: | mail |
| ⏳ à relire | ការជជែកជាក្រុម | Grouped Chat | mail |
| ⏳ à relire | ភ្ញៀវ | Guest | mail |
| ⏳ à relire | លាក់ការសន្ទនាទាំងអស់ | Hide all conversations | mail |
| ⏳ à relire | ក្នុង Odoo | In Odoo | mail |
| ⏳ à relire | បញ្ចូលចម្លើយគំរូ | Insert a Canned response | mail |
| ⏳ à relire | ដំឡើង Odoo | Install Odoo | mail |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលមិនត្រឹមត្រូវ | Invalid email address | mail |
| ⏳ à relire | អាសយដ្ឋានអ្នកផ្ញើមិនត្រឹមត្រូវ | Invalid from address | mail |
| ⏳ à relire | អញ្ជើញ "%s" | Invite "%s" | mail |
| ⏳ à relire | អញ្ជើញមិត្តរួមការងារ | Invite teammates | mail |
| ⏳ à relire | អញ្ជើញមិត្តរួមការងារតាមអ៊ីមែល | Invite teammates via email | mail |
| ⏳ à relire | ជាសមាជិក | Is Member | mail |
| ⏳ à relire | ចូលរួម | Join | mail |
| ⏳ à relire | ទៅកាន់ | Jump | mail |
| ⏳ à relire | ទៅកាន់សារថ្មីបំផុត | Jump to Present | mail |
| ⏳ à relire | ពេលចុងក្រោយដែលចម្លើយគំរូនេះត្រូវបានប្រើ | Last time this canned_response was used | mail |
| ⏳ à relire | ចាកចេញ | Leave | mail |
| ⏳ à relire | បញ្ជីសកម្មភាព | List Activity | mail |
| ⏳ à relire | បង្ហាញបន្ថែម | Load more | mail |
| ⏳ à relire | កត់ចំណាំ | Log | mail |
| ⏳ à relire | កត់ចំណាំផ្ទៃក្នុង… | Log an internal note… | mail |
| ⏳ à relire | កត់ចំណាំ | Log note | mail |
| ⏳ à relire | អ៊ីមែល | Mail | mail |
| ⏳ à relire | ទម្រង់ឆានែលសារ | Mail Channel Form | mail |
| ⏳ à relire | អ៊ីមែលផ្ញើបរាជ័យ | Mail Failures | mail |
| ⏳ à relire | គ្រប់គ្រងគំរូ | Manage Templates | mail |
| ⏳ à relire | សម្គាល់ថារួចរាល់ | Mark Done | mail |
| ⏳ à relire | សម្គាល់ទាំងអស់ថាបានអាន | Mark all read | mail |
| ⏳ à relire | សម្គាល់ថាបានអាន | Mark as Read | mail |
| ⏳ à relire | សម្គាល់ថារួចរាល់ | Mark as done | mail |
| ⏳ à relire | សមាជិកនៃក្រុមទាំងនោះនឹងត្រូវបន្ថែមជាអ្នកតាមដានដោយស្វ័យប្រវត្តិ។ ចំណាំថាពួកគេអាចគ្រប់គ្រងការចុះឈ្មោះរបស់ខ្លួនដោយផ្ទាល់ ប្រសិនបើចាំបាច់។ | Members of those groups will automatically added as followers. Note that they will be able to manage their subscription manually if necessary. | mail |
| ⏳ à relire | ផ្ញើសារទៅ "%(subChannelName)s" | Message "%(subChannelName)s" | mail |
| ⏳ à relire | ផ្ញើសារទៅ #%(threadName)s… | Message #%(threadName)s… | mail |
| ⏳ à relire | ផ្ញើសារទៅ %(thread name)s… | Message %(thread name)s… | mail |
| ⏳ à relire | បានចម្លងសារ! | Message Copied! | mail |
| ⏳ à relire | ចម្លងសារមិនបាន (គ្មានការអនុញ្ញាត?)! | Message Copy Failed (Permission denied?)! | mail |
| ⏳ à relire | ចម្លងតំណសារមិនបាន (គ្មានការអនុញ្ញាត?)! | Message Link Copy Failed (Permission denied?)! | mail |
| ⏳ à relire | បានផ្ញើសារលើ "%s" | Message posted on "%s" | mail |
| ⏳ à relire | សារដែលបានសម្គាល់ថាបានអាន នឹងបង្ហាញក្នុងប្រវត្តិ។ | Messages marked as read will appear in the history. | mail |
| ⏳ à relire | ខ្វះអាសយដ្ឋានអ៊ីមែល | Missing email address | mail |
| ⏳ à relire | ខ្វះអាសយដ្ឋានអ្នកផ្ញើ | Missing from address | mail |
| ⏳ à relire | សកម្មភាពផ្សេងទៀត | More Actions | mail |
| ⏳ à relire | តួនាទីរបស់ខ្ញុំ | My Roles | mail |
| ⏳ à relire | សារថ្មី | New message | mail |
| ⏳ à relire | សារថ្មីនឹងបង្ហាញនៅទីនេះ។ | New messages appear here. | mail |
| ⏳ à relire | ព្រឹកថ្ងៃច័ន្ទក្រោយ | Next Monday Morning | mail |
| ⏳ à relire | សប្ដាហ៍ក្រោយ | Next Week | mail |
| ⏳ à relire | គ្មានអ្នកតាមដាន | No Followers | mail |
| ⏳ à relire | រកមិនឃើញចម្លើយគំរូទេ។ តោះបង្កើតមួយ! | No canned response found. Let's create one! | mail |
| ⏳ à relire | គ្មានខ្លឹមសារ។ | No content. | mail |
| ⏳ à relire | មិនទាន់មានការសន្ទនានៅឡើយ... | No conversation yet... | mail |
| ⏳ à relire | គ្មានសារក្នុងប្រវត្តិ | No history messages | mail |
| ⏳ à relire | រកមិនឃើញសារ | No messages found | mail |
| ⏳ à relire | រកមិនឃើញតួនាទីទេ។ តោះបង្កើតមួយ! | No roles found. Let's create one! | mail |
| ⏳ à relire | គ្មានគំរូដែលបានរក្សាទុក | No saved templates | mail |
| ⏳ à relire | គ្មានសារដែលបានដាក់ផ្កាយ | No starred messages | mail |
| ⏳ à relire | រកមិនឃើញខ្សែសារ។ | No thread found. | mail |
| ⏳ à relire | រកមិនឃើញអ្នកប្រើ | No users found | mail |
| ⏳ à relire | គ្មានការគ្រោងទុក | None planned | mail |
| ⏳ à relire | ការជូនដំណឹង | Notification | mail |
| ⏳ à relire | បានអនុញ្ញាតការជូនដំណឹង | Notifications allowed | mail |
| ⏳ à relire | បានរារាំងការជូនដំណឹង | Notifications blocked | mail |
| ⏳ à relire | ជូនដំណឹងដល់អ្នកទាំងអស់ | Notify everyone | mail |
| ⏳ à relire | ជូនដំណឹងទៅមនុស្សច្រើននាក់ក្នុងពេលតែមួយ ដោយ @-លើកឡើងតួនាទីក្នុងការសន្ទនា។ | Notify multiple people at once by @-mentioning roles in conversations. | mail |
| ⏳ à relire | ជូនដំណឹងដល់អ្នកប្រើដែលមានតួនាទីនេះ | Notify users with this role | mail |
| ⏳ à relire | ជូនដំណឹងដល់អ្នកប្រើដែលមានតួនាទីនេះ និងមានសិទ្ធិមើលឆានែលនេះ | Notify users with this role who have permission to view this channel | mail |
| ⏳ à relire | Odoo នឹងមិនផ្ញើការជូនដំណឹងលើឧបករណ៍នេះទេ។ | Odoo will not send notifications on this device. | mail |
| ⏳ à relire | Odoo នឹងផ្ញើការជូនដំណឹងលើឧបករណ៍នេះ! | Odoo will send notifications on this device! | mail |
| ⏳ à relire | នៅ | On | mail |
| ⏳ à relire | បើកម៉ឺនុយសកម្មភាព | Open Actions Menu | mail |
| ⏳ à relire | បើកឆានែល | Open Channel | mail |
| ⏳ à relire | បើកផ្ទាំងសរសេរសារពេញ | Open Full Composer | mail |
| ⏳ à relire | បើកកាត | Open card | mail |
| ⏳ à relire | បើកការមើលជាមុនក្នុងផ្ទាំងដាច់ដោយឡែក។ | Open preview in a separate window. | mail |
| ⏳ à relire | បានបដិសេធមិនទទួល | Opted Out | mail |
| ⏳ à relire | សារដើមត្រូវបានលុប | Original message was deleted | mail |
| ⏳ à relire | អវត្តមានពីថ្ងៃ | Out Of Office From | mail |
| ⏳ à relire | អវត្តមានពីការិយាល័យ | Out-of-office | mail |
| ⏳ à relire | សារពេលអវត្តមាន | Out-of-office message | mail |
| ⏳ à relire | ចេញ | Outgoing | mail |
| ⏳ à relire | ជ្រើសរើសម៉ោងជាក់លាក់ | Pick a specific time | mail |
| ⏳ à relire | បានគ្រោងទុក | Planned | mail |
| ⏳ à relire | សកម្មភាពដែលបានគ្រោងទុក | Planned Activities | mail |
| ⏳ à relire | សូមបញ្ចូលអ៊ីមែលដែលត្រឹមត្រូវ | Please provide a valid email | mail |
| ⏳ à relire | របៀបទទួលការជូនដំណឹងពីប្រវត្តិសារ៖ - តាមអ៊ីមែល៖ ការជូនដំណឹងត្រូវបានផ្ញើទៅអាសយដ្ឋានអ៊ីមែលរបស់អ្នក - ក្នុង Odoo៖ ការជូនដំណឹងបង្ហាញក្នុងប្រអប់សារ Odoo របស់អ្នក | Policy on how to handle Chatter notifications: - By Emails: notifications are sent to your email address - In Odoo: notifications appear in your Odoo Inbox | mail |
| ⏳ à relire | បើកឯកសារភ្ជាប់ក្នុងផ្ទាំងដាច់ដោយឡែក | Pop out Attachments | mail |
| ⏳ à relire | មិនអាចបើកក្នុងផ្ទាំងដាច់ដោយឡែកលើទូរស័ព្ទបានទេ។ | Pop out is not supported on mobile. | mail |
| ⏳ à relire | ឯកជនភាព | Privacy | mail |
| ⏳ à relire | កំពុងដំណើរការ | Processing | mail |
| ⏳ à relire | ឆានែលសាធារណៈ | Public Channel | mail |
| ⏳ à relire | កំពុងរង់ចាំផ្ញើ | Queued | mail |
| ⏳ à relire | ស្វែងរករហ័ស | Quick search | mail |
| ⏳ à relire | ស្វែងរករហ័ស… | Quick search… | mail |
| ⏳ à relire | បង្ហាញតិចវិញ | Read Less | mail |
| ⏳ à relire | អានបន្ថែម | Read More | mail |
| ⏳ à relire | ដកផ្កាយចេញ | Remove Star | mail |
| ⏳ à relire | ដកអ្នកតាមដាននេះចេញ | Remove this follower | mail |
| ⏳ à relire | ប្ដូរឈ្មោះខ្សែសារ | Rename Thread | mail |
| ⏳ à relire | ឆ្លើយតបទាំងអស់ | Reply All | mail |
| ⏳ à relire | កំណត់ពេលឡើងវិញ | Reschedule | mail |
| ⏳ à relire | កំណត់ទីតាំងដើមឡើងវិញ | Reset initial position | mail |
| ⏳ à relire | ត្រឡប់វិញ | Revert | mail |
| ⏳ à relire | ស្វែងរកតួនាទី | Roles Search | mail |
| ⏳ à relire | រក្សាទុកជាគំរូ | Save as Template | mail |
| ⏳ à relire | រក្សាទុកការកែប្រែ | Save editing | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាព | Schedule Activity | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាពលើកំណត់ត្រាដែលបានជ្រើសរើស | Schedule Activity On Selected Records | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាព ដើម្បីជួយអ្នកបំពេញការងារ។ | Schedule activities to help you get things done. | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាព | Schedule activity | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាព | Schedule an activity | mail |
| ⏳ à relire | កំណត់ពេលសកម្មភាពលើកំណត់ត្រាដែលបានជ្រើសរើស | Schedule an activity on selected records | mail |
| ⏳ à relire | សារដែលបានកំណត់ពេល | Scheduled Messages | mail |
| ⏳ à relire | ស្វែងរកក្រុម | Search Groups | mail |
| ⏳ à relire | ស្វែងរកសារ | Search Message | mail |
| ⏳ à relire | ស្វែងរកសារ | Search Messages | mail |
| ⏳ à relire | ស្វែងរកបន្ថែម... | Search More... | mail |
| ⏳ à relire | ប៊ូតុងស្វែងរក | Search button | mail |
| ⏳ à relire | ស្វែងរកឆានែល... | Search for a channel... | mail |
| ⏳ à relire | ស្វែងរកអ្នកប្រើ... | Search for a user... | mail |
| ⏳ à relire | កំពុងស្វែងរក | Search in progress | mail |
| ⏳ à relire | ជ្រើសរើសគំរូ | Select a Template | mail |
| ⏳ à relire | ជ្រើសរើសអ្នកប្រើ... | Select a user... | mail |
| ⏳ à relire | ផ្ញើ & អញ្ជើញថ្មីទៀត | Send & New Invitation | mail |
| ⏳ à relire | ផ្ញើអ៊ីមែល | Send Email | mail |
| ⏳ à relire | ផ្ញើការអញ្ជើញ | Send Invitation | mail |
| ⏳ à relire | ផ្ញើពេលក្រោយ | Send Later | mail |
| ⏳ à relire | ផ្ញើឥឡូវ | Send Now | mail |
| ⏳ à relire | ផ្ញើសារទៅអ្នកតាមដាន… | Send a message to followers… | mail |
| ⏳ à relire | ផ្ញើអ៊ីមែល | Send email | mail |
| ⏳ à relire | លុបសារនេះចោលជារៀងរហូតមែនទេ? | Send this message to the great trash can in the sky? | mail |
| ⏳ à relire | កំពុងផ្ញើ | Sending | mail |
| ⏳ à relire | កំណត់អ៊ីមែល | Set Email | mail |
| ⏳ à relire | កំណត់កាលបរិច្ឆេទផ្ញើ | Set Scheduled Date | mail |
| ⏳ à relire | កំណត់ សកម្ម ជា មិនពិត ដើម្បីលាក់ឆានែលដោយមិនចាំបាច់លុប។ | Set active to false to hide the channel without removing it. | mail |
| ⏳ à relire | ចែករំលែក | Shared | mail |
| ⏳ à relire | ផ្លូវកាត់ | Shortcut | mail |
| ⏳ à relire | បង្ហាញសកម្មភាពទាំងអស់ | Show All Activities | mail |
| ⏳ à relire | បង្ហាញអ្នកតាមដាន | Show Followers | mail |
| ⏳ à relire | បង្ហាញសកម្មភាពរបស់ខ្ញុំ | Show My Activities | mail |
| ⏳ à relire | បង្ហាញសកម្មភាព | Show activities | mail |
| ⏳ à relire | បង្ហាញខ្លឹមសារដែលបានកាត់ | Show trimmed content | mail |
| ⏳ à relire | កំពុងបង្ហាញសារ %(count)s ដំបូងដែលរកឃើញ។ សូមបង្រួមការស្វែងរក ឬរំកិលចុះដើម្បីមើលបន្ថែម។ | Showing the first %(count)s messages found. Narrow your search or scroll to see more. | mail |
| ⏳ à relire | បានដាក់ផ្កាយ | Starred | mail |
| ⏳ à relire | សារដែលបានដាក់ផ្កាយ | Starred message | mail |
| ⏳ à relire | សារដែលបានដាក់ផ្កាយ | Starred messages | mail |
| ⏳ à relire | ចាប់ផ្ដើមដោយ %(authorName)s | Started by %(authorName)s | mail |
| ⏳ à relire | កុំឱ្យខកខាន! បើកការជូនដំណឹង ដើម្បីកុំឱ្យខកខានសារណាមួយ។ | Stay tuned! Enable push notifications to never miss a message. | mail |
| ⏳ à relire | ឈប់ឆ្លើយតប | Stop replying | mail |
| ⏳ à relire | ខ្លឹមសារជំនួស | Substitution | mail |
| ⏳ à relire | ការជូនដំណឹងពីប្រព័ន្ធ | System notification | mail |
| ⏳ à relire | គំរូ | Templates | mail |
| ⏳ à relire | ការកំណត់ការជាវត្រូវបានអនុវត្តដោយជោគជ័យ។ | The subscription preferences were successfully applied. | mail |
| ⏳ à relire | សកម្មភាពនេះនឹងផ្ញើអ៊ីមែល។ | This action will send an email. | mail |
| ⏳ à relire | ការសន្ទនានេះមិនមានទេ។ | This conversation isn’t available. | mail |
| ⏳ à relire | អ៊ីមែលនេះស្ថិតក្នុងបញ្ជីខ្មៅសម្រាប់ការផ្ញើអ៊ីមែលទ្រង់ទ្រាយធំ។ ចុចដើម្បីដកចេញពីបញ្ជីខ្មៅ។ | This email is blacklisted for mass mailings. Click to unblacklist. | mail |
| ⏳ à relire | នេះជាការចាប់ផ្ដើមនៃក្រុម %(conversationName)s | This is the start of %(conversationName)s group | mail |
| ⏳ à relire | នេះជាការចាប់ផ្ដើមនៃឆានែល #%(channelName)s | This is the start of the #%(channelName)s channel | mail |
| ⏳ à relire | នេះជាការចាប់ផ្ដើមនៃការជជែកផ្ទាល់របស់អ្នកជាមួយ %(userName)s | This is the start of your direct chat with %(userName)s | mail |
| ⏳ à relire | សារនេះត្រូវបានផ្ញើរួចហើយ។ | This message has already been sent. | mail |
| ⏳ à relire | កំណត់ត្រានេះមានសកម្មភាពករណីលើកលែង។ | This record has an exception activity. | mail |
| ⏳ à relire | ខ្សែសារនេះលែងមានទៀតហើយ។ | This thread is no longer available. | mail |
| ⏳ à relire | រូបភាពខ្សែសារ | Thread Image | mail |
| ⏳ à relire | រូបភាពខ្សែសារ | Thread image | mail |
| ⏳ à relire | ទៅកាន់៖ | To: | mail |
| ⏳ à relire | ថ្ងៃនេះ៖ | Today: | mail |
| ⏳ à relire | បើក/បិទផ្ទាំងជ្រើសរូបអារម្មណ៍ | Toggle Emoji Picker | mail |
| ⏳ à relire | ថ្ងៃស្អែក | Tomorrow | mail |
| ⏳ à relire | រសៀលថ្ងៃស្អែក | Tomorrow Afternoon | mail |
| ⏳ à relire | ព្រឹកថ្ងៃស្អែក | Tomorrow Morning | mail |
| ⏳ à relire | ថ្ងៃស្អែក៖ | Tomorrow: | mail |
| ⏳ à relire | ប្រធានបទដែលពិភាក្សាក្នុងក្រុមនេះ... | Topics discussed in this group... | mail |
| ⏳ à relire | ការផ្លាស់ប្ដូរដែលបានកត់ត្រា | Tracked Changes | mail |
| ⏳ à relire | បកប្រែ | Translate | mail |
| ⏳ à relire | ការបកប្រែបរាជ័យ | Translation Failure | mail |
| ⏳ à relire | បើកការជូនដំណឹង | Turn on notifications | mail |
| ⏳ à relire | ដកការចាត់តាំង | Unassign | mail |
| ⏳ à relire | ដកការចាត់តាំងពីខ្ញុំ | Unassign from me | mail |
| ⏳ à relire | គ្មានឈ្មោះ | Unnamed | mail |
| ⏳ à relire | ដកការខ្ទាស់ | Unpin | mail |
| ⏳ à relire | ដកផ្កាយទាំងអស់ | Unstar all | mail |
| ⏳ à relire | ផ្ទុកឯកសារឡើង | Upload File | mail |
| ⏳ à relire | ផ្ទុកឯកសារឡើង | Upload file | mail |
| ⏳ à relire | ប្រើចម្លើយគំរូ ដើម្បីបញ្ចូលសារដែលសរសេររួចយ៉ាងរហ័សដោយ ::shortcut ។ អ្នកអាចកែអត្ថបទមុនពេលផ្ញើ។ | Use canned responses to quickly insert prewritten messages with ::shortcut . You can edit the text before sending. | mail |
| ⏳ à relire | អ្នកប្រើ | Users | mail |
| ⏳ à relire | ឆ្លើយតបស្វ័យប្រវត្តិពេលអវត្តមាន | Vacation Responder | mail |
| ⏳ à relire | មើលសកម្មភាពទាំងអស់ | View all activities | mail |
| ⏳ à relire | សំឡេង & វីដេអូ | Voice & Video | mail |
| ⏳ à relire | ការកំណត់សំឡេង និងវីដេអូ | Voice & Video Settings | mail |
| ⏳ à relire | សារជាសំឡេង | Voice Message | mail |
| ⏳ à relire | សូមស្វាគមន៍មកកាន់ #%(channelName)s! | Welcome to #%(channelName)s! | mail |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលរបស់ | What's the email address of | mail |
| ⏳ à relire | សរសេរមតិ | Write Feedback | mail |
| ⏳ à relire | ម្សិលមិញ | Yesterday | mail |
| ⏳ à relire | ម្សិលមិញ៖ | Yesterday: | mail |
| ⏳ à relire | អ្នកហៀបនឹងចាកចេញពីការសន្ទនាជាក្រុមនេះ ហើយនឹងលែងអាចចូលបាន លុះត្រាតែមានគេអញ្ជើញម្ដងទៀត។ តើអ្នកពិតជាចង់បន្តមែនទេ? | You are about to leave this group conversation and will no longer have access to it unless you are invited again. Are you sure you want to continue? | mail |
| ⏳ à relire | អ្នកលែងតាមដាន "%(thread_name)s" ហើយ។ | You are no longer following "%(thread_name)s". | mail |
| ⏳ à relire | អ្នកជាអ្នកគ្រប់គ្រងឆានែលនេះ។ តើអ្នកពិតជាចង់ចាកចេញមែនទេ? | You are the administrator of this channel. Are you sure you want to leave? | mail |
| ⏳ à relire | អ្នកអាចដាក់ផ្កាយលើសារណាមួយ ហើយវានឹងបង្ហាញក្នុងប្រអប់សារនេះ។ | You can mark any message as 'starred', and it shows up in this mailbox. | mail |
| ⏳ à relire | អ្នកអាចជជែកបានតែជាមួយអ្នកប្រើដែលមានស្រាប់ប៉ុណ្ណោះ។ | You can only chat with existing users. | mail |
| ⏳ à relire | អ្នកអាចជជែកបានតែជាមួយដៃគូដែលមានគណនីអ្នកប្រើផ្ទាល់ខ្លួនប៉ុណ្ណោះ។ | You can only chat with partners that have a dedicated user. | mail |
| ⏳ à relire | អ្នកអាចប្រើ '/' ដើម្បីបញ្ជាក់ថាអតិថិជនគ្មានលេខអត្តសញ្ញាណកម្មសារពើពន្ធ។ | You can use '/' to indicate that the customer has no Tax ID. | mail |
| ⏳ à relire | អ្នក៖ | You: | mail |
| ⏳ à relire | សារពេលអវត្តមានរបស់អ្នក... | Your out-of-office message... | mail |
| ⏳ à relire | ដោយ | by | mail |
| ⏳ à relire | ថ្ងៃហួសកំណត់៖ | days overdue: | mail |
| ⏳ à relire | ថ្ងៃ៖ | days: | mail |
| ⏳ à relire | រួចរាល់ | done | mail |
| ⏳ à relire | ឧ. សួស្តី តើខ្ញុំអាចជួយអ្វីបាន? | e.g. Hello, how may I help you? | mail |
| ⏳ à relire | ឧ. សួស្ដី | e.g. hello | mail |
| ⏳ à relire | ឧ. mail@example.com | e.g. mail@example.com | mail |
| ⏳ à relire | ឧ. ជំនួយ | e.g. support | mail |
| ⏳ à relire | សម្រាប់ | for | mail |
| ⏳ à relire | ក្នុងពីរបីវិនាទីទៀត | in a few seconds | mail |
| ⏳ à relire | ឥឡូវនេះ | now | mail |
| ⏳ à relire | នៅថ្ងៃ៖ | on: | mail |
| ⏳ à relire | បានសរសេរ | wrote | mail |
| ⏳ à relire | លក្ខណៈសម្បត្តិទាំងនេះត្រូវបានកំណត់ឱ្យ ត្រូវនឹងដំណើរការរបស់អ្នកផ្តល់សេវា និងការភ្ជាប់របស់ពួកគេជាមួយ Odoo សម្រាប់វិធីទូទាត់នេះ។ ការផ្លាស់ប្តូរណាមួយអាចបណ្តាលឱ្យមានកំហុស ហើយគួរសាកល្បងលើមូលដ្ឋានទិន្នន័យសាកល្បងជាមុនសិន។ | These properties are set to match the behavior of providers and that of their integration with Odoo regarding this payment method. Any change may result in errors and should be tested on a test database first. | payment |
| ⏳ à relire | កំណត់អ្នកផ្តល់សេវាទូទាត់ | Configure a payment provider | payment |
| ⏳ à relire | បើកវិធីទូទាត់ | Enable Payment Methods | payment |
| ⏳ à relire | មិនបានផ្សាយ | Unpublished | payment |
| ⏳ à relire | បានផ្សាយ | Published | payment |
| ⏳ à relire | គាំទ្រគ្រប់ប្រទេស។ | All countries are supported. | payment |
| ⏳ à relire | គាំទ្រគ្រប់រូបិយប័ណ្ណ។ | All currencies are supported. | payment |
| ⏳ à relire | ការព្រមាន មិនអាចបង្កើតអ្នកផ្តល់សេវាទូទាត់ពីប៊ូតុង ថ្មី បានទេ។ សូមប្រើសកម្មភាព ចម្លង ជំនួសវិញ។ | Warning Creating a payment provider from the CREATE button is not supported. Please use the Duplicate action instead. | payment |
| ⏳ à relire | អនុញ្ញាតការទូទាត់រហ័ស | Allow Express Checkout | payment |
| ⏳ à relire | អនុញ្ញាតឱ្យរក្សាទុកវិធីទូទាត់ | Allow Saving Payment Methods | payment |
| ⏳ à relire | សារពេលបានអនុញ្ញាត | Authorize Message | payment |
| ⏳ à relire | លទ្ធភាពប្រើប្រាស់ | Availability | payment |
| ⏳ à relire | វិធីដែលអាចប្រើបាន | Available methods | payment |
| ⏳ à relire | ម៉ាក | Brands | payment |
| ⏳ à relire | សារពេលបោះបង់ | Cancelled Message | payment |
| ⏳ à relire | ប្រមូលប្រាក់ដោយដៃ | Capture Amount Manually | payment |
| ⏳ à relire | ប្រមូលចំនួនទឹកប្រាក់ពី Odoo នៅពេលការដឹកជញ្ជូនបានបញ្ចប់។ ប្រើជម្រើសនេះ ប្រសិនបើអ្នកចង់កាត់ប្រាក់ពីកាតរបស់អតិថិជន តែនៅពេល អ្នកប្រាកដថាអាចដឹកទំនិញទៅឱ្យពួកគេបាន។ | Capture the amount from Odoo, when the delivery is completed. Use this if you want to charge your customers cards only when you are sure you can ship the goods to them. | payment |
| ⏳ à relire | ម៉ូឌុលដែលពាក់ព័ន្ធ | Corresponding Module | payment |
| ⏳ à relire | ប្រទេស | Countries | payment |
| ⏳ à relire | កំណត់លំដាប់បង្ហាញ | Define the display order | payment |
| ⏳ à relire | សារពេលរួចរាល់ | Done Message | payment |
| ⏳ à relire | សារជំនួយ | Help Message | payment |
| ⏳ à relire | ក្នុងរបៀបសាកល្បង ការទូទាត់មិនពិតត្រូវបានដំណើរការតាមផ្ទាំងទូទាត់សាកល្បង។ គួរប្រើរបៀបនេះនៅពេលកំណត់អ្នកផ្តល់សេវា។ | In test mode, a fake payment is processed through a test payment interface. This mode is advised when setting up the provider. | payment |
| ⏳ à relire | ដំឡើងអ្នកផ្តល់សេវាដែលអ្នកចង់បន្ថែម។ | Install the provider you want to add. | payment |
| ⏳ à relire | ស្ថានភាពដំឡើង | Installation State | payment |
| ⏳ à relire | ចំនួនទឹកប្រាក់អតិបរមា | Maximum Amount | payment |
| ⏳ à relire | រកមិនឃើញវិធីទូទាត់សម្រាប់អ្នកផ្តល់សេវាទូទាត់របស់អ្នកទេ។ | No payment methods found for your payment providers. | payment |
| ⏳ à relire | គ្មានអ្នកផ្តល់សេវា | No providers available | payment |
| ⏳ à relire | ការតាមដានការទូទាត់ | Payment Followup | payment |
| ⏳ à relire | ទម្រង់ទូទាត់ | Payment Form | payment |
| ⏳ à relire | អ្នកផ្តល់សេវាទូទាត់ | Payment provider | payment |
| ⏳ à relire | សារពេលកំពុងរង់ចាំ | Pending Message | payment |
| ⏳ à relire | វិធីទូទាត់ចម្បង | Primary Payment Method | payment |
| ⏳ à relire | អ្នកផ្តល់សេវា | Provider | payment |
| ⏳ à relire | អ្នកផ្តល់សេវា | Providers | payment |
| ⏳ à relire | ជ្រើសរើសប្រទេស។ ទុកទទេដើម្បីអនុញ្ញាតគ្រប់ប្រទេស។ | Select countries. Leave empty to allow any. | payment |
| ⏳ à relire | ជ្រើសរើសប្រទេស។ ទុកទទេដើម្បីឱ្យប្រើបានគ្រប់ទីកន្លែង។ | Select countries. Leave empty to make available everywhere. | payment |
| ⏳ à relire | ជ្រើសរើសរូបិយប័ណ្ណ។ ទុកទទេដើម្បីអនុញ្ញាតគ្រប់រូបិយប័ណ្ណ។ | Select currencies. Leave empty to allow any. | payment |
| ⏳ à relire | វិធីទូទាត់ដែលគាំទ្រ | Supported Payment Methods | payment |
| ⏳ à relire | គាំទ្រដោយ | Supported by | payment |
| ⏳ à relire | របៀបសាកល្បង | Test Mode | payment |
| ⏳ à relire | រូបភាពមូលដ្ឋានដែលប្រើសម្រាប់វិធីទូទាត់នេះ ក្នុងទំហំ 64x64 px។ | The base image used for this payment method; in a 64x64 px format. | payment |
| ⏳ à relire | ម៉ាកនៃវិធីទូទាត់ដែលនឹងបង្ហាញលើទម្រង់ទូទាត់។ | The brands of the payment methods that will be displayed on the payment form. | payment |
| ⏳ à relire | ប្រទេសដែលអ្នកផ្តល់សេវាទូទាត់នេះអាចប្រើបាន។ ទុកទទេដើម្បីឱ្យប្រើបានគ្រប់ប្រទេស។ | The countries in which this payment provider is available. Leave blank to make it available in all countries. | payment |
| ⏳ à relire | បញ្ជីប្រទេសដែលអាចប្រើវិធីទូទាត់នេះបាន (ប្រសិនបើអ្នកផ្តល់សេវាអនុញ្ញាត)។ នៅប្រទេសផ្សេងទៀត អតិថិជនមិនអាចប្រើវិធីទូទាត់នេះបានទេ។ | The list of countries in which this payment method can be used (if the provider allows it). In other countries, this payment method is not available to customers. | payment |
| ⏳ à relire | បញ្ជីរូបិយប័ណ្ណដែលវិធីទូទាត់នេះគាំទ្រ (ប្រសិនបើអ្នកផ្តល់សេវាអនុញ្ញាត)។ ពេលទូទាត់ជារូបិយប័ណ្ណផ្សេង អតិថិជនមិនអាចប្រើវិធីទូទាត់នេះបានទេ។ | The list of currencies for that are supported by this payment method (if the provider allows it). When paying with another currency, this payment method is not available to customers. | payment |
| ⏳ à relire | បញ្ជីអ្នកផ្តល់សេវាដែលគាំទ្រវិធីទូទាត់នេះ។ | The list of providers supporting this payment method. | payment |
| ⏳ à relire | ចំនួនទឹកប្រាក់ទូទាត់អតិបរមាដែលអាចប្រើអ្នកផ្តល់សេវាទូទាត់នេះបាន។ ទុកទទេដើម្បីឱ្យប្រើបានគ្រប់ចំនួនទឹកប្រាក់។ | The maximum payment amount that this payment provider is available for. Leave blank to make it available for any payment amount. | payment |
| ⏳ à relire | សារដែលបង្ហាញ ប្រសិនបើការទូទាត់ត្រូវបានអនុញ្ញាត | The message displayed if payment is authorized | payment |
| ⏳ à relire | សារដែលបង្ហាញ ប្រសិនបើការបញ្ជាទិញត្រូវបានបោះបង់ក្នុងអំឡុងពេលទូទាត់ | The message displayed if the order is cancelled during the payment process | payment |
| ⏳ à relire | សារដែលបង្ហាញ ប្រសិនបើការបញ្ជាទិញបានបញ្ចប់ដោយជោគជ័យបន្ទាប់ពីការទូទាត់ | The message displayed if the order is successfully done after the payment process | payment |
| ⏳ à relire | សារដែលបង្ហាញ ប្រសិនបើការបញ្ជាទិញកំពុងរង់ចាំបន្ទាប់ពីការទូទាត់ | The message displayed if the order pending after the payment process | payment |
| ⏳ à relire | សារដែលបង្ហាញដើម្បីពន្យល់ និងជួយក្នុងការទូទាត់ | The message displayed to explain and help the payment process | payment |
| ⏳ à relire | វិធីទូទាត់ចម្បងនៃវិធីទូទាត់នេះ ប្រសិនបើវាជាម៉ាក។ ឧទាហរណ៍ "កាត" គឺជាវិធីទូទាត់ចម្បងនៃម៉ាកកាត "VISA"។ | The primary payment method of the current payment method, if the latter is a brand. For example, "Card" is the primary payment method of the card brand "VISA". | payment |
| ⏳ à relire | កូដបច្ចេកទេសនៃវិធីទូទាត់នេះ។ | The technical code of this payment method. | payment |
| ⏳ à relire | ជម្រើសនេះកំណត់ថាតើអតិថិជនអាចរក្សាទុកវិធីទូទាត់របស់ពួកគេជាសញ្ញាសម្គាល់ទូទាត់បានឬអត់។ សញ្ញាសម្គាល់ទូទាត់គឺជាតំណអនាមិកទៅកាន់ព័ត៌មានវិធីទូទាត់ដែលបានរក្សាទុកក្នុង មូលដ្ឋានទិន្នន័យរបស់អ្នកផ្តល់សេវា ដែលអនុញ្ញាតឱ្យអតិថិជនប្រើវាម្តងទៀតសម្រាប់ការទិញលើកក្រោយ។ | This controls whether customers can save their payment methods as payment tokens. A payment token is an anonymous link to the payment method details saved in the provider's database, allowing the customer to reuse it for a next purchase. | payment |
| ⏳ à relire | ជម្រើសនេះកំណត់ថាតើអតិថិជនអាចប្រើវិធីទូទាត់រហ័សបានឬអត់។ ការទូទាត់រហ័សអនុញ្ញាតឱ្យអតិថិជនបង់ប្រាក់តាម Google Pay និង Apple Pay ដែលព័ត៌មានអាសយដ្ឋានត្រូវបានប្រមូលនៅពេលទូទាត់។ | This controls whether customers can use express payment methods. Express checkout enables customers to pay with Google Pay and Apple Pay from which address information is collected at payment. | payment |
| ⏳ à relire | ដើម្បីបន្ថែមអ្នកផ្តល់សេវាទៅក្រុមហ៊ុនបច្ចុប្បន្ន៖ | To add a provider to the current company: | payment |
| ⏳ à relire | ជ្រើសក្រុមហ៊ុនមេនៅក្នុងម៉ឺនុយប្តូរក្រុមហ៊ុន។ | Toggle the main company in the company switcher. | payment |
| ⏳ à relire | កំណត់ថាតើអ្នកផ្តល់សេវាត្រូវបានបង្ហាញលើគេហទំព័រឬអត់។ សញ្ញាសម្គាល់នៅតែដំណើរការ ប៉ុន្តែបង្ហាញតែលើទម្រង់គ្រប់គ្រងប៉ុណ្ណោះ។ | Whether the provider is visible on the website or not. Tokens remain functional but are only visible on manage forms. | payment |
| ⏳ à relire | វិធីទូទាត់ | payment method | payment |
| ⏳ à relire | អ្នកផ្តល់សេវា | provider | payment |
| ⏳ à relire | លេខទូរស័ព្ទ | Phone Number | phone_validation |
| ⏳ à relire | (ការសងប្រាក់វិញ) | (Refund) | point_of_sale |
| ⏳ à relire | % បញ្ចុះតម្លៃ | % Disc | point_of_sale |
| ⏳ à relire | %s ជិតអស់ក្រដាសហើយ។ | %s almost runs out of paper. | point_of_sale |
| ⏳ à relire | រកឃើញអតិថិជន %s នាក់សម្រាប់ "%s"។ | %s customer(s) found for "%s". | point_of_sale |
| ⏳ à relire | %s មានចំនួនទឹកប្រាក់សរុប %s។ តើអ្នកពិតជាចង់លុបការបញ្ជាទិញនេះមែនទេ? | %s has a total amount of %s, are you sure you want to delete this order? | point_of_sale |
| ⏳ à relire | ត្រូវការ %s | %s required | point_of_sale |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យកែប្រែ %s ទេ | %s update not allowed | point_of_sale |
| ⏳ à relire | (ច្បាប់ចម្លង!) | (DUPLICATE !) | point_of_sale |
| ⏳ à relire | (គិតត្រឹមពេលបើក) | (as of opening) | point_of_sale |
| ⏳ à relire | + បន្ថែម | + Add | point_of_sale |
| ⏳ à relire | + ហាងថ្មី | + New Shop | point_of_sale |
| ⏳ à relire | នឹងកំណត់នៅពេលក្រោយ | To be determined | point_of_sale |
| ⏳ à relire | រួមមាន | Includes | point_of_sale |
| ⏳ à relire | អតិបរមា | Maximum | point_of_sale |
| ⏳ à relire | បាកូដ | Barcodes | point_of_sale, product |
| ⏳ à relire | រំលងអេក្រង់មើលជាមុន | Skip Preview Screen | point_of_sale |
| ⏳ à relire | ពេលបិទ | Closing | point_of_sale |
| ⏳ à relire | ប្រាក់ដើមគ្រា | Opening | point_of_sale |
| ⏳ à relire | បានលក់ | Sold | point_of_sale |
| ⏳ à relire | ? | ? | point_of_sale |
| ⏳ à relire | ? ចុច "បញ្ជាក់" ដើម្បីបញ្ជាក់ការទូទាត់។ | ? Clicking "Confirm" will validate the payment. | point_of_sale |
| ⏳ à relire | ការទូទាត់តាមកូដ QR គ្របដណ្តប់ចំនួនទឹកប្រាក់ត្រូវបង់រួចហើយ។ សូមផ្ញើវា ឬលុបវាចេញជាមុនសិន។ | A QR code payment already covers the amount due. Send it or remove it first. | point_of_sale |
| ⏳ à relire | វគ្គគឺជារយៈពេលមួយ ជាធម្មតាមួយថ្ងៃ ដែលអ្នកលក់តាមរយៈចំណុចលក់។ | A session is a period of time, usually one day, during which you sell through the Point of Sale. | point_of_sale |
| ⏳ à relire | មានវគ្គមួយកំពុងបើកសម្រាប់ម៉ាស៊ីនគិតលុយនេះ។ ការកំណត់ខ្លះអាចប្តូរបានតែបន្ទាប់ពីបិទវគ្គរួច។ | A session is currently opened for this PoS. Some settings can only be changed after the session is closed. | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់ | AMOUNT | point_of_sale |
| ⏳ à relire | ទទួលប្រាក់ទឹកតែពីអតិថិជន ឬប្តូរប្រាក់អាប់របស់គេជាប្រាក់ទឹកតែ | Accept customer tips or convert their change to a tip | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយ Mercado Pago លើម៉ាស៊ីនឆូតកាត | Accept payments with Mercado Pago on a terminal | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយ Viva.com លើម៉ាស៊ីនឆូតកាត ឬដោយប៉ះលើទូរស័ព្ទ | Accept payments with Viva.com on a terminal or tap on phone | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយម៉ាស៊ីនឆូតកាត Pine Labs | Accept payments with a Pine Labs payment terminal | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយម៉ាស៊ីនឆូតកាត QFPay | Accept payments with a QFPay payment terminal | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយម៉ាស៊ីនឆូតកាត Razorpay | Accept payments with a Razorpay payment terminal | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយម៉ាស៊ីនឆូតកាត Stripe | Accept payments with a Stripe payment terminal | point_of_sale |
| ⏳ à relire | ទទួលការទូទាត់ជាមួយម៉ាស៊ីនឆូតកាត Adyen | Accept payments with an Adyen payment terminal | point_of_sale |
| ⏳ à relire | មិនមានសិទ្ធិចូលប្រើ | Access Denied | point_of_sale |
| ⏳ à relire | សញ្ញាសម្គាល់ចូលប្រើ | Access Token | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិគណនេយ្យដែលប្រើដើម្បីបង្កើតវិក្កយបត្រ។ | Accounting journal used to create invoices. | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិគណនេយ្យដែលប្រើដើម្បីចុះបញ្ជីការចុះទិន្នានុប្បវត្តិនៃវគ្គម៉ាស៊ីនគិតលុយ និងការទូទាត់វិក្កយបត្រពីម៉ាស៊ីនគិតលុយ។ | Accounting journal used to post POS session journal entries and POS invoice payments. | point_of_sale |
| ⏳ à relire | បើកមុខងារ SMS សម្រាប់ point_of_sale | Activate SMS feature for point_of_sale | point_of_sale |
| ⏳ à relire | បន្ថែម | Add | point_of_sale |
| ⏳ à relire | បន្ថែមម៉ាស៊ីនបោះពុម្ព | Add Printer | point_of_sale |
| ⏳ à relire | បន្ថែមប្រាក់ទឹកតែ | Add Tip | point_of_sale |
| ⏳ à relire | បន្ថែម | Add a | point_of_sale, web |
| ⏳ à relire | បន្ថែមកំណត់ចំណាំពេលបិទ... | Add a closing note... | point_of_sale |
| ⏳ à relire | បន្ថែមសារផ្ទាល់ខ្លួននៅក្បាល និងចុងបង្កាន់ដៃ | Add a custom message to header and footer | point_of_sale |
| ⏳ à relire | បន្ថែមអតិថិជន | Add a customer | point_of_sale |
| ⏳ à relire | បន្ថែមវិធីទូទាត់ថ្មី | Add a new payment method | point_of_sale |
| ⏳ à relire | បន្ថែមកំណត់ចំណាំពេលបើក... | Add an opening note... | point_of_sale |
| ⏳ à relire | បន្ថែមកំណត់ចំណាំផ្ទៃក្នុងលើបន្ទាត់ការបញ្ជាទិញសម្រាប់ផ្ទះបាយ | Add internal notes on order lines for the kitchen | point_of_sale |
| ⏳ à relire | បន្ថែមទៅការបញ្ជាទិញ | Add to order | point_of_sale |
| ⏳ à relire | បន្ថែមប៊ូតុងសម្រាប់កំណត់ការបញ្ចុះតម្លៃលើការបញ្ជាទិញទាំងមូល | Adds a button to set a global discount | point_of_sale |
| ⏳ à relire | ការត្រួតពិនិត្យសាច់ប្រាក់កម្រិតខ្ពស់ | Advanced Cash Control | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Adyen | Adyen Payment Terminal | point_of_sale |
| ⏳ à relire | ពេលរសៀល | Afternoon | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញទាំងអស់ | All Orders | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំទាំងអស់ | All notes | point_of_sale |
| ⏳ à relire | អនុញ្ញាតឱ្យដឹកជញ្ជូនពេលក្រោយ | Allow Ship Later | point_of_sale |
| ⏳ à relire | អនុញ្ញាតឱ្យអ្នកគិតលុយកំណត់ការបញ្ចុះតម្លៃតាមបន្ទាត់នីមួយៗ | Allow cashiers to set a discount per line | point_of_sale |
| ⏳ à relire | អនុញ្ញាតឱ្យចូលមើលការបញ្ជាទិញកំពុងដំណើរការរបស់គ្នាទៅវិញទៅមក | Allow to access each other's active orders | point_of_sale |
| ⏳ à relire | អនុញ្ញាតឱ្យចូល និងប្តូររវាងបុគ្គលិកដែលបានជ្រើសរើស | Allow to log and switch between selected Employees | point_of_sale |
| ⏳ à relire | បានអនុញ្ញាត | Allowed | point_of_sale |
| ⏳ à relire | គម្លាតចំនួនទឹកប្រាក់ដែលអនុញ្ញាត | Amount Authorized Difference | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់បានបង់ | Amount Paid | point_of_sale |
| ⏳ à relire | ចំនួនភ្ញៀវ | Amount of guests | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់សរុប | Amount total | point_of_sale |
| ⏳ à relire | មានកំហុសកើតឡើងពេលព្យាយាមបិទវគ្គ។ អ្នកនឹងត្រូវនាំទៅផ្នែកគ្រប់គ្រង ដើម្បីបិទវគ្គដោយដៃ។ | An error has occurred when trying to close the session. You will be redirected to the back-end to manually close the session. | point_of_sale |
| ⏳ à relire | មានកំហុសពេលផ្ទុកតម្លៃផលិតផល។ សូមប្រាកដថាបញ្ជីតម្លៃទាំងអស់អាចប្រើបាននៅម៉ាស៊ីនគិតលុយ។ | An error occurred when loading product prices. Make sure all pricelists are available in the POS. | point_of_sale |
| ⏳ à relire | មានកំហុសពេលបិទវគ្គ។ ការបញ្ជាទិញដែលមិនទាន់ធ្វើសមកាលកម្មនឹងមាននៅវគ្គបន្ទាប់។ ទំព័រនឹងត្រូវផ្ទុកឡើងវិញ។ | An error occurred while closing the session. Unsynced orders will be available in the next session. The page will be reloaded. | point_of_sale |
| ⏳ à relire | មានកំហុសពេលបង្កើតវិក្កយបត្រ។ អ្នកអាចព្យាយាមម្តងទៀតពីបញ្ជីការបញ្ជាទិញ។ | An error occurred while generating an invoice. You can try again from the order list. | point_of_sale |
| ⏳ à relire | មានកំហុសពេលផ្ទុកកម្មវិធីគិតលុយ៖ | An error occurred while loading the Point of Sale: | point_of_sale |
| ⏳ à relire | ឈ្មោះសម្គាល់ផ្ទៃក្នុងនៃចំណុចលក់។ | An internal identification of the point of sale. | point_of_sale |
| ⏳ à relire | មានកំហុសមិនស្គាល់មួយបានកើតឡើង។ តើអ្នកចង់ទាញយកបង្កាន់ដៃជំនួសវិញទេ? | An unknown error occurred. Do you want to download the receipt instead? | point_of_sale |
| ⏳ à relire | តើអ្នកប្រាកដទេថាអតិថិជនចង់បង់ | Are you sure that the customer wants to pay | point_of_sale |
| ⏳ à relire | គម្លាតដែលអនុញ្ញាត | Authorized Difference | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃដោយស្វ័យប្រវត្តិ | Automatic Receipt Printing | point_of_sale |
| ⏳ à relire | បើកថតដាក់លុយដោយស្វ័យប្រវត្តិ។ | Automatically open the cashdrawer. | point_of_sale |
| ⏳ à relire | បញ្ជាក់ការបញ្ជាទិញដោយស្វ័យប្រវត្តិ | Automatically validate order | point_of_sale |
| ⏳ à relire | បញ្ជាក់ដោយស្វ័យប្រវត្តិនូវការបញ្ជាទិញដែលបានបង់តាមម៉ាស៊ីនឆូតកាត។ | Automatically validates orders paid with a payment terminal. | point_of_sale |
| ⏳ à relire | ការភ្ជាប់ AvaTax ជាមួយម៉ាស៊ីនគិតលុយ | AvaTax PoS Integration | point_of_sale |
| ⏳ à relire | អាចប្រើបាន | Available | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផលដែលអាចប្រើបាននៅម៉ាស៊ីនគិតលុយ | Available PoS Product Categories | point_of_sale |
| ⏳ à relire | ទម្រង់កំណត់ស្រាប់ដែលអាចប្រើបាន | Available Presets | point_of_sale |
| ⏳ à relire | បញ្ជីតម្លៃដែលអាចប្រើបាន | Available Pricelists | point_of_sale |
| ⏳ à relire | អាចប្រើចន្លោះ | Available between | point_of_sale |
| ⏳ à relire | អាចប្រើនៅចំណុចលក់ | Available in POS | point_of_sale |
| ⏳ à relire | ផ្នែកគ្រប់គ្រង | Backend | point_of_sale |
| ⏳ à relire | វិក្កយបត្រពីផ្នែកគ្រប់គ្រង | Backend Invoice | point_of_sale |
| ⏳ à relire | រូបភាពផ្ទៃខាងក្រោយ | Background Image | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនស្កេនបាកូដ | Barcode Scanner | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនស្កេនបាកូដ/ម៉ាស៊ីនអានកាត | Barcode Scanner/Card Reader | point_of_sale |
| ⏳ à relire | បង្កាន់ដៃសាមញ្ញ | Basic Receipt | point_of_sale |
| ⏳ à relire | សូមចំណាំថា ការផ្ទុកទិន្នន័យឡើងវិញនឹងលុបការបញ្ជាទិញដែលមិនទាន់រក្សាទុក។ | Be aware that reloading data will delete unsaved orders. | point_of_sale |
| ⏳ à relire | វិក្កយបត្រ និងបង្កាន់ដៃ | Bills & Receipts | point_of_sale |
| ⏳ à relire | ការកក់ | Booking | point_of_sale |
| ⏳ à relire | បង្កើនការលក់របស់អ្នកជាមួយកម្មវិធីច្រើនប្រភេទ៖ គូប៉ុង ការផ្សព្វផ្សាយ កាតអំណោយ ភក្ដីភាព។ អាចកំណត់លក្ខខណ្ឌជាក់លាក់បាន (ផលិតផល អតិថិជន ចំនួនទិញអប្បបរមា រយៈពេល)។ រង្វាន់អាចជាការបញ្ចុះតម្លៃ (% ឬចំនួនទឹកប្រាក់) ឬផលិតផលឥតគិតថ្លៃ។ | Boost your sales with multiple kinds of programs: Coupons, Promotions, Gift Card, Loyalty. Specific conditions can be set (products, customers, minimum purchase amount, period). Rewards can be discounts (% or amount) or free products. | point_of_sale |
| ⏳ à relire | ម៉ាកកាត | Brand of card | point_of_sale |
| ⏳ à relire | ដោយ៖ | By: | point_of_sale |
| ⏳ à relire | រំលងការបោះពុម្ពតាមកម្មវិធីរុករក ហើយបោះពុម្ពតាមរយៈ hardware proxy។ | Bypass browser printing and prints via the hardware proxy. | point_of_sale |
| ⏳ à relire | សាច់ប្រាក់ | CASH | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំអតិថិជន | CUSTOMER NOTE | point_of_sale |
| ⏳ à relire | មិនអាចប្តូរអតិថិជនបានទេ | Can't change customer | point_of_sale |
| ⏳ à relire | បោះបង់ការបញ្ជាទិញ | Cancel Order | point_of_sale |
| ⏳ à relire | បោះបង់ការបញ្ជាទិញ | Cancel Orders | point_of_sale |
| ⏳ à relire | បោះបង់ការទូទាត់ | Cancel Payment | point_of_sale |
| ⏳ à relire | បោះបង់សំណើទូទាត់ | Cancel Payment Request | point_of_sale |
| ⏳ à relire | មិនអាចកែប្រែបន្ទាត់ការបញ្ជាទិញបានទេ | Cannot edit orderline | point_of_sale |
| ⏳ à relire | មិនអាចកែប្រែប្រាក់ទឹកតែបានទេ | Cannot modify a tip | point_of_sale |
| ⏳ à relire | មិនអាចអាប់ប្រាក់បានទេ បើគ្មានវិធីទូទាត់ជាសាច់ប្រាក់ | Cannot return change without a cash payment method | point_of_sale |
| ⏳ à relire | លេខកាត (4 ខ្ទង់ចុងក្រោយ) | Card Number(Last 4 Digit) | point_of_sale |
| ⏳ à relire | ឈ្មោះម្ចាស់កាត | Card Owner name | point_of_sale |
| ⏳ à relire | ម៉ាកកាត | Card's Brand | point_of_sale |
| ⏳ à relire | ឈ្មោះម្ចាស់កាត | Cardholder Name | point_of_sale |
| ⏳ à relire | កន្ត្រក | Cart | point_of_sale |
| ⏳ à relire | ការរាប់សាច់ប្រាក់ | Cash Count | point_of_sale |
| ⏳ à relire | ដាក់សាច់ប្រាក់ចូល | Cash In | point_of_sale |
| ⏳ à relire | ដាក់ / ដកសាច់ប្រាក់ | Cash In / Out | point_of_sale |
| ⏳ à relire | ដាក់/ដកសាច់ប្រាក់ | Cash In/Out | point_of_sale |
| ⏳ à relire | ដកសាច់ប្រាក់ចេញ | Cash Out | point_of_sale |
| ⏳ à relire | ការបង្គត់សាច់ប្រាក់ | Cash Rounding | point_of_sale |
| ⏳ à relire | ការបង្គត់សាច់ប្រាក់ (ម៉ាស៊ីនគិតលុយ) | Cash Rounding (PoS) | point_of_sale |
| ⏳ à relire | ត្រួតពិនិត្យសាច់ប្រាក់ - ពេលបិទ | Cash control - closing | point_of_sale |
| ⏳ à relire | ត្រួតពិនិត្យសាច់ប្រាក់ - ពេលបើក | Cash control - opening | point_of_sale |
| ⏳ à relire | ដាក់ / ដកសាច់ប្រាក់ | Cash in / out | point_of_sale |
| ⏳ à relire | ការដាក់/ដកសាច់ប្រាក់ចំនួន %s ត្រូវបានរំលង។ | Cash in/out of %s is ignored. | point_of_sale |
| ⏳ à relire | ព័ត៌មានលម្អិតនៃចលនាសាច់ប្រាក់ | Cash move details | point_of_sale |
| ⏳ à relire | ការបង្គត់សាច់ប្រាក់ | Cash rounding | point_of_sale |
| ⏳ à relire | ថតដាក់លុយ | Cashdrawer | point_of_sale |
| ⏳ à relire | ប្រភេទត្រូវបានប្រើដើម្បីរកមើលផលិតផលរបស់អ្នក តាមរយៈ អេក្រង់ប៉ះ។ | Categories are used to browse your products through the touchscreen interface. | point_of_sale |
| ⏳ à relire | ឈ្មោះប្រភេទ | Category Name | point_of_sale |
| ⏳ à relire | ប្រភេទដែលប្រើនៅចំណុចលក់។ | Category used in the Point of Sale. | point_of_sale |
| ⏳ à relire | ប្តូរប្រាក់ទឹកតែ | Change Tip | point_of_sale |
| ⏳ à relire | ធីកប្រសិនបើផលិតផលត្រូវថ្លឹងដោយជញ្ជីងដែលភ្ជាប់ជាមួយប្រព័ន្ធ។ | Check if the product should be weighted using the hardware scale integration. | point_of_sale |
| ⏳ à relire | ធីកប្រសិនបើអ្នកចង់ឱ្យផលិតផលនេះបង្ហាញនៅចំណុចលក់។ | Check if you want this product to appear in the Point of Sale. | point_of_sale |
| ⏳ à relire | បញ្ជីត្រួតពិនិត្យ | Check list | point_of_sale |
| ⏳ à relire | ពិនិត្យចំនួនសាច់ប្រាក់ក្នុងថតដាក់លុយ ពេលបើក និងពេលបិទ។ | Check the amount of the cashbox at opening and closing. | point_of_sale |
| ⏳ à relire | សូមពិនិត្យការតភ្ជាប់អ៊ីនធឺណិត រួចព្យាយាមធ្វើសមកាលកម្មម្តងទៀតដោយចុចប៊ូតុង wifi ពណ៌ក្រហម (ផ្នែកខាងលើខាងស្តាំនៃអេក្រង់)។ | Check the internet connection then try to sync again by clicking on the red wifi button (upper right of the screen). | point_of_sale |
| ⏳ à relire | សូមពិនិត្យការកំណត់ 'Device ID' របស់ម៉ាស៊ីនបោះពុម្ព។ វាគួរតែកំណត់ជា៖ local_printer | Check the printer configuration for the 'Device ID' setting. It should be set to: local_printer | point_of_sale |
| ⏳ à relire | កំពុងពិនិត្យសិទ្ធិចូលប្រើបណ្តាញមូលដ្ឋាន... | Checking Local Network Access permission... | point_of_sale |
| ⏳ à relire | ជ្រើសរើសរបបសារពើពន្ធជាក់លាក់សម្រាប់ការបញ្ជាទិញ អាស្រ័យលើប្រភេទអតិថិជន (រួចពន្ធ ញ៉ាំនៅហាង ឬខ្ចប់យកទៅ ។ល។)។ | Choose a specific fiscal position at the order depending on the kind of customer (tax exempt, onsite vs. takeaway, etc.). | point_of_sale |
| ⏳ à relire | ជ្រើសរើសការបញ្ជាទិញ | Choose an order | point_of_sale |
| ⏳ à relire | ជ្រើសរើសអតិថិជន | Choose customer | point_of_sale |
| ⏳ à relire | ជ្រើសរើសរបៀបបោះពុម្ព URL ទៅកាន់វិបផតថលលើបង្កាន់ដៃ។ | Choose how the URL to the portal will be print on the receipt. | point_of_sale |
| ⏳ à relire | ជ្រើសរើសពន្ធដែលអ្នកចង់អនុវត្ត | Choose the tax you want to apply | point_of_sale |
| ⏳ à relire | ចុចទីនេះដើម្បីបិទវគ្គ | Click here to close the session | point_of_sale |
| ⏳ à relire | បិទម៉ាស៊ីនគិតលុយ | Close Register | point_of_sale |
| ⏳ à relire | បិទវគ្គ និងចុះបញ្ជី | Close Session & Post Entries | point_of_sale |
| ⏳ à relire | បានបិទ និងបានចុះបញ្ជី | Closed & Posted | point_of_sale |
| ⏳ à relire | ការត្រួតពិនិត្យពេលបិទ | Closing Control | point_of_sale |
| ⏳ à relire | កាលបរិច្ឆេទបិទ | Closing Date | point_of_sale |
| ⏳ à relire | ការចុះបញ្ជីពេលបិទតាមផលិតផល | Closing Entry by product | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំពេលបិទ | Closing Notes | point_of_sale |
| ⏳ à relire | កំពុងបិទម៉ាស៊ីនគិតលុយ | Closing Register | point_of_sale |
| ⏳ à relire | កំពុងបិទវគ្គ | Closing Session | point_of_sale |
| ⏳ à relire | កំហុសពេលបិទវគ្គ | Closing session error | point_of_sale |
| ⏳ à relire | កូដ៖ | Code: | point_of_sale |
| ⏳ à relire | កាក់/ក្រដាសប្រាក់ | Coins/Bills | point_of_sale |
| ⏳ à relire | កាក់/ក្រដាសប្រាក់ | Coins/Notes | point_of_sale |
| ⏳ à relire | ជម្រើសឈុតផលិតផល | Combo Choices | point_of_sale |
| ⏳ à relire | កំណត់ | Configure | point_of_sale |
| ⏳ à relire | កំណត់ទម្រង់កំណត់ស្រាប់ | Configure Presets | point_of_sale |
| ⏳ à relire | កំណត់ចំណុចលក់យ៉ាងហោចណាស់មួយ។ | Configure at least one Point of Sale. | point_of_sale |
| ⏳ à relire | បញ្ជាក់ការទូទាត់ | Confirm Payment | point_of_sale |
| ⏳ à relire | ភ្ជាប់ឧបករណ៍ទៅម៉ាស៊ីនគិតលុយរបស់អ្នកដោយគ្មាន IoT Box | Connect device to your PoS without an IoT Box | point_of_sale |
| ⏳ à relire | ភ្ជាប់ឧបករណ៍ទៅម៉ាស៊ីនគិតលុយរបស់អ្នកដោយគ្មាន IoT Box។ | Connect devices to your PoS without an IoT Box. | point_of_sale |
| ⏳ à relire | ភ្ជាប់ឧបករណ៍ដោយប្រើ IoT Box | Connect devices using an IoT Box | point_of_sale |
| ⏳ à relire | ឧបករណ៍ដែលបានភ្ជាប់ | Connected Devices | point_of_sale |
| ⏳ à relire | កំពុងភ្ជាប់ទៅ Proxy | Connecting to Proxy | point_of_sale |
| ⏳ à relire | ដាច់ការតភ្ជាប់ | Connection Lost | point_of_sale |
| ⏳ à relire | កំហុសការតភ្ជាប់ | Connection error | point_of_sale |
| ⏳ à relire | ការតភ្ជាប់ទៅ IoT Box បរាជ័យ | Connection to IoT Box failed | point_of_sale |
| ⏳ à relire | ការតភ្ជាប់ទៅម៉ាស៊ីនបោះពុម្ពបរាជ័យ | Connection to the printer failed | point_of_sale |
| ⏳ à relire | ព័ត៌មានទំនាក់ទំនង | Contact Info | point_of_sale |
| ⏳ à relire | បន្តលក់ | Continue Selling | point_of_sale |
| ⏳ à relire | បន្តដោយមានមុខងារមានកម្រិត | Continue with limited functionality | point_of_sale |
| ⏳ à relire | ថ្លៃដើម៖ | Cost: | point_of_sale |
| ⏳ à relire | ចំនួនរាប់ | Count | point_of_sale |
| ⏳ à relire | បង្កើតវិក្កយបត្រ | Create Invoices | point_of_sale |
| ⏳ à relire | បង្កើតលេខឡូត៍/លេខស៊េរី... | Create Lot/Serial number... | point_of_sale |
| ⏳ à relire | បង្កើតដោយដៃ | Create Manually | point_of_sale |
| ⏳ à relire | បង្កើតផលិតផល | Create Product | point_of_sale |
| ⏳ à relire | បង្កើតការបញ្ជាទិញថ្មីនៅចំណុចលក់ | Create a new POS order | point_of_sale |
| ⏳ à relire | បង្កើតចំណុចលក់ថ្មី | Create a new PoS | point_of_sale |
| ⏳ à relire | បង្កើតផលិតផលថ្មី | Create new product | point_of_sale |
| ⏳ à relire | វគ្គបច្ចុប្បន្ន | Current Session | point_of_sale |
| ⏳ à relire | អ្នកទទួលខុសត្រូវវគ្គបច្ចុប្បន្ន | Current Session Responsible | point_of_sale |
| ⏳ à relire | ស្ថានភាពវគ្គបច្ចុប្បន្ន | Current Session State | point_of_sale |
| ⏳ à relire | ក្បាល និងចុងបង្កាន់ដៃផ្ទាល់ខ្លួន | Custom Header & Footer | point_of_sale |
| ⏳ à relire | អេក្រង់អតិថិជន | Customer Display | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំអតិថិជន | Customer Note | point_of_sale |
| ⏳ à relire | ត្រូវការអតិថិជន | Customer Required | point_of_sale |
| ⏳ à relire | ត្រូវការអាសយដ្ឋានអតិថិជន | Customer address is required | point_of_sale |
| ⏳ à relire | ត្រូវការអតិថិជនសម្រាប់វិធីទូទាត់ %s។ | Customer is required for %s payment method. | point_of_sale |
| ⏳ à relire | ប្រាក់ទឹកតែរបស់អតិថិជន មិនអាចកែប្រែដោយផ្ទាល់បានទេ | Customer tips, cannot be modified directly | point_of_sale |
| ⏳ à relire | ការលក់ប្រចាំថ្ងៃ | Daily Sale | point_of_sale |
| ⏳ à relire | គ្រោះថ្នាក់៖ ផលិតផលច្រើនពេក | Dangerous: Too Many Products | point_of_sale |
| ⏳ à relire | ដាច់ការតភ្ជាប់ទៅមូលដ្ឋានទិន្នន័យ | Database Connection Lost | point_of_sale |
| ⏳ à relire | ជ្រើសរើសកាលបរិច្ឆេទ | DatePicker | point_of_sale |
| ⏳ à relire | របបសារពើពន្ធលំនាំដើម | Default Fiscal Position | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិលំនាំដើម | Default Journals | point_of_sale |
| ⏳ à relire | ទម្រង់កំណត់ស្រាប់លំនាំដើម | Default Preset | point_of_sale |
| ⏳ à relire | តម្លៃលំនាំដើម | Default Price | point_of_sale |
| ⏳ à relire | បញ្ជីតម្លៃលំនាំដើម | Default Pricelist | point_of_sale |
| ⏳ à relire | ពន្ធលក់លំនាំដើម | Default Sales Tax | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិលំនាំដើមសម្រាប់ការបញ្ជាទិញ និងវិក្កយបត្រ | Default journals for orders and invoices | point_of_sale |
| ⏳ à relire | ពន្ធលក់លំនាំដើមសម្រាប់ផលិតផល | Default sales tax for products | point_of_sale |
| ⏳ à relire | បង្កើតប្រភេទថ្មី | Define a new category | point_of_sale |
| ⏳ à relire | កំណត់ទម្រង់កំណត់ស្រាប់ដើម្បីគ្រប់គ្រងពន្ធ និងតម្លៃសម្រាប់ញ៉ាំនៅហាង ខ្ចប់យកទៅ សមាជិក... | Define presets to manage taxes & prices for dine in, take out, members... | point_of_sale |
| ⏳ à relire | កំណត់ផលិតផល និងប្រភេទសម្រាប់ចំណុចលក់ ហាងលក់រាយ និងភោជនីយដ្ឋាន | Define products and categories for POS retail and restaurant | point_of_sale |
| ⏳ à relire | កំណត់ឈ្មោះវិធីទូទាត់ ដែលនឹងបង្ហាញនៅចំណុចលក់ ពេលជ្រើសរើសការទូទាត់។ | Defines the name of the payment method that will be displayed in the Point of Sale when the payments are selected. | point_of_sale |
| ⏳ à relire | រយៈពេលរហូតដល់បញ្ជាក់ | Delay Validation | point_of_sale |
| ⏳ à relire | កំណត់លំដាប់បង្ហាញនៅលើម៉ាស៊ីនចំណុចលក់ | Determine the display order in the POS Terminal | point_of_sale |
| ⏳ à relire | គម្លាត | Difference | point_of_sale |
| ⏳ à relire | ញ៉ាំនៅហាង | Dine in | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំអំពីការបញ្ចុះតម្លៃ | Discount Notice | point_of_sale |
| ⏳ à relire | បញ្ចុះតម្លៃ៖ | Discount: | point_of_sale |
| ⏳ à relire | បង្ហាញ និងធ្វើបច្ចុប្បន្នភាពព័ត៌មានផលិតផលរបស់អ្នកតាមរយៈស្លាកតម្លៃអេឡិចត្រូនិក | Display and update your products information through electronic price tags | point_of_sale |
| ⏳ à relire | បង្ហាញផលិតផលដាក់ជាក្រុមតាមប្រភេទ។ | Display products grouped by categories. | point_of_sale |
| ⏳ à relire | បង្ហាញការបែងចែកបន្ទាត់លក់តាមផលិតផល នៅក្នុងការចុះបញ្ជីពេលបិទដែលបង្កើតដោយស្វ័យប្រវត្តិ។ | Display the breakdown of sales lines by product in the automatically generated closing entry. | point_of_sale |
| ⏳ à relire | បង្ហាញតម្លៃផលិតផលរបស់អ្នកតាមរយៈស្លាកតម្លៃអេឡិចត្រូនិក | Display the price of your products through electronic price tags | point_of_sale |
| ⏳ à relire | តើអ្នកចង់បើកបញ្ជីអតិថិជន ដើម្បីជ្រើសរើសអតិថិជនទេ? | Do you want to open the customer list to select customer? | point_of_sale |
| ⏳ à relire | ទាញយករបាយការណ៍នៃការលក់ទាំងអស់របស់វគ្គម៉ាស៊ីនគិតលុយបច្ចុប្បន្ន | Download a report with all the sales of the current PoS Session | point_of_sale |
| ⏳ à relire | កែប្រែព័ត៌មានលម្អិត | Edit Details | point_of_sale |
| ⏳ à relire | កែប្រែការទូទាត់ | Edit Payment | point_of_sale |
| ⏳ à relire | បានកែប្រែ | Edited | point_of_sale |
| ⏳ à relire | ជញ្ជីងអេឡិចត្រូនិក | Electronic Scale | point_of_sale |
| ⏳ à relire | បុគ្គលិកដែលប្រើម៉ាស៊ីនគិតលុយ។ | Employee who uses the cash register. | point_of_sale |
| ⏳ à relire | បុគ្គលិកអាចស្កេនប័ណ្ណរបស់ខ្លួន ឬបញ្ចូលលេខ PIN ដើម្បីចូលវគ្គម៉ាស៊ីនគិតលុយ។ ព័ត៌មានចូលទាំងនេះអាចកំណត់បាននៅផ្ទាំង *ការកំណត់ធនធានមនុស្ស* នៃទម្រង់បុគ្គលិក។ | Employees can scan their badge or enter a PIN to log in to a PoS session. These credentials are configurable in the *HR Settings* tab of the employee form. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញទទេ | Empty Order | point_of_sale |
| ⏳ à relire | បើកការស្កេនបាកូដជាមួយម៉ាស៊ីនស្កេនបាកូដដែលភ្ជាប់ពីចម្ងាយ និងការអូសកាតជាមួយម៉ាស៊ីនអានកាត Vantiv។ | Enable barcode scanning with a remotely connected barcode scanner and card swiping with a Vantiv card reader. | point_of_sale |
| ⏳ à relire | បើកវិធីទូទាត់រហ័ស ដើម្បីបញ្ជាក់ការបញ្ជាទិញនៅលើអេក្រង់ផលិតផល។ | Enable fast payment methods to validate orders on the product screen. | point_of_sale |
| ⏳ à relire | បើកការភ្ជាប់ជញ្ជីងអេឡិចត្រូនិក។ | Enables Electronic Scale integration. | point_of_sale |
| ⏳ à relire | សូមប្រាកដថាអ្នកបានបញ្ជាក់ការសងប្រាក់វិញ មុនពេលទទួលការបញ្ជាទិញផ្សេងទៀត។ | Ensure you validate the refund before taking another order. | point_of_sale |
| ⏳ à relire | IP ម៉ាស៊ីនបោះពុម្ព Epson | Epson Printer IP | point_of_sale |
| ⏳ à relire | អាសយដ្ឋាន IP ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ Epson | Epson Receipt Printer IP Address | point_of_sale |
| ⏳ à relire | កំហុស៖ គ្មានការតភ្ជាប់អ៊ីនធឺណិត។ | Error: no internet connection. | point_of_sale |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញដែលមានស្រាប់ | Existing orderlines | point_of_sale |
| ⏳ à relire | ការដឹកជញ្ជូនរំពឹងទុក៖ | Expected delivery: | point_of_sale |
| ⏳ à relire | ព័ត៌មានបន្ថែម | Extra Info | point_of_sale |
| ⏳ à relire | នាមវលីបាកូដបម្រុង | Fallback Nomenclature | point_of_sale |
| ⏳ à relire | វិធីទូទាត់រហ័ស | Fast Payment Methods | point_of_sale |
| ⏳ à relire | ការបញ្ជាក់ការទូទាត់រហ័ស | Fast Payment Validation | point_of_sale |
| ⏳ à relire | ហិរញ្ញវត្ថុ | Financials | point_of_sale |
| ⏳ à relire | រកមិនឃើញរបបសារពើពន្ធ | Fiscal Position not found | point_of_sale |
| ⏳ à relire | បញ្ជីតម្លៃបត់បែន | Flexible Pricelists | point_of_sale |
| ⏳ à relire | ពន្ធបត់បែន | Flexible Taxes | point_of_sale |
| ⏳ à relire | ចុងបង្កាន់ដៃ | Footer | point_of_sale |
| ⏳ à relire | សម្រាប់ចំណុចលក់ទាំងអស់។ | For all point of sale. | point_of_sale |
| ⏳ à relire | សម្រាប់អេក្រង់ប៉ះឧស្សាហកម្មដែលមិនសូវច្បាស់លាស់។ | For imprecise industrial touchscreens. | point_of_sale |
| ⏳ à relire | បង្ខំបោះបង់ | Force Cancel | point_of_sale |
| ⏳ à relire | បង្ខំបញ្ចប់ | Force Done | point_of_sale |
| ⏳ à relire | បង្ខំបោះបង់ | Force cancel | point_of_sale |
| ⏳ à relire | បង្ខំបញ្ចប់ | Force done | point_of_sale |
| ⏳ à relire | តម្រូវឱ្យជ្រើសរើសអតិថិជន ពេលប្រើវិធីទូទាត់នេះ ហើយបំបែកការចុះទិន្នានុប្បវត្តិតាមអតិថិជននីមួយៗ។ វាអាចធ្វើឱ្យដំណើរការបិទវគ្គយឺត។ | Forces to set a customer when using this payment method and splits the journal entries for each customer. It could slow down the closing process. | point_of_sale |
| ⏳ à relire | អាចប្រើបានដោយសេរី៖ | Free To Use: | point_of_sale |
| ⏳ à relire | បរិមាណឥតគិតថ្លៃ | Free quantity | point_of_sale |
| ⏳ à relire | ពេញលេញ | Full | point_of_sale |
| ⏳ à relire | ឈ្មោះផលិតផលពេញ | Full Product Name | point_of_sale |
| ⏳ à relire | សមកាលកម្មពេញលេញ៖ | Full Synchronization: | point_of_sale |
| ⏳ à relire | បានចេញវិក្កយបត្រពេញលេញ | Fully Invoiced | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំទូទៅរបស់អតិថិជន | General Customer Note | point_of_sale |
| ⏳ à relire | កំណត់លំដាប់នៅពេលបង្ហាញបញ្ជីប្រភេទផលិតផល។ | Gives the sequence order when displaying a list of product categories. | point_of_sale |
| ⏳ à relire | បញ្ចុះតម្លៃលើការបញ្ជាទិញទាំងមូល | Global Discounts | point_of_sale |
| ⏳ à relire | លើសពីចំនួនដែលអនុញ្ញាត | Greater than allowed | point_of_sale |
| ⏳ à relire | ដាក់ផលិតផលជាក្រុមតាមប្រភេទ | Group products by categories | point_of_sale |
| ⏳ à relire | ការតភ្ជាប់ HTTPS ទៅ IoT Box បរាជ័យ | HTTPS connection to IoT Box failed | point_of_sale |
| ⏳ à relire | ក្បាលបង្កាន់ដៃ | Header | point_of_sale |
| ⏳ à relire | លាក់ព័ត៌មានលម្អិត | Hide details | point_of_sale |
| ⏳ à relire | លាក់រូបភាពនៅម៉ាស៊ីនគិតលុយ | Hide pictures in POS | point_of_sale |
| ⏳ à relire | ម៉ោងនៃថ្ងៃសម្រាប់ការបញ្ជាទិញ | Hour of the day for the order | point_of_sale |
| ⏳ à relire | របៀបគ្រប់គ្រងតម្លៃដែលរួមបញ្ចូលពន្ធ | How to manage tax-included prices | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំផ្ទៃក្នុង | INTERNAL NOTE | point_of_sale |
| ⏳ à relire | កំណត់អត្តសញ្ញាណអតិថិជន | Identify Customer | point_of_sale |
| ⏳ à relire | ប្រសិនបើអ្នកនៅលើម៉ាស៊ីនមេដែលមានសុវត្ថិភាព (HTTPS) សូមប្រាកដថាអ្នកបានទទួលយកវិញ្ញាបនបត្រដោយដៃ ដោយចូលទៅកាន់ %s។ | If you are on a secure server (HTTPS) please make sure you manually accepted the certificate by accessing %s. | point_of_sale |
| ⏳ à relire | ប្រសិនបើអ្នកដឹកជញ្ជូនផលិតផលទាំងអស់ក្នុងពេលតែមួយ ការដឹកជញ្ជូននឹងត្រូវកំណត់ពេលតាមរយៈពេលរង់ចាំវែងបំផុតនៃផលិតផល។ បើមិនដូច្នោះទេ វានឹងផ្អែកលើរយៈពេលខ្លីបំផុត។ | If you deliver all products at once, the delivery order will be scheduled based on the greatest product lead time. Otherwise, it will be based on the shortest. | point_of_sale |
| ⏳ à relire | ធ្វើឱ្យការរុករកប្រសើរឡើងសម្រាប់អេក្រង់ប៉ះឧស្សាហកម្មដែលមិនសូវច្បាស់លាស់ | Improve navigation for imprecise industrial touchscreens | point_of_sale |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូនមិនត្រឹមត្រូវ | Incorrect address for shipping | point_of_sale |
| ⏳ à relire | ព័ត៌មានអំពីផលិតផលរបស់អ្នក។ | Information about your product. | point_of_sale |
| ⏳ à relire | ដំឡើងកម្មវិធី | Install App | point_of_sale |
| ⏳ à relire | ការដំឡើងតារាងគណនីពីការកំណត់ទូទៅនៃកម្មវិធី វិក្កយបត្រ/គណនេយ្យ នឹងបង្កើតវិធីទូទាត់តាមធនាគារ និងសាច់ប្រាក់ ដោយស្វ័យប្រវត្តិ។ | Installing chart of accounts from the General Settings of Invocing/Accounting app will create Bank and Cash payment methods automatically. | point_of_sale |
| ⏳ à relire | ភ្ជាប់ជាមួយ | Integrate with | point_of_sale |
| ⏳ à relire | ការភ្ជាប់ប្រព័ន្ធ | Integration | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំផ្ទៃក្នុង | Internal Notes | point_of_sale |
| ⏳ à relire | កូដ QR មិនត្រឹមត្រូវ! សូមស្កេនម្តងទៀត! | Invalid QR Code! Please, Scan again! | point_of_sale |
| ⏳ à relire | សារពើភ័ណ្ឌ | Inventory | stock |
| ⏳ à relire | ការគ្រប់គ្រងស្តុក | Inventory Management | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិវិក្កយបត្រ | Invoice Journal | point_of_sale |
| ⏳ à relire | លេខវិក្កយបត្រ | Invoice Number | point_of_sale |
| ⏳ à relire | អាសយដ្ឋាន IP របស់ IoT Box | IoT Box IP Address | point_of_sale |
| ⏳ à relire | ជាបារ/ភោជនីយដ្ឋាន | Is a Bar/Restaurant | point_of_sale |
| ⏳ à relire | អ្នកអាចបោះពុម្ពបង្កាន់ដៃរបស់អ្នកដោយប្រើ IoT Box។ | It is possible to print your tickets by making use of an IoT Box. | point_of_sale |
| ⏳ à relire | ហាក់ដូចជាអ្នកមិនមានសិទ្ធិគ្រប់គ្រាន់ដើម្បីផ្ទុកទិន្នន័យទេ។ | It seems like you don't have enough rights to load data. | point_of_sale |
| ⏳ à relire | ហាក់ដូចជាម៉ាស៊ីនបោះពុម្ពអស់ក្រដាសហើយ។ | It seems that the printer runs out of paper. | point_of_sale |
| ⏳ à relire | ស្ថានភាពសិទ្ធិ LNA | LNA Permission status | point_of_sale |
| ⏳ à relire | រកឃើញផលិតផលចំនួនច្រើន | Large Product Count Detected | point_of_sale |
| ⏳ à relire | របាររំកិលធំ | Large Scrollbars | point_of_sale |
| ⏳ à relire | សាច់ប្រាក់ពេលបិទវគ្គចុងក្រោយ | Last Session Closing Cash | point_of_sale |
| ⏳ à relire | កាលបរិច្ឆេទបិទវគ្គចុងក្រោយ | Last Session Closing Date | point_of_sale |
| ⏳ à relire | ដំណើរការការណែនាំសាកល្បង | Launch fake tours | point_of_sale |
| ⏳ à relire | សូមសរសេរមូលហេតុនៅទីនេះ | Leave a reason here | point_of_sale |
| ⏳ à relire | ទុកទទេ ដើម្បីប្រើគណនីបំណុលត្រូវទាររបស់អតិថិជន | Leave empty to use the receivable account of customer | point_of_sale |
| ⏳ à relire | ទុកទទេ ដើម្បីប្រើគណនីបំណុលត្រូវទាររបស់អតិថិជន។ កំណត់ទិន្នានុប្បវត្តិដែលត្រូវចុះបញ្ជីការទូទាត់សរុប (ឬការទូទាត់នីមួយៗ ប្រសិនបើបានបើក «កំណត់អត្តសញ្ញាណអតិថិជន») បន្ទាប់ពីបិទវគ្គ។ សម្រាប់ទិន្នានុប្បវត្តិសាច់ប្រាក់ ប្រព័ន្ធចុះដោយផ្ទាល់ទៅគណនីលំនាំដើមនៃទិន្នានុប្បវត្តិ តាមរយៈជួររបាយការណ៍។ សម្រាប់ទិន្នានុប្បវត្តិធនាគារ ប្រព័ន្ធចុះទៅគណនីមិនទាន់ទូទាត់ដែលបានកំណត់ក្នុងវិធីទូទាត់នេះ។ អនុញ្ញាតតែទិន្នានុប្បវត្តិសាច់ប្រាក់ និងធនាគារប៉ុណ្ណោះ។ | Leave empty to use the receivable account of customer. Defines the journal where to book the accumulated payments (or individual payment if Identify Customer is true) after closing the session. For cash journal, we directly write to the default account in the journal via statement lines. For bank journal, we write to the outstanding account specified in this payment method. Only cash and bank journals are allowed. | point_of_sale |
| ⏳ à relire | មានកម្រិត | Limited | point_of_sale |
| ⏳ à relire | សមកាលកម្មមានកម្រិត៖ | Limited Synchronization: | point_of_sale |
| ⏳ à relire | បញ្ចុះតម្លៃតាមបន្ទាត់ | Line Discounts | point_of_sale |
| ⏳ à relire | ភ្ជាប់ថតដាក់លុយ | Link Cashdrawer | point_of_sale |
| ⏳ à relire | ផ្ទុកការបញ្ជាទិញ | Load Order | point_of_sale |
| ⏳ à relire | ផ្ទុកទិន្នន័យគំរូ | Load Sample | point_of_sale |
| ⏳ à relire | អាសយដ្ឋាន IP ក្នុងបណ្តាញមូលដ្ឋានរបស់ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ Epson ឬលេខស៊េរីរបស់វា ប្រសិនបើជម្រើស 'Automatic Certificate Update' ត្រូវបានបើកនៅក្នុងការកំណត់ម៉ាស៊ីនបោះពុម្ព។ | Local IP address of an Epson receipt printer, or its serial number if the 'Automatic Certificate Update' option is enabled in the printer settings. | point_of_sale |
| ⏳ à relire | ការចូលប្រើបណ្តាញមូលដ្ឋាន | Local Network Access | point_of_sale |
| ⏳ à relire | ការកំណត់ការចូលប្រើបណ្តាញមូលដ្ឋានត្រូវបានបើក ប៉ុន្តែកម្មវិធីរុករករបស់អ្នកមិនមែនផ្អែកលើ Chromium ទេ។ សូមប្រើកម្មវិធីរុករកដែលផ្អែកលើ Chromium ដើម្បីប្រើមុខងារនេះ។ សូមចំណាំថា ឧបករណ៍ iOS មិនទាន់គាំទ្រការចូលប្រើបណ្តាញមូលដ្ឋាននៅឡើយទេ។ | Local Network Access configuration is enabled, but your browser is not Chromium-based. Please use a Chromium-based browser to benefit from this feature. Please note that IOS devices do not support Local Network Access yet. | point_of_sale |
| ⏳ à relire | ការចូលប្រើបណ្តាញមូលដ្ឋានត្រូវបានបើកសម្រាប់ម៉ាស៊ីនគិតលុយនេះ ប៉ុន្តែកំណែកម្មវិធីរុករករបស់អ្នកមិនគាំទ្រវាទេ។ សូមធ្វើបច្ចុប្បន្នភាពកម្មវិធីរុករករបស់អ្នកទៅកំណែចុងក្រោយ។ | Local Network Access is enabled for this POS, but your browser version does not support it. Please update your browser to the latest version. | point_of_sale |
| ⏳ à relire | ការចូលប្រើបណ្តាញមូលដ្ឋានមិនទាន់បានកំណត់សម្រាប់ម៉ាស៊ីនគិតលុយនេះទេ។ | Local Network Access is not configured for this POS. | point_of_sale |
| ⏳ à relire | បានផ្តល់សិទ្ធិចូលប្រើបណ្តាញមូលដ្ឋាន។ | Local Network Access permission granted. | point_of_sale |
| ⏳ à relire | សិទ្ធិចូលប្រើបណ្តាញមូលដ្ឋានត្រូវបានបដិសេធ។ ឧបករណ៍ខ្លះអាចដំណើរការមិនប្រក្រតី។ សូមអនុញ្ញាតការចូលប្រើបណ្តាញមូលដ្ឋាននៅក្នុងការកំណត់កម្មវិធីរុករករបស់អ្នក។ | Local Network Access permission is denied. Some hardware devices might not work properly. Please allow Local Network Access in your browser settings. | point_of_sale |
| ⏳ à relire | សិទ្ធិចូលប្រើបណ្តាញមូលដ្ឋានមិនទាន់ត្រូវបានផ្តល់នៅឡើយទេ។ ឧបករណ៍ខ្លះអាចដំណើរការមិនប្រក្រតី។ សូមអនុញ្ញាតការចូលប្រើបណ្តាញមូលដ្ឋាននៅក្នុងការកំណត់កម្មវិធីរុករករបស់អ្នក។ | Local Network Access permission is not yet granted. Some hardware devices might not work properly. Please allow Local Network Access in your browser settings. | point_of_sale |
| ⏳ à relire | ចូលគណនីជាបុគ្គលិក | Log in with Employees | point_of_sale |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lot/Serial number | point_of_sale |
| ⏳ à relire | ត្រូវការលេខឡូត៍/លេខស៊េរីសម្រាប់ | Lot/Serial number(s) required for | point_of_sale |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lot/serial Number | point_of_sale |
| ⏳ à relire | ពេលថ្ងៃត្រង់ | Lunch | point_of_sale |
| ⏳ à relire | សូមប្រាកដថាអ្នកកំពុងប្រើ IoT Box v18.12 ឬខ្ពស់ជាងនេះ។ សូមចូលទៅកាន់ %s ដើម្បីទទួលយកវិញ្ញាបនបត្ររបស់ IoT Box របស់អ្នក។ | Make sure you are using IoT Box v18.12 or higher. Navigate to %s to accept the certificate of your IoT Box. | point_of_sale |
| ⏳ à relire | គ្រប់គ្រងម៉ាស៊ីនបោះពុម្ព | Manage Printers | point_of_sale |
| ⏳ à relire | គ្រប់គ្រងការផ្សព្វផ្សាយដែលផ្តល់ការបញ្ចុះតម្លៃ ឬអំណោយដល់អតិថិជន | Manage promotion that will grant customers discounts or gifts | point_of_sale |
| ⏳ à relire | ប្រាក់ចំណេញដុល៖ | Margin: | point_of_sale |
| ⏳ à relire | ប្រាក់ចំណេញដុល និងថ្លៃដើម | Margins & Costs | point_of_sale |
| ⏳ à relire | លើសចំនួនអតិបរមា | Maximum Exceeded | point_of_sale |
| ⏳ à relire | ចំនួនទំនិញអតិបរមាដែលអាចជ្រើសរើសក្នុងឈុតផលិតផល។ | Maximum number of items to select in the combo. | point_of_sale |
| ⏳ à relire | បរិមាណអតិបរមា | Maximum quantity | point_of_sale |
| ⏳ à relire | បានដល់តម្លៃអតិបរមា | Maximum value reached | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Mercado Pago | Mercado Pago Payment Terminal | point_of_sale |
| ⏳ à relire | ឈ្មោះវិធី | Method Name | point_of_sale |
| ⏳ à relire | ខ្វះព័ត៌មានចាំបាច់ | Missing required | point_of_sale |
| ⏳ à relire | ម៉ូឌុល Pos Hr | Module Pos Hr | point_of_sale |
| ⏳ à relire | វគ្គរបស់ខ្ញុំ | My Sessions | point_of_sale |
| ⏳ à relire | មិនមាន | N/A | point_of_sale |
| ⏳ à relire | ថ្មី | NEW | point_of_sale |
| ⏳ à relire | កែប្រែកំណត់ចំណាំ | NOTE UPDATE | point_of_sale |
| ⏳ à relire | ត្រូវការវិក្កយបត្រទេ? | Need an invoice? | point_of_sale |
| ⏳ à relire | ត្រូវការអតិថិជនដើម្បីចេញវិក្កយបត្រ | Need customer to invoice | point_of_sale |
| ⏳ à relire | កំហុសបណ្តាញ | Network Error | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញថ្មី | New Order | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់ថ្មី | New amount | point_of_sale |
| ⏳ à relire | បញ្ជីការបញ្ជាទិញបន្ទាប់ | Next Order List | point_of_sale |
| ⏳ à relire | គ្មានការតភ្ជាប់អ៊ីនធឺណិត | No Internet Connection | point_of_sale |
| ⏳ à relire | គ្មានចំណុចលក់ | No Point of Sale | point_of_sale |
| ⏳ à relire | មិនទាន់បានជ្រើសរើសម៉ាស៊ីនគិតលុយ | No Point of Sale selected | point_of_sale |
| ⏳ à relire | មិនទាន់មានផលិតផលទេ? | No Product Yet? | point_of_sale |
| ⏳ à relire | មិនទាន់បានកំណត់នាមវលីបាកូដទេ។ អ្នកអាចប្តូរវាបាននៅក្នុងការកំណត់។ | No barcode nomenclature has been configured. This can be changed in the configuration settings. | point_of_sale |
| ⏳ à relire | រកមិនឃើញចលនាសាច់ប្រាក់ | No cash move found | point_of_sale |
| ⏳ à relire | រកមិនឃើញអតិថិជនទេ សូមចុច Enter ដើម្បីផ្ទុកបន្ថែម។ | No customers found, press enter to load more. | point_of_sale |
| ⏳ à relire | មិនទាន់មានទិន្នន័យនៅឡើយ! | No data yet! | point_of_sale |
| ⏳ à relire | រកមិនឃើញលេខឡូត៍/លេខស៊េរីដែលមានស្រាប់... | No existing Lot/Serial number found... | point_of_sale |
| ⏳ à relire | គ្មានលេខស៊េរី/លេខឡូត៍ដែលមានស្រាប់ | No existing serial/lot number | point_of_sale |
| ⏳ à relire | រកមិនឃើញអតិថិជនផ្សេងទៀតសម្រាប់ "%s" ទេ។ | No more customer found for "%s". | point_of_sale |
| ⏳ à relire | រកមិនឃើញការបញ្ជាទិញទេ | No orders found | point_of_sale |
| ⏳ à relire | រកមិនឃើញផលិតផលផ្សេងទៀតសម្រាប់ "%s" ទេ។ | No other products found for "%s". | point_of_sale |
| ⏳ à relire | រកមិនឃើញផលិតផលសម្រាប់ | No products found for | point_of_sale |
| ⏳ à relire | រកមិនឃើញវគ្គទេ | No sessions found | point_of_sale |
| ⏳ à relire | គ្មានម៉ោងទំនេរសម្រាប់ថ្ងៃនេះទេ | No slot available for this day | point_of_sale |
| ⏳ à relire | នាមវលីបាកូដ | Nomenclature | point_of_sale |
| ⏳ à relire | មិនបានបោះបង់ | Not Cancelled | point_of_sale |
| ⏳ à relire | មិនទាន់ចេញវិក្កយបត្រ | Not Invoiced | point_of_sale |
| ⏳ à relire | មិនមាន | Not available | point_of_sale |
| ⏳ à relire | មិនទាន់មានមុខងារនេះ | Not implemented | point_of_sale |
| ⏳ à relire | គំរូកំណត់ចំណាំ | Note Models | point_of_sale |
| ⏳ à relire | ចំនួនក្នុងមួយទំព័រ | Number by page | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញសងប្រាក់វិញ | Number of Refund Orders | point_of_sale |
| ⏳ à relire | ចំនួនវគ្គសង្គ្រោះ | Number of Rescue Session | point_of_sale |
| ⏳ à relire | ចំនួនទំនិញឥតគិតថ្លៃដែលរួមបញ្ចូលក្នុងឈុតផលិតផល។ | Number of free items included in the combo. | point_of_sale |
| ⏳ à relire | ចំនួនទំនិញដែលបានសងប្រាក់វិញក្នុងជួរការបញ្ជាទិញនេះ។ | Number of items refunded in this orderline. | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញដែលទំនិញពីការបញ្ជាទិញនេះត្រូវបានសងប្រាក់វិញ | Number of orders where items from this order were refunded | point_of_sale |
| ⏳ à relire | កំហុសម៉ាស៊ីនមេ Odoo | Odoo Server Error | point_of_sale |
| ⏳ à relire | គ្មានអ៊ីនធឺណិត | Offline | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញពេលគ្មានអ៊ីនធឺណិត | Offline Orders | point_of_sale |
| ⏳ à relire | ការទូទាត់ដោយចុចម្តង | One-click Payment | point_of_sale |
| ⏳ à relire | ការកក់តាមអនឡាញ | Online Booking | point_of_sale |
| ⏳ à relire | ការទូទាត់តាមអនឡាញ ការទូទាត់ពេលដឹកជញ្ជូន ការទូទាត់តាមម៉ាស៊ីនឆូតកាត និងវិធីទូទាត់ដែលតម្រូវឱ្យកំណត់អត្តសញ្ញាណអតិថិជន មិនត្រូវបានគាំទ្រសម្រាប់ការបញ្ជាក់ការទូទាត់រហ័សទេ។ | Online payment, delivery payment, terminal payment, and methods that require customer identification are not supported for fast payment validation. | point_of_sale |
| ⏳ à relire | ការកក់តាមអនឡាញសម្រាប់ម៉ាស៊ីនគិតលុយ | Online reservation for Point of Sale | point_of_sale |
| ⏳ à relire | បន្ទាត់សងប្រាក់វិញនេះអនុញ្ញាតតែបរិមាណអវិជ្ជមានប៉ុណ្ណោះ។ សូមចុច +/- ដើម្បីកែបរិមាណដែលត្រូវសងវិញ។ | Only a negative quantity is allowed for this refund line. Click on +/- to modify the quantity to be refunded. | point_of_sale |
| ⏳ à relire | បង្គត់តែលើសាច់ប្រាក់ប៉ុណ្ណោះ | Only apply rounding on cash | point_of_sale |
| ⏳ à relire | តែលើវិធីទូទាត់ជាសាច់ប្រាក់ប៉ុណ្ណោះ | Only on cash methods | point_of_sale |
| ⏳ à relire | មានតែអ្នកប្រើដែលមានសិទ្ធិអ្នកគ្រប់គ្រងលើកម្មវិធីម៉ាស៊ីនគិតលុយប៉ុណ្ណោះ ដែលអាចកែប្រែតម្លៃផលិតផលលើការបញ្ជាទិញបាន។ | Only users with Manager access rights for PoS app can modify the product prices on orders. | point_of_sale |
| ⏳ à relire | អូ៎! | Oops! | point_of_sale |
| ⏳ à relire | អូ៎.. | Oops.. | point_of_sale |
| ⏳ à relire | បើកថតដាក់លុយ | Open Cashbox | point_of_sale |
| ⏳ à relire | បើកម៉ាស៊ីនគិតលុយ | Open Register | point_of_sale |
| ⏳ à relire | បើកផ្ទាំងព័ត៌មានលម្អិតសាច់ប្រាក់ | Open the money details popup | point_of_sale |
| ⏳ à relire | បើកដោយ | Opened By | point_of_sale |
| ⏳ à relire | បើកដោយ | Opened by | point_of_sale |
| ⏳ à relire | សមតុល្យពេលបើក ឧ៖ 123 | Opening Balance Eg: 123 | point_of_sale |
| ⏳ à relire | ការត្រួតពិនិត្យពេលបើក | Opening Control | point_of_sale |
| ⏳ à relire | ប្រាក់ដើមគ្រា បូកនឹងប្រតិបត្តិការសាច់ប្រាក់ទាំងអស់។ | Opening balance summed to all cash transactions. | point_of_sale |
| ⏳ à relire | សាច់ប្រាក់ពេលបើក | Opening cash | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំពេលបើក | Opening note | point_of_sale |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ | Operation Type | point_of_sale |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការបង្ហាញនៅក្នុងផ្ទាំងគ្រប់គ្រងស្តុក។ | Operation types show up in the Inventory dashboard. | point_of_sale |
| ⏳ à relire | ផលិតផលជម្រើសបន្ថែម | Optional Products | point_of_sale |
| ⏳ à relire | ផលិតផលជម្រើសបន្ថែម៖ | Optional Products: | point_of_sale |
| ⏳ à relire | ផលិតផលជម្រើសបន្ថែមត្រូវបានណែនាំ នៅពេលអតិថិជនបន្ថែមទំនិញទៅកន្ត្រក (ឧ. ពេលបន្ថែមប៊ឺហ្គឺ នឹងណែនាំភេសជ្ជៈត្រជាក់ ឬដំឡូងបំពង)។ | Optional products are suggested when customers add items to their cart (e.g., adding a burger suggests cold drinks or fries). | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញ | Order Count | point_of_sale |
| ⏳ à relire | ជួរការបញ្ជាទិញ | Order Lines | point_of_sale |
| ⏳ à relire | ឈ្មោះការបញ្ជាទិញ | Order Name | point_of_sale |
| ⏳ à relire | លេខការបញ្ជាទិញ | Order Number | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញហួសសម័យ | Order Outdated | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពការបញ្ជាទិញ | Order Printers | point_of_sale |
| ⏳ à relire | លេខយោងការបញ្ជាទិញ | Order Ref | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញដែលទំនិញត្រូវបានសងប្រាក់វិញក្នុងការបញ្ជាទិញនេះ | Order from which items were refunded in this order | point_of_sale |
| ⏳ à relire | បានរក្សាទុកការបញ្ជាទិញសម្រាប់ពេលក្រោយ | Order saved for later | point_of_sale |
| ⏳ à relire | ការវិភាគការបញ្ជាទិញ | Orders Analysis | point_of_sale |
| ⏳ à relire | ស្ថានភាពការបញ្ជាទិញ | Orders status | point_of_sale |
| ⏳ à relire | ពន្ធដើម | Original Tax | point_of_sale |
| ⏳ à relire | ឧបករណ៍ផ្សេងទៀត | Other Devices | point_of_sale |
| ⏳ à relire | ព័ត៌មានផ្សេងទៀត | Other Information | point_of_sale |
| ⏳ à relire | ប្រភេទនៅចំណុចលក់ | POS Category | point_of_sale |
| ⏳ à relire | ផលិតផលជម្រើសបន្ថែមនៅចំណុចលក់ | POS Optional Products | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញនៅចំណុចលក់ | POS Order Count | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ | POS Orders | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផលនៅចំណុចលក់ | POS Product Category | point_of_sale |
| ⏳ à relire | លំដាប់នៅចំណុចលក់ | POS Sequence | point_of_sale |
| ⏳ à relire | ប្រភេទមេ | Parent Category | point_of_sale |
| ⏳ à relire | លេខកូដអនុម័តការទូទាត់ | Payment APPR Code | point_of_sale |
| ⏳ à relire | ធនាគារចេញកាត | Payment Issuer Bank | point_of_sale |
| ⏳ à relire | របៀបទូទាត់ | Payment Mode | point_of_sale |
| ⏳ à relire | ការទូទាត់បានជោគជ័យ | Payment Successful | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត | Payment Terminals | point_of_sale |
| ⏳ à relire | ID ប្រតិបត្តិការទូទាត់ | Payment Transaction ID | point_of_sale |
| ⏳ à relire | វិធីទូទាត់ដែលអាចប្រើបាន | Payment methods available | point_of_sale |
| ⏳ à relire | លេខយោងការទូទាត់ | Payment reference number | point_of_sale |
| ⏳ à relire | លេខយោងការទូទាត់ពីម៉ាស៊ីនឆូតកាតរបស់អ្នកផ្តល់សេវា | Payment reference number from payment provider terminal | point_of_sale |
| ⏳ à relire | សំណើទូទាត់កំពុងរង់ចាំ | Payment request pending | point_of_sale |
| ⏳ à relire | ការទូទាត់ត្រូវបានបង្វិលវិញ | Payment reversed | point_of_sale |
| ⏳ à relire | គម្លាតការទូទាត់ | Payments Difference | point_of_sale |
| ⏳ à relire | ការទូទាត់ជា | Payments in | point_of_sale |
| ⏳ à relire | ការទូទាត់៖ | Payments: | point_of_sale |
| ⏳ à relire | ជ្រើសរើសប្រភេទផលិតផលដែលអាចប្រើបាននៅម៉ាស៊ីនគិតលុយ | Pick which product PoS categories are available | point_of_sale |
| ⏳ à relire | ចំនួនការផ្ទេរ | Picking Count | point_of_sale |
| ⏳ à relire | ការផ្ទេរ | Pickings | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Pine Labs | Pine Labs Payment Terminal | point_of_sale |
| ⏳ à relire | សូមបញ្ជាក់ចំនួនទឹកប្រាក់ធំ | Please Confirm Large Amount | point_of_sale |
| ⏳ à relire | សូមបន្ថែមអតិថិជនដែលត្រឹមត្រូវទៅការបញ្ជាទិញ។ | Please add a valid customer to the order. | point_of_sale |
| ⏳ à relire | សូមបង្កើត/ជ្រើសរើសម៉ាស៊ីនគិតលុយខាងលើ ដើម្បីបង្ហាញជម្រើសការកំណត់។ | Please create/select a Point of Sale above to show the configuration options. | point_of_sale |
| ⏳ à relire | សូមប្រាកដថា IoT Box ត្រូវបានបើក និងភ្ជាប់ទៅបណ្តាញ មុនពេលព្យាយាមម្តងទៀត។ | Please ensure the IoT box is turned on and connected to the network before retrying. | point_of_sale |
| ⏳ à relire | សូមប្រាកដថាអ្នកបានភ្ជាប់អ៊ីនធឺណិត មុនពេលព្យាយាមម្តងទៀត។ | Please ensure you are connected to the internet before retrying. | point_of_sale |
| ⏳ à relire | សូមបោះពុម្ពវិក្កយបត្រពីផ្នែកគ្រប់គ្រង | Please print the invoice from the backend | point_of_sale |
| ⏳ à relire | សូមស្កេនកូដ QR ដោយប្រើ %s | Please scan the QR code with %s | point_of_sale |
| ⏳ à relire | សូមជ្រើសរើសវិធីទូទាត់ | Please select a payment method | point_of_sale |
| ⏳ à relire | សូមជ្រើសរើសម៉ោងមុនពេលបន្ត។ | Please select a time slot before proceeding. | point_of_sale |
| ⏳ à relire | សូមជ្រើសរើសអតិថិជន | Please select the Customer | point_of_sale |
| ⏳ à relire | ផ្ទាំងម៉ាស៊ីនគិតលុយ | PoS Interface | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ | PoS Orders | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផលម៉ាស៊ីនគិតលុយ | PoS Product Categories | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផលនៅចំណុចលក់ | PoS Product Category | point_of_sale |
| ⏳ à relire | ចំណុចលក់ | Point Of Sale | point_of_sale |
| ⏳ à relire | ចំណុចលក់ | Point of Sale | point_of_sale |
| ⏳ à relire | ការវិភាគចំណុចលក់ | Point of Sale Analysis | point_of_sale |
| ⏳ à relire | ប្រភេទនៅចំណុចលក់ | Point of Sale Category | point_of_sale |
| ⏳ à relire | ការកំណត់ចំណុចលក់ | Point of Sale Config | point_of_sale |
| ⏳ à relire | ទិន្នានុប្បវត្តិម៉ាស៊ីនគិតលុយ | Point of Sale Journal | point_of_sale |
| ⏳ à relire | បញ្ជីចំណុចលក់ | Point of Sale List | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយ | Point of Sales | point_of_sale |
| ⏳ à relire | ការកំណត់ចំណុចលក់ | Pos Config | point_of_sale |
| ⏳ à relire | ជាម៉ាស៊ីនបោះពុម្ពការបញ្ជាទិញ | Pos Is Order Printer | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញនៅចំណុចលក់ | Pos Order Count | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផលនៅចំណុចលក់ | Pos Product Categories | point_of_sale |
| ⏳ à relire | វគ្គចំណុចលក់ | Pos Session | point_of_sale |
| ⏳ à relire | រយៈពេលវគ្គចំណុចលក់ | Pos Session Duration | point_of_sale |
| ⏳ à relire | ស្ថានភាពវគ្គចំណុចលក់ | Pos Session State | point_of_sale |
| ⏳ à relire | ឈ្មោះអ្នកប្រើនៃវគ្គចំណុចលក់ | Pos Session Username | point_of_sale |
| ⏳ à relire | មិនអនុញ្ញាតបរិមាណវិជ្ជមានទេ | Positive quantity not allowed | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពសម្រាប់ការរៀបចំ | Preparation Printers | point_of_sale |
| ⏳ à relire | ទម្រង់ការបញ្ជាទិញ | Preset | point_of_sale |
| ⏳ à relire | ម៉ោងកំណត់ | Preset time | point_of_sale |
| ⏳ à relire | បញ្ជីការបញ្ជាទិញមុនៗ | Previous Order List | point_of_sale |
| ⏳ à relire | ការត្រួតពិនិត្យតម្លៃ | Price Control | point_of_sale |
| ⏳ à relire | តម្លៃមិនរួមពន្ធ៖ | Price excl. Tax: | point_of_sale |
| ⏳ à relire | តម្លៃរួមពន្ធ៖ | Price incl. Tax: | point_of_sale |
| ⏳ à relire | បញ្ជីតម្លៃ | Pricelists | point_of_sale |
| ⏳ à relire | ស្លាកតម្លៃអេឡិចត្រូនិក Pricer | Pricer electronic price tags | point_of_sale |
| ⏳ à relire | ស្លាក Pricer | Pricer tags | point_of_sale |
| ⏳ à relire | តម្លៃ | Pricing | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃសាមញ្ញ | Print Basic Receipt | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃពេញលេញ | Print Full Receipt | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃ | Print Receipt | point_of_sale |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍ | Print Report | point_of_sale |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍នៃការលក់ទាំងអស់ក្នុងវគ្គបច្ចុប្បន្ន | Print a report with all the sales of the current PoS Session | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃសាមញ្ញគ្មានតម្លៃ។ អាចប្រើសម្រាប់កាដូ។ | Print basic ticket without prices. Can be used for gifts. | point_of_sale |
| ⏳ à relire | បោះពុម្ពព័ត៌មាននៅលើបង្កាន់ដៃ ដើម្បីឱ្យអតិថិជនអាចមើលវិក្កយបត្របានយ៉ាងងាយស្រួលគ្រប់ពេល តាមរយៈផតថល Odoo។ | Print information on the receipt to allow the customer to easily access the invoice anytime, from Odoo's portal. | point_of_sale |
| ⏳ à relire | បោះពុម្ពការបញ្ជាទិញនៅផ្ទះបាយ នៅបារ ។ល។ | Print orders at the kitchen, at the bar, etc. | point_of_sale |
| ⏳ à relire | បោះពុម្ពបង្កាន់ដៃដោយស្វ័យប្រវត្តិ នៅពេលការទូទាត់ត្រូវបានកត់ត្រា | Print receipts automatically once the payment is registered | point_of_sale |
| ⏳ à relire | បោះពុម្ពតាមរយៈប្រូកស៊ី | Print via Proxy | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ព | Printer | point_of_sale |
| ⏳ à relire | គម្របម៉ាស៊ីនបោះពុម្ពកំពុងបើក។ សូមបិទវា ហើយព្យាយាមម្តងទៀត! | Printer cover is open. Please close it and try again! | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ព | Printers | point_of_sale |
| ⏳ à relire | ការបោះពុម្ពបរាជ័យ | Printing failed | point_of_sale |
| ⏳ à relire | កម្មវិធីរុករកខ្លះមិនគាំទ្រការបោះពុម្ពទេ | Printing is not supported on some browsers | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផល និងប្រភេទចំណុចលក់ | Product & PoS categories | point_of_sale |
| ⏳ à relire | ការពិពណ៌នាផលិតផល | Product Description | point_of_sale |
| ⏳ à relire | រូបភាពផលិតផល | Product Image | point_of_sale |
| ⏳ à relire | ព័ត៌មានផលិតផល | Product Info | point_of_sale |
| ⏳ à relire | ឈ្មោះផលិតផល | Product Name | point_of_sale |
| ⏳ à relire | តម្លៃផលិតផល | Product Prices | point_of_sale |
| ⏳ à relire | ប្រភេទផលិតផល | Product Product Categories | point_of_sale |
| ⏳ à relire | ស្លាកផលិតផល | Product Tags | point_of_sale |
| ⏳ à relire | គំរូផលិតផល | Product Template | point_of_sale |
| ⏳ à relire | ឯកតាផលិតផល | Product Unit | point_of_sale |
| ⏳ à relire | តម្លៃផលិតផលលើបង្កាន់ដៃ | Product prices on receipts | point_of_sale |
| ⏳ à relire | ផលិតផលប្រាក់ទឹកតែ | Product tips | point_of_sale |
| ⏳ à relire | ប្រូម៉ូសិន គូប៉ុង កាតអំណោយ និងកម្មវិធីភក្ដីភាព | Promotions, Coupons, Gift Card & Loyalty Program | point_of_sale |
| ⏳ à relire | ប្រូកស៊ីបានភ្ជាប់ | Proxy Connected | point_of_sale |
| ⏳ à relire | ប្រូកស៊ីបានផ្តាច់ | Proxy Disconnected | point_of_sale |
| ⏳ à relire | ការព្រមានប្រូកស៊ី | Proxy Warning | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត QFPay | QFPay Payment Terminal | point_of_sale |
| ⏳ à relire | កូដ QR | QR Code | point_of_sale |
| ⏳ à relire | ទម្រង់កូដ QR | QR Code Format | point_of_sale |
| ⏳ à relire | ការទូទាត់តាមកូដ QR | QR Code Payment | point_of_sale |
| ⏳ à relire | បរិមាណ | Qty | point_of_sale |
| ⏳ à relire | ផ្ទុកទិន្នន័យសំខាន់ៗឡើងវិញយ៉ាងរហ័ស។ | Quickly refresh essential data. | point_of_sale |
| ⏳ à relire | មូលហេតុ | REASON | point_of_sale |
| ⏳ à relire | បានសងប្រាក់វិញ៖ | REFUNDED: | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Razorpay | Razorpay Payment Terminal | point_of_sale |
| ⏳ à relire | ផ្នែកខាងក្រោមបង្កាន់ដៃ | Receipt Footer | point_of_sale |
| ⏳ à relire | ផ្នែកខាងលើបង្កាន់ដៃ | Receipt Header | point_of_sale |
| ⏳ à relire | លេខបង្កាន់ដៃ | Receipt Number | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ | Receipt Printer | point_of_sale |
| ⏳ à relire | បានផ្ញើបង្កាន់ដៃ និងវិក្កយបត្រដោយជោគជ័យ | Receipt and invoice sent successfully | point_of_sale |
| ⏳ à relire | បានផ្ញើបង្កាន់ដៃដោយជោគជ័យ | Receipt sent successfully | point_of_sale |
| ⏳ à relire | ណែនាំពេល «បន្ថែមទៅកន្ត្រក» | Recommend when 'Adding to Cart' | point_of_sale |
| ⏳ à relire | កត់ត្រាការទូទាត់ដែលធ្វើតាមម៉ាស៊ីនឆូតកាត ក្នុងទិន្នានុប្បវត្តិនេះ។ | Record payments with a terminal on this journal. | point_of_sale |
| ⏳ à relire | បានចាប់ផ្តើមការសងប្រាក់វិញ | Refund Initiated | point_of_sale |
| ⏳ à relire | ការសងប្រាក់វិញបានជោគជ័យ | Refund Successful | point_of_sale |
| ⏳ à relire | ការសងប្រាក់វិញកំពុងដំណើរការ | Refund in process | point_of_sale |
| ⏳ à relire | បានសងប្រាក់វិញ | Refunded | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញដែលបានសងប្រាក់វិញ | Refunded Order | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញដែលបានសងប្រាក់វិញ | Refunded Orders | point_of_sale |
| ⏳ à relire | បរិមាណដែលបានសងប្រាក់វិញ | Refunded Quantity | point_of_sale |
| ⏳ à relire | កំពុងសងប្រាក់វិញ | Refunding | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយ | Register | point_of_sale |
| ⏳ à relire | ផ្ទុកឡើងវិញ | Reload | point_of_sale |
| ⏳ à relire | ផ្ទុកទិន្នន័យឡើងវិញ | Reload Data | point_of_sale |
| ⏳ à relire | ផ្ទុកទិន្នន័យទាំងអស់ឡើងវិញ (អាចចំណាយពេលយូរ អាស្រ័យលើបរិមាណទិន្នន័យ)។ | Reload all data (may take longer depending on the amount of data). | point_of_sale |
| ⏳ à relire | ផ្ទុកទិន្នន័យឡើងវិញ | Reload data | point_of_sale |
| ⏳ à relire | ដកចេញមួយ | Remove one | point_of_sale |
| ⏳ à relire | បោះពុម្ពវិក្កយបត្រម្តងទៀត | Reprint Invoice | point_of_sale |
| ⏳ à relire | បានផ្ញើសំណើ | Request sent | point_of_sale |
| ⏳ à relire | កម្រិតប្រភេទ | Restrict Categories | point_of_sale |
| ⏳ à relire | អនុញ្ញាតតែអ្នកគ្រប់គ្រងឱ្យកែប្រែតម្លៃ | Restrict Price Modifications to Managers | point_of_sale |
| ⏳ à relire | អនុញ្ញាតតែអ្នកគ្រប់គ្រងឱ្យកែប្រែតម្លៃ | Restrict price modification to managers | point_of_sale |
| ⏳ à relire | ព្យាយាមម្តងទៀត | Retry | point_of_sale |
| ⏳ à relire | ប្រគល់ផលិតផលវិញ | Return Products | point_of_sale |
| ⏳ à relire | បានផ្ញើសំណើបង្វិលវិញទៅម៉ាស៊ីនឆូតកាត | Reversal request sent to terminal | point_of_sale |
| ⏳ à relire | បង្វិលការទូទាត់វិញ | Reverse Payment | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ដែលបានបញ្ច្រាស | Reversed POS Order | point_of_sale |
| ⏳ à relire | ពិនិត្យ | Review | point_of_sale |
| ⏳ à relire | ពិនិត្យការបញ្ជាទិញ | Review Orders | point_of_sale |
| ⏳ à relire | កំហុសការបង្គត់ក្នុងជួរការទូទាត់ | Rounding error in payment lines | point_of_sale |
| ⏳ à relire | ការដំណើរការការណែនាំសាកល្បងនឹងបង្កើតការបញ្ជាទិញដោយចៃដន្យ។ ប្រើដោយការទទួលខុសត្រូវរបស់អ្នកផ្ទាល់។ | Running a fake tour will create random orders. Use at your own risk. | point_of_sale |
| ⏳ à relire | បានបើក SMS | SMS Enabled | point_of_sale |
| ⏳ à relire | បានលក់៖ | SOLD: | point_of_sale |
| ⏳ à relire | ចំនួនជួរលក់ | Sale Line Count | point_of_sale |
| ⏳ à relire | ព័ត៌មានលម្អិតការលក់ | Sales Details | point_of_sale |
| ⏳ à relire | ជញ្ជីង | Scale | point_of_sale |
| ⏳ à relire | ស្កេនបាកូដដើម្បីបង្កើតដោយស្វ័យប្រវត្តិ ឬផ្ទុកទិន្នន័យគំរូរបស់យើង។ | Scan a barcode to create automatically, or load our sample data. | point_of_sale |
| ⏳ à relire | ស្កេនតាមរយៈប្រូកស៊ី | Scan via Proxy | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនស្កេន | Scanner | point_of_sale |
| ⏳ à relire | ស្វែងរកអតិថិជន... | Search Customers... | point_of_sale |
| ⏳ à relire | ស្វែងរកការបញ្ជាទិញ... | Search Orders... | point_of_sale |
| ⏳ à relire | ស្វែងរកផលិតផល | Search Products | point_of_sale |
| ⏳ à relire | ស្វែងរកការបញ្ជាលក់ | Search Sales Order | point_of_sale |
| ⏳ à relire | ស្វែងរកបន្ថែម | Search more | point_of_sale |
| ⏳ à relire | ស្វែងរកផលិតផល... | Search products... | point_of_sale |
| ⏳ à relire | ជ្រើសរើស | Select | point_of_sale, web |
| ⏳ à relire | ជ្រើសរើសចំណុចលក់ ដើម្បីចាប់ផ្តើមចែករំលែកការបញ្ជាទិញ | Select PoS to start sharing orders | point_of_sale |
| ⏳ à relire | សូមជ្រើសរើសវិធីទូទាត់ ដើម្បីបញ្ជាក់ការបញ្ជាទិញ។ | Select a payment method to validate the order. | point_of_sale |
| ⏳ à relire | ជ្រើសរើសទម្រង់ការបញ្ជាទិញ | Select a preset | point_of_sale |
| ⏳ à relire | ជ្រើសរើសការបញ្ជាទិញ ឬស្កេនកូដ QR | Select an order or scan QR code | point_of_sale |
| ⏳ à relire | ជ្រើសរើសទម្រង់ការបញ្ជាទិញ | Select preset | point_of_sale |
| ⏳ à relire | ជ្រើសរើសបញ្ជីតម្លៃ | Select the pricelist | point_of_sale |
| ⏳ à relire | ជ្រើសរើសផលិតផលដែលត្រូវសងប្រាក់វិញ ហើយកំណត់បរិមាណ | Select the product(s) to refund and set the quantity | point_of_sale |
| ⏳ à relire | ជ្រើសរើសកាលបរិច្ឆេទដឹកជញ្ជូន | Select the shipping date | point_of_sale |
| ⏳ à relire | មិនប៉ះពាល់ដល់ផ្ទាំងបញ្ជាទិញដោយខ្លួនឯងទេ។ | Self-ordering interfaces are not impacted. | point_of_sale |
| ⏳ à relire | ចេញវិក្កយបត្រដោយខ្លួនឯង | Self-service invoicing | point_of_sale |
| ⏳ à relire | លក់ផលិតផល ហើយដឹកជញ្ជូនពេលក្រោយ។ | Sell products and deliver them later. | point_of_sale |
| ⏳ à relire | ផ្ញើសំណើទូទាត់ | Send Payment Request | point_of_sale |
| ⏳ à relire | ផ្ញើសំណើសងប្រាក់វិញ | Send Refund Request | point_of_sale |
| ⏳ à relire | ផ្ញើបង្កាន់ដៃជាសារ SMS | Send Text receipt Using sms | point_of_sale |
| ⏳ à relire | បម្រើដោយ %s | Served by %s | point_of_sale |
| ⏳ à relire | បម្រើដោយ៖ | Served by: | point_of_sale |
| ⏳ à relire | បញ្ហាទំនាក់ទំនងជាមួយម៉ាស៊ីនមេ | Server communication problem | point_of_sale |
| ⏳ à relire | ID វគ្គ | Session ID | point_of_sale |
| ⏳ à relire | ការចុះទិន្នានុប្បវត្តិនៃវគ្គ | Session Journal Entry | point_of_sale |
| ⏳ à relire | របាយការណ៍វគ្គ | Session Report | point_of_sale |
| ⏳ à relire | ស្ថិតិវគ្គ | Session Statistics | point_of_sale |
| ⏳ à relire | វគ្គ | Sessions | point_of_sale |
| ⏳ à relire | កំណត់គម្លាតអតិបរមា | Set Maximum Difference | point_of_sale |
| ⏳ à relire | កំណត់គម្លាតអតិបរមាដែលអនុញ្ញាត រវាងប្រាក់រំពឹងទុក និងប្រាក់រាប់បាន ពេលបិទវគ្គ | Set a maximum difference allowed between the expected and counted money during the closing of the session | point_of_sale |
| ⏳ à relire | កំណត់គម្លាតអតិបរមាដែលអនុញ្ញាត រវាងប្រាក់រំពឹងទុក និងប្រាក់រាប់បាន ពេលបិទវគ្គ។ | Set a maximum difference allowed between the expected and counted money during the closing of the session. | point_of_sale |
| ⏳ à relire | កំណត់របបសារពើពន្ធ | Set fiscal position | point_of_sale |
| ⏳ à relire | កំណត់តម្លៃច្រើនសម្រាប់ផលិតផលនីមួយៗ ការបញ្ចុះតម្លៃស្វ័យប្រវត្តិ ។ល។ | Set multiple prices per product, automated discounts, etc. | point_of_sale |
| ⏳ à relire | កំណត់រូបភាពផ្ទៃខាងក្រោយនៃអេក្រង់អតិថិជន | Set the background image of your customer display | point_of_sale |
| ⏳ à relire | កំណត់ការបញ្ចុះតម្លៃថ្មី | Set the new discount | point_of_sale |
| ⏳ à relire | កំណត់តម្លៃថ្មី | Set the new price | point_of_sale |
| ⏳ à relire | កំណត់បរិមាណថ្មី | Set the new quantity | point_of_sale |
| ⏳ à relire | ការកំណត់នៅលើទំព័រនេះនឹងអនុវត្តចំពោះចំណុចលក់នេះ។ | Settings on this page will apply to this point of sale. | point_of_sale |
| ⏳ à relire | ចែករំលែកការបញ្ជាទិញដែលកំពុងបើក | Share Open Orders | point_of_sale |
| ⏳ à relire | ដឹកជញ្ជូនពេលក្រោយ | Ship Later | point_of_sale |
| ⏳ à relire | គោលការណ៍ដឹកជញ្ជូន | Shipping Policy | point_of_sale |
| ⏳ à relire | ផ្លូវកាត់ដើម្បីរំលងអេក្រង់ទូទាត់ | Shortcut to skip payment screen | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពប្រភេទ | Show Category Images | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពផលិតផល | Show Product Images | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពប្រភេទ | Show category images | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពប្រភេទនៅក្នុងផ្ទាំងចំណុចលក់។ | Show category images in the Point of Sale interface. | point_of_sale |
| ⏳ à relire | បង្ហាញព័ត៌មានលម្អិត | Show details | point_of_sale |
| ⏳ à relire | បង្ហាញអេក្រង់ចូលរបស់បុគ្គលិក | Show employee login screen | point_of_sale |
| ⏳ à relire | បង្ហាញប្រាក់ចំណេញដុល និងថ្លៃដើម | Show margins & costs | point_of_sale |
| ⏳ à relire | បង្ហាញប្រាក់ចំណេញដុល និងថ្លៃដើម នៅក្នុងព័ត៌មានផលិតផល | Show margins & costs on product information | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពផលិតផល | Show product images | point_of_sale |
| ⏳ à relire | បង្ហាញរូបភាពផលិតផលនៅក្នុងផ្ទាំងចំណុចលក់។ | Show product images in the Point of Sale interface. | point_of_sale |
| ⏳ à relire | ចន្លោះម៉ោង | Slot | point_of_sale |
| ⏳ à relire | ខ្វះលេខឡូត៍/លេខស៊េរីមួយចំនួន | Some Serial/Lot Numbers are missing | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញមួយចំនួនមិនអាចផ្ញើទៅម៉ាស៊ីនមេបានទេ ដោយសារកំហុសការកំណត់។ អ្នកអាចចាកចេញពីចំណុចលក់បាន ប៉ុន្តែកុំបិទវគ្គ មុនពេលដោះស្រាយបញ្ហានេះរួច។ | Some orders could not be submitted to the server due to configuration errors. You can exit the Point of Sale, but do not close the session before the issue has been resolved. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញមួយចំនួនមិនអាចផ្ញើទៅម៉ាស៊ីនមេបានទេ ដោយសារបញ្ហាការតភ្ជាប់អ៊ីនធឺណិត។ អ្នកអាចចាកចេញពីចំណុចលក់បាន ប៉ុន្តែកុំបិទវគ្គ មុនពេលដោះស្រាយបញ្ហានេះរួច។ | Some orders could not be submitted to the server due to internet connection issues. You can exit the Point of Sale, but do not close the session before the issue has been resolved. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញដែលបានបង់មួយចំនួន មិនទាន់បានធ្វើសមកាលកម្មទៅម៉ាស៊ីនមេនៅឡើយទេ។ ការបិទ ឬផ្ទុកឡើងវិញឥឡូវនេះ អាចធ្វើឱ្យបាត់បង់ទិន្នន័យ។ | Some paid orders have not been synced to the server yet. Closing or reloading now may cause data loss. | point_of_sale |
| ⏳ à relire | ខ្វះព័ត៌មានចាំបាច់មួយចំនួន។ | Some required information is missing. | point_of_sale |
| ⏳ à relire | ដំណើរការមួយចំនួន ឬទាំងអស់ បន្ទាប់ពីធ្វើសមកាលកម្មការបញ្ជាទិញ បានបរាជ័យ។ | Some, if not all, post-processing after syncing order failed. | point_of_sale |
| ⏳ à relire | មានបញ្ហាអ្វីមួយកើតឡើង... ប្រសិនបើអ្នកពិតជាជាប់គាំង សូមចែករំលែករបាយការណ៍នេះជាមួយក្រុមជំនួយរបស់អ្នក | Something went wrong... If you really are stuck, share the report with your friendly support service | point_of_sale |
| ⏳ à relire | បញ្ឈប់ | Stop | point_of_sale |
| ⏳ à relire | បញ្ឈប់ម៉ាស៊ីនស្កេនបាកូដ | Stop Barcode Scanner | point_of_sale |
| ⏳ à relire | រក្សាទុកការបញ្ជាទិញដែលបានកែប្រែ នៅក្នុងផ្នែកគ្រប់គ្រង | Store edited orders in the backend | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Stripe | Stripe Payment Terminal | point_of_sale |
| ⏳ à relire | សរុបរង (មិនរួមពន្ធ) | Subtotal w/o Tax | point_of_sale |
| ⏳ à relire | សរុបរង (មិនរួមបញ្ចុះតម្លៃ) | Subtotal w/o discount | point_of_sale |
| ⏳ à relire | បានធ្វើប្រតិបត្តិការសាច់ប្រាក់ %s ចំនួន %s ដោយជោគជ័យ។ | Successfully made a cash %s of %s. | point_of_sale |
| ⏳ à relire | យកទៅផ្ទះ / ដឹកជញ្ជូន / សមាជិក | Take out / Delivery / Members | point_of_sale |
| ⏳ à relire | ការបង្ហាញពន្ធ | Tax Display | point_of_sale |
| ⏳ à relire | មិនរួមពន្ធ | Tax Excl. | point_of_sale |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ៖ %(vatId)s | Tax ID: %(vatId)s | point_of_sale |
| ⏳ à relire | រួមពន្ធ | Tax Incl. | point_of_sale |
| ⏳ à relire | តម្លៃជម្រើសរបបសារពើពន្ធ | Tax Regime Selection value | point_of_sale |
| ⏳ à relire | ពន្ធដែលត្រូវអនុវត្ត | Taxes to Apply | point_of_sale |
| ⏳ à relire | ពន្ធ៖ | Taxes: | point_of_sale |
| ⏳ à relire | ទូរស័ព្ទ៖ | Tel: | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ Epson នឹងត្រូវប្រើជំនួសម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃដែលភ្ជាប់នឹង IoT Box។ | The Epson receipt printer will be used instead of the receipt printer connected to the IoT Box. | point_of_sale |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីនេះត្រូវបានបន្ថែមរួចហើយ។ | The Lot/Serial number is already added. | point_of_sale |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីមិនត្រឹមត្រូវ | The Lot/Serial number is not valid | point_of_sale |
| ⏳ à relire | ចំណុចលក់រកមិនឃើញផលិតផល អតិថិជន បុគ្គលិក ឬសកម្មភាពណាមួយ ដែលភ្ជាប់នឹងបាកូដដែលបានស្កេនទេ។ | The Point of Sale could not find any product, customer, employee or action associated with the scanned barcode. | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់មិនអាចលើសចំនួនត្រូវបង់បានទេ ប្រសិនបើមិនបានកំណត់វិធីទូទាត់ជាសាច់ប្រាក់។ | The amount cannot be higher than the due amount if you don't have a cash payment method configured. | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់ក្នុងជួរការទូទាត់ត្រូវតែបង្គត់ ដើម្បីបញ្ជាក់ប្រតិបត្តិការ។ ភាពជាក់លាក់នៃការបង្គត់គឺ %(rounding)s ដូច្នេះសូមបញ្ចូល %(expectedAmount)s ជាចំនួនទូទាត់ ជំនួសឱ្យ %(paidAmount)s។ | The amount of your payment lines must be rounded to validate the transaction. The rounding precision is %(rounding)s so you should set %(expectedAmount)s as payment amount instead of %(paidAmount)s. | point_of_sale |
| ⏳ à relire | ម៉ាកនៃកាតទូទាត់ (ឧ. Visa, AMEX, ...) | The brand of the payment card (e.g. Visa, AMEX, ...) | point_of_sale |
| ⏳ à relire | ការតភ្ជាប់ទៅមូលដ្ឋានទិន្នន័យក្នុងឧបករណ៍ត្រូវបានដាច់។ ការផ្ទុកទំព័រឡើងវិញនឹងស្តារវាឡើងវិញ និងការពារកុំឱ្យបាត់ការបញ្ជាទិញដែលមិនទាន់រក្សាទុក។ | The connection to the local database was lost. Reloading the page will restore it and prevent any loss of unsaved orders. | point_of_sale |
| ⏳ à relire | មិនអាចទាញយកលេខស៊េរី/លេខឡូត៍ដែលមានស្រាប់បានទេ។ បន្តដោយមិនពិនិត្យសុពលភាពនៃលេខស៊េរី/លេខឡូត៍ឬ? | The existing serial/lot numbers could not be retrieved. Continue without checking the validity of serial/lot numbers ? | point_of_sale |
| ⏳ à relire | របបសារពើពន្ធដែលបានប្រើក្នុងការបញ្ជាទិញដើម មិនត្រូវបានផ្ទុកទេ។ សូមបន្ថែមវានៅក្នុងការកំណត់ចំណុចលក់ ដើម្បីឱ្យវាត្រូវបានផ្ទុក។ | The fiscal position used in the original order is not loaded. Make sure it is loaded by adding it in the pos configuration. | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ពបានផ្តល់លេខកូដកំហុសដូចខាងក្រោម៖ %s ដើម្បីដឹងព័ត៌មានលម្អិតអំពីមូលហេតុនៃកំហុស សូមស្វែងរកតាមអ៊ីនធឺណិត៖ Epson Server Direct Print %s | The following error code was given by the printer: %s To find more details on the error reason, please search online for: Epson Server Direct Print %s | point_of_sale |
| ⏳ à relire | ឈ្មោះម៉ាស៊ីន ឬអាសយដ្ឋាន IP របស់ប្រូកស៊ីឧបករណ៍។ នឹងរកឃើញដោយស្វ័យប្រវត្តិ ប្រសិនបើទុកទទេ។ | The hostname or ip address of the hardware proxy, Will be autodetected if left empty. | point_of_sale |
| ⏳ à relire | គម្លាតអតិបរមាដែលអនុញ្ញាតគឺ %s។ សូមទាក់ទងអ្នកគ្រប់គ្រងរបស់អ្នក ដើម្បីយល់ព្រមលើគម្លាតពេលបិទ។ | The maximum difference allowed is %s. Please contact your manager to accept the closing difference. | point_of_sale |
| ⏳ à relire | ប្រាក់ដែលបានរាប់មិនត្រូវនឹងចំនួនរំពឹងទុកទេ។ តើចង់កត់ត្រាគម្លាតនេះក្នុងបញ្ជីគណនេយ្យឬ? | The money counted doesn't match what we expected. Want to log the difference for the books? | point_of_sale |
| ⏳ à relire | ចំនួនការបញ្ជាទិញនៅចំណុចលក់ដែលទាក់ទងនឹងអតិថិជននេះ | The number of point of sales orders related to this customer | point_of_sale |
| ⏳ à relire | មិនអាចផ្ញើការបញ្ជាទិញទៅម៉ាស៊ីនមេបានទេ ដោយសារកំហុសមិនស្គាល់ | The order could not be sent to the server due to an unknown error | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនេះត្រូវបានកែប្រែនៅលើឧបករណ៍ផ្សេង។ ប្រសិនបើអ្នកបានកែប្រែជួរការបញ្ជាទិញដែលមានស្រាប់ សូមពិនិត្យថាការកែប្រែរបស់អ្នកមិនត្រូវបានសរសេរជាន់ពីលើ។ ការបញ្ជាទិញនឹងត្រូវផ្ញើទៅម៉ាស៊ីនមេ ជាមួយការកែប្រែចុងក្រោយដែលបានធ្វើនៅលើឧបករណ៍នេះ។ | The order has been modified on another device. If you have modified existing order lines, check that your changes have not been overwritten. The order will be sent to the server with the last changes made on this device. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនេះត្រូវបានធ្វើសមកាលកម្មរួចហើយ។ សូមចេញវិក្កយបត្រពីផ្នែកគ្រប់គ្រង សម្រាប់ការបញ្ជាទិញ៖ | The order has been synchronized earlier. Please make the invoice from the backend for the order: | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ដែលត្រូវបានបញ្ច្រាស បន្ទាប់ពីបិទវគ្គ ដើម្បីចេញវិក្កយបត្រសម្រាប់វា។ | The pos order that was reverted after closing the session to create an invoice for it. | point_of_sale |
| ⏳ à relire | កំណត់ចំណាំដែលបានកំណត់ជាមុនសម្រាប់ចំណុចលក់នេះ។ | The predefined notes of this point of sale. | point_of_sale |
| ⏳ à relire | តារាងតម្លៃដែលប្រើ ប្រសិនបើមិនបានជ្រើសរើសអតិថិជន ឬអតិថិជនមិនមានតារាងតម្លៃលក់កំណត់។ | The pricelist used if no customer is selected or if the customer has no Sale Pricelist configured if any. | point_of_sale |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅម៉ាស៊ីនបោះពុម្ពបានទេ។ | The printer is not reachable. | point_of_sale |
| ⏳ à relire | អេក្រង់បង្កាន់ដៃនឹងត្រូវរំលង ប្រសិនបើបង្កាន់ដៃអាចបោះពុម្ពដោយស្វ័យប្រវត្តិ។ | The receipt screen will be skipped if the receipt can be printed automatically. | point_of_sale |
| ⏳ à relire | បង្កាន់ដៃនឹងត្រូវបោះពុម្ពដោយស្វ័យប្រវត្តិ នៅចុងបញ្ចប់នៃការបញ្ជាទិញនីមួយៗ។ | The receipt will automatically be printed at the end of each order. | point_of_sale |
| ⏳ à relire | មិនអាចបើកម៉ាស៊ីនគិតលុយបានទេ ពេលគ្មានអ៊ីនធឺណិត។ សូមព្យាយាមម្តងទៀត។ | The register cannot be opened while offline. Please try again. | point_of_sale |
| ⏳ à relire | បរិមាណដែលស្នើសុំសងប្រាក់វិញ លើសបរិមាណដែលបានបញ្ជាទិញ។ ស្នើសុំ %s ប៉ុន្តែអាចសងប្រាក់វិញបានតែ %s ប៉ុណ្ណោះ។ | The requested quantity to be refunded is higher than the ordered quantity. %s is requested while only %s can be refunded. | point_of_sale |
| ⏳ à relire | បរិមាណដែលស្នើសុំសងប្រាក់វិញ លើសបរិមាណដែលអាចសងវិញបាន។ | The requested quantity to be refunded is higher than the refundable quantity. | point_of_sale |
| ⏳ à relire | អតិថិជនដែលបានជ្រើសរើសត្រូវមានអាសយដ្ឋាន។ | The selected customer needs an address. | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនមេបានជួបកំហុស ពេលទទួលការបញ្ជាទិញរបស់អ្នក។ | The server encountered an error while receiving your order. | point_of_sale |
| ⏳ à relire | វគ្គនេះបានបើកយូរខុសពីធម្មតា។ សូមពិចារណាបិទវា។ | The session has been opened for an unusually long period. Please consider closing. | point_of_sale |
| ⏳ à relire | វគ្គនេះកំពុងត្រូវបានបិទដោយអ្នកប្រើម្នាក់ទៀត។ ទំព័រនឹងត្រូវផ្ទុកឡើងវិញ។ | The session is being closed by another user. The page will be reloaded. | point_of_sale |
| ⏳ à relire | ប្រាក់ទឹកតែត្រូវបានបន្ថែមទៅក្នុងការបញ្ជាទិញ។ ប៉ុន្តែជួរការទូទាត់ដែលបានជ្រើសរើស មិនអនុញ្ញាតឱ្យបន្ថែមប្រាក់ទឹកតែទេ។ | The tip has been added to the order. However,the selected payment line does not allow tips to be added. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Adyen។ សូមកំណត់ព័ត៌មានចូលប្រើ Adyen របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by Adyen. Set your Adyen credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Mercado Pago នៅលើម៉ាស៊ីនឆូតកាត | The transactions are processed by Mercado Pago on terminal | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Mercado Pago។ សូមកំណត់ព័ត៌មានចូលប្រើ Mercado Pago របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by Mercado Pago. Set your Mercado Pago credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Pine Labs នៅលើម៉ាស៊ីនឆូតកាត។ | The transactions are processed by Pine Labs on the terminal. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Pine Labs។ សូមកំណត់ព័ត៌មានចូលប្រើ Pine Labs របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by Pine Labs. Set your Pine Labs credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ QFPay នៅលើម៉ាស៊ីនឆូតកាត។ | The transactions are processed by QFPay on the terminal. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ QFPay។ សូមកំណត់ព័ត៌មានចូលប្រើ QFPay របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by QFPay. Set your QFPay credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Razorpay។ សូមកំណត់ព័ត៌មានចូលប្រើ Razorpay របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by Razorpay. Set your Razorpay credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Stripe។ សូមកំណត់ព័ត៌មានចូលប្រើ Stripe របស់អ្នក នៅលើវិធីទូទាត់ដែលពាក់ព័ន្ធ។ | The transactions are processed by Stripe. Set your Stripe credentials on the related payment method. | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានដំណើរការដោយ Viva.com នៅលើម៉ាស៊ីនឆូតកាត ឬដោយប៉ះលើទូរស័ព្ទ។ | The transactions are processed by Viva.com on terminal or tap on phone. | point_of_sale |
| ⏳ à relire | ប្រភេទនៃកាតទូទាត់ (ឧ. កាតឥណទាន ឬកាតឥណពន្ធ) | The type of the payment card (e.g. CREDIT CARD OR DEBIT CARD) | point_of_sale |
| ⏳ à relire | សមតុល្យពេលបិទតាមទ្រឹស្តី | Theoretical Closing Balance | point_of_sale |
| ⏳ à relire | មានផលិតផល %(count)s សម្រាប់ចំណុចលក់នេះ (ដែនកំណត់ដែលបានកំណត់៖ %(limit)s)។ ការផ្ទុកផលិតផលទាំងអស់អាចធ្វើឱ្យចំណុចលក់យឺត។ តើអ្នកចង់បន្តការធ្វើសមកាលកម្មពេញលេញឬ? | There are %(count)s products available for this PoS (configured limit: %(limit)s). Loading all products may slow down the Point of Sale. Do you want to continue with Full Synchronization? | point_of_sale |
| ⏳ à relire | មានផលិតផល %(count)s សម្រាប់ចំណុចលក់នេះ (ដែនកំណត់ដែលបានកំណត់៖ %(limit)s)។ ការផ្ទុកផលិតផលច្រើនបែបនេះនឹងធ្វើឱ្យប្រព័ន្ធយឺតខ្លាំង ហើយអាចគាំង ឬលែងឆ្លើយតប។ យើងណែនាំយ៉ាងមុតមាំឱ្យប្រើការធ្វើសមកាលកម្មមានកំណត់ជំនួសវិញ។ តើអ្នកនៅតែចង់បន្តឬ? | There are %(count)s products available for this PoS (configured limit: %(limit)s). Loading this many products will severely slow down the system and may cause it to crash or become unresponsive. It is strongly recommended to use Limited Synchronization instead. Do you still want to proceed? | point_of_sale |
| ⏳ à relire | គ្មានផលិតផលនៅក្នុងប្រភេទនេះទេ។ | There are no products in this category. | point_of_sale |
| ⏳ à relire | មានការទូទាត់អេឡិចត្រូនិកមួយកំពុងដំណើរការរួចហើយ។ | There is already an electronic payment in progress. | point_of_sale |
| ⏳ à relire | ក្រុមហ៊ុនមិនទាន់មានតារាងគណនីនៅឡើយទេ។ សូមចូលទៅការកំណត់វិក្កយបត្រ ដើម្បីដំឡើងតារាងគណនី។ | There is no Chart of Accounts configured on the company. Please go to the invoicing settings to install a Chart of Accounts. | point_of_sale |
| ⏳ à relire | ចំណុចលក់នេះគ្មានវិធីទូទាត់ជាសាច់ប្រាក់ សម្រាប់អាប់ប្រាក់ទេ។ សូមបង់ចំនួនពិតប្រាកដ ឬបន្ថែមវិធីទូទាត់ជាសាច់ប្រាក់នៅក្នុងការកំណត់ចំណុចលក់ | There is no cash payment method available in this point of sale to handle the change. Please pay the exact amount or add a cash payment method in the point of sale configuration | point_of_sale |
| ⏳ à relire | គ្មានលេខស៊េរី/លេខឡូត៍សម្រាប់ផលិតផលដែលបានជ្រើសរើសទេ ហើយមិនអនុញ្ញាតឱ្យបង្កើតវាពីកម្មវិធីចំណុចលក់ទេ។ | There is no serial/lot number for the selected product, and their creation is not allowed from the Point of Sale app. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញត្រូវមានផលិតផលយ៉ាងហោចណាស់មួយ មុននឹងអាចបញ្ជាក់ និងចេញវិក្កយបត្របាន។ | There must be at least one product in your order before it can be validated and invoiced. | point_of_sale |
| ⏳ à relire | វិធីទូទាត់ទាំងនេះនឹងអាចប្រើសម្រាប់ការទូទាត់រហ័ស | These payment methods will be available for fast payment | point_of_sale |
| ⏳ à relire | សកម្មភាពនេះនឹងលុបការបញ្ជាទិញដែលមិនទាន់រក្សាទុក និងទិន្នន័យផ្សេងទៀតដែលរក្សាទុកក្នុងឧបករណ៍នេះ | This action will delete all unsaved orders and other locally stored data | point_of_sale |
| ⏳ à relire | បាកូដនេះមិនត្រូវនឹងស្តង់ដារ GS1 ទេ។ សូមពិចារណាកំណត់កម្មវិធីអានបាកូដបម្រុង នៅក្នុងការកំណត់ចំណុចលក់។ | This barcode is not compatible with the GS1 standard. Consider configuring a fallback barcode parser from the PoS settings. | point_of_sale |
| ⏳ à relire | វាលនេះបង្ហាញគម្លាតអតិបរមាដែលអនុញ្ញាត រវាងសមតុល្យបញ្ចប់ និងសាច់ប្រាក់តាមទ្រឹស្តី ពេលបិទវគ្គ សម្រាប់អ្នកដែលមិនមែនជាអ្នកគ្រប់គ្រងចំណុចលក់។ ប្រសិនបើលើសគម្លាតអតិបរមានេះ អ្នកប្រើនឹងទទួលបានសារកំហុសពេលបិទវគ្គ ដែលប្រាប់ថាត្រូវទាក់ទងអ្នកគ្រប់គ្រងរបស់ខ្លួន។ | This field depicts the maximum difference allowed between the ending balance and the theoretical cash when closing a session, for non-POS managers. If this maximum is reached, the user will have an error message at the closing of his session saying that he needs to contact his manager. | point_of_sale |
| ⏳ à relire | ជម្រើសនេះ ឬបន្សំជម្រើសនេះមិនមានទេ | This option or combination of options is not available | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនេះមានជួរសងប្រាក់វិញសម្រាប់ %s រួចហើយ។ មិនអាចប្តូរអតិថិជនរបស់វាបានទេ។ សូមបង្កើតការបញ្ជាទិញថ្មីសម្រាប់អតិថិជនថ្មី។ | This order already has refund lines for %s. We can't change the customer associated to it. Create a new order for the new customer. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនេះកំពុងធ្វើសមកាលកម្ម សូមរង់ចាំបន្តិចមុននឹងបើកវា។ | This order is currently syncing, please wait a moment before loading it. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញនេះមិនទាន់បានធ្វើសមកាលកម្មទៅម៉ាស៊ីនមេនៅឡើយទេ។ សូមប្រាកដថាវាបានធ្វើសមកាលកម្ម រួចព្យាយាមម្តងទៀត។ | This order is not yet synced to server. Make sure it is synced then try again. | point_of_sale |
| ⏳ à relire | ជួរការបញ្ជាទិញនេះត្រូវបានផ្ញើទៅផ្ទះបាយរួចហើយ ហើយមិនអាចកែប្រែបានទេ។ | This orderline has already been sent to the kitchen and cannot be edited. | point_of_sale |
| ⏳ à relire | ផលិតផលនេះត្រូវបានប្រើជាឯកសារយោង នៅលើបង្កាន់ដៃអតិថិជន។ | This product is used as reference on customer receipts. | point_of_sale |
| ⏳ à relire | ពន្ធនេះត្រូវបានអនុវត្តចំពោះផលិតផលថ្មីទាំងអស់ ដែលបានបង្កើតក្នុងកាតាឡុក។ | This tax is applied to any new product created in the catalog. | point_of_sale |
| ⏳ à relire | ការកំណត់ទាំងនេះប្រើរួមសម្រាប់ចំណុចលក់ទាំងអស់។ | Those settings are common to all PoS. | point_of_sale |
| ⏳ à relire | បង្កាន់ដៃ | Ticket | point_of_sale |
| ⏳ à relire | ប្រាក់ទឹកតែ | Tip | point_of_sale |
| ⏳ à relire | ផលិតផលប្រាក់ទឹកតែ | Tip Product | point_of_sale |
| ⏳ à relire | ប្រាក់ទឹកតែ | Tips | point_of_sale |
| ⏳ à relire | ត្រូវបិទ | To Close | point_of_sale |
| ⏳ à relire | ត្រូវបង់ | To Pay | point_of_sale |
| ⏳ à relire | ត្រូវសងប្រាក់វិញ៖ | To Refund: | point_of_sale |
| ⏳ à relire | ត្រូវថ្លឹងដោយជញ្ជីង | To Weigh With Scale | point_of_sale |
| ⏳ à relire | ដើម្បីបើកការបង្កើតវិក្កយបត្រ សូមបន្ថែមទិន្នានុប្បវត្តិសម្រាប់វា នៅក្នុងការកំណត់។ | To enable invoice creation, please add a journal for it in the settings. | point_of_sale |
| ⏳ à relire | ដើម្បីកត់ត្រាការបញ្ជាទិញថ្មី សូមចាប់ផ្តើមវគ្គថ្មី។ | To record new orders, start a new session. | point_of_sale |
| ⏳ à relire | ថ្លៃដើមសរុប៖ | Total Cost: | point_of_sale |
| ⏳ à relire | បញ្ចុះតម្លៃសរុប | Total Discount | point_of_sale |
| ⏳ à relire | ប្រាក់ចំណេញដុលសរុប៖ | Total Margin: | point_of_sale |
| ⏳ à relire | ចំនួនបានបង់សរុប (រួមការបង្គត់) | Total Paid (with rounding) | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់ទូទាត់សរុប | Total Payments Amount | point_of_sale |
| ⏳ à relire | តម្លៃសរុប | Total Price | point_of_sale |
| ⏳ à relire | តម្លៃសរុបមិនរួមពន្ធ៖ | Total Price excl. Tax: | point_of_sale |
| ⏳ à relire | តម្លៃសរុបរួមពន្ធ៖ | Total Price incl. Tax: | point_of_sale |
| ⏳ à relire | អតបសរុប៖ | Total VAT: | point_of_sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់សរុបនៃការទូទាត់។ | Total amount of the payment. | point_of_sale |
| ⏳ à relire | ថ្លៃដើមសរុប | Total cost | point_of_sale |
| ⏳ à relire | សរុប៖ | Total: | point_of_sale |
| ⏳ à relire | សរុប៖ %s | Total: %s | point_of_sale |
| ⏳ à relire | តាមដានការកែប្រែការបញ្ជាទិញ | Track orders edits | point_of_sale |
| ⏳ à relire | ប្រតិបត្តិការត្រូវបានបោះបង់ | Transaction cancelled | point_of_sale |
| ⏳ à relire | ចំណុចលក់ដែលទុកចិត្ត | Trusted POS | point_of_sale |
| ⏳ à relire | ការកំណត់ចំណុចលក់ដែលទុកចិត្ត | Trusted Point of Sale Configurations | point_of_sale |
| ⏳ à relire | ប្រភេទកូដ QR ដែលត្រូវបង្កើតសម្រាប់វិធីទូទាត់នេះ។ | Type of QR-code to be generated for this payment method. | point_of_sale |
| ⏳ à relire | ប្រភេទកាតដែលបានប្រើ | Type of card used | point_of_sale |
| ⏳ à relire | ឈប់ជ្រើសរើស | UNSELECT | point_of_sale |
| ⏳ à relire | មិនអាចទាញយកវិក្កយបត្របានទេ។ | Unable to download invoice. | point_of_sale |
| ⏳ à relire | មិនអាចអានបាកូដបានទេ | Unable to parse barcode | point_of_sale |
| ⏳ à relire | មិនអាចបង្ហាញព័ត៌មានអំពីកំហុសនេះបានទេ។ | Unable to show information about this error. | point_of_sale |
| ⏳ à relire | មិនអាចធ្វើសមកាលកម្មការបញ្ជាទិញបានទេ | Unable to sync order | point_of_sale |
| ⏳ à relire | តម្លៃឯកតា៖ | Unit price: | point_of_sale |
| ⏳ à relire | បាកូដមិនស្គាល់ | Unknown Barcode | point_of_sale |
| ⏳ à relire | កំហុសមិនស្គាល់ | Unknown Error | point_of_sale |
| ⏳ à relire | ទម្រង់បាកូដមិនគាំទ្រ | Unsupported Barcode Format | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញមិនទាន់ធ្វើសមកាលកម្ម | Unsynced order | point_of_sale |
| ⏳ à relire | រហូតដល់ការតភ្ជាប់ត្រូវបានស្តារឡើងវិញ ចំណុចលក់ Odoo នឹងដំណើរការដោយមុខងារមានកំណត់។ | Until the connection is reestablished, Odoo Point of Sale will operate with limited functionality. | point_of_sale |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពបរិមាណក្នុងស្តុក | Update quantities in stock | point_of_sale |
| ⏳ à relire | លក់បន្ថែម និងលក់ផលិតផលពាក់ព័ន្ធ | Upsell & Cross-Sell | point_of_sale |
| ⏳ à relire | ប្រើទម្រង់ការបញ្ជាទិញ | Use Presets | point_of_sale |
| ⏳ à relire | ប្រើម៉ាស៊ីនឆូតកាត | Use a Payment Terminal | point_of_sale |
| ⏳ à relire | ប្រើបញ្ជីតម្លៃ។ | Use a pricelist. | point_of_sale |
| ⏳ à relire | ប្រើការផ្គូផ្គងពន្ធដោយស្វ័យប្រវត្តិជាមួយ Avatax | Use automatic taxes mapping with Avatax | point_of_sale |
| ⏳ à relire | ប្រើការផ្គូផ្គងពន្ធដោយស្វ័យប្រវត្តិជាមួយ Avatax នៅចំណុចលក់ | Use automatic taxes mapping with Avatax in PoS | point_of_sale |
| ⏳ à relire | ប្រើបាកូដដើម្បីស្កេនផលិតផល កាតអតិថិជន ។ល។ | Use barcodes to scan products, customer cards, etc. | point_of_sale |
| ⏳ à relire | ប្រើរបបសារពើពន្ធ ដើម្បីអនុវត្តពន្ធខុសៗគ្នាតាមការបញ្ជាទិញ | Use fiscal positions to get different taxes by order | point_of_sale |
| ⏳ à relire | ប្រើសម្រាប់កត់ត្រាការដកទំនិញ។ ផលិតផលត្រូវបានដកចេញពីទីតាំងប្រភពលំនាំដើម។ | Used to record product pickings. Products are consumed from its default source location. | point_of_sale |
| ⏳ à relire | អតប | VAT | point_of_sale |
| ⏳ à relire | អតប៖ | VAT: | point_of_sale |
| ⏳ à relire | វ៉ារ្យ៉ង់មិនមានទេ | Variant does not exist | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនឆូតកាត Viva.com | Viva.com Payment Terminal | point_of_sale |
| ⏳ à relire | កំពុងរង់ចាំកាត | Waiting for card | point_of_sale |
| ⏳ à relire | ឃ្លាំង (ចំណុចលក់) | Warehouse (PoS) | point_of_sale |
| ⏳ à relire | ពេលបិទ មានតែអ្នកគ្រប់គ្រងចំណុចលក់ទេ ដែលអាចមើលប្រាក់ចំណេញដុល និងថ្លៃដើមរបស់ផលិតផល នៅក្នុងព័ត៌មានផលិតផល។ | When disabled, only PoS manager can view the margin and cost of product among the Product info. | point_of_sale |
| ⏳ à relire | រាល់ពេលបិទវគ្គ ការចុះទិន្នានុប្បវត្តិមួយនឹងត្រូវបង្កើតក្នុងទិន្នានុប្បវត្តិគណនេយ្យខាងក្រោម សម្រាប់ការបញ្ជាទិញទាំងអស់ដែលមិនទាន់ចេញវិក្កយបត្រ។ វិក្កយបត្រត្រូវបានកត់ត្រាក្នុងគណនេយ្យដាច់ដោយឡែក។ | Whenever you close a session, one entry is generated in the following accounting journal for all the orders not invoiced. Invoices are recorded in accounting separately. | point_of_sale |
| ⏳ à relire | តើអ្នកចង់បន្តដោយមិនបោះពុម្ព ឬព្យាយាមម្តងទៀត? | Would you like to continue without printing or retry? | point_of_sale |
| ⏳ à relire | បច្ចុប្បន្នអ្នកគ្មានអ៊ីនធឺណិតទេ។ ការផ្ទុកទំព័រឡើងវិញអាចធ្វើឱ្យបាត់ទិន្នន័យដែលមិនទាន់រក្សាទុក។ | You are currently offline. Reloading the page may cause you to lose unsaved data. | point_of_sale |
| ⏳ à relire | អ្នកកំពុងលក់ផលិតផលដែលមានលេខស៊េរី/លេខឡូត៍ ប៉ុន្តែលេខខ្លះមិនទាន់បានកំណត់។ តើអ្នកនៅតែចង់បន្តឬ? | You are trying to sell products with serial/lot numbers, but some of them are not set. Would you like to proceed anyway? | point_of_sale |
| ⏳ à relire | អ្នកមិនអាចប្តូរ %s នៃការបញ្ជាទិញសងប្រាក់វិញបានទេ។ | You can not change the %s of the refund order. | point_of_sale |
| ⏳ à relire | អ្នកអាចធ្វើបច្ចុប្បន្នភាពវា ដោយជ្រើសរើសជម្រើសមួយខាងក្រោម៖ | You can update it by selecting one of the following options: | point_of_sale |
| ⏳ à relire | អ្នកត្រូវជ្រើសរើសអតិថិជន មុននឹងអាចចេញវិក្កយបត្រ ឬដឹកជញ្ជូនការបញ្ជាទិញ។ | You need to select the customer before you can invoice or ship an order. | point_of_sale |
| ⏳ à relire | អ្នកនៅមាន | You still have | point_of_sale |
| ⏳ à relire | IoT box របស់អ្នករកមិនឃើញម៉ាស៊ីនបោះពុម្ពទេ សូមប្រាកដថាវាបានភ្ជាប់ និងបើក មុននឹងព្យាយាមម្តងទៀត។ | Your IoT box cannot find the printer, please ensure it is connected and turned on before retrying. | point_of_sale |
| ⏳ à relire | នៅសល់, | available, | point_of_sale |
| ⏳ à relire | បញ្ចុះតម្លៃលើ | discount off on | point_of_sale |
| ⏳ à relire | ឧ. សាច់ប្រាក់ | e.g. Cash | point_of_sale |
| ⏳ à relire | ឧ. ប៉ារ៉ាសេតាមុល 500mg | e.g. Cheese Burger | point_of_sale |
| ⏳ à relire | ឧ. អាសយដ្ឋានក្រុមហ៊ុន គេហទំព័រ | e.g. Company Address, Website | point_of_sale |
| ⏳ à relire | ឧ. ឱសថស្ថានកំពត | e.g. NYC Shop | point_of_sale |
| ⏳ à relire | ឧ. គោលការណ៍ប្តូរ ឬសងទំនិញ, សូមអរគុណសម្រាប់ការទិញទំនិញជាមួយយើង! | e.g. Return Policy, Thanks for shopping with us! | point_of_sale |
| ⏳ à relire | ឧ. ភេសជ្ជៈ | e.g. Soft Drinks | point_of_sale |
| ⏳ à relire | ម៉ាស៊ីនបោះពុម្ព ePos | ePos Printer | point_of_sale |
| ⏳ à relire | អ៊ីមែល | email | point_of_sale |
| ⏳ à relire | បរាជ័យ។ សូមព្យាយាមម្តងទៀត | failed. Please try again | point_of_sale |
| ⏳ à relire | សម្រាប់ការបញ្ជាទិញចំនួន | for an order of | point_of_sale |
| ⏳ à relire | តាមការព្យាករ | forecasted | point_of_sale |
| ⏳ à relire | ចាប់ពី | from | point_of_sale |
| ⏳ à relire | កំពុងដំណើរការ | in progress | point_of_sale |
| ⏳ à relire | ក្នុងប្រភេទនេះ។ | in this category. | point_of_sale |
| ⏳ à relire | រួមបញ្ចូល | included | point_of_sale |
| ⏳ à relire | មុខ | items | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញបើកសម្រាប់ប៉ុន្មានថ្ងៃខាងមុខ។ | open orders for the next few days. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញបើកដែលគ្រោងទុកសម្រាប់ពេលក្រោយ។ | open orders planned for later. | point_of_sale |
| ⏳ à relire | ការបញ្ជាទិញ៖ | orders: | point_of_sale |
| ⏳ à relire | វគ្គសង្គ្រោះមិនទាន់បិទ | outstanding rescue session | point_of_sale |
| ⏳ à relire | ផ្តល់សិទ្ធិចូលវិបផតថល | Grant portal access | portal |
| ⏳ à relire | បន្ថែមរបាយការណ៍សម្រាប់បុគ្គលិកម្នាក់ៗ | Add a report per each employee | pos_hr |
| ⏳ à relire | សិទ្ធិកម្រិតខ្ពស់ | Advanced rights | pos_hr |
| ⏳ à relire | បុគ្គលិកទាំងអស់ | All Employees | pos_hr |
| ⏳ à relire | សិទ្ធិមូលដ្ឋាន | Basic rights | pos_hr |
| ⏳ à relire | មិនអាចបង្កើតរបាយការណ៍តាមបុគ្គលិកបានទេ៖ មានបុគ្គលិកតែម្នាក់បានចូលក្នុងវគ្គនេះ។ | Cannot generate report per employee: only one employee logged in during this session. | pos_hr |
| ⏳ à relire | ដាក់/ដកសាច់ប្រាក់ | Cash in/out | pos_hr |
| ⏳ à relire | ឈ្មោះអ្នកគិតលុយ | Cashier name | pos_hr |
| ⏳ à relire | បុគ្គលិកដែលភ្ជាប់នឹងអ្នកប្រើដែលមានតួនាទីជាអ្នកគ្រប់គ្រងម៉ាស៊ីនគិតលុយ ត្រូវបានបន្ថែមទៅក្នុងបញ្ជីនេះដោយស្វ័យប្រវត្តិ | Employees linked to users with the PoS Manager role are automatically added to this list | pos_hr |
| ⏳ à relire | បុគ្គលិកដែលមានសិទ្ធិមូលដ្ឋាន | Employees with basic access | pos_hr |
| ⏳ à relire | បុគ្គលិកដែលមានសិទ្ធិអ្នកគ្រប់គ្រង | Employees with manager access | pos_hr |
| ⏳ à relire | បុគ្គលិកដែលមានសិទ្ធិអប្បបរមា | Employees with minimal access | pos_hr |
| ⏳ à relire | បញ្ចូលលេខ PIN របស់អ្នក | Enter your PIN | pos_hr |
| ⏳ à relire | បើទុកទទេ បុគ្គលិកទាំងអស់អាចចូលម៉ាស៊ីនគិតលុយបាន | If left empty, all employees can log in to PoS | pos_hr |
| ⏳ à relire | សិទ្ធិអប្បបរមា | Minimal rights | pos_hr |
| ⏳ à relire | គ្មានអ្នកគិតលុយ | No Cashiers | pos_hr |
| ⏳ à relire | មានតែអ្នកគិតលុយដែលភ្ជាប់នឹងអ្នកប្រើដែលបានចូល (%s) ទេ ទើបអាចចូលទៅផ្នែកគ្រប់គ្រងបាន។ | Only the cashier linked to the logged-in user (%s) can proceed to the Backend. | pos_hr |
| ⏳ à relire | រកមិនឃើញលេខ PIN | PIN not found | pos_hr |
| ⏳ à relire | ពាក្យសម្ងាត់? | Password? | pos_hr |
| ⏳ à relire | ជ្រើសអ្នកគិតលុយ | Select Cashier | pos_hr |
| ⏳ à relire | ជ្រើសបុគ្គលិក | Select Employee(s) | pos_hr |
| ⏳ à relire | មិនមានអ្នកគិតលុយទំនេរទេ។ | There is no cashier available. | pos_hr |
| ⏳ à relire | ដោះសោម៉ាស៊ីនគិតលុយ | Unlock Register | pos_hr |
| ⏳ à relire | លេខ PIN មិនត្រឹមត្រូវ | Wrong PIN | pos_hr |
| ⏳ à relire | អ្នកមិនមានសិទ្ធិប្តូរតម្លៃផលិតផលទេ។ | You are not allowed to change the price of a product. | pos_hr |
| ⏳ à relire | %s ពិន្ទុ | %s Points | pos_loyalty |
| ⏳ à relire | %s: %s សមតុល្យ: %s | %s: %s Balance: %s | pos_loyalty |
| ⏳ à relire | មានការបញ្ចុះតម្លៃលើការបញ្ជាទិញទាំងមូលដែលល្អជាងនេះ បានអនុវត្តរួចហើយ។ | A better global discount is already applied. | pos_loyalty |
| ⏳ à relire | គូប៉ុង/កាតភក្ដីភាពនីមួយៗ ត្រូវមានលេខកូដតែមួយគត់មិនជាន់គ្នា។ | A coupon/loyalty card must have a unique code. | pos_loyalty |
| ⏳ à relire | មិនអាចផ្ទុករង្វាន់មួយបានទេ | A reward could not be loaded | pos_loyalty |
| ⏳ à relire | បញ្ចូលសមតុល្យ | Add Balance | pos_loyalty |
| ⏳ à relire | បន្ថែមកាតអំណោយដែលមានស្រាប់ | Add existing Gift Card | pos_loyalty |
| ⏳ à relire | ចំណុចលក់ទាំងអស់ | All PoS | pos_loyalty |
| ⏳ à relire | មានកំហុសពេលពិនិត្យកាតអំណោយ។ | An error occurred while checking the gift card. | pos_loyalty |
| ⏳ à relire | តើអ្នកពិតជាចង់ដក %s ចេញពីការបញ្ជាទិញនេះមែនទេ? អ្នកនៅតែអាចទាមទារវាវិញបាន តាមរយៈប៊ូតុងរង្វាន់។ | Are you sure you want to remove %s from this order? You will still be able to claim it through the reward button. | pos_loyalty |
| ⏳ à relire | រង្វាន់ដែលអាចទទួលបាន | Available rewards | pos_loyalty |
| ⏳ à relire | សមតុល្យបច្ចុប្បន្ន៖ | Current Balance: | pos_loyalty |
| ⏳ à relire | ត្រូវការអតិថិជន | Customer needed | pos_loyalty |
| ⏳ à relire | កំពុងបិទរង្វាន់ | Deactivating reward | pos_loyalty |
| ⏳ à relire | បញ្ចូលកូដ | Enter Code | pos_loyalty |
| ⏳ à relire | បញ្ចូលលេខកាតអំណោយ | Enter Gift Card Number | pos_loyalty |
| ⏳ à relire | បញ្ចូលចំនួនទឹកប្រាក់ | Enter amount | pos_loyalty |
| ⏳ à relire | កំហុសក្នុងការផ្ទៀងផ្ទាត់រង្វាន់ | Error validating rewards | pos_loyalty |
| ⏳ à relire | ផុតកំណត់ | Expiration | pos_loyalty |
| ⏳ à relire | កាតអំណោយ ឬកូដបញ្ចុះតម្លៃ | Gift card or Discount code | pos_loyalty |
| ⏳ à relire | លេខកូដកាតអំណោយមិនត្រឹមត្រូវ | Invalid Gift Card Code | pos_loyalty |
| ⏳ à relire | រកមិនឃើញកាបូបអេឡិចត្រូនិកដែលត្រឹមត្រូវ | No valid eWallet found | pos_loyalty |
| ⏳ à relire | សូមជ្រើសអតិថិជន និងកាបូបអេឡិចត្រូនិកដែលត្រឹមត្រូវ។ | Please select a customer and a valid eWallet. | pos_loyalty |
| ⏳ à relire | សូមជ្រើសផលិតផលសម្រាប់រង្វាន់នេះ | Please select a product for this reward | pos_loyalty |
| ⏳ à relire | សងប្រាក់វិញចូលកាបូបអេឡិចត្រូនិក | Refund with eWallet | pos_loyalty |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យសងប្រាក់វិញលើផលិតផលបញ្ចូលទឹកប្រាក់ ឬផលិតផលរង្វាន់ នៃកម្មវិធីកាបូបអេឡិចត្រូនិក ឬកាតអំណោយទេ។ | Refunding a top up or reward product for an eWallet or gift card program is not allowed. | pos_loyalty |
| ⏳ à relire | កំណត់កម្មវិធីឡើងវិញ | Reset Programs | pos_loyalty |
| ⏳ à relire | ដាក់ឱ្យប្រើតែនៅហាងទាំងនេះប៉ុណ្ណោះ។ ចំណាំ៖ កម្មវិធីនឹងប្រើបានតែនៅហាងដែលប្រើរូបិយប័ណ្ណដូចកម្មវិធីប៉ុណ្ណោះ។ | Restrict publishing to those shops. Note: A program will only be used in the shops using the same currency as the program. | pos_loyalty |
| ⏳ à relire | រង្វាន់ | Reward | pos_loyalty |
| ⏳ à relire | ជ្រើសកម្មវិធី | Select program | pos_loyalty |
| ⏳ à relire | លក់កាតអំណោយជាកាតពិត? | Sell physical gift card? | pos_loyalty |
| ⏳ à relire | លក់/គ្រប់គ្រងកាតអំណោយជាកាតពិត | Sell/Manage physical gift card | pos_loyalty |
| ⏳ à relire | បានប្រើ៖ | Spent: | pos_loyalty |
| ⏳ à relire | កូដគូប៉ុងនោះត្រូវបានស្កេន និងបើកដំណើរការរួចហើយ។ | That coupon code has already been scanned and activated. | pos_loyalty |
| ⏳ à relire | កម្មវិធីកូដប្រូម៉ូសិននោះត្រូវបានបើកដំណើរការរួចហើយ។ | That promo code program has already been activated. | pos_loyalty |
| ⏳ à relire | កម្មវិធីកូដប្រូម៉ូសិននោះបានផុតកំណត់ហើយ។ | That promo code program is expired. | pos_loyalty |
| ⏳ à relire | កម្មវិធីកូដប្រូម៉ូសិននោះមិនទាន់មានសុពលភាពនៅឡើយទេ។ | That promo code program is not yet valid. | pos_loyalty |
| ⏳ à relire | កម្មវិធីកូដប្រូម៉ូសិននោះតម្រូវឱ្យប្រើបញ្ជីតម្លៃជាក់លាក់មួយ។ | That promo code program requires a specific pricelist. | pos_loyalty |
| ⏳ à relire | សកម្មភាពរបាយការណ៍ដែលត្រូវដំណើរការ នៅពេលបង្កើតគូប៉ុង/កាតអំណោយ/កាតភក្ដីភាពនៅចំណុចលក់។ | The report action to be executed when creating a coupon/gift card/loyalty card in the PoS. | pos_loyalty |
| ⏳ à relire | រង្វាន់ "%s" មានកំហុសក្នុងលក្ខខណ្ឌ (domain) របស់វា។ លក្ខខណ្ឌនេះត្រូវតែត្រូវគ្នាជាមួយម៉ាស៊ីនគិតលុយ | The reward "%s" contain an error in its domain, your domain must be compatible with the PoS client | pos_loyalty |
| ⏳ à relire | មិនអាចអនុវត្តរង្វាន់បានទេ។ | The reward could not be applied. | pos_loyalty |
| ⏳ à relire | គូប៉ុងមិនមានពិន្ទុគ្រប់គ្រាន់ដើម្បីទទួលរង្វាន់នេះទេ។ | There are not enough points on the coupon to claim this reward. | pos_loyalty |
| ⏳ à relire | មិនមានផលិតផលគ្រប់គ្រាន់ក្នុងកន្ត្រកដើម្បីទទួលរង្វាន់នេះទេ។ | There are not enough products in the basket to claim this reward. | pos_loyalty |
| ⏳ à relire | កូដនេះហាក់ដូចជាមិនត្រឹមត្រូវ។ សូមពិនិត្យលេខកូដកាតអំណោយ ហើយព្យាយាមម្តងទៀត។ | This code seems to be invalid, please check the Gift Card code and try again. | pos_loyalty |
| ⏳ à relire | កាតអំណោយនេះមិនបានភ្ជាប់នឹងការបញ្ជាទិញណាមួយទេ។ តើអ្នកពិតជាចង់អនុវត្តរង្វាន់របស់វាមែនទេ? | This gift card is not linked to any order. Do you really want to apply its reward? | pos_loyalty |
| ⏳ à relire | ប្រើសម្រាប់បោះពុម្ពកាតអំណោយដែលបានបង្កើតពីចំណុចលក់។ | This is used to print the generated gift cards from PoS. | pos_loyalty |
| ⏳ à relire | ប្រភេទបញ្ចុះតម្លៃមិនស្គាល់ | Unknown discount type | pos_loyalty |
| ⏳ à relire | កាតអំណោយមិនទាន់បានបង់ប្រាក់ | Unpaid gift card | pos_loyalty |
| ⏳ à relire | កាតអំណោយមិនទាន់បានបង់ប្រាក់ ត្រូវបានបដិសេធ។ | Unpaid gift card rejected. | pos_loyalty |
| ⏳ à relire | រហូតដល់៖ | Until: | pos_loyalty |
| ⏳ à relire | ប្រើកាបូបអេឡិចត្រូនិកដើម្បីទូទាត់ | Use eWallet to pay | pos_loyalty |
| ⏳ à relire | ទទួលបាន៖ | Won: | pos_loyalty |
| ⏳ à relire | អ្នកមិនអាចប្តូរបរិមាណ ឬតម្លៃនៃកាតអំណោយជាកាតពិតបានទេ។ | You cannot change the quantity or price of a physical gift card. | pos_loyalty |
| ⏳ à relire | អ្នកមិនអាចកំណត់បរិមាណ ឬតម្លៃអវិជ្ជមានឱ្យកាតអំណោយ ឬកាបូបអេឡិចត្រូនិកបានទេ។ | You cannot set negative quantity or price to gift card or ewallet. | pos_loyalty |
| ⏳ à relire | ទូទាត់ដោយកាបូបអេឡិចត្រូនិក | eWallet Pay | pos_loyalty |
| ⏳ à relire | សងប្រាក់វិញចូលកាបូបអេឡិចត្រូនិក | eWallet Refund | pos_loyalty |
| ⏳ à relire | កាបូបអេឡិចត្រូនិកតម្រូវឱ្យជ្រើសអតិថិជនជាមុន | eWallet requires a customer to be selected | pos_loyalty |
| ⏳ à relire | គ្មានកាលបរិច្ឆេទផុតកំណត់ | no expiration | pos_loyalty |
| ⏳ à relire | អ្នកផ្តល់សេវាដែលមានទាំងអស់ | All available providers | pos_online_payment |
| ⏳ à relire | អ្នកផ្តល់សេវាដែលអនុញ្ញាត | Allowed Providers | pos_online_payment |
| ⏳ à relire | ការទូទាត់អនឡាញ | Online Payment | pos_online_payment |
| ⏳ à relire | ការទូទាត់អនឡាញក្នុងគណនេយ្យ | Online accounting payment | pos_online_payment |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ | POS Order | pos_online_payment |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ដែលភ្ជាប់នឹងការទូទាត់នេះ | The Point of Sale order linked to this payment | pos_online_payment |
| ⏳ à relire | ប្រើវិធីទូទាត់នេះសម្រាប់ការទូទាត់អនឡាញ (ការទូទាត់ធ្វើនៅលើគេហទំព័រ តាមរយៈអ្នកផ្តល់សេវាទូទាត់អនឡាញ) | Use this payment method for online payments (payments made on a web page with online payment providers) | pos_online_payment |
| ⏳ à relire | អ្នកមិនទាន់បានបើកដំណើរការ | You have not activated any | pos_online_payment |
| ⏳ à relire | អ្នកផ្តល់សេវាទូទាត់ | payment provider | pos_online_payment |
| ⏳ à relire | ណាមួយ ដើម្បីអនុញ្ញាតការទូទាត់អនឡាញទេ។ | to allow online payments. | pos_online_payment |
| ⏳ à relire | ផលិតផលប្រាក់កក់ | Down Payment Product | pos_sale |
| ⏳ à relire | ក្រុមលក់ (ម៉ាស៊ីនគិតលុយ) | Sales Team (PoS) | pos_sale |
| ⏳ à relire | ការលក់ត្រូវបានរាយការណ៍ទៅក្រុមលក់ខាងក្រោម | Sales are reported to the following sales team | pos_sale |
| ⏳ à relire | ការលក់របស់ម៉ាស៊ីនគិតលុយនេះ នឹងភ្ជាប់ទៅក្រុមលក់នេះ។ | This Point of sale's sales will be related to this Sales Team. | pos_sale |
| ⏳ à relire | ផលិតផលនេះនឹងត្រូវបានប្រើនៅពេលបង់ប្រាក់កក់ | This product will be applied when down payment is made | pos_sale |
| ⏳ à relire | ផលិតផលនេះនឹងត្រូវបានប្រើជាប្រាក់កក់លើការបញ្ជាលក់។ | This product will be used as down payment on a sale order. | pos_sale |
| ⏳ à relire | ចំនួនវ៉ារ្យ៉ង់ផលិតផល | # Product Variants | product |
| ⏳ à relire | ចំនួនផលិតផល | # Products | product |
| ⏳ à relire | បាកូដការវេចខ្ចប់ | Packaging Barcodes | product |
| ⏳ à relire | ការពិពណ៌នាផលិតផលដែលអ្នកចង់ជូនដំណឹងដល់អតិថិជន។ ការពិពណ៌នានេះនឹងត្រូវចម្លងទៅគ្រប់ការបញ្ជាលក់ ការដឹកជញ្ជូនចេញ និងវិក្កយបត្រអតិថិជន/លិខិតឥណទាន។ | A description of the Product that you want to communicate to your customers. This description will be copied to every Sales Order, Delivery Order and Customer Invoice/Credit Note | product |
| ⏳ à relire | តារាងតម្លៃ គឺជាសំណុំតម្លៃលក់ ឬច្បាប់សម្រាប់គណនាតម្លៃនៃជួរការបញ្ជាលក់ ដោយផ្អែកលើផលិតផល ប្រភេទផលិតផល កាលបរិច្ឆេទ និងបរិមាណដែលបានបញ្ជាទិញ។ នេះជាឧបករណ៍ដ៏ល្អសម្រាប់គ្រប់គ្រងតម្លៃច្រើនប្រភេទ ការបញ្ចុះតម្លៃតាមរដូវ ជាដើម។ | A price is a set of sales prices or rules to compute the price of sales order lines based on products, product categories, dates and ordered quantities. This is the perfect tool to handle several pricings, seasonal discounts, etc. | product |
| ⏳ à relire | ផលិតផលសកម្ម | Active Products | product |
| ⏳ à relire | បន្ថែមផលិតផល | Add Products | product |
| ⏳ à relire | បន្ថែមផលិតផលទៅរបាយការណ៍បញ្ជីតម្លៃ | Add Products to pricelist report | product |
| ⏳ à relire | បន្ថែមតម្លៃ | Add a price | product |
| ⏳ à relire | បន្ថែមបរិមាណ | Add a quantity | product |
| ⏳ à relire | បន្ថែមផលិតផលដោយប្រើប៊ូតុង "បន្ថែមផលិតផល" នៅខាងលើស្តាំ ដើម្បី ដាក់វាក្នុងរបាយការណ៍។ | Add products using the "Add Products" button at the top right to include them in the report. | product |
| ⏳ à relire | ការវេចខ្ចប់បន្ថែមសម្រាប់ផលិតផលនេះ ដែលអាចប្រើសម្រាប់ការលក់ | Additional packagings for this product which can be used for sales | product |
| ⏳ à relire | ស្លាកផលិតផលទាំងអស់ | All Product Tag | product |
| ⏳ à relire | គ្រប់ប្រទេស | All countries | product |
| ⏳ à relire | អនុវត្តលើ | Applied On | product |
| ⏳ à relire | អនុវត្តលើ | Apply on | product |
| ⏳ à relire | កំណត់អាទិភាពក្នុងបញ្ជីអ្នកផ្គត់ផ្គង់ផលិតផល។ | Assigns the priority to the list of product vendor. | product |
| ⏳ à relire | អាចបង្ហាញបរិមាណបានច្រើនបំផុត %s ក្នុងពេលតែមួយ។ សូមដកបរិមាណដែលបានជ្រើសចេញ ដើម្បីបន្ថែមបរិមាណផ្សេង។ | At most %s quantities can be displayed simultaneously. Remove a selected quantity to add others. | product |
| ⏳ à relire | ត្រឡប់ទៅការបញ្ជាទិញ | Back to Order | product |
| ⏳ à relire | ត្រឡប់ទៅសម្រង់តម្លៃ | Back to Quotation | product |
| ⏳ à relire | លាហើយ កំណត់ត្រា! | Bye-bye, record! | product |
| ⏳ à relire | ឈុតផលិតផល | Combo | product |
| ⏳ à relire | ជម្រើសឈុតផលិតផល | Combo Choice | product |
| ⏳ à relire | ធាតុក្នុងឈុតផលិតផល | Combo Item | product |
| ⏳ à relire | តម្លៃឈុតផលិតផល | Combo Price | product |
| ⏳ à relire | ថ្លៃដើម | Cost | product |
| ⏳ à relire | ក្រុមប្រទេស | Country Groups | product |
| ⏳ à relire | បង្កើតតារាងតម្លៃថ្មី | Create a new pricelist | product |
| ⏳ à relire | បង្កើតផលិតផល | Create a product | product |
| ⏳ à relire | បង្កើតពេលបញ្ជាទិញ | Create on Order | product |
| ⏳ à relire | កំណត់ស្លាកថ្មី | Define a new tag | product |
| ⏳ à relire | ចំនួនឯកសារ | Documents Count | product |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់នៃតម្លៃអ្នកផ្គត់ផ្គង់នេះ | End date for this vendor price | product |
| ⏳ à relire | កាលបរិច្ឆេទ និងម៉ោងបញ្ចប់សុពលភាពនៃជួរតារាងតម្លៃ ពេលវេលាដែលបង្ហាញអាស្រ័យលើល្វែងម៉ោងដែលបានកំណត់ក្នុងការកំណត់ផ្ទាល់ខ្លួនរបស់អ្នក។ | Ending datetime for the pricelist item validation The displayed value depends on the timezone set in your preferences. | product |
| ⏳ à relire | មានបញ្ហាក្នុងការនាំចេញឯកសារ។ សូមព្យាយាមម្តងទៀត។ | Error exporting file. Please try again. | product |
| ⏳ à relire | ឈ្មោះច្បាប់ជាក់លាក់សម្រាប់ជួរតារាងតម្លៃនេះ។ | Explicit rule name for this pricelist line. | product |
| ⏳ à relire | តម្លៃបន្ថែម | Extra Price | product |
| ⏳ à relire | ចំណូលចិត្ត | Favorite | product |
| ⏳ à relire | ដើម្បីឱ្យច្បាប់នេះអនុវត្ត បរិមាណទិញ/លក់ត្រូវតែធំជាង ឬស្មើនឹងបរិមាណអប្បបរមាដែលបានបញ្ជាក់ក្នុងវាលនេះ។ គិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល។ | For the rule to apply, bought/sold quantity must be greater than or equal to the minimum quantity specified in this field. Expressed in the default unit of measure of the product. | product |
| ⏳ à relire | ទំនិញ គឺជាវត្ថុ និងទំនិញរូបីដែលអ្នកផ្តល់ជូន។ សេវាកម្ម គឺជាផលិតផលអរូបីដែលអ្នកផ្តល់ជូន។ | Goods are tangible materials and merchandise you provide. A service is a non-material product you provide. | product |
| ⏳ à relire | លេខយោងផ្ទៃក្នុង | Internal Reference | product |
| ⏳ à relire | លេខទំនិញអន្តរជាតិ (EAN) ដែលប្រើសម្រាប់កំណត់អត្តសញ្ញាណផលិតផល។ | International Article Number used for product identification. | product |
| ⏳ à relire | ប្រតិបត្តិការមិនត្រឹមត្រូវ | Invalid Operation | product |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូន | Lead Time | product |
| ⏳ à relire | រយៈពេលគិតជាថ្ងៃ ចាប់ពីការបញ្ជាក់ការបញ្ជាទិញ រហូតដល់ការទទួលផលិតផលនៅឃ្លាំងរបស់អ្នក។ ប្រព័ន្ធប្រើវាដើម្បីគណនាផែនការបញ្ជាទិញដោយស្វ័យប្រវត្តិ។ | Lead time in days between the confirmation of the purchase order and the receipt of the products in your warehouse. Used by the scheduler for automatic computation of the purchase order planning. | product |
| ⏳ à relire | ភស្តុភារ | Logistics | product |
| ⏳ à relire | បរិមាណអប្បបរមា | Min. Quantity | product |
| ⏳ à relire | រកមិនឃើញផលិតផលទេ។ | No products could be found. | product |
| ⏳ à relire | គ្មានផលិតផលក្នុងរបាយការណ៍ទេ | No products found in the report | product |
| ⏳ à relire | រកមិនឃើញតារាងតម្លៃអ្នកផ្គត់ផ្គង់ទេ | No vendor pricelist found | product |
| ⏳ à relire | ទេ រក្សាទុកវា | No, keep it | product |
| ⏳ à relire | គ្មាន | Nothing | product |
| ⏳ à relire | អូ៎! '%(fileName)s' មិនត្រូវបានផ្ទុកឡើងទេ ដោយសារទម្រង់ឯកសាររបស់វាមិនត្រូវបានអនុញ្ញាត។ | Oops! '%(fileName)s' didn’t upload since its format isn’t allowed. | product |
| ⏳ à relire | ជម្រើស | Options | product |
| ⏳ à relire | តម្លៃដើម | Original Price | product |
| ⏳ à relire | ការវេចខ្ចប់ | Packagings | product |
| ⏳ à relire | សូមបញ្ចូលចំនួនគត់វិជ្ជមាន។ | Please enter a positive whole number. | product |
| ⏳ à relire | សូមជ្រើសផលិតផលជាមុនសិន។ | Please select some products first. | product |
| ⏳ à relire | តម្លៃដែលផលិតផលត្រូវលក់ឱ្យអតិថិជន។ | Price at which the product is sold to customers. | product |
| ⏳ à relire | តម្លៃ៖ | Price: | product |
| ⏳ à relire | ឈ្មោះតារាងតម្លៃ | Pricelist Name | product |
| ⏳ à relire | របាយការណ៍បញ្ជីតម្លៃ | Pricelist Report | product |
| ⏳ à relire | ច្បាប់តារាងតម្លៃ | Pricelist Rules | product |
| ⏳ à relire | បោះពុម្ពស្លាក | Print Labels | product |
| ⏳ à relire | ចំនួនផលិតផល | Product Count | product |
| ⏳ à relire | លក្ខណៈសម្បត្តិផលិតផល | Product Properties | product |
| ⏳ à relire | ស្លាកផលិតផល | Product Tag | product |
| ⏳ à relire | គំរូផលិតផល | Product Templates | product |
| ⏳ à relire | ព័ត៌មានជំនួយផលិតផល | Product Tooltip | product |
| ⏳ à relire | ប្រភេទផលិតផល | Product Type | product |
| ⏳ à relire | វ៉ារ្យ៉ង់ផលិតផល | Product Variants | product |
| ⏳ à relire | តម្លៃផលិតផល | Products Price | product |
| ⏳ à relire | តារាងតម្លៃផលិតផល | Products Price List | product |
| ⏳ à relire | ស្វែងរកតម្លៃផលិតផល | Products Price Search | product |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការទិញ | Purchase Description | product |
| ⏳ à relire | បរិមាណ | Quantities | product |
| ⏳ à relire | បរិមាណនេះមានរួចហើយ (%s)។ | Quantity already present (%s). | product |
| ⏳ à relire | ការពិពណ៌នាក្នុងសម្រង់តម្លៃ | Quotation Description | product |
| ⏳ à relire | កត់ត្រាតម្លៃដែលអ្នកផ្គត់ផ្គង់របស់អ្នកស្នើសម្រាប់ផលិតផលនីមួយៗ ដោយផ្អែកលើបរិមាណ និងរយៈពេល។ | Register the prices requested by your vendors for each product, based on the quantity and the period. | product |
| ⏳ à relire | ដកបរិមាណចេញ | Remove quantity | product |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការលក់ | Sales Description | product |
| ⏳ à relire | តម្លៃលក់ | Sales Price | product |
| ⏳ à relire | តម្លៃលក់ | Sales Prices | product |
| ⏳ à relire | ស្វែងរកផលិតផល | Search a product | product |
| ⏳ à relire | សេវាកម្ម | Service | product |
| ⏳ à relire | បង្ហាញឈ្មោះ | Show Name | product |
| ⏳ à relire | កាលបរិច្ឆេទចាប់ផ្តើមនៃតម្លៃអ្នកផ្គត់ផ្គង់នេះ | Start date for this vendor price | product |
| ⏳ à relire | កាលបរិច្ឆេទ និងម៉ោងចាប់ផ្តើមសុពលភាពនៃជួរតារាងតម្លៃ ពេលវេលាដែលបង្ហាញអាស្រ័យលើល្វែងម៉ោងដែលបានកំណត់ក្នុងការកំណត់ផ្ទាល់ខ្លួនរបស់អ្នក។ | Starting datetime for the pricelist item validation The displayed value depends on the timezone set in your preferences. | product |
| ⏳ à relire | ស្លាកប្រើសម្រាប់ស្វែងរកផលិតផលតាមប្រធានបទ។ | Tags are used to search product for a given theme. | product |
| ⏳ à relire | តម្លៃទាបបំផុតក្នុងចំណោមផលិតផលនៃឈុតនេះ។ តម្លៃនេះប្រើដើម្បីបែងចែកតម្លៃឈុតនេះតាមសមាមាត្រ ធៀបនឹងឈុតផ្សេងទៀតក្នុងផលិតផលឈុតតែមួយ។ វិធីនេះធានាថា មិនថាអ្នកប្រើជ្រើសផលិតផលណាក្នុងឈុតទេ តម្លៃនៅតែដដែលជានិច្ច។ | The minimum price among the products in this combo. This value will be used to prorate the price of this combo with respect to the other combos in a combo product. This heuristic ensures that whatever product the user chooses in a combo, it will always be the same price. | product |
| ⏳ à relire | ចំនួនផលិតផលក្នុងប្រភេទនេះ (មិនរាប់ប្រភេទរង) | The number of products under this category (Does not consider the children categories) | product |
| ⏳ à relire | តម្លៃសម្រាប់ទិញផលិតផល | The price to purchase a product | product |
| ⏳ à relire | បរិមាណដែលត្រូវទិញពីអ្នកផ្គត់ផ្គង់នេះ ដើម្បីទទួលបានតម្លៃឯកតានេះ។ បើបានកំណត់ឯកតារបស់អ្នកផ្គត់ផ្គង់ បរិមាណត្រូវបញ្ជាក់ជាឯកតានោះ បើមិនដូច្នោះទេ ត្រូវបញ្ជាក់ជាឯកតាលំនាំដើមរបស់ផលិតផល។ | The quantity to purchase from this vendor to benefit from the unit price. If a vendor unit is set, quantity should be specified in this unit, otherwise it should be specified in the default unit of the product. | product |
| ⏳ à relire | តម្លៃលក់ត្រូវគ្រប់គ្រងពីគំរូផលិតផល។ ចុចប៊ូតុង 'កំណត់វ៉ារ្យ៉ង់' ដើម្បីកំណត់តម្លៃបន្ថែមតាមលក្ខណៈ។ | The sale price is managed from the product template. Click on the 'Configure Variants' button to set the extra attribute prices. | product |
| ⏳ à relire | កំណត់ចំណាំនេះត្រូវបន្ថែមទៅការបញ្ជាលក់ និងវិក្កយបត្រ។ | This note is added to sales orders and invoices. | product |
| ⏳ à relire | កំណត់ចំណាំនេះសម្រាប់ប្រើតែផ្ទៃក្នុងប៉ុណ្ណោះ។ | This note is only for internal purposes. | product |
| ⏳ à relire | លេខកូដផលិតផលរបស់អ្នកផ្គត់ផ្គង់នេះនឹងត្រូវប្រើពេលបោះពុម្ពសំណើសម្រង់តម្លៃ។ ទុកទំនេរដើម្បីប្រើលេខកូដផ្ទៃក្នុង។ | This vendor's product code will be used when printing a request for quotation. Keep empty to use the internal one. | product |
| ⏳ à relire | ឈ្មោះផលិតផលរបស់អ្នកផ្គត់ផ្គង់នេះនឹងត្រូវប្រើពេលបោះពុម្ពសំណើសម្រង់តម្លៃ។ ទុកទំនេរដើម្បីប្រើឈ្មោះផ្ទៃក្នុង។ | This vendor's product name will be used when printing a request for quotation. Keep empty to use the internal one. | product |
| ⏳ à relire | ឈ្មោះឯកតា | Unit Name | product |
| ⏳ à relire | ឯកតារង្វាស់ | Units of Measure | product |
| ⏳ à relire | ប្រើសម្រាប់ការលក់ឱ្យដៃគូនេះ | Used for sales to the current partner | product |
| ⏳ à relire | ឈ្មោះអ្នកប្រើ | Username | product |
| ⏳ à relire | តម្លៃរបស់ផលិតផល (គណនាដោយស្វ័យប្រវត្តិតាមថ្លៃដើមមធ្យម AVCO)។ ប្រើដើម្បីវាយតម្លៃផលិតផល នៅពេលមិនដឹងថ្លៃទិញ (ឧ. ការកែតម្រូវស្តុក)។ ប្រើដើម្បីគណនាប្រាក់ចំណេញលើការបញ្ជាលក់។ | Value of the product (automatically computed in AVCO). Used to value the product when the purchase cost is not known (e.g. inventory adjustment). Used to compute margins on sale orders. | product |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់វ៉ារ្យ៉ង់ | Variant Seller | product |
| ⏳ à relire | ស្លាកវ៉ារ្យ៉ង់ | Variant Tags | product |
| ⏳ à relire | វ៉ារ្យ៉ង់ | Variants | product |
| ⏳ à relire | ព័ត៌មានអ្នកផ្គត់ផ្គង់ | Vendor Information | product |
| ⏳ à relire | បញ្ជីតម្លៃអ្នកផ្គត់ផ្គង់ | Vendor Pricelists | product |
| ⏳ à relire | លេខកូដផលិតផលរបស់អ្នកផ្គត់ផ្គង់ | Vendor Product Code | product |
| ⏳ à relire | ឈ្មោះផលិតផលរបស់អ្នកផ្គត់ផ្គង់ | Vendor Product Name | product |
| ⏳ à relire | បង្ហាញដល់អតិថិជន | Visible to customers | product |
| ⏳ à relire | មាឌ | Volume | product |
| ⏳ à relire | ឈ្មោះឯកតារង្វាស់មាឌ | Volume unit of measure label | product |
| ⏳ à relire | ការព្រមាន | Warnings | product |
| ⏳ à relire | ទម្ងន់ | Weight | product |
| ⏳ à relire | ឈ្មោះឯកតារង្វាស់ទម្ងន់ | Weight unit of measure label | product |
| ⏳ à relire | កំណត់ថាតើស្លាកនេះត្រូវបង្ហាញដល់អតិថិជនឬអត់។ | Whether the tag is displayed to customers. | product |
| ⏳ à relire | អ្នកអាចកំណត់តារាងតម្លៃឱ្យអតិថិជនរបស់អ្នក ឬជ្រើសរើសមួយនៅពេលបង្កើតសម្រង់តម្លៃលក់ថ្មី។ | You can assign pricelists to your customers or select one when creating a new sales quotation. | product |
| ⏳ à relire | អ្នកមិនអាចកែប្រែផលិតផលនេះក្នុងកាតាឡុកបានទេ។ | You can't edit this product in the catalog. | product |
| ⏳ à relire | អ្នកត្រូវកំណត់ផលិតផលសម្រាប់អ្វីៗទាំងអស់ដែលអ្នកលក់ ឬទិញ មិនថាជាផលិតផលទុកក្នុងស្តុក ទំនិញប្រើប្រាស់ ឬសេវាកម្មទេ។ | You must define a product for everything you sell or purchase, whether it's a storable product, a consumable or a service. | product |
| ⏳ à relire | អ្នកត្រូវទុកបរិមាណយ៉ាងហោចណាស់មួយ។ | You must leave at least one quantity. | product |
| ⏳ à relire | ឧ. ជម្រើសប៊ឺហ្គឺ | e.g. Burger Choice | product |
| ⏳ à relire | ឧ. ចង្កៀង | e.g. Lamps | product |
| ⏳ à relire | ឧ. អាហារចាប់ផ្តើម - អាហារចម្បង - បង្អែម | e.g. Starter - Meal - Desert | product |
| ⏳ à relire | ឧ. អ្នកលក់រាយ USD | e.g. USD Retailers | product |
| ⏳ à relire | ក្នុងមួយ | per | product |
| ⏳ à relire | ជិតផុតកំណត់ ផុតកំណត់ | Expiring Expired | product_expiry |
| ⏳ à relire | ថ្ងៃក្រោយការទទួលទំនិញ | days after receipt | product_expiry |
| ⏳ à relire | ថ្ងៃមុនកាលបរិច្ឆេទផុតកំណត់ | days before expiration date | product_expiry |
| ⏳ à relire | កាលបរិច្ឆេទជូនដំណឹង | Alert Date | product_expiry |
| ⏳ à relire | ឡូត៍ដែលត្រូវជូនដំណឹង | Alert Lots | product_expiry |
| ⏳ à relire | ជូនដំណឹងចាប់ពី | Alert from | product_expiry |
| ⏳ à relire | បរិមាណដែលអាចប្រើបាន | Available Quantity | product_expiry |
| ⏳ à relire | បរិមាណដែលអាចប្រើបាន (គណនាដោយ បរិមាណមានក្នុងស្តុក - បរិមាណកក់ទុក - បរិមាណត្រូវដកចេញ) ក្នុងបរិបទដែលមានទីតាំងស្តុកតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្នុងបរិបទដែលមានឃ្លាំងតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុករបស់ឃ្លាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្រៅពីនេះ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុកណាមួយដែលមានប្រភេទ 'ផ្ទៃក្នុង'។ | Available quantity (computed as Quantity On Hand - reserved quantity - quantity to remove) In a context with a single Stock Location, this includes goods stored in this location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | product_expiry |
| ⏳ à relire | កាលបរិច្ឆេទប្រើប្រាស់ល្អបំផុតមុន | Best Before Date | product_expiry |
| ⏳ à relire | ប្រើប្រាស់ល្អបំផុតមុន | Best before | product_expiry |
| ⏳ à relire | កាលបរិច្ឆេទប្រើប្រាស់ល្អបំផុតមុន | Best before Date | product_expiry |
| ⏳ à relire | កាលបរិច្ឆេទសម្រាប់កំណត់ឡូត៍ និងលេខស៊េរីដែលផុតកំណត់ ដោយប្រើតម្រង "ការជូនដំណឹងផុតកំណត់"។ | Date to determine the expired lots and serial numbers using the filter "Expiration Alerts". | product_expiry |
| ⏳ à relire | ការជូនដំណឹងផុតកំណត់ | Expiration Alerts | product_expiry |
| ⏳ à relire | ផុតកំណត់៖ | Expiration: | product_expiry |
| ⏳ à relire | ឡូត៍ផុតកំណត់ | Expired Lots | product_expiry |
| ⏳ à relire | ស្តុកផុតកំណត់ | Expired Stock | product_expiry |
| ⏳ à relire | បរិមាណព្យាករ (គណនាដោយ បរិមាណមានក្នុងស្តុក - ចេញ + ចូល - បរិមាណត្រូវដកចេញ) ក្នុងបរិបទដែលមានទីតាំងស្តុកតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្នុងបរិបទដែលមានឃ្លាំងតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុករបស់ឃ្លាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្រៅពីនេះ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុកណាមួយដែលមានប្រភេទ 'ផ្ទៃក្នុង'។ | Forecast quantity (computed as Quantity On Hand - Outgoing + Incoming - Quantity to Remove) In a context with a single Stock Location, this includes goods stored in this location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | product_expiry |
| ⏳ à relire | បរិមាណព្យាករ | Forecasted Quantity | product_expiry |
| ⏳ à relire | បរិមាណអាចប្រើបានដោយសេរី | Free To Use Quantity | product_expiry |
| ⏳ à relire | ចំនួនថ្ងៃក្រោយការទទួលផលិតផល (ពីអ្នកផ្គត់ផ្គង់ ឬចូលស្តុកក្រោយការផលិត) ដែលបន្ទាប់ពីនោះ ទំនិញអាចក្លាយជាគ្រោះថ្នាក់ ហើយមិនត្រូវប្រើប្រាស់ទៀតទេ។ វានឹងត្រូវគណនាលើលេខឡូត៍/លេខស៊េរី។ | Number of days after the receipt of the products (from the vendor or in stock after production) after which the goods may become dangerous and must not be consumed. It will be computed on the lot/serial number. | product_expiry |
| ⏳ à relire | ចំនួនថ្ងៃមុនកាលបរិច្ឆេទផុតកំណត់ ដែលត្រូវជូនដំណឹងលើលេខឡូត៍/លេខស៊េរី។ វានឹងត្រូវគណនាលើលេខឡូត៍/លេខស៊េរី។ | Number of days before the Expiration Date after which an alert should be raised on the lot/serial number. It will be computed on the lot/serial number. | product_expiry |
| ⏳ à relire | ចំនួនថ្ងៃមុនកាលបរិច្ឆេទផុតកំណត់ ដែលទំនិញត្រូវដកចេញពីស្តុក ហើយលែងរាប់បញ្ចូលក្នុងស្តុកដែលនៅល្អទៀត។ វានឹងត្រូវគណនាលើលេខឡូត៍/លេខស៊េរី។ | Number of days before the Expiration Date after which the goods should be removed from the stock and not be counted in the Fresh On Hand Stock anymore.It will be computed on the lot/serial number. | product_expiry |
| ⏳ à relire | ចំនួនថ្ងៃមុនកាលបរិច្ឆេទផុតកំណត់ ដែលទំនិញចាប់ផ្តើមខូចគុណភាព ប៉ុន្តែមិនទាន់មានគ្រោះថ្នាក់នៅឡើយ។ វានឹងត្រូវគណនាលើលេខឡូត៍/លេខស៊េរី។ | Number of days before the Expiration Date after which the goods starts deteriorating, without being dangerous yet. It will be computed on the lot/serial number. | product_expiry |
| ⏳ à relire | បរិមាណមានក្នុងស្តុកដែលមិនទាន់កក់ទុកសម្រាប់ការផ្ទេរ ហើយនៅល្អ គិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល | On hand quantity which hasn't been reserved on a transfer and is still fresh, in the default unit of measure of the product | product_expiry |
| ⏳ à relire | ការជូនដំណឹងផលិតផលផុតកំណត់ | Product Expiry Alert | product_expiry |
| ⏳ à relire | កាលបរិច្ឆេទដកចេញពីស្តុក | Removal Date | product_expiry |
| ⏳ à relire | ដកចេញ៖ | Removal: | product_expiry |
| ⏳ à relire | បានដល់កាលបរិច្ឆេទផុតកំណត់ហើយ។ | The Expiration Date has been reached. | product_expiry |
| ⏳ à relire | នេះជាកាលបរិច្ឆេទដែលទំនិញមានលេខស៊េរីនេះត្រូវដកចេញពីស្តុក ហើយលែងរាប់បញ្ចូលក្នុងស្តុកដែលនៅល្អទៀត។ កាលបរិច្ឆេទនេះនឹងប្រើក្នុងយុទ្ធសាស្ត្របញ្ចេញស្តុក FEFO។ | This is the date on which the goods with this Serial Number should be removed from the stock and not be counted in the Fresh On Hand Stock anymore. This date will be used in FEFO removal strategy. | product_expiry |
| ⏳ à relire | នេះជាកាលបរិច្ឆេទដែលទំនិញមានលេខស៊េរីនេះចាប់ផ្តើមខូចគុណភាព ប៉ុន្តែមិនទាន់មានគ្រោះថ្នាក់នៅឡើយ។ | This is the date on which the goods with this Serial Number start deteriorating, without being dangerous yet. | product_expiry |
| ⏳ à relire | ត្រូវដកចេញ | To Remove | product_expiry |
| ⏳ à relire | ត្រូវដកចេញឥឡូវ | To remove now | product_expiry |
| ⏳ à relire | ត្រូវដកចេញនៅ | To remove on | product_expiry |
| ⏳ à relire | ប្រើកាលបរិច្ឆេទផុតកំណត់ | Use Expiration Date | product_expiry |
| ⏳ à relire | នៅពេលធីកប្រអប់នេះ អ្នកអាចកំណត់កាលបរិច្ឆេទដើម្បីគ្រប់គ្រងការផុតកំណត់របស់ផលិតផល នៅលើផលិតផល និងលើលេខឡូត៍/លេខស៊េរីដែលពាក់ព័ន្ធ | When this box is ticked, you have the possibility to specify dates to manage product expiration, on the product and on the corresponding lot/serial numbers | product_expiry |
| ⏳ à relire | ចំនួនជួរ | # of Lines | purchase |
| ⏳ à relire | បានចាក់សោ | Locked | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃ ការបញ្ជាទិញ | Request for Quotation Purchase Order | purchase |
| ⏳ à relire | ផ្គូផ្គងវិក្កយបត្រទិញ | Bill Matching | purchase |
| ⏳ à relire | ប្រៀបធៀបតម្លៃ | Price Comparison | purchase |
| ⏳ à relire | ផ្គូផ្គងការទិញ | Purchase Matching | purchase |
| ⏳ à relire | បានទិញ | Purchased | purchase |
| ⏳ à relire | ថ្ងៃមុន | day(s) before | purchase |
| ⏳ à relire | ស្នើសុំការបញ្ជាក់ | Ask confirmation | purchase |
| ⏳ à relire | ព្រមាន៖ ការបញ្ជាទិញនេះប្រហែលជាស្ទួននឹង | Warning: this order might be a duplicate of | purchase |
| ⏳ à relire | ទទួលស្គាល់ | Acknowledge | purchase |
| ⏳ à relire | បន្ថែមផលិតផល | Add a product | purchase |
| ⏳ à relire | បន្ថែមផលិតផល ឬសេវាកម្មទៅសម្រង់តម្លៃរបស់អ្នក។ | Add some products or services to your quotation. | purchase |
| ⏳ à relire | បន្ថែម/ដកអ្នកតាមដាន | Add/Remove Followers | purchase |
| ⏳ à relire | ចំនួនថ្ងៃដើម្បីបញ្ជាទិញ (ទាំងអស់) | All Days to Order | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃព្រាងទាំងអស់ | All Draft RFQs | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃយឺតទាំងអស់ | All Late RFQs | purchase |
| ⏳ à relire | ការបញ្ជាទិញដែលទទួលទំនិញយឺតទាំងអស់ | All Late Receipt POs | purchase |
| ⏳ à relire | ការបញ្ជាទិញមិនទាន់ទទួលស្គាល់ទាំងអស់ | All Not Acknowledged POs | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃបានផ្ញើទាំងអស់ | All Sent RFQs | purchase |
| ⏳ à relire | រយៈពេលរវាងកាលបរិច្ឆេទគ្រោងទុក និងកាលបរិច្ឆេទបញ្ជាទិញ សម្រាប់ជួរការបញ្ជាទិញនីមួយៗ។ | Amount of time between date planned and order by date for each purchase order line. | purchase |
| ⏳ à relire | រយៈពេលរវាងការអនុម័តការទិញ និងកាលបរិច្ឆេទបញ្ជាទិញ។ | Amount of time between purchase approval and order by date. | purchase |
| ⏳ à relire | អនុម័តការបញ្ជាទិញ | Approve Order | purchase |
| ⏳ à relire | តើអ្នកពិតជាចង់បោះបង់សំណើសម្រង់តម្លៃ/ការបញ្ជាទិញដែលបានជ្រើសរើសមែនទេ? | Are you sure you want to cancel the selected RFQs/Orders? | purchase |
| ⏳ à relire | បំពេញស្វ័យប្រវត្តិ | Auto-complete | purchase |
| ⏳ à relire | បំពេញស្វ័យប្រវត្តិពីវិក្កយបត្រទិញ លិខិតឥណទាន ឬការបញ្ជាទិញពីមុន។ | Auto-complete from a previous bill, refund, or purchase order. | purchase |
| ⏳ à relire | ផ្ញើអ៊ីមែលបញ្ជាក់ទៅអ្នកផ្គត់ផ្គង់ដោយស្វ័យប្រវត្តិ X ថ្ងៃមុនកាលបរិច្ឆេទទទួលទំនិញរំពឹងទុក ដើម្បីស្នើឱ្យគេបញ្ជាក់កាលបរិច្ឆេទពិតប្រាកដ។ | Automatically send a confirmation email to the vendor X days before the expected receipt date, asking him to confirm the exact date. | purchase |
| ⏳ à relire | ថ្លៃដើមមធ្យម | Average Cost | purchase |
| ⏳ à relire | ចំនួនវិក្កយបត្រទិញ | Bill Count | purchase |
| ⏳ à relire | ជួរវិក្កយបត្រទិញ | Bill Lines | purchase |
| ⏳ à relire | បានចេញវិក្កយបត្រ | Billed | purchase |
| ⏳ à relire | បរិមាណបានចេញវិក្កយបត្រ | Billed Qty | purchase |
| ⏳ à relire | បរិមាណបានចេញវិក្កយបត្រ | Billed Quantity | purchase |
| ⏳ à relire | ស្ថានភាពវិក្កយបត្រ | Billing Status | purchase |
| ⏳ à relire | វិក្កយបត្រទិញបានទទួល | Bills Received | purchase |
| ⏳ à relire | ទិដ្ឋភាពប្រតិទិន | Calendar View | purchase |
| ⏳ à relire | បញ្ជាក់ការបញ្ជាទិញ | Confirm Order | purchase |
| ⏳ à relire | បញ្ជាក់សំណើសម្រង់តម្លៃ | Confirm RFQ | purchase |
| ⏳ à relire | បញ្ជាក់ការទិញរបស់អ្នក។ | Confirm your purchase. | purchase |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាក់ | Confirmation Date | purchase |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាក់ឆ្នាំមុន | Confirmation Date Last Year | purchase |
| ⏳ à relire | គោលការណ៍ត្រួតពិនិត្យវិក្កយបត្រទិញ | Control Policy | purchase |
| ⏳ à relire | បង្កើតវិក្កយបត្រទិញ | Create Bills | purchase |
| ⏳ à relire | ចំនួនថ្ងៃមុនទទួលទំនិញ | Days Before Receipt | purchase |
| ⏳ à relire | ចំនួនថ្ងៃដើម្បីបញ្ជាក់ | Days to Confirm | purchase |
| ⏳ à relire | ចំនួនថ្ងៃដើម្បីបញ្ជាទិញ | Days to Order | purchase |
| ⏳ à relire | ចំនួនថ្ងៃដើម្បីទទួលទំនិញ | Days to Receive | purchase |
| ⏳ à relire | កំណត់លក្ខខណ្ឌរបស់អ្នក ... | Define your terms and conditions ... | purchase |
| ⏳ à relire | កាលបរិច្ឆេទដឹកជញ្ជូនដែលរំពឹងពីអ្នកផ្គត់ផ្គង់។ តាមលំនាំដើម កាលបរិច្ឆេទនេះគណនាតាមរយៈពេលដឹកជញ្ជូនក្នុងតារាងតម្លៃអ្នកផ្គត់ផ្គង់ បើគ្មាន គឺថ្ងៃនេះ។ | Delivery date expected from vendor. This date respectively defaults to vendor pricelist lead time then today's date. | purchase |
| ⏳ à relire | កាលបរិច្ឆេទដឹកជញ្ជូនដែលអ្នកផ្គត់ផ្គង់បានសន្យា។ កាលបរិច្ឆេទនេះប្រើដើម្បីកំណត់ពេលផលិតផលរំពឹងមកដល់។ | Delivery date promised by vendor. This date is used to determine expected arrival of products. | purchase |
| ⏳ à relire | បង្ហាញកាលបរិច្ឆេទដែលសម្រង់តម្លៃត្រូវតែបញ្ជាក់ និងប្តូរទៅជាការបញ្ជាទិញ។ | Depicts the date within which the Quotation should be confirmed and converted into a purchase order. | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃព្រាង | Draft RFQ | purchase |
| ⏳ à relire | ការបញ្ជាទិញស្ទួន | Duplicated Order | purchase |
| ⏳ à relire | ការមកដល់រំពឹងទុក | Expected Arrival | purchase |
| ⏳ à relire | បានចេញវិក្កយបត្រពេញលេញ | Fully Billed | purchase |
| ⏳ à relire | ទម្ងន់សរុប | Gross Weight | purchase |
| ⏳ à relire | បញ្ជាក់បរិមាណផលិតផលដែលអ្នកចង់បញ្ជាទិញ។ | Indicate the product quantity you want to order. | purchase |
| ⏳ à relire | ការព្រមានផ្ទៃក្នុងសម្រាប់ដៃគូ ឬផលិតផល ដែលអ្នកប្រើបានកំណត់។ | Internal warning for the partner or the products as set by the user. | purchase |
| ⏳ à relire | វិក្កយបត្រ និងទំនិញចូល | Invoices and Incoming Shipments | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃយឺត | Late RFQ | purchase |
| ⏳ à relire | ការទទួលទំនិញយឺត | Late Receipt | purchase |
| ⏳ à relire | ការទទួលទំនិញយឺត | Late Receipts | purchase |
| ⏳ à relire | តោះបង្កើតសំណើសម្រង់តម្លៃដំបូងរបស់អ្នក។ | Let's create your first request for quotation. | purchase |
| ⏳ à relire | សាកល្បងកម្មវិធីការទិញ ដើម្បីគ្រប់គ្រងដំណើរការពីការទិញ ដល់ការទទួលទំនិញ និងការត្រួតពិនិត្យវិក្កយបត្រ។ | Let's try the Purchase app to manage the flow from purchase to reception and invoice control. | purchase |
| ⏳ à relire | បញ្ចូលសំណើសម្រង់តម្លៃចូលគ្នា | Merge RFQs | purchase |
| ⏳ à relire | របស់ខ្ញុំ | My | purchase |
| ⏳ à relire | ចំនួនថ្ងៃដើម្បីបញ្ជាទិញ (របស់ខ្ញុំ) | My Days to Order | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃព្រាងរបស់ខ្ញុំ | My Draft RFQs | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃយឺតរបស់ខ្ញុំ | My Late RFQs | purchase |
| ⏳ à relire | ការបញ្ជាទិញដែលទទួលទំនិញយឺតរបស់ខ្ញុំ | My Late Receipt POs | purchase |
| ⏳ à relire | ការបញ្ជាទិញមិនទាន់ទទួលស្គាល់របស់ខ្ញុំ | My Not Acknowledged POs | purchase |
| ⏳ à relire | ការបញ្ជាទិញរបស់ខ្ញុំ | My Orders | purchase |
| ⏳ à relire | ការទិញរបស់ខ្ញុំ | My Purchases | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃកំពុងរង់ចាំរបស់ខ្ញុំ | My Waiting RFQs | purchase |
| ⏳ à relire | ឈ្មោះ លេខ TIN អ៊ីមែល ឬលេខយោង | Name, TIN, Email, or Reference | purchase |
| ⏳ à relire | គ្មានផលិតផលសម្រាប់អ្នកផ្គត់ផ្គង់ដែលបានជ្រើសទេ។ | No Products for the selected Vendor. | purchase |
| ⏳ à relire | គ្មានការវិភាគការទិញ | No Purchase Analysis | purchase |
| ⏳ à relire | រកមិនឃើញផលិតផលទេ។ តោះបង្កើតមួយ! | No product found. Let's create one! | purchase |
| ⏳ à relire | រកមិនឃើញការបញ្ជាទិញទេ។ តោះបង្កើតមួយ! | No purchase order found. Let's create one! | purchase |
| ⏳ à relire | រកមិនឃើញសំណើសម្រង់តម្លៃទេ។ តោះបង្កើតមួយ! | No request for quotation found. Let's create one! | purchase |
| ⏳ à relire | មិនទាន់ទទួលស្គាល់ | Not Acknowledged | purchase |
| ⏳ à relire | គ្មានអ្វីត្រូវចេញវិក្កយបត្រ | Nothing to Bill | purchase |
| ⏳ à relire | ចំនួនថ្ងៃមុនកាលបរិច្ឆេទទទួលទំនិញដែលបានសន្យា ដើម្បីផ្ញើអ៊ីមែលរំលឹក | Number of days to send reminder email before the promised receipt date | purchase |
| ⏳ à relire | តាមបរិមាណដែលបានបញ្ជាទិញ | On ordered quantities | purchase |
| ⏳ à relire | តាមបរិមាណដែលបានបញ្ជាទិញ៖ ត្រួតពិនិត្យវិក្កយបត្រទិញតាមបរិមាណដែលបានបញ្ជាទិញ។ តាមបរិមាណដែលបានទទួល៖ ត្រួតពិនិត្យវិក្កយបត្រទិញតាមបរិមាណដែលបានទទួល។ | On ordered quantities: Control bills based on ordered quantities. On received quantities: Control bills based on received quantities. | purchase |
| ⏳ à relire | តាមបរិមាណដែលបានទទួល | On received quantities | purchase |
| ⏳ à relire | ពេលអ្នកទទួលបានតម្លៃពីអ្នកផ្គត់ផ្គង់ អ្នកអាចបំពេញការបញ្ជាទិញជាមួយតម្លៃត្រឹមត្រូវ។ | Once you get the price from the vendor, you can complete the purchase order with the right price. | purchase |
| ⏳ à relire | នៅពេលអ្នកបានបញ្ជាទិញផលិតផលពីអ្នកផ្គត់ផ្គង់រួច សូមបញ្ជាក់សំណើសម្រង់តម្លៃ ហើយវានឹងក្លាយជាការបញ្ជាទិញ។ | Once you ordered your products to your supplier, confirm your request for quotation and it will turn into a purchase order. | purchase |
| ⏳ à relire | ថ្ងៃកំណត់បញ្ជាទិញ | Order Deadline | purchase |
| ⏳ à relire | លេខយោងការបញ្ជាទិញ | Order Reference | purchase |
| ⏳ à relire | ប្រទេសរបស់ដៃគូ | Partner Country | purchase |
| ⏳ à relire | មើលអ៊ីមែលរំលឹកជាមុន ដោយផ្ញើវាទៅខ្លួនអ្នក។ | Preview the reminder email by sending it to yourself. | purchase |
| ⏳ à relire | អាទិភាព | Priority | purchase |
| ⏳ à relire | ការវិភាគការទិញ | Purchase Analysis | purchase |
| ⏳ à relire | ចំនួនការបញ្ជាទិញ | Purchase Order Count | purchase |
| ⏳ à relire | ជួរការបញ្ជាទិញ | Purchase Order Lines | purchase |
| ⏳ à relire | ឈ្មោះការបញ្ជាទិញ | Purchase Order Name | purchase |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase Orders | purchase |
| ⏳ à relire | ការព្រមានការទិញ | Purchase Warning | purchase |
| ⏳ à relire | ការបញ្ជាទិញដែលបានចេញវិក្កយបត្ររួច។ | Purchase orders that have been invoiced. | purchase |
| ⏳ à relire | ការបញ្ជាទិញដែលមានជួរមិនទាន់ចេញវិក្កយបត្រ។ | Purchase orders that include lines not invoiced. | purchase |
| ⏳ à relire | បានទិញក្នុងរយៈពេល 365 ថ្ងៃចុងក្រោយ | Purchased in the last 365 days | purchase |
| ⏳ à relire | បរិមាណបានចេញវិក្កយបត្រ | Qty Billed | purchase |
| ⏳ à relire | បរិមាណបានបញ្ជាទិញ | Qty Ordered | purchase |
| ⏳ à relire | បរិមាណបានទទួល | Qty Received | purchase |
| ⏳ à relire | បរិមាណត្រូវចេញវិក្កយបត្រ | Qty to be Billed | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃ | RFQ | purchase |
| ⏳ à relire | បានផ្ញើសំណើសម្រង់តម្លៃ | RFQ Sent | purchase |
| ⏳ à relire | ការរំលឹកទទួលទំនិញ | Receipt Reminder | purchase |
| ⏳ à relire | អ៊ីមែលរំលឹកទទួលទំនិញ | Receipt Reminder Email | purchase |
| ⏳ à relire | បរិមាណបានទទួល | Received Qty | purchase |
| ⏳ à relire | បរិមាណបានទទួល | Received Quantity | purchase |
| ⏳ à relire | ឯកតារង្វាស់យោង | Reference Unit of Measure | purchase |
| ⏳ à relire | លេខយោងនៃឯកសារដែលបង្កើតសំណើបញ្ជាទិញនេះ (ឧ. ការបញ្ជាលក់) | Reference of the document that generated this purchase order request (e.g. a sales order) | purchase |
| ⏳ à relire | លេខយោងនៃការបញ្ជាលក់ ឬសម្រង់តម្លៃដែលអ្នកផ្គត់ផ្គង់បានផ្ញើ។ វាប្រើសម្រាប់ផ្គូផ្គងនៅពេលអ្នកទទួលផលិតផល ព្រោះលេខយោងនេះជាធម្មតាត្រូវបានសរសេរនៅលើប័ណ្ណដឹកជញ្ជូនដែលអ្នកផ្គត់ផ្គង់ផ្ញើមក។ | Reference of the sales order or bid sent by the vendor. It's used to do the matching when you receive the products as this reference is usually written on the delivery order sent by your vendor. | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃ | Request for Quotation | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃ | Requests for Quotation | purchase |
| ⏳ à relire | សំណើសម្រង់តម្លៃ គឺជាឯកសារដែលត្រូវផ្ញើទៅអ្នកផ្គត់ផ្គង់របស់អ្នក ដើម្បីសុំតម្លៃផលិតផលផ្សេងៗដែលអ្នកគិតចង់ទិញ។ នៅពេលព្រមព្រៀងគ្នាជាមួយអ្នកផ្គត់ផ្គង់រួច សំណើទាំងនោះនឹងត្រូវបញ្ជាក់ ហើយប្តូរទៅជាការបញ្ជាទិញ។ | Requests for quotation are documents that will be sent to your suppliers to request prices for different products you consider buying. Once an agreement has been found with the supplier, they will be confirmed and turned into purchase orders. | purchase |
| ⏳ à relire | កាលបរិច្ឆេទគ្រោងទុក | Scheduled Date | purchase |
| ⏳ à relire | ស្វែងរកការបញ្ជាទិញ | Search Purchase Order | purchase |
| ⏳ à relire | ស្វែងរកឈ្មោះអ្នកផ្គត់ផ្គង់ ឬបង្កើតថ្មីភ្លាមៗ។ | Search a vendor name, or create one on the fly. | purchase |
| ⏳ à relire | ឈ្មោះផ្នែក (ឧ. ផលិតផល សេវាកម្ម) | Section Name (eg. Products, Services) | purchase |
| ⏳ à relire | ជ្រើសផលិតផល ឬបង្កើតថ្មីភ្លាមៗ។ | Select a product, or create a new one on the fly. | purchase |
| ⏳ à relire | ជ្រើសរើសឯកសារទិញ | Select a purchase document | purchase |
| ⏳ à relire | ផ្ញើការបញ្ជាទិញ | Send PO | purchase |
| ⏳ à relire | ផ្ញើសំណើសម្រង់តម្លៃ | Send RFQ | purchase |
| ⏳ à relire | ផ្ញើការរំលឹក | Send Reminder | purchase |
| ⏳ à relire | ផ្ញើសំណើសម្រង់តម្លៃទៅអ្នកផ្គត់ផ្គង់របស់អ្នក។ | Send the request for quotation to your vendor. | purchase |
| ⏳ à relire | ដាក់ជាសេចក្តីព្រាងវិញ | Set to Draft | purchase |
| ⏳ à relire | ឈ្មោះផ្នែករង | Subsection Name | purchase |
| ⏳ à relire | រូបិយប័ណ្ណអ្នកផ្គត់ផ្គង់ | Supplier Currency | purchase |
| ⏳ à relire | ពន្ធសរុប | Tax Totals | purchase |
| ⏳ à relire | មិនរួមពន្ធ៖ | Tax excl.: | purchase |
| ⏳ à relire | រួមពន្ធ៖ | Tax incl.: | purchase |
| ⏳ à relire | វាលបច្ចេកទេសសម្រាប់ចំណុចប្រទាក់អ្នកប្រើ។ | Technical field for UX purpose. | purchase |
| ⏳ à relire | ការវិភាគនេះជួយឱ្យអ្នកពិនិត្យ និងវិភាគប្រវត្តិការទិញ និងលទ្ធផលការទិញរបស់ក្រុមហ៊ុនបានយ៉ាងងាយស្រួល។ អ្នកអាចតាមដានលទ្ធផលនៃការចរចា លទ្ធផលការដឹកជញ្ជូនរបស់អ្នកផ្គត់ផ្គង់ ជាដើម។ | This analysis allows you to easily check and analyse your company purchase history and performance. You can track your negotiation performance, the delivery performance of your vendors, etc | purchase |
| ⏳ à relire | រូបិយប័ណ្ណនេះនឹងត្រូវប្រើសម្រាប់ការទិញពីដៃគូនេះ | This currency will be used for purchases from the current partner | purchase |
| ⏳ à relire | កំណត់ចំណាំនេះត្រូវបន្ថែមទៅការបញ្ជាទិញ។ | This note is added to purchase orders. | purchase |
| ⏳ à relire | ចំនួនសរុបមិនរួមពន្ធ | Total Untaxed amount | purchase |
| ⏳ à relire | ចំនួនសរុប | Total amount | purchase |
| ⏳ à relire | សរុបជារូបិយប័ណ្ណ | Total in currency | purchase |
| ⏳ à relire | សាកល្បងដកតម្រងខាងលើចេញ ដើម្បីពង្រីកការស្វែងរករបស់អ្នក | Try removing the top filter to broaden your search | purchase |
| ⏳ à relire | ដោះសោ | Unlock | purchase |
| ⏳ à relire | មិនរួមពន្ធ | Untaxed | purchase |
| ⏳ à relire | សរុបមិនរួមពន្ធ | Untaxed Total | purchase |
| ⏳ à relire | ផ្ទុកវិក្កយបត្រទិញឡើង | Upload Bill | purchase |
| ⏳ à relire | ប្រទេសរបស់អ្នកផ្គត់ផ្គង់ | Vendor Country | purchase |
| ⏳ à relire | លេខយោងរបស់អ្នកផ្គត់ផ្គង់ | Vendor Reference | purchase |
| ⏳ à relire | រង់ចាំវិក្កយបត្រទិញ | Waiting Bills | purchase |
| ⏳ à relire | អ្នកអាចស្វែងរកអ្នកផ្គត់ផ្គង់តាមឈ្មោះ លេខ TIN អ៊ីមែល ឬលេខយោងផ្ទៃក្នុង។ | You can find a vendor by its Name, TIN, Email or Internal Reference. | purchase |
| ⏳ à relire | អ្នកអាចផ្ទុកវិក្កយបត្រទិញឡើងបានសម្រាប់តែអ្នកផ្គត់ផ្គង់ម្នាក់ក្នុងមួយលើកប៉ុណ្ណោះ។ | You can only upload a bill for a single vendor at a time. | purchase |
| ⏳ à relire | អ្នកត្រូវបង្កើតផលិតផលសម្រាប់អ្វីៗទាំងអស់ដែលអ្នកលក់ ឬទិញ មិនថាជាផលិតផលរក្សាទុកក្នុងស្តុក ទំនិញប្រើប្រាស់ ឬសេវាកម្មទេ។ | You must define a product for everything you sell or purchase, whether it's a storable product, a consumable or a service. | purchase |
| ⏳ à relire | % ដឹកជញ្ជូនទាន់ពេល | % On-Time Delivery | purchase_stock |
| ⏳ à relire | អត្រាទាន់ពេល | On-time Rate | purchase_stock |
| ⏳ à relire | មិនទាន់មានទិន្នន័យ | No data yet | purchase_stock |
| ⏳ à relire | បន្ថែមទាំងអស់ | Add All | purchase_stock |
| ⏳ à relire | ក្រោយខែបន្ទាប់ ឆ្នាំមុន | After next month last year | purchase_stock |
| ⏳ à relire | ជានិច្ច | Always | purchase_stock |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ណាមួយក្នុងតារាងតម្លៃរបស់ផលិតផល | Any vendor on the product's pricelist | purchase_stock |
| ⏳ à relire | ការមកដល់ | Arrival | purchase_stock |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ដែលមាន | Available Vendor | purchase_stock |
| ⏳ à relire | ផ្អែកលើ | Based on | purchase_stock |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ចប់នៃការទទួលទំនិញលើកទីមួយ។ | Completion date of the first receipt order. | purchase_stock |
| ⏳ à relire | ប្រចាំថ្ងៃ | Daily | purchase_stock |
| ⏳ à relire | កំណត់ថាតើត្រូវដាក់សំណើសម្រង់តម្លៃជាក្រុមតាមកាលបរិច្ឆេទរំពឹងថានឹងមកដល់ឬទេ លើកលែងតែប្រតិបត្តិការដឹកជញ្ជូនផ្ទាល់ (dropship)។ តាមការបញ្ជាទិញ៖ តម្រូវការបំពេញស្តុកនឹងត្រូវដាក់ជាក្រុម លើកលែងតែ MTO។ ប្រចាំថ្ងៃ៖ តម្រូវការបំពេញស្តុកនឹងត្រូវដាក់ជាក្រុម ប្រសិនបើរំពឹងថានឹងមកដល់ក្នុងថ្ងៃតែមួយ ប្រចាំសប្តាហ៍៖ តម្រូវការបំពេញស្តុកនឹងត្រូវដាក់ជាក្រុម ប្រសិនបើរំពឹងថានឹងមកដល់ក្នុងសប្តាហ៍តែមួយ ឬថ្ងៃដូចគ្នាក្នុងសប្តាហ៍ ជានិច្ច៖ តម្រូវការបំពេញស្តុកនឹងត្រូវដាក់ជាក្រុមជានិច្ច។ | Define if RFQ should be grouped together based on expected arrival, except for dropship operations. On Order: Replenishment needs will be grouped together except for MTO. Daily: Replenishment needs will be grouped if the expected arrival is the same day Weekly: Replenishment needs will be grouped if the expected arrival is the same week or week day Always: Replenishment needs will always be grouped. | purchase_stock |
| ⏳ à relire | ដឹកជញ្ជូនទៅ | Deliver To | purchase_stock |
| ⏳ à relire | ចំនួនថ្ងៃពិតប្រាកដរហូតដល់មកដល់ | Effective Days To Arrival | purchase_stock |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ដែលប្រើ | Effective Vendor | purchase_stock |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ដែលបានកំណត់ដោយផ្ទាល់ ឬអ្នកផ្គត់ផ្គង់ដែលគណនាឱ្យប្រើសម្រាប់ការបំពេញស្តុកនេះ | Either the vendor set directly or the one computed to be used by this replenishment | purchase_stock |
| ⏳ à relire | កាលបរិច្ឆេទរំពឹងទុក | Expected Date | purchase_stock |
| ⏳ à relire | របាយការណ៍ព្យាករ | Forecast Report | purchase_stock |
| ⏳ à relire | ការព្យាករ | Forecasted | purchase_stock, stock |
| ⏳ à relire | បានទទួលទាំងស្រុង | Fully Received | purchase_stock |
| ⏳ à relire | បង្កើតវិក្កយបត្រអ្នកផ្គត់ផ្គង់ព្រាង។ | Generate the draft vendor bill. | purchase_stock |
| ⏳ à relire | ទទួលការណែនាំអំពីផលិតផលដែលត្រូវទិញពី %(vendorName)s ដោយផ្អែកលើស្តុកដែលមាន បរិមាណកំពុងមកដល់ និងបរិមាណលក់ដែលរំពឹងទុក។ កំណត់រយៈពេលយោង ដើម្បីប៉ាន់ស្មានការលក់ ហើយប្រើភាគរយ ដើម្បីគិតដល់រដូវកាល និងការកើនឡើង/ការថយចុះនៃអាជីវកម្ម។ | Get recommendations of products to purchase at %(vendorName)s based on stock on hand, incoming quantities, and expected sales volumes. Set a reference period to estimate sales, and use the percentage to take into account seasonality and the increase/decrease of business. | purchase_stock |
| ⏳ à relire | ត្រឡប់ទៅការបញ្ជាទិញវិញ ដើម្បីបង្កើតវិក្កយបត្រអ្នកផ្គត់ផ្គង់។ | Go back to the purchase order to generate the vendor bill. | purchase_stock |
| ⏳ à relire | ទំនិញបានទទួល តែមិនទាន់ចេញវិក្កយបត្រ | Goods Received Not Invoiced | purchase_stock |
| ⏳ à relire | ដាក់សំណើសម្រង់តម្លៃជាក្រុម | Group RFQ | purchase_stock |
| ⏳ à relire | ចំនួនការទទួលទំនិញ | Incoming Shipment count | purchase_stock |
| ⏳ à relire | ការទទួលទំនិញ | Incoming Shipments | purchase_stock |
| ⏳ à relire | 12 ខែចុងក្រោយ | Last 12 months | purchase_stock |
| ⏳ à relire | 3 ខែចុងក្រោយ | Last 3 months | purchase_stock |
| ⏳ à relire | 30 ថ្ងៃចុងក្រោយ | Last 30 days | purchase_stock |
| ⏳ à relire | 7 ថ្ងៃចុងក្រោយ | Last 7 days | purchase_stock |
| ⏳ à relire | ត្រីមាសដដែល ឆ្នាំមុន | Last year quarter | purchase_stock |
| ⏳ à relire | ខែបន្ទាប់ ឆ្នាំមុន | Next month last year | purchase_stock |
| ⏳ à relire | មិនទាន់ទទួល | Not Received | purchase_stock |
| ⏳ à relire | OTD (ដឹកជញ្ជូនទាន់ពេល) | OTD | purchase_stock |
| ⏳ à relire | តាមការបញ្ជាទិញ | On Order | purchase_stock |
| ⏳ à relire | អត្រាដឹកជញ្ជូនទាន់ពេល | On-Time Delivery Rate | purchase_stock |
| ⏳ à relire | ក្នុងរយៈពេល x ថ្ងៃចុងក្រោយ៖ ចំនួនផលិតផលដែលបានទទួលទាន់ពេល ចែកនឹងចំនួនផលិតផលដែលបានបញ្ជាទិញ។ x គឺជាប៉ារ៉ាម៉ែត្រប្រព័ន្ធ purchase_stock.on_time_delivery_days ឬតម្លៃលំនាំដើម 365 | Over the past x days; the number of products received on time divided by the number of ordered products.x is either the System Parameter purchase_stock.on_time_delivery_days or the default 365 | purchase_stock |
| ⏳ à relire | បានទទួលមួយផ្នែក | Partially Received | purchase_stock |
| ⏳ à relire | ដំណើរការបរិមាណទទួលទាំងអស់។ | Process all the receipt quantities. | purchase_stock |
| ⏳ à relire | ចំនួនការបញ្ជាទិញ | Purchase order count | purchase_stock |
| ⏳ à relire | ស្ថានភាពការទទួលទំនិញ | Receipt Status | purchase_stock |
| ⏳ à relire | ទទួលផលិតផលដែលបានបញ្ជាទិញ។ | Receive the ordered products. | purchase_stock |
| ⏳ à relire | ក្រហម៖ យឺត ទឹកក្រូច៖ ត្រូវដំណើរការថ្ងៃនេះ បៃតង៖ ទាន់ពេល | Red: Late Orange: To process today Green: On time | purchase_stock |
| ⏳ à relire | បំពេញស្តុកសម្រាប់ | Replenish for | purchase_stock |
| ⏳ à relire | សំណើសម្រង់តម្លៃ៖ | Requests for quotation : | purchase_stock |
| ⏳ à relire | ការកក់ទុក | Reservation | purchase_stock |
| ⏳ à relire | ខែដដែល ឆ្នាំមុន | Same month last year | purchase_stock |
| ⏳ à relire | ចលនាស្តុក | Stock Moves | purchase_stock |
| ⏳ à relire | ណែនាំ | Suggest | purchase_stock |
| ⏳ à relire | នេះនឹងកំណត់ប្រភេទប្រតិបត្តិការនៃការទទួលទំនិញ | This will determine operation type of incoming shipment | purchase_stock |
| ⏳ à relire | ការជ្រើសរយៈពេល | Time Perdiod Selection | purchase_stock |
| ⏳ à relire | បញ្ជាក់ការទទួលផលិតផលដែលបានបញ្ជាទិញទាំងអស់។ | Validate the receipt of all ordered products. | purchase_stock |
| ⏳ à relire | តារាងតម្លៃអ្នកផ្គត់ផ្គង់ | Vendor Pricelist | purchase_stock |
| ⏳ à relire | ថ្ងៃក្នុងសប្តាហ៍ | Week Day | purchase_stock |
| ⏳ à relire | ប្រចាំសប្តាហ៍ | Weekly | purchase_stock |
| ⏳ à relire | ថ្ងៃ | day(s) | purchase_stock |
| ⏳ à relire | ផ្អែកលើ ID អតិថិជន | Based on Customer ID | sale |
| ⏳ à relire | ផ្អែកលើលេខយោងឯកសារ | Based on Document Reference | sale |
| ⏳ à relire | បរិមាណដែលបានដឹកជញ្ជូន | Delivered quantities | sale |
| ⏳ à relire | គោលការណ៍ចេញវិក្កយបត្រ | Invoicing Policy | sale |
| ⏳ à relire | ទីផ្សារ | Marketing | sale |
| ⏳ à relire | ផលិតផលជម្រើសបន្ថែមត្រូវបានណែនាំរាល់ពេលអតិថិជនចុច *បន្ថែមទៅកន្ត្រក* (យុទ្ធសាស្ត្រលក់បន្ថែម ឧ. សម្រាប់កុំព្យូទ័រ៖ ការធានា កម្មវិធី ជាដើម)។ | Optional Products are suggested whenever the customer hits *Add to Cart* (cross-sell strategy, e.g. for computers: warranty, software, etc.). | sale |
| ⏳ à relire | បរិមាណដែលបានបញ្ជាទិញ៖ ចេញវិក្កយបត្រតាមបរិមាណដែលអតិថិជនបានបញ្ជាទិញ។ បរិមាណដែលបានដឹកជញ្ជូន៖ ចេញវិក្កយបត្រតាមបរិមាណដែលបានដឹកជញ្ជូនដល់អតិថិជន។ | Ordered Quantity: Invoice quantities ordered by the customer. Delivered Quantity: Invoice quantities delivered to the customer. | sale |
| ⏳ à relire | បរិមាណដែលបានបញ្ជាទិញ | Ordered quantities | sale |
| ⏳ à relire | ចេញវិក្កយបត្រចំណាយឱ្យអតិថិជនវិញ | Re-Invoice Costs | sale |
| ⏳ à relire | ណែនាំពេល 'បន្ថែមទៅកន្ត្រក' ឬក្នុងសម្រង់តម្លៃ | Recommend when 'Adding to Cart' or quotation | sale |
| ⏳ à relire | ចំនួនការបញ្ជាលក់ | Sale Order Count | sale |
| ⏳ à relire | ការបញ្ជាលក់ | Sale Orders | sale |
| ⏳ à relire | ការព្រមានការលក់ | Sale Warning | sale |
| ⏳ à relire | តម្លៃលក់ | Sales price | sale |
| ⏳ à relire | ចំណាយ វិក្កយបត្រទិញ ឬការផ្ទេរស្តុក ដែលបានបញ្ជាក់ (កំណត់ឱ្យតាមដានថ្លៃចំណាយ) អាចចេញវិក្កយបត្រឱ្យអតិថិជនតាមថ្លៃដើម ឬតាមតម្លៃលក់។ | Validated expenses, vendor bills, or stock pickings (set up to track costs) can be invoiced to the customer at either cost or sales price. | sale |
| ⏳ à relire | អ្នកអាចកំណត់នៅទីនេះនូវប្រភេទលេខយោងទូទាត់ដែលនឹងបង្ហាញលើការបញ្ជាលក់។ លេខយោងនេះនឹងត្រូវផ្តល់ឱ្យអតិថិជន នៅពេលគេជ្រើសរើសវិធីទូទាត់។ | You can set here the communication type that will appear on sales orders.The communication will be given to the customer when they choose the payment method. | sale |
| ⏳ à relire | ប្រសិនបើធីក រាល់ពេលអ្នកលក់ផលិតផលនេះតាមការបញ្ជាលក់ សំណើសម្រង់តម្លៃនឹងត្រូវបង្កើតដោយស្វ័យប្រវត្តិ ដើម្បីទិញផលិតផលនេះ។ គន្លឹះ៖ កុំភ្លេចកំណត់អ្នកផ្គត់ផ្គង់លើផលិតផល។ | If ticked, each time you sell this product through a SO, a RfQ is automatically created to buy the product. Tip: don't forget to set a vendor on the product. | sale_purchase |
| ⏳ à relire | ការបំពេញស្តុក | Reordering | sale_purchase |
| ⏳ à relire | សេវាកម្មម៉ៅការបន្ត | Subcontract Service | sale_purchase |
| ⏳ à relire | ទំនិញមានយឺត | Late Availability | sale_stock |
| ⏳ à relire | ចំនួនការបញ្ជាលក់ | Sale order count | sale_stock |
| ⏳ à relire | សមាជិក | Members | sales_team |
| ⏳ à relire | ផ្ញើ SMS | Send SMS | sms |
| ⏳ à relire | លេខទូរស័ព្ទនេះស្ថិតក្នុងបញ្ជីខ្មៅសម្រាប់ទីផ្សារតាម SMS។ ចុចដើម្បីដកចេញពីបញ្ជីខ្មៅ។ | This phone number is blacklisted for SMS Marketing. Click to unblacklist. | sms |
| ⏳ à relire | ក្រុមផ្ទាំងគ្រប់គ្រង | Dashboard Group | spreadsheet_dashboard |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង | Dashboards | spreadsheet_dashboard |
| ⏳ à relire | ទិន្នន័យ | Data | spreadsheet_dashboard |
| ⏳ à relire | ក្រុម | Group | spreadsheet_dashboard |
| ⏳ à relire | បានផ្សព្វផ្សាយ | Is Published | spreadsheet_dashboard |
| ⏳ à relire | សៀវភៅបញ្ជី | Spreadsheets | spreadsheet_dashboard |
| ⏳ à relire | ប្រសិនបើផលិតផលច្រើនមានបុព្វបទដូចគ្នា ពួកវានឹងប្រើលំដាប់លេខរួមគ្នា បើមិនដូច្នោះទេ លំដាប់លេខនឹងសម្រាប់តែផលិតផលនោះ។ * សេចក្តីពន្យល់ (សម្រាប់បុព្វបទ)៖ - ឆ្នាំបច្ចុប្បន្ន (4 ខ្ទង់)៖ %(year)s - ឆ្នាំបច្ចុប្បន្ន (2 ខ្ទង់)៖ %(y)s - ខែ៖ %(month)s - ថ្ងៃ៖ %(day)s - ថ្ងៃទីប៉ុន្មានក្នុងឆ្នាំ៖ %(doy)s - សប្តាហ៍ទីប៉ុន្មានក្នុងឆ្នាំ៖ %(woy)s - ថ្ងៃក្នុងសប្តាហ៍ (0 = ថ្ងៃច័ន្ទ)៖ %(weekday)s - ម៉ោង 00->24៖ %(h24)s - ម៉ោង 00->12៖ %(h12)s - នាទី៖ %(min)s - វិនាទី៖ %(sec)s | If multiple products share the same prefix, they will share the same sequence, otherwise the sequence will be dedicated to the product. * Legend (for prefix): - Current Year with Century: %(year)s - Current Year without Century: %(y)s - Month: %(month)s - Day: %(day)s - Day of the Year: %(doy)s - Week of the Year: %(woy)s - Day of the Week (0:Monday): %(weekday)s - Hour 00->24: %(h24)s - Hour 00->12: %(h12)s - Minute: %(min)s - Second: %(sec)s | stock |
| ⏳ à relire | * សេចក្តីព្រាង៖ ការផ្ទេរមិនទាន់បានបញ្ជាក់។ មិនអនុវត្តការកក់ទុកទេ។ * រង់ចាំប្រតិបត្តិការផ្សេង៖ ការផ្ទេរនេះកំពុងរង់ចាំប្រតិបត្តិការមួយផ្សេងទៀត មុនពេលរួចរាល់។ * កំពុងរង់ចាំ៖ ការផ្ទេរកំពុងរង់ចាំផលិតផលខ្លះឱ្យមានក្នុងស្តុក។ (a) គោលការណ៍ដឹកជញ្ជូនគឺ "ឱ្យបានឆាប់តាមដែលអាចធ្វើបាន"៖ មិនអាចកក់ទុកផលិតផលណាមួយបានទេ។ (b) គោលការណ៍ដឹកជញ្ជូនគឺ "នៅពេលផលិតផលទាំងអស់រួចរាល់"៖ មិនអាចកក់ទុកផលិតផលទាំងអស់បានទេ។ * រួចរាល់៖ ការផ្ទេររួចរាល់សម្រាប់ដំណើរការ។ (a) គោលការណ៍ដឹកជញ្ជូនគឺ "ឱ្យបានឆាប់តាមដែលអាចធ្វើបាន"៖ ផលិតផលយ៉ាងហោចណាស់មួយត្រូវបានកក់ទុក។ (b) គោលការណ៍ដឹកជញ្ជូនគឺ "នៅពេលផលិតផលទាំងអស់រួចរាល់"៖ ផលិតផលទាំងអស់ត្រូវបានកក់ទុក។ * បានបញ្ចប់៖ ការផ្ទេរត្រូវបានដំណើរការ។ * បានបោះបង់៖ ការផ្ទេរត្រូវបានបោះបង់។ | * Draft: The transfer is not confirmed yet. Reservation doesn't apply. * Waiting another operation: This transfer is waiting for another operation before being ready. * Waiting: The transfer is waiting for the availability of some products. (a) The shipping policy is "As soon as possible": no product could be reserved. (b) The shipping policy is "When all products are ready": not all the products could be reserved. * Ready: The transfer is ready to be processed. (a) The shipping policy is "As soon as possible": at least one product has been reserved. (b) The shipping policy is "When all products are ready": all product have been reserved. * Done: The transfer has been processed. * Cancelled: The transfer has been cancelled. | stock |
| ⏳ à relire | នៅពេលខុសពី 0 កាលបរិច្ឆេទរាប់ស្តុកសម្រាប់ផលិតផលដែលរក្សាទុកនៅទីតាំងនេះ នឹងត្រូវកំណត់ដោយស្វ័យប្រវត្តិតាមភាពញឹកញាប់ដែលបានកំណត់។ | When different than 0, inventory count date for products stored at this location will be automatically set at the defined frequency. | stock |
| ⏳ à relire | # ការប្រគល់វិញ | # Returns | stock |
| ⏳ à relire | * ថ្មី៖ ចលនាស្តុកត្រូវបានបង្កើត ប៉ុន្តែមិនទាន់បញ្ជាក់។ * រង់ចាំចលនាផ្សេង៖ ចលនាស្តុកដែលភ្ជាប់ត្រូវតែបញ្ចប់មុនចលនានេះ។ * កំពុងរង់ចាំ៖ ចលនាស្តុកត្រូវបានបញ្ជាក់ ប៉ុន្តែមិនអាចកក់ទុកផលិតផលបានទេ។ * មាន៖ ផលិតផលនៃចលនាស្តុកត្រូវបានកក់ទុក។ * បានបញ្ចប់៖ ផលិតផលត្រូវបានផ្ទេរ ហើយការផ្ទេរត្រូវបានបញ្ជាក់។ | * New: The stock move is created but not confirmed. * Waiting Another Move: A linked stock move should be done before this one. * Waiting: The stock move is confirmed but the product can't be reserved. * Available: The product of the stock move is reserved. * Done: The product has been transferred and the transfer has been confirmed. | stock |
| ⏳ à relire | * អ្នកផ្គត់ផ្គង់៖ ទីតាំងនិម្មិតតំណាងឱ្យទីតាំងប្រភពនៃផលិតផលដែលមកពីអ្នកផ្គត់ផ្គង់របស់អ្នក * និម្មិត៖ ទីតាំងនិម្មិតប្រើដើម្បីបង្កើតរចនាសម្ព័ន្ធឋានានុក្រមសម្រាប់ឃ្លាំងរបស់អ្នក ដោយប្រមូលទីតាំងរងរបស់វា។ មិនអាចផ្ទុកផលិតផលដោយផ្ទាល់បានទេ * ផ្ទៃក្នុង៖ ទីតាំងជាក់ស្តែងនៅក្នុងឃ្លាំងរបស់អ្នក * អតិថិជន៖ ទីតាំងនិម្មិតតំណាងឱ្យទីតាំងគោលដៅនៃផលិតផលដែលផ្ញើទៅអតិថិជនរបស់អ្នក * ការខាតបង់ស្តុក៖ ទីតាំងនិម្មិតដែលជាគូភាគីសម្រាប់ប្រតិបត្តិការកែតម្រូវកម្រិតស្តុក (ការរាប់ស្តុកជាក់ស្តែង) * ផលិតកម្ម៖ ទីតាំងគូភាគីនិម្មិតសម្រាប់ប្រតិបត្តិការផលិតកម្ម។ មានន័យថា ទីតាំងនេះប្រើប្រាស់គ្រឿងផ្សំ និងផលិតផលិតផលសម្រេច * ក្នុងដំណើរ៖ ទីតាំងគូភាគីដែលគួរប្រើសម្រាប់ប្រតិបត្តិការរវាងក្រុមហ៊ុន ឬរវាងឃ្លាំង | * Vendor: Virtual location representing the source location for products coming from your vendors * Virtual: Virtual location used to create a hierarchical structure for your warehouse by aggregating its child locations. Can't directly contain products * Internal: Physical locations inside your warehouses, * Customer: Virtual location representing the destination location for products sent to your customers * Inventory Loss: Virtual location serving as the counterpart for inventory operations done to correct stock levels (Physical inventories) * Production: Virtual counterpart location for production operations. I.e. This location consumes components and produces finished products * Transit: Counterpart location that should be used for inter-company or inter-warehouses operations | stock |
| ⏳ à relire | /ថ្ងៃ | /day | stock |
| ⏳ à relire | 2 x 7 ជាមួយតម្លៃ | 2 x 7 with price | stock |
| ⏳ à relire | 4 x 12 - មួយសម្រាប់ឡូត៍/លេខស៊េរីនីមួយៗ | 4 x 12 - One per lot/SN | stock |
| ⏳ à relire | 4 x 12 - មួយសម្រាប់ឯកតានីមួយៗ | 4 x 12 - One per unit | stock |
| ⏳ à relire | 4 x 12 ជាមួយតម្លៃ | 4 x 12 with price | stock |
| ⏳ à relire | 4 x 7 ជាមួយតម្លៃ | 4 x 7 with price | stock |
| ⏳ à relire | ការផ្ទេរនៅសល់ | Back Orders | stock |
| ⏳ à relire | ប្រតិបត្តិការ | Operations | stock |
| ⏳ à relire | កំពុងរង់ចាំ | Waiting | stock |
| ⏳ à relire | ចូល៖ | In: | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lot/Serial Numbers | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lots/Serial Numbers | stock |
| ⏳ à relire | អតិបរមា៖ | Max: | stock |
| ⏳ à relire | អប្បបរមា៖ | Min: | stock |
| ⏳ à relire | ចលនាស្តុក | Moves | stock |
| ⏳ à relire | ការផ្ទេរបន្ទាប់ | Next Transfer | stock |
| ⏳ à relire | ចេញ៖ | Out: | stock |
| ⏳ à relire | ចលនាផលិតផល | Product Moves | stock |
| ⏳ à relire | ច្បាប់ដាក់ទំនិញចូលកន្លែង | Putaway Rules | stock |
| ⏳ à relire | ផ្លូវស្តុក | Routes | stock |
| ⏳ à relire | សមត្ថភាពផ្ទុក | Storage Capacities | stock |
| ⏳ à relire | ការតាមដានប្រភព | Traceability | stock |
| ⏳ à relire | បរិមាណអតិបរមា៖ | Max qty: | stock |
| ⏳ à relire | បរិមាណអប្បបរមា៖ | Min qty: | stock |
| ⏳ à relire | ផលិតផលគ្រប់គ្រងស្តុក គឺជាផលិតផលដែលអ្នកគ្រប់គ្រងស្តុករបស់វា។ | A storable product is a product for which you manage stock. | stock |
| ⏳ à relire | ឈ្មោះសកម្មភាព | Action Name | stock |
| ⏳ à relire | ទិដ្ឋភាពសកម្មភាព | Activity view | stock |
| ⏳ à relire | បន្ថែមផលិតផល | Add a Product | stock |
| ⏳ à relire | បន្ថែមលេខឡូត៍/លេខស៊េរី | Add a lot/serial number | stock |
| ⏳ à relire | បន្ថែមទីតាំងថ្មី | Add a new location | stock |
| ⏳ à relire | បន្ថែមប្រភេទកន្លែងផ្ទុកថ្មី | Add a new storage category | stock |
| ⏳ à relire | បន្ថែមកំណត់ចំណាំផ្ទៃក្នុងដែលនឹងបោះពុម្ពលើសន្លឹកប្រតិបត្តិការផ្ទេរ | Add an internal note that will be printed on the Picking Operations sheet | stock |
| ⏳ à relire | បន្ថែមជួរ៖ %s | Add line: %s | stock |
| ⏳ à relire | ព័ត៌មានបន្ថែម | Additional Info | stock |
| ⏳ à relire | ការកែតម្រូវ | Adjustments | stock |
| ⏳ à relire | ប្រភេទទាំងអស់ | All Categories | stock |
| ⏳ à relire | ផលិតផលទាំងអស់ | All Products | stock |
| ⏳ à relire | ឃ្លាំងទាំងអស់ | All Warehouses | stock |
| ⏳ à relire | អនុញ្ញាតផលិតផលថ្មី | Allow New Product | stock |
| ⏳ à relire | អនុញ្ញាតផលិតផលចម្រុះ | Allow mixed products | stock |
| ⏳ à relire | ប្រភេទណាមួយ | Any Category | stock |
| ⏳ à relire | អនុវត្តទាំងអស់ | Apply All | stock |
| ⏳ à relire | តើអ្នកប្រាកដថាចង់បោះបង់ការផ្ទេរនេះមែនទេ? | Are you sure you want to cancel this transfer? | stock |
| ⏳ à relire | ឱ្យបានឆាប់តាមដែលអាចធ្វើបាន | As soon as possible | stock |
| ⏳ à relire | សួរ | Ask | stock |
| ⏳ à relire | ចាត់តាំង | Assign | stock |
| ⏳ à relire | ចាត់តាំងទាំងអស់ | Assign All | stock |
| ⏳ à relire | ចលនាដែលបានកក់ទុក | Assigned Moves | stock |
| ⏳ à relire | ចាត់ឱ្យ | Assigned To | stock |
| ⏳ à relire | នៅពេលបញ្ជាក់ | At Confirmation | stock |
| ⏳ à relire | នៅអតិថិជន | At Customer | stock |
| ⏳ à relire | បោះពុម្ពប័ណ្ណដឹកជញ្ជូនដោយស្វ័យប្រវត្តិ | Auto Print Delivery Slip | stock |
| ⏳ à relire | បោះពុម្ពស្លាកឡូត៍/លេខស៊េរីដោយស្វ័យប្រវត្តិ | Auto Print Lot/SN Labels | stock |
| ⏳ à relire | បោះពុម្ពស្លាកផលិតផលដោយស្វ័យប្រវត្តិ | Auto Print Product Labels | stock |
| ⏳ à relire | បោះពុម្ពប័ណ្ណប្រគល់វិញដោយស្វ័យប្រវត្តិ | Auto Print Return Slip | stock |
| ⏳ à relire | ស្វ័យប្រវត្តិ | Automatic | stock |
| ⏳ à relire | ផលិតផលដែលមានក្នុងស្តុក | Available Products | stock |
| ⏳ à relire | ស្តុកមធ្យម៖ | Average Stock: | stock |
| ⏳ à relire | ការផ្ទេរនៅសល់នៃ | Back Order of | stock |
| ⏳ à relire | ការផ្ទេរនៅសល់ | Backorders | stock |
| ⏳ à relire | មុនកាលបរិច្ឆេទគ្រោងទុក | Before scheduled date | stock |
| ⏳ à relire | តាមឡូត៍ | By Lots | stock |
| ⏳ à relire | តាមបរិមាណ | By Quantity | stock |
| ⏳ à relire | តាមលេខស៊េរីតែមួយគត់ | By Unique Serial Number | stock |
| ⏳ à relire | សមត្ថភាពផ្ទុកតាមផលិតផល | Capacity by Product | stock |
| ⏳ à relire | ផ្លូវស្តុកតាមប្រភេទ | Category Routes | stock |
| ⏳ à relire | ពិនិត្យមើលស្តុក | Check Availability | stock |
| ⏳ à relire | ទីតាំងជិតបំផុត | Closest Location | stock |
| ⏳ à relire | ភាពមិនស៊ីគ្នា | Conflicts | stock |
| ⏳ à relire | ប៊ូតុងផ្ទាំងបញ្ជា | Control panel buttons | stock |
| ⏳ à relire | ចំនួនចលនារួចរាល់ | Count Move Ready | stock |
| ⏳ à relire | ចំនួនការផ្ទេរនៅសល់ | Count Picking Backorders | stock |
| ⏳ à relire | ចំនួនការផ្ទេរយឺត | Count Picking Late | stock |
| ⏳ à relire | ចំនួនការផ្ទេររួចរាល់ | Count Picking Ready | stock |
| ⏳ à relire | ចំនួនការផ្ទេរកំពុងរង់ចាំ | Count Picking Waiting | stock |
| ⏳ à relire | សន្លឹករាប់ស្តុក | Count Sheet | stock |
| ⏳ à relire | ទីតាំងគូភាគី | Counterpart Locations | stock |
| ⏳ à relire | បង្កើតការផ្ទេរនៅសល់ | Create Backorder | stock |
| ⏳ à relire | បង្កើតថ្មី | Create New | stock |
| ⏳ à relire | បង្កើតលេខឡូត៍/លេខស៊េរីថ្មី | Create New Lots/Serial Numbers | stock |
| ⏳ à relire | បង្កើតប្រភេទប្រតិបត្តិការថ្មី | Create a new operation type | stock |
| ⏳ à relire | បង្កើតច្បាប់ដាក់ទំនិញចូលកន្លែងថ្មី ដើម្បីបញ្ជូនផលិតផលជាក់លាក់ទៅទីតាំងគោលដៅត្រឹមត្រូវរបស់វាដោយស្វ័យប្រវត្តិ នៅពេលទទួលទំនិញ។ | Create new putaway rules to dispatch automatically specific products to their appropriate destination location upon receptions. | stock |
| ⏳ à relire | បង្កើតផលិតផលគ្រប់គ្រងស្តុកខ្លះ ដើម្បីមើលព័ត៌មានស្តុករបស់វានៅក្នុងទិដ្ឋភាពនេះ។ | Create some storable products to see their stock info in this view. | stock |
| ⏳ à relire | កាលបរិច្ឆេទបង្កើត | Creation date | stock |
| ⏳ à relire | កាលបរិច្ឆេទបង្កើតជួរចលនានេះ រហូតដល់ពេលធ្វើបច្ចុប្បន្នភាពដោយសារ៖ បរិមាណកើនឡើង ស្ថានភាព 'បានរើស' ត្រូវបានធ្វើបច្ចុប្បន្នភាព ឬជួរចលនាត្រូវបានបញ្ចប់។ | Creation date of this move line until updated due to: quantity being increased, 'picked' status has updated, or move line is done. | stock |
| ⏳ à relire | បរិមាណផលិតផលបច្ចុប្បន្ន។ ក្នុងបរិបទដែលមានទីតាំងស្តុកតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្នុងបរិបទដែលមានឃ្លាំងតែមួយ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុករបស់ឃ្លាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ដែលរក្សាទុកនៅទីតាំងស្តុករបស់ឃ្លាំងនៃហាងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្រៅពីនេះ វារួមបញ្ចូលទំនិញដែលរក្សាទុកនៅទីតាំងស្តុកណាមួយដែលមានប្រភេទ 'ផ្ទៃក្នុង'។ | Current quantity of products. In a context with a single Stock Location, this includes goods stored at this Location, or any of its children. In a context with a single Warehouse, this includes goods stored in the Stock Location of this Warehouse, or any of its children. stored in the Stock Location of the Warehouse of this Shop, or any of its children. Otherwise, this includes goods stored in any Stock Location with 'internal' type. | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីផ្ទាល់ខ្លួន | Custom Lot/Serial | stock |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូនជូនអតិថិជន | Customer Lead Time | stock |
| ⏳ à relire | ទីតាំងអតិថិជន | Customer Locations | stock |
| ⏳ à relire | ការរាប់ស្តុកតាមវដ្ត | Cyclic Counting | stock |
| ⏳ à relire | តម្រូវការប្រចាំថ្ងៃ៖ | Daily Demand: | stock |
| ⏳ à relire | កាលបរិច្ឆេទគ្រោងទុក | Date Scheduled | stock |
| ⏳ à relire | កាលបរិច្ឆេទដែលការផ្ទេរត្រូវបានដំណើរការ ឬបោះបង់។ | Date at which the transfer has been processed or cancelled. | stock |
| ⏳ à relire | កាលបរិច្ឆេទដែលអ្នកគួរបញ្ជាទិញមុន ដើម្បីកុំឱ្យស្តុកធ្លាក់ក្រោមកម្រិតអប្បបរមា។ ប្រសិនបើគ្មានអ្វីត្រូវបញ្ជាទិញ ខណៈដែលមានកាលបរិច្ឆេទកំណត់ នោះប្រហែលជាដោយសារមានទំនិញរំពឹងថានឹងមកដល់នាពេលអនាគត បន្ទាប់ពីស្តុកធ្លាក់ដល់កម្រិតអប្បបរមា (អាចអស់ស្តុក)។ សូមពិនិត្យរបាយការណ៍ព្យាករ។ | Date before which you should order to avoid falling below the minimum. If you have nothing to order while a deadline is found, it may be because a future arrival is expected after the minimum quantity is reached (potential stockout). Check the Forecast Report. | stock |
| ⏳ à relire | កាលបរិច្ឆេទរាប់ស្តុកដែលគ្រោងបន្ទាប់ ផ្អែកលើកាលវិភាគតាមវដ្ត។ | Date for next planned inventory based on cyclic schedule. | stock |
| ⏳ à relire | កាលបរិច្ឆេទផ្ទេរ | Date of Transfer | stock |
| ⏳ à relire | កាលបរិច្ឆេទរាប់ស្តុកចុងក្រោយនៅទីតាំងនេះ។ | Date of the last inventory at this location. | stock |
| ⏳ à relire | ចំនួនថ្ងៃពេលដាក់ផ្កាយ | Days when starred | stock |
| ⏳ à relire | ហួសកាលបរិច្ឆេទកំណត់ និង/ឬហួសកាលបរិច្ឆេទគ្រោងទុក | Deadline exceed or/and by the scheduled | stock |
| ⏳ à relire | កំណត់ឃ្លាំងថ្មី | Define a new warehouse | stock |
| ⏳ à relire | កំណត់ទីតាំងរបស់អ្នកឱ្យឆ្លុះបញ្ចាំងពីរចនាសម្ព័ន្ធ និង ការរៀបចំឃ្លាំងរបស់អ្នក។ Odoo អាចគ្រប់គ្រងទីតាំងជាក់ស្តែង (ឃ្លាំង ធ្នើ ប្រអប់ ។ល។) ទីតាំងដៃគូ (អតិថិជន អ្នកផ្គត់ផ្គង់) និងទីតាំងនិម្មិតដែលជាគូភាគីនៃ ប្រតិបត្តិការស្តុក ដូចជាការប្រើប្រាស់ក្នុងការបញ្ជាផលិត ការរាប់ស្តុក ។ល។ | Define your locations to reflect your warehouse structure and organization. Odoo is able to manage physical locations (warehouses, shelves, bin, etc), partner locations (customers, vendors) and virtual locations which are the counterpart of the stock operations like the manufacturing orders consumptions, inventories, etc. | stock |
| ⏳ à relire | កំណត់វិធីសាស្ត្រលំនាំដើមដែលប្រើដើម្បីណែនាំទីតាំងជាក់លាក់ (ធ្នើ) ដែលត្រូវយកផលិតផលចេញ ឡូត៍ណា ។ល។ សម្រាប់ទីតាំងនេះ។ វិធីសាស្ត្រនេះអាចកំណត់ជាកាតព្វកិច្ចនៅកម្រិតប្រភេទផលិតផល ហើយប្រសិនបើមិនបានកំណត់នៅទីនេះទេ ប្រព័ន្ធនឹងប្រើការកំណត់របស់ទីតាំងមេ។ FIFO៖ ផលិតផល/ឡូត៍ដែលចូលស្តុកមុនគេ នឹងត្រូវយកចេញមុនគេ។ LIFO៖ ផលិតផល/ឡូត៍ដែលចូលស្តុកក្រោយគេ នឹងត្រូវយកចេញមុនគេ។ ទីតាំងជិតបំផុត៖ ផលិតផល/ឡូត៍ដែលនៅជិតទីតាំងគោលដៅបំផុត នឹងត្រូវយកចេញមុនគេ។ កញ្ចប់តិចបំផុត៖ ផលិតផល/ឡូត៍ដែលរក្សាទុកក្នុងកញ្ចប់ដែលមានបរិមាណតិចបំផុត នឹងត្រូវយកចេញមុនគេ។ FEFO៖ ផលិតផល/ឡូត៍ដែលមានកាលបរិច្ឆេទដកចេញជិតបំផុត នឹងត្រូវយកចេញមុនគេ (វិធីសាស្ត្រនេះអាចប្រើបានលុះត្រាតែបើកការកំណត់ "កាលបរិច្ឆេទផុតកំណត់")។ | Defines the default method used for suggesting the exact location (shelf) where to take the products from, which lot etc. for this location. This method can be enforced at the product category level, and a fallback is made on the parent locations if none is set here. FIFO: products/lots that were stocked first will be moved out first. LIFO: products/lots that were stocked last will be moved out first. Closest Location: products/lots closest to the target location will be moved out first. Least Packages: products/lots that were stocked in package with least amount of qty will be moved out first. FEFO: products/lots with the closest removal date will be moved out first (the availability of this method depends on the "Expiration Dates" setting). | stock |
| ⏳ à relire | ប័ណ្ណដឹកជញ្ជូន | Delivery Slip | stock |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូន គិតជាថ្ងៃ។ វាជាចំនួនថ្ងៃដែលបានសន្យាជាមួយអតិថិជន ចាប់ពីការបញ្ជាក់ការបញ្ជាលក់ រហូតដល់ការដឹកជញ្ជូន។ | Delivery lead time, in days. It's the number of days, promised to the customer, between the confirmation of the sales order and the delivery. | stock |
| ⏳ à relire | ចំនួនការដឹកជញ្ជូនចេញ | Delivery order count | stock |
| ⏳ à relire | តម្រូវការ | Demand | stock |
| ⏳ à relire | អាស្រ័យលើម៉ូឌុលដែលបានដំឡើង វានឹងអនុញ្ញាតឱ្យអ្នកកំណត់ផ្លូវស្តុករបស់ផលិតផល៖ ថាតើវានឹងត្រូវទិញ ផលិត បំពេញស្តុកតាមការបញ្ជាទិញ ។ល។ | Depending on the modules installed, this will allow you to define the route of the product: whether it will be bought, manufactured, replenished on order, etc. | stock |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការផ្ទេរ | Description Of Picking | stock |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការដឹកជញ្ជូនចេញ | Description for Delivery Orders | stock |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការផ្ទេរផ្ទៃក្នុង | Description for Internal Transfers | stock |
| ⏳ à relire | ការពិពណ៌នាសម្រាប់ការទទួលទំនិញ | Description for Receipts | stock |
| ⏳ à relire | ការពិពណ៌នាលើការដឹកជញ្ជូនចេញ | Description on Delivery Orders | stock |
| ⏳ à relire | ការពិពណ៌នាលើការផ្ទេរ | Description on Picking | stock |
| ⏳ à relire | ការពិពណ៌នាលើការទទួលទំនិញ | Description on Receptions | stock |
| ⏳ à relire | អាសយដ្ឋានគោលដៅ | Destination Address | stock |
| ⏳ à relire | ប្រទេសគោលដៅ | Destination Country | stock |
| ⏳ à relire | ទីតាំងគោលដៅ | Destination Location | stock |
| ⏳ à relire | ចលនាគោលដៅ | Destination Moves | stock |
| ⏳ à relire | បានធ្វើដោយ | Done By | stock |
| ⏳ à relire | ចលនាសេចក្តីព្រាង | Draft Moves | stock |
| ⏳ à relire | ដោយសារការទទួលទំនិញដែលគ្រោងទុកនាពេលអនាគត អ្នកអាចនឹងមានស្តុកលើស។ សូមពិនិត្យរបាយការណ៍ព្យាករ មុនពេលបញ្ជាទិញបន្ថែម | Due to receipts scheduled in the future, you might end up with excessive stock . Check the Forecasted Report before reordering | stock |
| ⏳ à relire | ពេលមកដល់ដំបូងបំផុតដែលអាចធ្វើបាន | Earliest Possible Arrival | stock |
| ⏳ à relire | ផ្លូវស្តុកដែលប្រើ | Effective Route | stock |
| ⏳ à relire | ផ្លូវស្តុកដែលបានកំណត់ដោយផ្ទាល់ ឬផ្លូវស្តុកដែលគណនាឱ្យប្រើសម្រាប់ការបំពេញស្តុកនេះ | Either the route set directly or the one computed to be used by this replenishment | stock |
| ⏳ à relire | ទីតាំងទទេ | Empty Locations | stock |
| ⏳ à relire | ធានាការតាមដានប្រភពនៃផលិតផលគ្រប់គ្រងស្តុកនៅក្នុងឃ្លាំងរបស់អ្នក។ | Ensure the traceability of a storable product in your warehouse. | stock |
| ⏳ à relire | ប្រតិបត្តិការស្តុកនីមួយៗក្នុង Odoo ផ្លាស់ទីផលិតផលពីទីតាំងមួយ ទៅទីតាំងមួយទៀត។ ឧទាហរណ៍ ប្រសិនបើអ្នកទទួលផលិតផល ពីអ្នកផ្គត់ផ្គង់ Odoo នឹងផ្លាស់ទីផលិតផលពីទីតាំងអ្នកផ្គត់ផ្គង់ ទៅទីតាំងស្តុក។ របាយការណ៍នីមួយៗអាចធ្វើលើ ទីតាំងជាក់ស្តែង ទីតាំងដៃគូ ឬទីតាំងនិម្មិត។ | Every stock operation in Odoo moves the products from one location to another one. For instance, if you receive products from a vendor, Odoo will move products from the Vendor location to the Stock location. Each report can be performed on physical, partner or virtual locations. | stock |
| ⏳ à relire | រំពឹង | Exp | stock |
| ⏳ à relire | ការដឹកជញ្ជូនរំពឹងទុក៖ | Expected Delivery: | stock |
| ⏳ à relire | ទីតាំងចុងក្រោយ | Final Location | stock |
| ⏳ à relire | លេខឡូត៍ដំបូង | First Lot Number | stock |
| ⏳ à relire | លេខស៊េរីដំបូង | First Serial Number | stock |
| ⏳ à relire | បង្ខំយុទ្ធសាស្ត្របញ្ចេញស្តុក | Force Removal Strategy | stock |
| ⏳ à relire | ការព្យាករ | Forecast | stock |
| ⏳ à relire | ស្តុកដែលព្យាករថាមាន | Forecast Availability | stock |
| ⏳ à relire | ការពិពណ៌នាការព្យាករ | Forecast Description | stock |
| ⏳ à relire | កាលបរិច្ឆេទព្យាករ | Forecasted Date | stock |
| ⏳ à relire | ស្តុកព្យាករ | Forecasted Inventory | stock |
| ⏳ à relire | របាយការណ៍ព្យាករ | Forecasted Report | stock |
| ⏳ à relire | ព្យាករ រួមទាំងការរង់ចាំ | Forecasted with Pending | stock |
| ⏳ à relire | ស្តុកទំនេរ | Free Stock | stock |
| ⏳ à relire | ស្តុកទំនេរកំពុងដឹកជញ្ជូន | Free Stock in Transit | stock |
| ⏳ à relire | អាចប្រើបានដោយសេរី | Free to Use | stock |
| ⏳ à relire | ឈ្មោះទីតាំងពេញ | Full Location Name | stock |
| ⏳ à relire | បង្កើតលេខឡូត៍ | Generate Lot numbers | stock |
| ⏳ à relire | បង្កើតលេខស៊េរី | Generate Serial numbers | stock |
| ⏳ à relire | បង្កើតលេខស៊េរី/ឡូត៍ | Generate Serials/Lots | stock |
| ⏳ à relire | ផ្តល់អាទិភាពខ្ពស់ជាងដល់ប្រភេទដែលជាក់លាក់ជាង ដើម្បីឱ្យវានៅខាងលើបញ្ជី។ | Give to the more specialized category, a higher priority to have them in top of the list. | stock |
| ⏳ à relire | កំណត់លំដាប់នៃជួរនេះ នៅពេលបង្ហាញឃ្លាំង។ | Gives the sequence of this line when displaying the warehouses. | stock |
| ⏳ à relire | មិនអាចបោះពុម្ពរបាយការណ៍ HTML ដោយស្វ័យប្រវត្តិបានទេ ដូច្នេះរំលងរបាយការណ៍៖ %s | HTML reports cannot be auto-printed, skipping report: %s | stock |
| ⏳ à relire | ឧបករណ៍ | Hardware | stock |
| ⏳ à relire | មានទំនិញនៅក្នុង | Has Contents | stock |
| ⏳ à relire | មានប្រភេទ | Having Category | stock |
| ⏳ à relire | កម្ពស់ | Height | stock |
| ⏳ à relire | រយៈពេលគិតទុកមុន | Horizon | stock |
| ⏳ à relire | របៀបកក់ទុកផលិតផលក្នុងការផ្ទេរនៃប្រភេទប្រតិបត្តិការនេះ។ | How products in transfers of this operation type should be reserved. | stock |
| ⏳ à relire | ប្រសិនបើផលិតផលទាំងអស់ដូចគ្នា | If all products are same | stock |
| ⏳ à relire | ប្រសិនបើទីតាំងទទេ | If the location is empty | stock |
| ⏳ à relire | ប្រសិនបើធីកប្រអប់នេះ Odoo នឹងបោះពុម្ពប័ណ្ណដឹកជញ្ជូននៃការផ្ទេរដោយស្វ័យប្រវត្តិ នៅពេលការផ្ទេរត្រូវបានបញ្ជាក់។ | If this checkbox is ticked, Odoo will automatically print the delivery slip of a picking when it is validated. | stock |
| ⏳ à relire | ប្រសិនបើធីកប្រអប់នេះ Odoo នឹងបោះពុម្ពស្លាកឡូត៍/លេខស៊េរីនៃការផ្ទេរដោយស្វ័យប្រវត្តិ នៅពេលការផ្ទេរត្រូវបានបញ្ជាក់។ | If this checkbox is ticked, Odoo will automatically print the lot/SN labels of a picking when it is validated. | stock |
| ⏳ à relire | ប្រសិនបើធីកប្រអប់នេះ Odoo នឹងបោះពុម្ពស្លាកផលិតផលនៃការផ្ទេរដោយស្វ័យប្រវត្តិ នៅពេលការផ្ទេរត្រូវបានបញ្ជាក់។ | If this checkbox is ticked, Odoo will automatically print the product labels of a picking when it is validated. | stock |
| ⏳ à relire | ប្រសិនបើធីកប្រអប់នេះ Odoo នឹងបោះពុម្ពប័ណ្ណប្រគល់វិញនៃការផ្ទេរដោយស្វ័យប្រវត្តិ នៅពេលការផ្ទេរត្រូវបានបញ្ជាក់។ | If this checkbox is ticked, Odoo will automatically print the return slip of a picking when it is validated. | stock |
| ⏳ à relire | ប្រសិនបើធីកតែជម្រើសនេះ ប្រព័ន្ធនឹងសន្មតថាអ្នកចង់បង្កើតលេខឡូត៍/លេខស៊េរីថ្មី ដូច្នេះអ្នកអាចបញ្ចូលវាក្នុងវាលអត្ថបទ។ | If this is checked only, it will suppose you want to create new Lots/Serial Numbers, so you can provide them in a text field. | stock |
| ⏳ à relire | ប្រសិនបើធីកជម្រើសនេះ អ្នកនឹងអាចជ្រើសរើសលេខឡូត៍/លេខស៊េរី។ អ្នកក៏អាចសម្រេចមិនដាក់ឡូត៍ក្នុងប្រភេទប្រតិបត្តិការនេះបានដែរ។ មានន័យថា វានឹងបង្កើតស្តុកដោយគ្មានឡូត៍ ឬមិនដាក់កម្រិតលើឡូត៍ដែលយក។ | If this is checked, you will be able to choose the Lots/Serial Numbers. You can also decide to not put lots in this operation type. This means it will create stock with no lot or not put a restriction on the lot taken. | stock |
| ⏳ à relire | ប្រសិនបើការផ្ទេរនេះត្រូវបានបំបែក វាលនេះនឹងភ្ជាប់ទៅការផ្ទេរដែលមានផ្នែកដែលបានដំណើរការរួចហើយ។ | If this shipment was split, then this field links to the shipment which contains the already processed part. | stock |
| ⏳ à relire | នាំចូលឡូត៍ | Import Lots | stock |
| ⏳ à relire | នាំចូលលេខស៊េរី | Import Serials | stock |
| ⏳ à relire | នាំចូលលេខស៊េរី/ឡូត៍ | Import Serials/Lots | stock |
| ⏳ à relire | ក្នុងករណីលំហូរចេញ សូមបញ្ជាក់ការផ្ទេរមុនកាលបរិច្ឆេទនេះ ដើម្បីអាចដឹកជញ្ជូនជូនអតិថិជនតាមកាលបរិច្ឆេទដែលបានសន្យា។ ក្នុងករណីលំហូរចូល សូមបញ្ជាក់ការផ្ទេរមុនកាលបរិច្ឆេទនេះ ដើម្បីឱ្យមានផលិតផលទាំងនេះក្នុងស្តុកតាមកាលបរិច្ឆេទដែលអ្នកផ្គត់ផ្គង់បានសន្យា | In case of outgoing flow, validate the transfer before this date to allow to deliver at promised date to the customer. In case of incoming flow, validate the transfer before this date in order to have these products in stock at the date promised by the supplier | stock |
| ⏳ à relire | ការផ្ទេរចូលជាសេចក្តីព្រាង | Incoming Draft Transfer | stock |
| ⏳ à relire | ប្រភេទសកម្មភាពដែលបានបញ្ជូនជារបាយការណ៍មិនត្រឹមត្រូវ ដូច្នេះរំលងសកម្មភាពនេះ | Incorrect type of action submitted as a report, skipping action | stock |
| ⏳ à relire | បង្ហាញគម្លាតរវាងបរិមាណតាមទ្រឹស្តីរបស់ផលិតផល និងបរិមាណដែលរាប់បាន។ | Indicates the gap between the product's theoretical quantity and its counted quantity. | stock |
| ⏳ à relire | តម្រូវការដំបូង | Initial Demand | stock |
| ⏳ à relire | ដំឡើងបាកូដ | Install Barcode | stock |
| ⏳ à relire | ទីតាំងបណ្តោះអាសន្ន | Intermediate Location | stock |
| ⏳ à relire | ផ្ទៃក្នុង | Internal | stock |
| ⏳ à relire | ទីតាំងផ្ទៃក្នុង | Internal Locations | stock |
| ⏳ à relire | ការផ្ទេរផ្ទៃក្នុង | Internal Transfer | stock |
| ⏳ à relire | ការណែនាំផ្ទៃក្នុងសម្រាប់ដៃគូ ឬក្រុមហ៊ុនមេរបស់ដៃគូ ដែលកំណត់ដោយអ្នកប្រើ។ | Internal instructions for the partner or its parent company as set by the user. | stock |
| ⏳ à relire | លេខយោងផ្ទៃក្នុង ក្នុងករណីដែលខុសពីលេខឡូត៍/លេខស៊េរីរបស់អ្នកផលិត | Internal reference number in case it differs from the manufacturer's lot/serial number | stock |
| ⏳ à relire | បរិមាណដែលបានរាប់ | Inventoried Quantity | stock |
| ⏳ à relire | ការកែតម្រូវស្តុក | Inventory Adjustments | stock |
| ⏳ à relire | ភាពញឹកញាប់នៃការរាប់ស្តុក | Inventory Frequency | stock |
| ⏳ à relire | ការខាតបង់ស្តុក | Inventory Loss | stock |
| ⏳ à relire | ទីតាំងខាតបង់ស្តុក | Inventory Loss Locations | stock |
| ⏳ à relire | ទិដ្ឋភាពទូទៅនៃសារពើភ័ណ្ឌ | Inventory Overview | stock |
| ⏳ à relire | ការវាយតម្លៃសារពើភ័ណ្ឌ | Inventory Valuation | stock |
| ⏳ à relire | ស្តុកតាមកាលបរិច្ឆេទ | Inventory at Date | stock |
| ⏳ à relire | ទទេ | Is Empty | stock |
| ⏳ à relire | វាបញ្ជាក់ថាទំនិញត្រូវដឹកជញ្ជូនម្តងមួយផ្នែក ឬទាំងអស់ក្នុងពេលតែមួយ | It specifies goods to be deliver partially or all at once | stock |
| ⏳ à relire | វាបញ្ជាក់ថាទំនិញត្រូវផ្ទេរម្តងមួយផ្នែក ឬទាំងអស់ក្នុងពេលតែមួយ | It specifies goods to be transferred partially or all at once | stock |
| ⏳ à relire | ទិន្នន័យ JSON សម្រាប់ផ្ទាំងលេចឡើង | JSON data for the popover widget | stock |
| ⏳ à relire | ផ្ទាំងបង្ហាញ JSON | Json Popup | stock |
| ⏳ à relire | ក្រាហ្វផ្ទាំងគ្រប់គ្រង Kanban | Kanban Dashboard Graph | stock |
| ⏳ à relire | រក្សាបន្ទាត់បច្ចុប្បន្ន | Keep current lines | stock |
| ⏳ à relire | ស្លាក | Labels | stock |
| ⏳ à relire | 12 ខែចុងក្រោយ | Last 12 Months | stock |
| ⏳ à relire | 30 ថ្ងៃចុងក្រោយ | Last 30 Days | stock |
| ⏳ à relire | កាលបរិច្ឆេទរាប់ចុងក្រោយ | Last Count Date | stock |
| ⏳ à relire | ការរាប់ស្តុកចុងក្រោយ | Last Inventory | stock |
| ⏳ à relire | ពេលវេលាចុងក្រោយដែលបរិមាណត្រូវបានធ្វើបច្ចុប្បន្នភាព | Last time the Quantity was Updated | stock |
| ⏳ à relire | ស្ថានភាពស្តុកផលិតផលចុងក្រោយនៃការផ្ទេរ | Latest product availability status of the picking | stock |
| ⏳ à relire | ព័ត៌មានរយៈពេលដឹកជញ្ជូន | Lead Time Information | stock |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូន៖ | Lead Time: | stock |
| ⏳ à relire | ប្រវែង | Length | stock |
| ⏳ à relire | ទុកវាលនេះទទេ ប្រសិនបើទីតាំងនេះប្រើរួមគ្នារវាងក្រុមហ៊ុន | Let this field empty if this location is shared between companies | stock |
| ⏳ à relire | ចលនាដែលភ្ជាប់ | Linked Moves | stock |
| ⏳ à relire | ទិដ្ឋភាពបញ្ជីនៃប្រតិបត្តិការលម្អិត | List view of detailed operations | stock |
| ⏳ à relire | ទិដ្ឋភាពបញ្ជីនៃការផ្ទេរបន្ទាប់ | List view of next transfers | stock |
| ⏳ à relire | ទិដ្ឋភាពបញ្ជីនៃប្រតិបត្តិការ | List view of operations | stock |
| ⏳ à relire | បាកូដទីតាំង | Location Barcode | stock |
| ⏳ à relire | ឈ្មោះទីតាំង | Location Name | stock |
| ⏳ à relire | ទីតាំងស្តុក | Location Stock | stock |
| ⏳ à relire | ប្រភេទទីតាំង | Location Type | stock |
| ⏳ à relire | ទីតាំង៖ ដាក់ទុកនៅ | Location: Store to | stock |
| ⏳ à relire | ទីតាំង៖ ពេលមកដល់ | Location: When arrives to | stock |
| ⏳ à relire | ទីតាំង | Locations | stock |
| ⏳ à relire | ចាក់សោ/ដោះសោ | Lock/Unlock | stock |
| ⏳ à relire | ទម្រង់ស្លាកឡូត៍សម្រាប់បោះពុម្ពស្វ័យប្រវត្តិ | Lot Label Format to auto-print | stock |
| ⏳ à relire | លេខឡូត៍ | Lot numbers | stock |
| ⏳ à relire | ស្លាកឡូត៍/លេខស៊េរី | Lot/SN Labels | stock |
| ⏳ à relire | ឡូត៍/លេខស៊េរី៖ | Lot/SN: | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lot/Serial # | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lot/Serial Number | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី (PDF) | Lot/Serial Number (PDF) | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី (ZPL) | Lot/Serial Number (ZPL) | stock |
| ⏳ à relire | ឈ្មោះលេខឡូត៍/លេខស៊េរី | Lot/Serial Number Name | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរី | Lots / Serial Numbers | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីជួយអ្នកតាមដានដំណើររបស់ផលិតផល។ ពីរបាយការណ៍តាមដានប្រភព អ្នកនឹងឃើញប្រវត្តិពេញលេញនៃការប្រើប្រាស់ ព្រមទាំងសមាសភាពរបស់វា។ | Lots/Serial numbers help you tracking the path followed by your products. From their traceability report you will see the full history of their use, as well as their composition. | stock |
| ⏳ à relire | ដោយដៃ | Manually | stock |
| ⏳ à relire | ផលិតកម្ម | Manufacturing | stock |
| ⏳ à relire | សម្គាល់ថាត្រូវធ្វើ | Mark as Todo | stock |
| ⏳ à relire | អតិបរមា | Max | stock |
| ⏳ à relire | បរិមាណអតិបរមា | Max Quantity | stock |
| ⏳ à relire | ទម្ងន់អតិបរមា | Max Weight | stock |
| ⏳ à relire | ចំនួនថ្ងៃអតិបរមាមុនកាលបរិច្ឆេទគ្រោងទុក ដែលត្រូវកក់ទុកផលិតផលនៃការផ្ទេរដែលមានអាទិភាព។ | Maximum number of days before scheduled date that priority picking products should be reserved. | stock |
| ⏳ à relire | ចំនួនថ្ងៃអតិបរមាមុនកាលបរិច្ឆេទគ្រោងទុក ដែលត្រូវកក់ទុកផលិតផល។ | Maximum number of days before scheduled date that products should be reserved. | stock |
| ⏳ à relire | ទម្ងន់អតិបរមាដែលអាចដឹកជញ្ជូនក្នុងការវេចខ្ចប់នេះ | Maximum weight shippable in this packaging | stock |
| ⏳ à relire | អប្បបរមា | Min | stock |
| ⏳ à relire | បរិមាណអប្បបរមា | Min Quantity | stock |
| ⏳ à relire | កាលបរិច្ឆេទចលនាស្តុក | Move Date | stock |
| ⏳ à relire | ជួរចលនាស្តុក | Move Lines | stock |
| ⏳ à relire | ផ្លាស់ទីកញ្ចប់ | Move a Pack | stock |
| ⏳ à relire | វិភាគចលនាស្តុក | Moves Analysis | stock |
| ⏳ à relire | ប្រវត្តិចលនាស្តុក | Moves History | stock |
| ⏳ à relire | ពហុគុណ | Multiple | stock |
| ⏳ à relire | ការរាប់របស់ខ្ញុំ | My Counts | stock |
| ⏳ à relire | ការផ្ទេររបស់ខ្ញុំ | My Transfers | stock |
| ⏳ à relire | ចំនួនចលនាស្តុកចូល | Nbr Moves In | stock |
| ⏳ à relire | ចំនួនចលនាស្តុកចេញ | Nbr Moves Out | stock |
| ⏳ à relire | បរិមាណព្យាករអវិជ្ជមាន | Negative Forecasted Quantity | stock |
| ⏳ à relire | ស្តុកអវិជ្ជមាន | Negative Stock | stock |
| ⏳ à relire | កាលបរិច្ឆេទរាប់បន្ទាប់ | Next Expected | stock |
| ⏳ à relire | លេខស៊េរីបន្ទាប់ | Next Serial | stock |
| ⏳ à relire | កាលបរិច្ឆេទបន្ទាប់ដែលត្រូវរាប់បរិមាណមានក្នុងស្តុក។ | Next date the On Hand Quantity should be counted. | stock |
| ⏳ à relire | គ្មានកញ្ចប់ | No Package | stock |
| ⏳ à relire | រកមិនឃើញតម្រូវការបែងចែកទេ។ | No allocation need found. | stock |
| ⏳ à relire | មិនមានប្រតិបត្តិការណាមួយលើឡូត៍នេះទេ។ | No operation made on this lot. | stock |
| ⏳ à relire | រកមិនឃើញច្បាប់ដាក់ទំនិញចូលកន្លែងទេ។ តោះបង្កើតមួយ! | No putaway rule found. Let's create one! | stock |
| ⏳ à relire | រកមិនឃើញចលនាស្តុកទេ | No stock move found | stock |
| ⏳ à relire | គ្មានស្តុកត្រូវបង្ហាញទេ | No stock to show | stock |
| ⏳ à relire | រកមិនឃើញការផ្ទេរទេ។ តោះបង្កើតមួយ! | No transfer found. Let's create one! | stock |
| ⏳ à relire | មិនមាន | Not Available | stock |
| ⏳ à relire | មិនបានពន្យារពេល | Not Snoozed | stock |
| ⏳ à relire | ចំនួនលេខស៊េរី | Number of SN | stock |
| ⏳ à relire | ចំនួនចលនាស្តុកចូលក្នុងរយៈពេល 12 ខែចុងក្រោយ | Number of incoming stock moves in the past 12 months | stock |
| ⏳ à relire | ចំនួនចលនាស្តុកចេញក្នុងរយៈពេល 12 ខែចុងក្រោយ | Number of outgoing stock moves in the past 12 months | stock |
| ⏳ à relire | Odoo បើកការមើលជាមុនជា PDF តាមលំនាំដើម។ ប្រសិនបើអ្នក (សម្រាប់តែអ្នកប្រើ Enterprise) ចង់បោះពុម្ពភ្លាមៗ សូមដំឡើងកម្មវិធី IoT នៅលើកុំព្យូទ័រដែលស្ថិតក្នុងបណ្ដាញមូលដ្ឋានតែមួយជាមួយ អ្នកស្កេនបាកូដ ហើយកំណត់ការបញ្ជូនរបាយការណ៍។ | Odoo opens a PDF preview by default. If you (Enterprise users only) want to print instantly, install the IoT App on a computer that is on the same local network as the barcode operator and configure the routing of the reports. | stock |
| ⏳ à relire | មានក្នុងស្តុក | On Hand | stock |
| ⏳ à relire | បរិមាណមានក្នុងស្តុក | On Hand Quantity | stock |
| ⏳ à relire | មានក្នុងស្តុក៖ | On hand: | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការសម្រាប់ការប្រគល់វិញ | Operation Type for Returns | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ | Operation Types | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ (PDF) | Operation type (PDF) | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ (ZPL) | Operation type (ZPL) | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ | Operations Types | stock |
| ⏳ à relire | អាសយដ្ឋានស្រេចចិត្តដែលត្រូវដឹកជញ្ជូនទំនិញទៅ ប្រើជាពិសេសសម្រាប់ការបែងចែកទំនិញ | Optional address where goods are to be delivered, specifically used for allotment | stock |
| ⏳ à relire | បញ្ជាទិញដល់កម្រិតអតិបរមា | Order To Max | stock |
| ⏳ à relire | ភាពញឹកញាប់នៃការបញ្ជាទិញ៖ | Ordering Frequency: | stock |
| ⏳ à relire | ភាពញឹកញាប់នៃការបញ្ជាទិញ៖ តាមតម្រូវការ | Ordering Frequency: On demand | stock |
| ⏳ à relire | ចលនាស្តុកដើម | Origin Moves | stock |
| ⏳ à relire | ការផ្ទេរចេញជាសេចក្តីព្រាង | Outgoing Draft Transfer | stock |
| ⏳ à relire | ប្រភេទកញ្ចប់ | Package Type | stock |
| ⏳ à relire | ប្រភេទកញ្ចប់ | Package Types | stock |
| ⏳ à relire | ការវេចខ្ចប់ | Packaging | stock |
| ⏳ à relire | កម្ពស់ការវេចខ្ចប់ | Packaging Height | stock |
| ⏳ à relire | បណ្ដោយការវេចខ្ចប់ | Packaging Length | stock |
| ⏳ à relire | បរិមាណការវេចខ្ចប់ | Packaging Quantity | stock |
| ⏳ à relire | ទទឹងការវេចខ្ចប់ | Packaging Width | stock |
| ⏳ à relire | ឯកតាវេចខ្ចប់ពីការបញ្ជាលក់ ឬការបញ្ជាទិញ | Packaging unit from sale or purchase orders | stock |
| ⏳ à relire | ទីតាំងមេ | Parent Location | stock |
| ⏳ à relire | មានមួយផ្នែក | Partially Available | stock |
| ⏳ à relire | ការរាប់ស្តុកជាក់ស្តែង | Physical Inventory | stock |
| ⏳ à relire | បានរើស | Picked | stock |
| ⏳ à relire | ការផ្ទេរ | Picking | stock |
| ⏳ à relire | ការណែនាំសម្រាប់រើសទំនិញ | Picking Instructions | stock |
| ⏳ à relire | បញ្ជីរើសទំនិញ | Picking Lists | stock |
| ⏳ à relire | ប្រតិបត្តិការរើសទំនិញ | Picking Operations | stock |
| ⏳ à relire | បញ្ជីរើសទំនិញ | Picking list | stock |
| ⏳ à relire | បញ្ហាកាលវិភាគ | Planning Issue | stock |
| ⏳ à relire | ប្រតិបត្តិការមុន | Preceding operations | stock |
| ⏳ à relire | បោះពុម្ពស្លាក | Print Label | stock |
| ⏳ à relire | បោះពុម្ពស្លាកជា៖ | Print label as: | stock |
| ⏳ à relire | បោះពុម្ពពេលបញ្ជាក់ | Print on Validation | stock |
| ⏳ à relire | ការផ្គត់ផ្គង់ | Procurement | stock |
| ⏳ à relire | ភាពមាននៃផលិតផល | Product Availability | stock |
| ⏳ à relire | ចំណុះផលិតផល | Product Capacity | stock |
| ⏳ à relire | ទម្រង់ស្លាកផលិតផលសម្រាប់បោះពុម្ពស្វ័យប្រវត្តិ | Product Label Format to auto-print | stock |
| ⏳ à relire | ស្លាកផលិតផល | Product Labels | stock |
| ⏳ à relire | តម្រងឡូត៍ផលិតផល | Product Lots Filter | stock |
| ⏳ à relire | បំពេញស្តុកផលិតផល | Product Replenish | stock |
| ⏳ à relire | ផលិតផលដែលលេខឡូត៍/លេខស៊េរីនេះមាន។ អ្នកមិនអាចប្ដូរវាបានទៀតទេ ប្រសិនបើវាត្រូវបានផ្លាស់ទីរួចហើយ។ | Product this lot/serial number contains. You cannot change it anymore if it has already been moved. | stock |
| ⏳ à relire | ឈ្មោះឯកតារង្វាស់ផលិតផល | Product unit of measure label | stock |
| ⏳ à relire | ទីតាំងផលិតកម្ម | Production Locations | stock |
| ⏳ à relire | ផលិតផលនឹងត្រូវកក់ទុកជាមុនសម្រាប់ការផ្ទេរដែលមានអាទិភាពខ្ពស់បំផុត។ | Products will be reserved first for the transfers with the highest priorities. | stock |
| ⏳ à relire | បរិមាណមានក្នុងស្តុក | Quantity On Hand | stock |
| ⏳ à relire | បរិមាណបានទទួល | Quantity Received | stock |
| ⏳ à relire | បរិមាណបានកក់ទុក | Quantity Reserved | stock |
| ⏳ à relire | បរិមាណគិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល | Quantity in the default UoM of the product | stock |
| ⏳ à relire | បរិមាណគិតជាឯកតាវេចខ្ចប់ | Quantity in the packaging unit | stock |
| ⏳ à relire | បរិមាណផលិតផលដែលគ្រោងនឹងចូល។ ក្នុងបរិបទដែលមានទីតាំងស្តុកតែមួយ វារួមបញ្ចូលទំនិញដែលមកដល់ទីតាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្នុងបរិបទដែលមានឃ្លាំងតែមួយ វារួមបញ្ចូលទំនិញដែលមកដល់ទីតាំងស្តុករបស់ឃ្លាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ បើមិនដូច្នោះទេ វារួមបញ្ចូលទំនិញដែលមកដល់ទីតាំងស្តុកណាមួយដែលមានប្រភេទ 'ផ្ទៃក្នុង'។ | Quantity of planned incoming products. In a context with a single Stock Location, this includes goods arriving to this Location, or any of its children. In a context with a single Warehouse, this includes goods arriving to the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods arriving to any Stock Location with 'internal' type. | stock |
| ⏳ à relire | បរិមាណផលិតផលដែលគ្រោងនឹងចេញ។ ក្នុងបរិបទដែលមានទីតាំងស្តុកតែមួយ វារួមបញ្ចូលទំនិញដែលចេញពីទីតាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ ក្នុងបរិបទដែលមានឃ្លាំងតែមួយ វារួមបញ្ចូលទំនិញដែលចេញពីទីតាំងស្តុករបស់ឃ្លាំងនេះ ឬទីតាំងរងណាមួយរបស់វា។ បើមិនដូច្នោះទេ វារួមបញ្ចូលទំនិញដែលចេញពីទីតាំងស្តុកណាមួយដែលមានប្រភេទ 'ផ្ទៃក្នុង'។ | Quantity of planned outgoing products. In a context with a single Stock Location, this includes goods leaving this Location, or any of its children. In a context with a single Warehouse, this includes goods leaving the Stock Location of this Warehouse, or any of its children. Otherwise, this includes goods leaving any Stock Location with 'internal' type. | stock |
| ⏳ à relire | បរិមាណផលិតផលដែលបានកក់ទុកក្នុងកំណត់ត្រាស្តុកនេះ គិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល | Quantity of reserved products in this quant, in the default unit of measure of the product | stock |
| ⏳ à relire | បរិមាណក្នុងមួយឡូត៍ | Quantity per Lot | stock |
| ⏳ à relire | ចំនួនប៉ុន្មាន | Quants | stock |
| ⏳ à relire | បរិមាណពិត | Real Quantity | stock |
| ⏳ à relire | ទទួលពី | Receive From | stock |
| ⏳ à relire | លេខយោងនៃឯកសារ | Reference of the document | stock |
| ⏳ à relire | ផ្លាស់ទីតាំង | Relocate | stock |
| ⏳ à relire | ផ្នែកនៅសល់នៃការផ្ទេរដែលបានដំណើរការមួយផ្នែក | Remaining parts of picking partially processed | stock |
| ⏳ à relire | យុទ្ធសាស្ត្របញ្ចេញស្តុក | Removal Strategy | stock |
| ⏳ à relire | លុបតម្លៃដែលបានបញ្ចូលដោយដៃ ហើយជំនួសដោយបរិមាណដែលត្រូវបញ្ជាទិញ ផ្អែកលើបរិមាណព្យាករ | Remove manually entered value and replace by the quantity to order based on the forecasted quantities | stock |
| ⏳ à relire | បរិមាណអតិបរមានៃការបំពេញស្តុក | Reordering Max Qty | stock |
| ⏳ à relire | បរិមាណអប្បបរមានៃការបំពេញស្តុក | Reordering Min Qty | stock |
| ⏳ à relire | ច្បាប់បំពេញស្តុក | Reordering Rules | stock |
| ⏳ à relire | បំពេញស្តុក | Replenish | stock |
| ⏳ à relire | បំពេញបរិមាណស្តុកវិញ | Replenish Quantities | stock |
| ⏳ à relire | ព័ត៌មានការបំពេញស្តុក | Replenishment Information | stock |
| ⏳ à relire | ស្វែងរករបាយការណ៍បំពេញស្តុក | Replenishment Report Search | stock |
| ⏳ à relire | ការបំពេញស្តុក | Replenishments | stock |
| ⏳ à relire | កំហុសក្នុងការបោះពុម្ពរបាយការណ៍ | Report Printing Error | stock |
| ⏳ à relire | ស្នើឱ្យរាប់ស្តុក | Request a Count | stock |
| ⏳ à relire | វិធីកក់ទុក | Reservation Method | stock |
| ⏳ à relire | កក់ទុក | Reserve | stock |
| ⏳ à relire | កក់ទុកតែកញ្ចប់ពេញ | Reserve Only Full Packagings | stock |
| ⏳ à relire | កក់ទុកតែកញ្ចប់ពេញ៖ មិនកក់ទុកកញ្ចប់មិនពេញទេ។ ប្រសិនបើអតិថិជនបញ្ជាទិញ 2 ប៉ាឡែត ដែលមួយៗមាន 1000 ឯកតា ហើយអ្នកមានតែ 1600 ក្នុងស្តុក នោះនឹងកក់ទុកតែ 1000 ប៉ុណ្ណោះ។ កក់ទុកកញ្ចប់មិនពេញ៖ អនុញ្ញាតឱ្យកក់ទុកកញ្ចប់មិនពេញ។ ប្រសិនបើអតិថិជនបញ្ជាទិញ 2 ប៉ាឡែត ដែលមួយៗមាន 1000 ឯកតា ហើយអ្នកមានតែ 1600 ក្នុងស្តុក នោះនឹងកក់ទុក 1600។ | Reserve Only Full Packagings: will not reserve partial packagings. If customer orders 2 pallets of 1000 units each and you only have 1600 in stock, then only 1000 will be reserved Reserve Partial Packagings: allow reserving partial packagings. If customer orders 2 pallets of 1000 units each and you only have 1600 in stock, then 1600 will be reserved | stock |
| ⏳ à relire | ការកក់ទុកតាមការវេចខ្ចប់ | Reserve Packagings | stock |
| ⏳ à relire | កក់ទុកកញ្ចប់មិនពេញ | Reserve Partial Packagings | stock |
| ⏳ à relire | បរិមាណបានកក់ទុក | Reserved Quantity | stock |
| ⏳ à relire | ប័ណ្ណប្រគល់វិញ | Return Slip | stock |
| ⏳ à relire | ប័ណ្ណប្រគល់វិញ | Return slip | stock |
| ⏳ à relire | ប្រភេទការប្រគល់វិញ | Returns Type | stock |
| ⏳ à relire | ត្រឡប់ការកែតម្រូវស្តុកវិញ | Revert Inventory Adjustment | stock |
| ⏳ à relire | ច្បាប់លើប្រភេទផលិតផល | Rules on Categories | stock |
| ⏳ à relire | ច្បាប់លើផលិតផល | Rules on Products | stock |
| ⏳ à relire | គ្រោងទុក | Scheduled | stock |
| ⏳ à relire | កាលបរិច្ឆេទគ្រោងទុករហូតដល់ចលនាស្តុករួចរាល់ បន្ទាប់មកជាកាលបរិច្ឆេទដំណើរការជាក់ស្តែង | Scheduled date until move is done, then date of actual move processing | stock |
| ⏳ à relire | កាលបរិច្ឆេទគ្រោងទុក ឬកាលបរិច្ឆេទដំណើរការ | Scheduled or processing date | stock |
| ⏳ à relire | ពេលវេលាគ្រោងទុកសម្រាប់ដំណើរការផ្នែកទីមួយនៃការដឹកជញ្ជូន។ | Scheduled time for the first part of the shipment to be processed. | stock |
| ⏳ à relire | ពេលវេលាគ្រោងទុកសម្រាប់ដំណើរការផ្នែកទីមួយនៃការដឹកជញ្ជូន។ ការកំណត់តម្លៃនៅទីនេះដោយដៃ នឹងកំណត់វាជាកាលបរិច្ឆេទរំពឹងទុកសម្រាប់ចលនាស្តុកទាំងអស់។ | Scheduled time for the first part of the shipment to be processed. Setting manually a value here would set it as expected date for all the stock moves. | stock |
| ⏳ à relire | ទីតាំងទំនិញបោះចោល | Scrap Location | stock |
| ⏳ à relire | ការបោះចោលទំនិញ | Scrap Orders | stock |
| ⏳ à relire | មូលហេតុបោះចោល | Scrap Reason | stock |
| ⏳ à relire | បោះចោលផលិតផល | Scrap products | stock |
| ⏳ à relire | ការបោះចោលផលិតផលនឹងដកវាចេញពីស្តុករបស់អ្នក។ ផលិតផលនឹង ទៅដល់ទីតាំងទំនិញបោះចោល ដែលអាចប្រើសម្រាប់ធ្វើរបាយការណ៍។ | Scrapping a product will remove it from your stock. The product will end up in a scrap location that can be used for reporting purpose. | stock |
| ⏳ à relire | ស្វែងរកទំនិញបោះចោល | Search Scrap | stock |
| ⏳ à relire | ជ្រើសកញ្ចប់ដែលត្រូវផ្លាស់ទី | Select Packages to Move | stock |
| ⏳ à relire | លេខស៊េរី | Serial Numbers | stock |
| ⏳ à relire | លេខស៊េរី | Serial numbers | stock |
| ⏳ à relire | កំណត់យុទ្ធសាស្ត្របញ្ចេញស្តុកជាក់លាក់មួយ ដែលនឹងប្រើសម្រាប់ប្រភេទផលិតផលនេះ ដោយមិនគិតពីទីតាំងប្រភព។ FIFO៖ ផលិតផល/ឡូត៍ដែលចូលស្តុកមុនគេ នឹងចេញមុនគេ។ LIFO៖ ផលិតផល/ឡូត៍ដែលចូលស្តុកចុងក្រោយ នឹងចេញមុនគេ។ ទីតាំងជិតបំផុត៖ ផលិតផល/ឡូត៍ដែលនៅជិតទីតាំងគោលដៅបំផុត នឹងចេញមុនគេ។ FEFO៖ ផលិតផល/ឡូត៍ដែលមានកាលបរិច្ឆេទដកចេញជិតបំផុត នឹងចេញមុនគេ (វិធីនេះអាចប្រើបានលុះត្រាតែបើកការកំណត់ "កាលបរិច្ឆេទផុតកំណត់")។ កញ្ចប់តិចបំផុត៖ ដូច FIFO ប៉ុន្តែប្រើកញ្ចប់តិចបំផុតតាមដែលអាចធ្វើបាន នៅពេលមានកញ្ចប់ច្រើនដែលមានផលិតផលដូចគ្នា។ | Set a specific removal strategy that will be used regardless of the source location for this product category. FIFO: products/lots that were stocked first will be moved out first. LIFO: products/lots that were stocked last will be moved out first. Closest location: products/lots closest to the target location will be moved out first. FEFO: products/lots with the closest removal date will be moved out first (the availability of this method depends on the "Expiration Dates" setting). Least Packages: FIFO but with the least number of packages possible when there are several packages containing the same product. | stock |
| ⏳ à relire | កំណត់ជា 0 | Set to 0 | stock |
| ⏳ à relire | កំណត់ស្មើបរិមាណមានក្នុងស្តុក | Set to quantity on hand | stock |
| ⏳ à relire | ឈ្មោះខ្លី | Short Name | stock |
| ⏳ à relire | ឈ្មោះខ្លីសម្រាប់សម្គាល់ឃ្លាំងរបស់អ្នក | Short name used to identify your warehouse | stock |
| ⏳ à relire | បង្ហាញប៊ូតុងស្ថានភាពបរិមាណមានក្នុងស្តុក | Show On Hand Qty Status Button | stock |
| ⏳ à relire | បង្ហាញប្រតិបត្តិការក្នុងទិដ្ឋភាពទូទៅ | Show Operation in Overview | stock |
| ⏳ à relire | ពន្យារពេល | Snooze | stock |
| ⏳ à relire | ទីតាំងប្រភព | Source Location | stock |
| ⏳ à relire | បំបែក | Split | stock |
| ⏳ à relire | ស្តុកកំពុងដឹកជញ្ជូន | Stock In Transit | stock |
| ⏳ à relire | ទីតាំងស្តុក | Stock Location | stock |
| ⏳ à relire | ទីតាំងស្តុក | Stock Locations | stock |
| ⏳ à relire | វិភាគចលនាស្តុក | Stock Moves Analysis | stock |
| ⏳ à relire | ប្រតិបត្តិការស្តុក | Stock Operation | stock |
| ⏳ à relire | បរិមាណស្តុកតាមទីតាំង | Stock Quant | stock |
| ⏳ à relire | ស្តុកដែលត្រូវកក់ទុក៖ | Stock To Reserve: | stock |
| ⏳ à relire | កម្រិតស្តុកដែលត្រូវឈានដល់ពេលបំពេញស្តុក។ | Stock level to reach when replenishing. | stock |
| ⏳ à relire | ចលនាស្តុកដែលមានស្តុក (ត្រៀមដំណើរការ) | Stock moves that are Available (Ready to process) | stock |
| ⏳ à relire | ចលនាស្តុកដែលបានបញ្ជាក់ មានស្តុក ឬកំពុងរង់ចាំ | Stock moves that are Confirmed, Available or Waiting | stock |
| ⏳ à relire | ចលនាស្តុកដែលបានដំណើរការរួច | Stock moves that have been processed | stock |
| ⏳ à relire | ចំណុះកន្លែងផ្ទុក | Storage Capacities | stock |
| ⏳ à relire | ប្រភេទកន្លែងផ្ទុក | Storage Categories | stock |
| ⏳ à relire | ប្រភេទកន្លែងផ្ទុក | Storage Category | stock |
| ⏳ à relire | ដាក់ទុកនៅ | Store to | stock |
| ⏳ à relire | ដាក់ទុកនៅទីតាំងរង | Store to sublocation | stock |
| ⏳ à relire | ទីតាំងរង | Sublocation | stock |
| ⏳ à relire | កាលបរិច្ឆេទជាក់ស្តែងដែលការផ្ទេរត្រូវបានដំណើរការ។ | The actual date when the transfer was processed. | stock |
| ⏳ à relire | ក្រុមហ៊ុនត្រូវបានកំណត់ដោយស្វ័យប្រវត្តិពីការកំណត់ផ្ទាល់ខ្លួនរបស់អ្នក។ | The company is automatically set from your user preferences. | stock |
| ⏳ à relire | ខានស្អែក | The day after tomorrow | stock |
| ⏳ à relire | ធាតុទីមួយក្នុងលំដាប់ គឺជាលំនាំដើម។ | The first in the sequence is the default one. | stock |
| ⏳ à relire | កម្រិតស្តុកអប្បបរមាដែលនឹងបង្កឱ្យមានការបំពេញស្តុក។ | The minimum Stock level that will trigger a replenishment. | stock |
| ⏳ à relire | ប្រតិបត្តិការនេះនាំផលិតផលទៅទីតាំងកណ្ដាល។ ប៉ុន្តែប្រតិបត្តិការនេះជាផ្នែកមួយនៃខ្សែប្រតិបត្តិការ ដែលមានគោលដៅទៅទីតាំងចុងក្រោយ។ | The operation brings the products to the intermediate location.But this operation is part of a chain of operations targeting the final location. | stock |
| ⏳ à relire | ប្រតិបត្តិការនេះយក និងណែនាំផលិតផលពីទីតាំងនេះ។ | The operation takes and suggests products from this location. | stock |
| ⏳ à relire | ប្រព័ន្ធប្រភេទប្រតិបត្តិការអនុញ្ញាតឱ្យអ្នកកំណត់ប្រភេទជាក់លាក់មួយដល់ប្រតិបត្តិការស្តុកនីមួយៗ ដែលនឹងប្ដូរទិដ្ឋភាពរបស់វាទៅតាមនោះ។ ឧទាហរណ៍ នៅលើប្រភេទប្រតិបត្តិការ អ្នកអាចកំណត់ថាតើត្រូវវេចខ្ចប់តាមលំនាំដើម ឬថាតើត្រូវបង្ហាញអតិថិជនឬទេ។ | The operation type system allows you to assign each stock operation a specific type which will alter its views accordingly. On the operation type you could e.g. specify if packing is needed by default, if it should show the customer. | stock |
| ⏳ à relire | ប្រតិបត្តិការនាំផលិតផលមកទីតាំងនេះ | The operations brings product to this location | stock |
| ⏳ à relire | ទីតាំងមេដែលរួមបញ្ចូលទីតាំងនេះ។ ឧទាហរណ៍៖ 'តំបន់បញ្ចេញទំនិញ' គឺជាទីតាំងមេរបស់ 'ច្រកទ្វារ 1'។ | The parent location that includes this location. Example : The 'Dispatch Zone' is the 'Gate 1' parent location. | stock |
| ⏳ à relire | បរិមាណផ្គត់ផ្គង់នឹងត្រូវបង្គត់ឡើងទៅពហុគុណនៃឯកតា/ការវេចខ្ចប់នេះ។ ប្រសិនបើមិនបានកំណត់ទេ វានឹងមិនត្រូវបង្គត់ទេ។ | The procurement quantity will be rounded up to a multiple of this unit/packaging. If it is not set, it is not rounded. | stock |
| ⏳ à relire | បរិមាណដែលបានរាប់របស់ផលិតផល។ | The product's counted quantity. | stock |
| ⏳ à relire | ប្រតិបត្តិការស្តុកដែលការវេចខ្ចប់ត្រូវបានធ្វើ | The stock operation where the packing has been made | stock |
| ⏳ à relire | មិនទាន់មានចលនាផលិតផលនៅឡើយទេ | There's no product move yet | stock |
| ⏳ à relire | ប្រអប់ធីកនេះគ្រាន់តែជាការបង្ហាញប៉ុណ្ណោះ វាមិនបញ្ជាក់ ឬបង្កើតចលនាផលិតផលណាមួយទេ។ | This checkbox is just indicative, it doesn't validate or generate any product moves. | stock |
| ⏳ à relire | នេះគឺជាទីតាំងគោលដៅលំនាំដើម នៅពេលប្រតិបត្តិការនេះត្រូវបានបង្កើតដោយដៃ។ ទោះយ៉ាងណា អាចប្ដូរវាបាននៅពេលក្រោយ ឬផ្លូវស្តុកអាចប្រើទីតាំងផ្សេងតាមលំនាំដើម។ | This is the default destination location when this operation is manually created. However, it is possible to change it afterwards or that the routes use another one by default. | stock |
| ⏳ à relire | នេះគឺជាទីតាំងប្រភពលំនាំដើម នៅពេលប្រតិបត្តិការនេះត្រូវបានបង្កើតដោយដៃ។ ទោះយ៉ាងណា អាចប្ដូរវាបាននៅពេលក្រោយ ឬផ្លូវស្តុកអាចប្រើទីតាំងផ្សេងតាមលំនាំដើម។ | This is the default source location when this operation is manually created. However, it is possible to change it afterwards or that the routes use another one by default. | stock |
| ⏳ à relire | នេះគឺជាបរិមាណផលិតផលដែលគ្រោងនឹងផ្លាស់ទី។ ការបន្ថយបរិមាណនេះមិនបង្កើតការផ្ទេរនៅសល់ទេ។ ការប្ដូរបរិមាណនេះលើចលនាស្តុកដែលបានកក់ទុករួច នឹងប៉ះពាល់ដល់ការកក់ទុកផលិតផល ហើយគួរធ្វើដោយប្រុងប្រយ័ត្ន។ | This is the quantity of product that is planned to be moved.Lowering this quantity does not generate a backorder.Changing this quantity on assigned moves affects the product reservation, and should be done with care. | stock |
| ⏳ à relire | ម៉ឺនុយនេះផ្ដល់ការតាមដានពេញលេញនៃប្រតិបត្តិការស្តុក លើផលិតផលជាក់លាក់មួយ។ អ្នកអាចត្រងតាមផលិតផល ដើម្បីមើលចលនាទាំងអស់កាលពីមុន ឬនាពេលអនាគតរបស់ផលិតផលនោះ។ | This menu gives you the full traceability of inventory operations on a specific product. You can filter on the product to see all the past or future movements for the product. | stock |
| ⏳ à relire | ម៉ឺនុយនេះផ្ដល់ការតាមដានពេញលេញនៃប្រតិបត្តិការស្តុកលើផលិតផលជាក់លាក់មួយ។ អ្នកអាចត្រងតាមផលិតផល ដើម្បីមើលចលនាទាំងអស់កាលពីមុនរបស់ផលិតផលនោះ។ | This menu gives you the full traceability of inventory operations on a specific product. You can filter on the product to see all the past movements for the product. | stock |
| ⏳ à relire | កំណត់ចំណាំនេះត្រូវបានបន្ថែមទៅការដឹកជញ្ជូនចេញ។ | This note is added to delivery orders. | stock |
| ⏳ à relire | កំណត់ចំណាំនេះត្រូវបានបន្ថែមទៅការផ្ទេរផ្ទៃក្នុង (ឧ. កន្លែងដែលត្រូវយកផលិតផលក្នុងឃ្លាំង)។ | This note is added to internal transfer orders (e.g. where to pick the product in the warehouse). | stock |
| ⏳ à relire | កំណត់ចំណាំនេះត្រូវបានបន្ថែមទៅការទទួលទំនិញ (ឧ. កន្លែងដែលត្រូវដាក់ផលិតផលក្នុងឃ្លាំង)។ | This note is added to receipt orders (e.g. where to store the product in the warehouse). | stock |
| ⏳ à relire | កំណត់ត្រានេះមានរួចហើយ | This record already exists | stock |
| ⏳ à relire | អ្នកប្រើនេះនឹងទទួលខុសត្រូវលើសកម្មភាពបន្ទាប់ៗ ដែលទាក់ទងនឹងប្រតិបត្តិការភស្តុភារសម្រាប់ផលិតផលនេះ។ | This user will be responsible of the next activities related to logistic operations for this product. | stock |
| ⏳ à relire | រយៈពេលបំពេញស្តុក៖ | Time to replenish: | stock |
| ⏳ à relire | ត្រូវអនុវត្ត | To Apply | stock |
| ⏳ à relire | ត្រូវរាប់ | To Count | stock |
| ⏳ à relire | ត្រូវដឹកជញ្ជូន | To Deliver | stock |
| ⏳ à relire | ត្រូវបញ្ជាទិញ | To Order | stock |
| ⏳ à relire | ត្រូវដំណើរការ | To Process | stock |
| ⏳ à relire | ត្រូវទទួល | To Receive | stock |
| ⏳ à relire | ត្រូវបំពេញស្តុក | To Reorder | stock |
| ⏳ à relire | សរុបដែលមាន | Total Available | stock |
| ⏳ à relire | តម្រូវការសរុប | Total Demand | stock |
| ⏳ à relire | ព្យាករសរុប | Total Forecasted | stock |
| ⏳ à relire | សរុបដែលអាចប្រើបានដោយសេរី | Total Free to Use | stock |
| ⏳ à relire | សរុបកំពុងមកដល់ | Total Incoming | stock |
| ⏳ à relire | សរុបមានក្នុងស្តុក | Total On Hand | stock |
| ⏳ à relire | សរុបចេញ | Total Outgoing | stock |
| ⏳ à relire | បរិមាណសរុប | Total Quantity | stock |
| ⏳ à relire | សរុបបានកក់ទុក | Total Reserved | stock |
| ⏳ à relire | របាយការណ៍តាមដានប្រភព | Traceability Report | stock |
| ⏳ à relire | តាមដានស្តុក | Track Inventory | stock |
| ⏳ à relire | តាមដានបរិមាណស្តុករបស់អ្នក ដោយបង្កើតផលិតផលដែលអាចរក្សាទុកក្នុងស្តុកបាន។ | Track your stock quantities by creating storable products. | stock |
| ⏳ à relire | ស្តុកដែលបានតាមដាន | Tracked Stock | stock |
| ⏳ à relire | ការតាមដាន | Tracking | stock |
| ⏳ à relire | ផ្ទេរទៅ | Transfer to | stock |
| ⏳ à relire | ការផ្ទេរអនុញ្ញាតឱ្យអ្នកផ្លាស់ទីផលិតផលពីទីតាំងមួយទៅទីតាំងមួយទៀត។ | Transfers allow you to move products from one location to another. | stock |
| ⏳ à relire | ឆ្លងកាត់ | Transit | stock |
| ⏳ à relire | ទីតាំងឆ្លងកាត់ | Transit Locations | stock |
| ⏳ à relire | របៀបចាប់ផ្ដើម | Trigger | stock |
| ⏳ à relire | ចាប់ផ្ដើមការបំពេញស្តុកសម្រាប់ផលិតផលដែលបានបោះចោល | Trigger replenishment for scrapped products | stock |
| ⏳ à relire | ចាប់ផ្ដើមការណែនាំបំពេញស្តុកសម្រាប់ទីតាំងនេះ នៅពេលចាំបាច់ | Trigger replenishment suggestions for this location when required | stock |
| ⏳ à relire | សូមសាកល្បងបន្ថែមការផ្ទេរចូល ឬចេញខ្លះ។ | Try to add some incoming or outgoing transfers. | stock |
| ⏳ à relire | ប្រភេទប្រតិបត្តិការ | Type of Operation | stock |
| ⏳ à relire | ពង្រីក | Unfold | stock |
| ⏳ à relire | លេខឡូត៍/លេខស៊េរីតែមួយគត់ | Unique Lot/Serial Number | stock |
| ⏳ à relire | ប្រសិនបើឯកសារប្រភពមិនបានកំណត់ពីមុនទេ នេះនឹងជាគោលការណ៍ដឹកជញ្ជូនលំនាំដើមសម្រាប់ប្រភេទប្រតិបត្តិការនេះ។ | Unless previously specified by the source document, this will be the default picking policy for this operation type. | stock |
| ⏳ à relire | លុបការកក់ទុក | Unreserve | stock |
| ⏳ à relire | កែបរិមាណ | Update Quantity | stock |
| ⏳ à relire | ប្រើលេខឡូត៍/លេខស៊េរីដែលមានស្រាប់ | Use Existing Lots/Serial Numbers | stock |
| ⏳ à relire | ប្រើលេខដែលមានស្រាប់ | Use Existing ones | stock |
| ⏳ à relire | ប្រើដោយ | Used by | stock |
| ⏳ à relire | ប្រើសម្រាប់តម្រៀបទិដ្ឋភាពកានបាន 'ប្រតិបត្តិការទាំងអស់' | Used to order the 'All Operations' kanban view | stock |
| ⏳ à relire | អ្នកប្រើដែលត្រូវបានចាត់តាំងឱ្យរាប់ផលិតផល។ | User assigned to do product count. | stock |
| ⏳ à relire | បញ្ជាក់ការរាប់ស្តុក | Validate Inventory | stock |
| ⏳ à relire | ទីតាំងអ្នកផ្គត់ផ្គង់ | Vendor Locations | stock |
| ⏳ à relire | មើលដ្យាក្រាម | View Diagram | stock |
| ⏳ à relire | និម្មិត | Virtual | stock |
| ⏳ à relire | ទីតាំងនិម្មិត | Virtual Locations | stock |
| ⏳ à relire | កំពុងរង់ចាំចលនាស្តុកផ្សេង | Waiting Another Move | stock |
| ⏳ à relire | កំពុងរង់ចាំប្រតិបត្តិការផ្សេង | Waiting Another Operation | stock |
| ⏳ à relire | ចលនាស្តុកកំពុងរង់ចាំ | Waiting Moves | stock |
| ⏳ à relire | ការគ្រប់គ្រងឃ្លាំង | Warehouse Management | stock |
| ⏳ à relire | ឃ្លាំង៖ | Warehouse: | stock |
| ⏳ à relire | ឃ្លាំង | Warehouses | stock |
| ⏳ à relire | ឯកតាទម្ងន់ | Weight unit | stock |
| ⏳ à relire | នៅពេលផលិតផលទាំងអស់រួចរាល់ | When all products are ready | stock |
| ⏳ à relire | នៅពេលផលិតផលមកដល់ | When product arrives in | stock |
| ⏳ à relire | នៅពេលបញ្ជាក់ការផ្ទេរ៖ * សួរ៖ អ្នកប្រើត្រូវបានសួរឱ្យជ្រើសថា តើចង់បង្កើតការផ្ទេរនៅសល់សម្រាប់ផលិតផលដែលនៅសល់ឬទេ * ជានិច្ច៖ ការផ្ទេរនៅសល់ត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិសម្រាប់ផលិតផលដែលនៅសល់ * មិនដែល៖ ផលិតផលដែលនៅសល់ត្រូវបានបោះបង់ | When validating a transfer: * Ask: users are asked to choose if they want to make a backorder for remaining products * Always: a backorder is automatically created for the remaining products * Never: remaining products are cancelled | stock |
| ⏳ à relire | ទទឹង | Width | stock |
| ⏳ à relire | សរសេរលេខឡូត៍/លេខស៊េរីមួយក្នុងមួយបន្ទាត់ ហើយបន្តដោយបរិមាណ។ | Write one lot/serial name per line, followed by the quantity. | stock |
| ⏳ à relire | អ្នកបានព្យាយាមបង្កើតកំណត់ត្រាដែលមានរួចហើយ។ កំណត់ត្រាដែលមានស្រាប់ត្រូវបានកែប្រែជំនួសវិញ។ | You tried to create a record that already exists. The existing record was modified instead. | stock |
| ⏳ à relire | ផលិតផលរបស់អ្នកខ្វះវិធីបំពេញស្តុក (ផ្លូវស្តុក អ្នកផ្គត់ផ្គង់ បញ្ជីសម្ភារៈផលិត)។ | Your product is missing a way to be replenished (Route, Vendor, Bill of Materials). | stock |
| ⏳ à relire | ស្លាក ZPL | ZPL Labels | stock |
| ⏳ à relire | ស្លាក ZPL - មួយក្នុងមួយឡូត៍/លេខស៊េរី | ZPL Labels - One per lot/SN | stock |
| ⏳ à relire | ស្លាក ZPL - មួយក្នុងមួយឯកតា | ZPL Labels - One per unit | stock |
| ⏳ à relire | ស្លាក ZPL ជាមួយតម្លៃ | ZPL Labels with price | stock |
| ⏳ à relire | ថ្ងៃមុន សម្រាប់ការផ្ទេរមានអាទិភាព | days before when starred | stock |
| ⏳ à relire | ថ្ងៃមុន/ | days before/ | stock |
| ⏳ à relire | ឧ. ច្រកផ្លូវ 1 | e.g. Aisle 1 | stock |
| ⏳ à relire | ឧ. CW | e.g. CW | stock |
| ⏳ à relire | ឧ. ឃ្លាំងកណ្ដាល | e.g. Central Warehouse | stock |
| ⏳ à relire | ឧ. LOT-PR-00012 | e.g. LOT-PR-00012 | stock |
| ⏳ à relire | ឧ. LOT/0001/20121 | e.g. LOT/0001/20121 | stock |
| ⏳ à relire | ឧ. PO0032 | e.g. PO0032 | stock |
| ⏳ à relire | ឧ. ការទទួលទំនិញ | e.g. Receptions | stock |
| ⏳ à relire | ឧ. ធ្នើ 1 | e.g. Shelf 1 | stock |
| ⏳ à relire | រំពឹងមកដល់នៅ | expected on | stock |
| ⏳ à relire | គ្រោងនៅ | planned on | stock |
| ⏳ à relire | កែតម្រូវការវាយតម្លៃស្តុក | Adjust Valuation | stock_account |
| ⏳ à relire | វិធីគណនាថ្លៃដើម | Cost Method | stock_account |
| ⏳ à relire | ថ្លៃដើមផលិតកម្ម | Cost of Production | stock_account |
| ⏳ à relire | វិធីគណនាថ្លៃដើម | Costing Method | stock_account |
| ⏳ à relire | កាលបរិច្ឆេទដែលការចុះទិន្នានុប្បវត្តិគណនេយ្យនឹងត្រូវបង្កើត ក្នុងករណីវាយតម្លៃស្តុកដោយស្វ័យប្រវត្តិ។ ប្រសិនបើទទេ នឹងប្រើកាលបរិច្ឆេទរាប់ស្តុក។ | Date at which the accounting entries will be created in case of automated inventory valuation. If empty, the inventory date will be used. | stock_account |
| ⏳ à relire | គណនីចំណាយដែលប្រើដើម្បីចាត់ថ្នាក់ឡើងវិញនូវផលិតផលដែលដកចេញពីស្តុក ហើយបញ្ជូនទៅទីតាំងនេះ | Expense account used to re-qualify products removed from stock and sent to this location | stock_account |
| ⏳ à relire | ចូលមុន ចេញមុន (FIFO) | First In First Out (FIFO) | stock_account |
| ⏳ à relire | ប្រសិនបើបានធីក ការវាយតម្លៃនឹងធ្វើដាច់ដោយឡែកតាមលេខឡូត៍/លេខស៊េរី។ | If checked, the valuation will be specific by Lot/Serial number. | stock_account |
| ⏳ à relire | គណនីខាតបង់ | Loss Account | stock_account |
| ⏳ à relire | តាមគ្រា (ពេលបិទបញ្ជី) | Periodic (at closing) | stock_account |
| ⏳ à relire | តាមគ្រា៖ ការចុះទិន្នានុប្បវត្តិគណនេយ្យត្រូវបានស្នើដោយដៃ នៅក្នុងរបាយការណ៍វាយតម្លៃស្តុក។ ជាប់ជានិច្ច៖ ការចុះទិន្នានុប្បវត្តិគណនេយ្យត្រូវបានបង្កើតដោយស្វ័យប្រវត្តិ ដើម្បីវាយតម្លៃស្តុក នៅពេលផលិតផលត្រូវបានចេញវិក្កយបត្រទិញ ឬវិក្កយបត្រលក់។ | Periodic: The accounting entries are suggested manually in the inventory valuation report. Perpetual: An accounting entry is automatically created to value the inventory when a product is billed or invoiced. | stock_account |
| ⏳ à relire | ជាប់ជានិច្ច (ពេលចេញវិក្កយបត្រ) | Perpetual (at invoicing) | stock_account |
| ⏳ à relire | បរិមាណនៅសល់ | Remaining Quantity | stock_account |
| ⏳ à relire | តម្លៃនៅសល់ | Remaining Value | stock_account |
| ⏳ à relire | តម្លៃស្តង់ដារ៖ ផលិតផលត្រូវបានវាយតម្លៃតាមថ្លៃដើមស្តង់ដារ ដែលបានកំណត់លើផលិតផល។ ថ្លៃដើមមធ្យម (AVCO)៖ ផលិតផលត្រូវបានវាយតម្លៃតាមថ្លៃដើមមធ្យមភាគទម្ងន់។ ចូលមុន ចេញមុន (FIFO)៖ ផលិតផលត្រូវបានវាយតម្លៃដោយសន្មតថា ផលិតផលដែលចូលក្រុមហ៊ុនមុនគេ នឹងចេញមុនគេ។ | Standard Price: The products are valued at their standard cost defined on the product. Average Cost (AVCO): The products are valued at weighted average cost. First In First Out (FIFO): The products are valued supposing those that enter the company first will also leave it first. | stock_account |
| ⏳ à relire | គណនីវាយតម្លៃស្តុក | Stock Valuation Account | stock_account |
| ⏳ à relire | តម្លៃបច្ចុប្បន្ននៃចលនាស្តុក។ វាស្មើសូន្យ ប្រសិនបើចលនាស្តុកមិនត្រូវបានវាយតម្លៃ។ | The current value of the move. It's zero if the move is not valued. | stock_account |
| ⏳ à relire | តម្លៃសរុប | Total Value | stock_account |
| ⏳ à relire | តម្លៃដើមក្នុងមួយឯកតា | Unit Cost | stock_account |
| ⏳ à relire | ការវាយតម្លៃតាមឡូត៍/លេខស៊េរី | Valuation by Lot/Serial | stock_account |
| ⏳ à relire | តម្លៃរបស់ឡូត៍ (គណនាដោយស្វ័យប្រវត្តិតាម AVCO)។ ប្រើដើម្បីវាយតម្លៃផលិតផល នៅពេលមិនដឹងថ្លៃទិញ (ឧ. ការកែតម្រូវស្តុក)។ ប្រើដើម្បីគណនាប្រាក់ចំណេញដុលលើការបញ្ជាលក់។ | Value of the lot (automatically computed in AVCO). Used to value the product when the purchase cost is not known (e.g. inventory adjustment). Used to compute margins on sale orders. | stock_account |
| ⏳ à relire | បន្ថែមឯកតារង្វាស់ថ្មី | Add a new unit of measure | uom |
| ⏳ à relire | មាន | Contains | uom |
| ⏳ à relire | ឯកតានេះធំជាង ឬតូចជាងប៉ុន្មាន បើធៀបនឹងឯកតារង្វាស់យោងរបស់វា | How much bigger or smaller this unit is compared to the reference UoM for this unit | uom |
| ⏳ à relire | ឯកតាយោង | Reference Unit | uom |
| ⏳ à relire | ស្វែងរកឯកតារង្វាស់ | Search UOM | uom |
| ⏳ à relire | # កម្មវិធីកែកូដ | # Code editor | web |
| ⏳ à relire | %s កំណត់ត្រា | %s records | web |
| ⏳ à relire | '%s' មិនមែនជាកាលបរិច្ឆេទ ឬកាលបរិច្ឆេទ និងម៉ោងត្រឹមត្រូវទេ | '%s' is not a correct date or datetime | web |
| ⏳ à relire | (កំណែ Community) | (Community Edition) | web |
| ⏳ à relire | (គ្មានលទ្ធផល) | (no result) | web |
| ⏳ à relire | (គ្មានអត្ថបទ) | (no string) | web |
| ⏳ à relire | + បន្ថែម %s | + Add %s | web |
| ⏳ à relire | + គ្រាប់ចុច | + KEY | web |
| ⏳ à relire | 1 កំណត់ត្រា | 1 record | web |
| ⏳ à relire | ត្រូវដាក់ឈ្មោះឱ្យតម្រងចំណូលចិត្តរបស់អ្នក។ | A name for your favorite filter is required. | web |
| ⏳ à relire | ត្រូវដាក់ឈ្មោះឱ្យសកម្មភាពថ្មីរបស់អ្នក។ | A name for your new action is required. | web |
| ⏳ à relire | ផ្ទាំងលោតឡើងមួយត្រូវបានរារាំង។ អ្នកប្រហែលជាត្រូវប្ដូរការកំណត់កម្មវិធីរុករករបស់អ្នក ដើម្បីអនុញ្ញាតផ្ទាំងលោតឡើងសម្រាប់ទំព័រនេះ។ | A popup window has been blocked. You may need to change your browser settings to allow popup windows for this page. | web |
| ⏳ à relire | កន្ទុយឯកសារដែលអនុញ្ញាត | Accepted file extensions | web |
| ⏳ à relire | កំហុសសិទ្ធិចូលប្រើ | Access Error | web |
| ⏳ à relire | ចូលប្រើកម្មវិធី Enterprise ទាំងអស់ | Access to all Enterprise Apps | web |
| ⏳ à relire | ID សកម្មភាព៖ | Action ID: | web |
| ⏳ à relire | ម៉ឺនុយសកម្មភាព | Actions menu | web |
| ⏳ à relire | បើករបៀបអ្នកអភិវឌ្ឍន៍ | Activate the developer mode | web |
| ⏳ à relire | បើករបៀបអ្នកអភិវឌ្ឍន៍ (ជាមួយ assets) | Activate the developer mode (with assets) | web |
| ⏳ à relire | បើករបៀបអ្នកអភិវឌ្ឍន៍ (ជាមួយ assets សាកល្បង) | Activate the developer mode (with tests assets) | web |
| ⏳ à relire | បន្ថែម %s | Add %s | web |
| ⏳ à relire | បន្ថែមរូបថត | Add Photo | web |
| ⏳ à relire | បន្ថែមតម្រងផ្ទាល់ខ្លួន | Add a custom filter | web |
| ⏳ à relire | បន្ថែមជួរឈរ | Add column | web |
| ⏳ à relire | បន្ថែមទៅចំណូលចិត្ត | Add to Favorites | web |
| ⏳ à relire | បន្ថែម៖ %s | Add: %s | web |
| ⏳ à relire | សូមកែតម្រងរបស់អ្នក ឬបង្កើតកំណត់ត្រាថ្មី។ | Adjust your filters or create a new record. | web |
| ⏳ à relire | កម្មវិធីទាំងអស់ | All Apps | web |
| ⏳ à relire | ប្រភេទ MIME ឯកសារដែលអនុញ្ញាត | Allowed file mimetype | web |
| ⏳ à relire | អត្ថបទជំនួស | Alternative text | web |
| ⏳ à relire | ជាចន្លោះជានិច្ច | Always range | web |
| ⏳ à relire | ក្នុងចំណោមកំណត់ត្រា %(total)s ដែលបានជ្រើសរើស មាន %(valid_count)s ដែលអាចធ្វើបច្ចុប្បន្នភាពនេះបាន។ | Among the %(total)s selected records, %(valid_count)s are valid for this update. | web |
| ⏳ à relire | មានសកម្មភាពដែលមានឈ្មោះដូចគ្នារួចហើយ។ | An action with the same name already exists. | web |
| ⏳ à relire | និងច្រើនទៀត | And more | web |
| ⏳ à relire | តើអ្នកពិតជាចង់ទុកកំណត់ត្រាដែលបានជ្រើសរើសទាំងអស់ក្នុងបណ្ណសារមែនទេ? | Are you sure that you want to archive all the selected records? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់ទុកកំណត់ត្រានេះក្នុងបណ្ណសារមែនទេ? | Are you sure that you want to archive this record? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់ចម្លងកំណត់ត្រាដែលបានជ្រើសរើសទាំងអស់មែនទេ? | Are you sure that you want to duplicate all the selected records? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់ដកសកម្មភាពបង្កប់នេះចេញមែនទេ? | Are you sure that you want to remove this embedded action? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបកំណត់ត្រាដែលបានជ្រើសរើសចំនួន %(nbSelected)s មែនទេ? | Are you sure you want to delete the %(nbSelected)s selected records? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបកំណត់ត្រាដែលបានជ្រើសរើសមែនទេ? | Are you sure you want to delete the selected record? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបជួរឈរនេះមែនទេ? | Are you sure you want to delete this column? | web |
| ⏳ à relire | តើអ្នកពិតជាចង់ធ្វើបច្ចុប្បន្នភាពកំណត់ត្រាចំនួន %(count)s មែនទេ? | Are you sure you want to update %(count)s records? | web |
| ⏳ à relire | ព្រួញ | Arrow | web |
| ⏳ à relire | រូបព្រួញ | Arrow icon | web |
| ⏳ à relire | លំដាប់ឡើង | Ascending | web |
| ⏳ à relire | ភ្ជាប់ | Attach | web |
| ⏳ à relire | រូបភាពឯកសារភ្ជាប់ | Attachment Image | web |
| ⏳ à relire | រក្សាទុកស្វ័យប្រវត្តិ | Autosave | web |
| ⏳ à relire | វាលដែលមាន | Available fields | web |
| ⏳ à relire | ត្រឡប់ទៅ “%s” | Back to “%s” | web |
| ⏳ à relire | ត្រឡប់ទៅទម្រង់ “%s” | Back to “%s” form | web |
| ⏳ à relire | ពណ៌ផ្ទៃខាងក្រោយ | Background color | web |
| ⏳ à relire | ផ្លាកសញ្ញា | Badge | web |
| ⏳ à relire | ផ្លាកសញ្ញា | Badges | web |
| ⏳ à relire | ផ្លាកសញ្ញាសម្រាប់ការជ្រើសរើសដែលមានតម្រង | Badges for Selection With Filter | web |
| ⏳ à relire | គំនូសតាងរបារ | Bar Chart | web |
| ⏳ à relire | មិនអាចដំណើរការម៉ាស៊ីនស្កេនបាកូដតាមកាមេរ៉ាបានត្រឹមត្រូវទេ។ | Barcode Video Scanner could not be mounted properly. | web |
| ⏳ à relire | រូបតំណាងបាទ/ទេ | Boolean Icon | web |
| ⏳ à relire | វាលបាទ/ទេ នៃម៉ូដែលដែលប្រើក្នុងទំនាក់ទំនង ដែលបញ្ជាក់ថាតើស្ថានភាពត្រូវបានបត់ ឬអត់។ | Boolean field from the model used in the relation, which indicates whether the state is folded or not. | web |
| ⏳ à relire | ឈ្មោះ class Bootstrap ដើម្បីប្ដូររចនាបថរបារវឌ្ឍនភាព នៅពេលតម្លៃលើសតម្លៃអតិបរមា | Bootstrap classname to customize the style of the progress bar when the maximum value is exceeded | web |
| ⏳ à relire | ធានាការជួសជុលកំហុស | Bugfixes guarantee | web |
| ⏳ à relire | ប៊ូតុង | Button | web |
| ⏳ à relire | ប្រភេទប៊ូតុង៖ | Button Type: | web |
| ⏳ à relire | បៃ | Bytes | web |
| ⏳ à relire | បៃ/Kb/Mb/Gb/Tb/Pb/Eb/Zb/Yb | Bytes/Kb/Mb/Gb/Tb/Pb/Eb/Zb/Yb | web |
| ⏳ à relire | សម្អាតទាំងអស់ | CLEAR ALL | web |
| ⏳ à relire | ហៅទូរសព្ទ | Call | web |
| ⏳ à relire | អាចបង្កើត | Can create | web |
| ⏳ à relire | អាចកែតម្លៃអតិបរមា | Can edit max value | web |
| ⏳ à relire | អាចកែតម្លៃ | Can edit value | web |
| ⏳ à relire | ប្ដូរតម្លៃលំនាំដើម៖ | Change default: | web |
| ⏳ à relire | ប្ដូរក្រាហ្វ | Change graph | web |
| ⏳ à relire | សូមពិនិត្យការអនុញ្ញាតរបស់កម្មវិធីរុករក | Check your browser permissions | web |
| ⏳ à relire | ប្រអប់ធីក | Checkbox | web |
| ⏳ à relire | ប្រអប់ធីក | Checkboxes | web |
| ⏳ à relire | ជ្រើសរើសឯកសារ | Choose File | web |
| ⏳ à relire | ជ្រើសរើសអ្នកប្រើ | Choose a user | web |
| ⏳ à relire | ជ្រើសរើសកម្រិតលម្អិតអតិបរមា (ថ្ងៃ ខែ ...) ដែលអ្នកចង់បានក្នុងផ្ទាំងជ្រើសរើសកាលបរិច្ឆេទ និងម៉ោង។ | Choose which maximal precision (days, months, ...) you want in the datetime picker. | web |
| ⏳ à relire | ជ្រើសរើសកម្រិតលម្អិតអប្បបរមា (ថ្ងៃ ខែ ...) ដែលអ្នកចង់បានក្នុងផ្ទាំងជ្រើសរើសកាលបរិច្ឆេទ និងម៉ោង។ | Choose which minimal precision (days, months, ...) you want in the datetime picker. | web |
| ⏳ à relire | ថ្នាក់ CSS | Classes | web |
| ⏳ à relire | សម្អាតទាំងអស់ | Clear All | web |
| ⏳ à relire | ចុចដើម្បីជ្រើសរើស | Click to select | web |
| ⏳ à relire | អាចចុចបាន | Clickable | web |
| ⏳ à relire | បិទ (Esc) | Close (Esc) | web |
| ⏳ à relire | បិទម៉ឺនុយ | Close menu | web |
| ⏳ à relire | ផ្ទាំងជ្រើសពណ៌ | Color Picker | web |
| ⏳ à relire | វាលពណ៌ | Color field | web |
| ⏳ à relire | ជួរឈរមិនបង្ហាញ៖ | Column invisible: | web |
| ⏳ à relire | បាត់ការតភ្ជាប់។ កំពុងព្យាយាមតភ្ជាប់ឡើងវិញ... | Connection lost. Trying to reconnect... | web |
| ⏳ à relire | ការតភ្ជាប់បានស្ដារឡើងវិញ។ អ្នកបានភ្ជាប់អ៊ីនធឺណិតវិញហើយ។ | Connection restored. You are back online. | web |
| ⏳ à relire | ស្ថិតិទំនាក់ទំនង | Contact Statistics | web |
| ⏳ à relire | បរិបទ៖ | Context: | web |
| ⏳ à relire | កំណត់ចំនួននាទីក្នុងការជ្រើសរើសម៉ោង។ ឧ. កំណត់ 15 ដើម្បីជ្រើសរើសរៀងរាល់ 15 នាទី។ | Control the number of minutes in the time selection. E.g. set it to 15 to work in quarters. | web |
| ⏳ à relire | បម្លែងទៅជា webp | Convert to webp | web |
| ⏳ à relire | បានចម្លង | Copied | web |
| ⏳ à relire | ចម្លងអត្ថបទទៅក្ដារតម្បៀតខ្ទាស់ | Copy Text to Clipboard | web |
| ⏳ à relire | ចម្លង URL ទៅក្ដារតម្បៀតខ្ទាស់ | Copy URL to Clipboard | web |
| ⏳ à relire | រក្សាសិទ្ធិ © 2004 | Copyright © 2004 | web |
| ⏳ à relire | មិនអាចបង្ហាញ PDF ដែលបានជ្រើសរើសបានទេ | Could not display the selected pdf | web |
| ⏳ à relire | មិនអាចបង្ហាញតារាងទិន្នន័យដែលបានជ្រើសរើសបានទេ | Could not display the selected spreadsheet | web |
| ⏳ à relire | មិនអាចកំណត់រូបភាពគម្របបានទេ៖ វាលមិនត្រឹមត្រូវ ("%s") ត្រូវបានផ្ដល់ក្នុងទិដ្ឋភាព។ | Could not set the cover image: incorrect field ("%s") is provided in the view. | web |
| ⏳ à relire | មិនអាចចាប់ផ្ដើមស្កេនបានទេ។ %(message)s | Could not start scanning. %(message)s | web |
| ⏳ à relire | បង្កើត "%s" | Create "%s" | web |
| ⏳ à relire | បង្កើត និងកែប្រែ... | Create and edit... | web |
| ⏳ à relire | បង្កើត... | Create... | web |
| ⏳ à relire | បូកបន្ត | Cumulative | web |
| ⏳ à relire | វាលតម្លៃបច្ចុប្បន្ន | Current value field | web |
| ⏳ à relire | %s ផ្ទាល់ខ្លួន | Custom %s | web |
| ⏳ à relire | សកម្មភាពបង្កប់ផ្ទាល់ខ្លួន | Custom Embedded Action | web |
| ⏳ à relire | តម្រងផ្ទាល់ខ្លួន | Custom Filter | web |
| ⏳ à relire | តម្រងផ្ទាល់ខ្លួន... | Custom Filter... | web |
| ⏳ à relire | ក្រុមផ្ទាល់ខ្លួន | Custom Group | web |
| ⏳ à relire | មូលដ្ឋានទិន្នន័យ | Database | web |
| ⏳ à relire | កាលបរិច្ឆេទ និងម៉ោង | Date & Time | web |
| ⏳ à relire | ទម្រង់កាលបរិច្ឆេទ | Date Format | web |
| ⏳ à relire | ចន្លោះកាលបរិច្ឆេទ | Date Range | web |
| ⏳ à relire | បិទរបៀបអ្នកអភិវឌ្ឍន៍ | Deactivate the developer mode | web |
| ⏳ à relire | ទសវត្សរ៍ | Decades | web |
| ⏳ à relire | ខ្ទង់ទសភាគ | Decimals | web |
| ⏳ à relire | តម្រងលំនាំដើម | Default filter | web |
| ⏳ à relire | លំនាំដើម៖ | Default: | web |
| ⏳ à relire | កំណត់ចំនួនតួអក្សរអប្បបរមាដើម្បីចាប់ផ្ដើមស្វែងរក។ បើមិនកំណត់ទេ ការស្វែងរកនឹងចាប់ផ្ដើមនៅពេលចុចលើវាល។ | Defines the minimum number of characters to perform the search. If not set, the search is performed on focus. | web |
| ⏳ à relire | ពន្យារពេលបង្ហាញរូបភាពពង្រីក គិតជាមិល្លីវិនាទី | Delay the apparition of the zoomed image with a value in milliseconds | web |
| ⏳ à relire | លុបធាតុ | Delete item | web |
| ⏳ à relire | លុបជួរ | Delete row | web |
| ⏳ à relire | លំដាប់ចុះ | Descending | web |
| ⏳ à relire | ឧបករណ៍អ្នកអភិវឌ្ឍន៍ | Developer Tools | web |
| ⏳ à relire | ខ្ទង់ | Digits | web |
| ⏳ à relire | បិទជម្រើស 'បង្កើត និងកែប្រែ' | Disable 'Create and Edit' option | web |
| ⏳ à relire | បិទជម្រើស 'បង្កើត' | Disable 'Create' option | web |
| ⏳ à relire | បិទការបង្កើត | Disable creation | web |
| ⏳ à relire | បិទការបើក | Disable opening | web |
| ⏳ à relire | បិទរបៀបអានតែប៉ុណ្ណោះ | Disable readonly | web |
| ⏳ à relire | ត្រូវបានបិទ ដោយសារការកំណត់មិនត្រឹមត្រូវ | Disabled due to invalid configuration | web |
| ⏳ à relire | បោះបង់ការផ្លាស់ប្ដូរទាំងអស់ | Discard all changes | web |
| ⏳ à relire | បោះបង់ការផ្លាស់ប្ដូរ | Discard changes | web |
| ⏳ à relire | បង្ហាញផ្ដេក | Display horizontally | web |
| ⏳ à relire | បង្ហាញវិនាទី | Display seconds | web |
| ⏳ à relire | បង្ហាញរូបសញ្ញាព្រមាន ប្រសិនបើកាលបរិច្ឆេទដែលបញ្ចូលស្ថិតនៅពេលអនាគត។ | Displays a warning icon if the input dates are in the future. | web |
| ⏳ à relire | បង្ហាញ ឬលាក់វិនាទីក្នុងតម្លៃកាលបរិច្ឆេទ និងម៉ោង។ មានឥទ្ធិពលតែលើទម្រង់កាលបរិច្ឆេទ និងម៉ោងសម្រាប់អានប៉ុណ្ណោះ។ | Displays or hides the seconds in the datetime value. Affect only the readable datetime format. | web |
| ⏳ à relire | បង្ហាញ ឬលាក់ម៉ោងក្នុងតម្លៃកាលបរិច្ឆេទ និងម៉ោង។ | Displays or hides the time in the datetime value. | web |
| ⏳ à relire | បង្ហាញកាលបរិច្ឆេទជា 31/01/%(year)s ឬជា Jan 31, %(year)s | Displays the date either in 31/01/%(year)s or in Jan 31, %(year)s | web |
| ⏳ à relire | បង្ហាញតម្លៃនៃវាលដែលបានជ្រើសរើសជាអត្ថបទណែនាំ។ ប្រសិនបើវាលដែលបានជ្រើសរើសទទេ អត្ថបទណែនាំថេរ (placeholder) នឹងត្រូវបង្ហាញជំនួសវិញ។ | Displays the value of the selected field as a textual hint. If the selected field is empty, the static placeholder attribute is displayed instead. | web |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបគំរូនាំចេញនេះមែនទេ? | Do you really want to delete this export template? | web |
| ⏳ à relire | ដែន | Domain | web |
| ⏳ à relire | ដែនមិនត្រឹមត្រូវ។ សូមកែវា | Domain is invalid. Please correct it | web |
| ⏳ à relire | ដែន៖ | Domain: | web |
| ⏳ à relire | សូមកុំទាន់ចាកចេញ | Don't leave yet, | web |
| ⏳ à relire | ទាញយក (vCard) | Download (vCard) | web |
| ⏳ à relire | ទាញយក xlsx | Download xlsx | web |
| ⏳ à relire | អូសឯកសារមកទីនេះ | Drag Files Here | web |
| ⏳ à relire | ម៉ឺនុយទម្លាក់ចុះ | Dropdown menu | web |
| ⏳ à relire | អត្ថបទណែនាំថាមវន្ត | Dynamic Placeholder | web |
| ⏳ à relire | អត្ថបទណែនាំថាមវន្ត | Dynamic placeholder | web |
| ⏳ à relire | កាលបរិច្ឆេទដំបូងបំផុតដែលទទួលយក | Earliest accepted date | web |
| ⏳ à relire | កែប្រែលក្ខខណ្ឌ | Edit Condition | web |
| ⏳ à relire | កែប្រែលក្ខណៈសម្បត្តិ | Edit Properties | web |
| ⏳ à relire | កែប្រែចំណូលចិត្ត | Edit favorite | web |
| ⏳ à relire | កែប្រែ៖ %s | Edit: %s | web |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលទទេ | Empty email address | web |
| ⏳ à relire | អនុញ្ញាតការចុះបន្ទាត់ | Enable line breaks | web |
| ⏳ à relire | បើកការពង្រីក | Enable zoom | web |
| ⏳ à relire | វាលកាលបរិច្ឆេទបញ្ចប់ | End date field | web |
| ⏳ à relire | បញ្ចូលតម្លៃលំនាំដើម | Enter a default value | web |
| ⏳ à relire | បញ្ចូលអ៊ីមែល | Enter an email | web |
| ⏳ à relire | ពង្រីកទាំងអស់ | Expand all | web |
| ⏳ à relire | នាំចេញ | Export | web |
| ⏳ à relire | នាំចេញទាំងអស់ | Export All | web |
| ⏳ à relire | ទម្រង់នាំចេញ៖ | Export Format: | web |
| ⏳ à relire | កន្សោមមិនត្រឹមត្រូវ។ សូមកែវា | Expression is invalid. Please correct it | web |
| ⏳ à relire | ID ខាងក្រៅ | External ID | web |
| ⏳ à relire | មេគុណ | Factor | web |
| ⏳ à relire | មិនអាចវាយតម្លៃបរិបទបានទេ៖ %(context)s។ | Failed to evaluate the context: %(context)s. | web |
| ⏳ à relire | ផ្ទាំងជ្រើសរើសវាល | Field Selector | web |
| ⏳ à relire | មិនគាំទ្រលក្ខណៈសម្បត្តិវាលទេ | Field properties not supported | web |
| ⏳ à relire | វាលដែលផ្ទុកតម្លៃអតិបរមានៃរបារវឌ្ឍនភាព។ ប្រសិនបើកំណត់ វានឹងបង្ហាញនៅជាប់របារវឌ្ឍនភាព (ឧ. 10 / 200)។ | Field that holds the maximum value of the progress bar. If set, will be displayed next to the progress bar (e.g. 10 / 200). | web |
| ⏳ à relire | វាល៖ | Field: | web |
| ⏳ à relire | វាលដែលត្រូវនាំចេញ | Fields to export | web |
| ⏳ à relire | តម្រង | Filters | web |
| ⏳ à relire | ប្ដូរអ័ក្ស | Flip axis | web |
| ⏳ à relire | ចំនួនទសភាគ | Float | web |
| ⏳ à relire | វាលបត់ | Fold field | web |
| ⏳ à relire | តាមទំនាក់ទំនង | Follow relations | web |
| ⏳ à relire | ដើម្បីឱ្យត្រូវគ្នាជាមួយ Excel មិនអាចនាំចេញទិន្នន័យបានទេ ប្រសិនបើមានជួរឈរលើសពី 16384។ គន្លឹះ៖ សាកល្បងប្ដូរអ័ក្ស ចម្រាញ់តម្រងបន្ថែម ឬកាត់បន្ថយចំនួនរង្វាស់។ | For Excel compatibility, data cannot be exported if there are more than 16384 columns. Tip: try to flip axis, filter further or reduce the number of measures. | web |
| ⏳ à relire | ឧទាហរណ៍ ប្រសិនបើតម្លៃគឺ "1" ហើយអ្នកបញ្ចូល "+=2" វានឹងត្រូវធ្វើបច្ចុប្បន្នភាពទៅជា "3"។ | For example, if the value is "1" and you enter "+=2", it will be updated to "3". | web |
| ⏳ à relire | ធ្វើទ្រង់ទ្រាយលេខ | Format number | web |
| ⏳ à relire | ធ្វើទ្រង់ទ្រាយតម្លៃតាមការកំណត់ភាសារបស់អ្នក - ឧ. សញ្ញាបំបែកខ្ទង់ពាន់ ការបង្គត់ ។ល។ | Format the value according to your language setup - e.g. thousand separators, rounding, etc. | web |
| ⏳ à relire | សុក្រ | Fri | web |
| ⏳ à relire | ពីស្ថានីយ Kiosk របស់អ្នក សូមបើក URL នេះ៖ | From your Kiosk, open this URL: | web |
| ⏳ à relire | មានអាជ្ញាប័ណ្ណ GNU LGPL | GNU LGPL Licensed | web |
| ⏳ à relire | ទទួលបានមុខងារនេះ និងច្រើនទៀតជាមួយ Odoo Enterprise! | Get this feature and much more with Odoo Enterprise! | web |
| ⏳ à relire | ទៅកាន់ URL | Go to URL | web |
| ⏳ à relire | កម្មវិធីមើល Google Slide | Google Slide Viewer | web |
| ⏳ à relire | ដៃអូស | Handle | web |
| ⏳ à relire | សូមប្រុងប្រយ័ត្ន! ការផ្លាស់ប្ដូរថ្មីៗរបស់អ្នកធំពេក មិនអាចរក្សាទុកដោយស្វ័យប្រវត្តិបានទេ។ សូមចុចប៊ូតុង %(upload_icon)s ឥឡូវនេះ ដើម្បីធានាថាការងាររបស់អ្នកត្រូវបានរក្សាទុក មុនពេលអ្នកចាកចេញពីផ្ទាំងនេះ។ | Heads up! Your recent changes are too large to save automatically. Please click the %(upload_icon)s button now to ensure your work is saved before you exit this tab. | web |
| ⏳ à relire | លាក់ក្នុង Kanban | Hide in Kanban | web |
| ⏳ à relire | លាក់ស្លាកអក្សរ | Hide label | web |
| ⏳ à relire | លាក់ម៉ូដែល | Hide model | web |
| ⏳ à relire | លាក់និមិត្តសញ្ញា | Hide symbol | web |
| ⏳ à relire | លាក់ព័ត៌មានលម្អិតបច្ចេកទេស | Hide technical details | web |
| ⏳ à relire | លាក់លេខសូន្យខាងចុង | Hide trailing zeros | web |
| ⏳ à relire | លាក់តម្លៃ | Hide value | web |
| ⏳ à relire | លាក់លេខសូន្យនៅខាងស្ដាំខ្ទង់ចុងក្រោយដែលមិនមែនសូន្យ ឧ. 1.20 ក្លាយជា 1.2 | Hide zeros to the right of the last non-zero digit, e.g. 1.20 becomes 1.2 | web |
| ⏳ à relire | ម៉ឺនុយដើម | Home Menu | web |
| ⏳ à relire | ខ្ញុំចង់ធ្វើបច្ចុប្បន្នភាពទិន្នន័យ (នាំចេញដែលអាចនាំចូលវិញបាន) | I want to update data (import-compatible export) | web |
| ⏳ à relire | កាលបរិច្ឆេទទម្រង់ ISO (ឧ. "2018-12-31") ឬ "%s"។ | ISO-formatted date (e.g. "2018-12-31") or "%s". | web |
| ⏳ à relire | ប្រសិនបើ True URL នឹងត្រូវប្រើដូចដើម ដោយមិនបន្ថែមបុព្វបទណាមួយទេ។ | If True, the url will be used as it is, without any prefix added to it. | web |
| ⏳ à relire | ប្រសិនបើធីក ការចុចលើស្លាកនឹងបើកទម្រង់ដែលអនុញ្ញាតឱ្យកែប្រែវាដោយផ្ទាល់។ សូមចំណាំថា ប្រសិនបើវាលពណ៌ក៏ត្រូវបានកំណត់ដែរ ការកែប្រែស្លាកនឹងមានអាទិភាព។ ដូច្នេះ ផ្ទាំងជ្រើសពណ៌នឹងមិនបង្ហាញនៅពេលចុចលើស្លាកទេ។ | If checked, clicking on the tag will open the form that allows to directly edit it. Note that if a color field is also set, the tag edition will prevail. So, the color picker will not be displayed on click on the tag. | web |
| ⏳ à relire | ប្រសិនបើធីក ប្រអប់ធីកនឹងបង្ហាញជាជួរឈរ។ បើមិនដូច្នោះទេ វានឹងបង្ហាញជាជួរដេក។ | If checked, the checkboxes will be displayed in a column. Otherwise, they will be inlined. | web |
| ⏳ à relire | ប្រសិនបើធីក កំណត់ត្រានឹងត្រូវរក្សាទុកភ្លាមៗ នៅពេលវាលត្រូវបានកែប្រែ។ | If checked, the record will be saved immediately when the field is modified. | web |
| ⏳ à relire | ប្រសិនបើធីក អ្នកប្រើនឹងមិនអាចបង្កើតកំណត់ត្រាពីអត្ថបទដែលវាយបញ្ចូលបានទេ ប៉ុន្តែនៅតែអាចបង្កើតកំណត់ត្រាតាមរយៈទម្រង់ក្នុងផ្ទាំងលោតឡើងបាន។ | If checked, users will not be able to create records based on the text input; they will still be able to create records via a popup form. | web |
| ⏳ à relire | ប្រសិនបើធីក អ្នកប្រើនឹងមិនអាចបង្កើតកំណត់ត្រាតាមរយៈទម្រង់ក្នុងផ្ទាំងលោតឡើងបានទេ ប៉ុន្តែនៅតែអាចបង្កើតកំណត់ត្រាពីអត្ថបទដែលវាយបញ្ចូលបាន។ | If checked, users will not be able to create records based through a popup form; they will still be able to create records based on the text input. | web |
| ⏳ à relire | ប្រសិនបើធីក អ្នកប្រើនឹងមិនអាចបង្កើតកំណត់ត្រាតាមរយៈបញ្ជីបំពេញស្វ័យប្រវត្តិបានទាល់តែសោះ។ | If checked, users won't be able to create records through the autocomplete dropdown at all. | web |
| ⏳ à relire | ID កំណត់ត្រាដែលមិនអាចចូលប្រើ ឬបាត់៖ %s | Inaccessible/missing record ID: %s | web |
| ⏳ à relire | រួមទាំងទិន្នន័យក្នុងបណ្ណសារ | Include archived | web |
| ⏳ à relire | បញ្ចូល | Insert | web |
| ⏳ à relire | បញ្ចូលវាល | Insert Field | web |
| ⏳ à relire | ដំឡើង %s | Install %s | web |
| ⏳ à relire | ចំនួនគត់ | Integer | web |
| ⏳ à relire | ឈ្មោះបង្ហាញមិនត្រឹមត្រូវ | Invalid Display Name | web |
| ⏳ à relire | ទិន្នន័យមិនត្រឹមត្រូវ | Invalid data | web |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលមិនត្រឹមត្រូវ៖ %(address)s | Invalid email address: %(address)s | web |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលមិនត្រឹមត្រូវ៖ %(addresses)s | Invalid email addresses: %(addresses)s | web |
| ⏳ à relire | អាសយដ្ឋានអ៊ីមែលមិនត្រឹមត្រូវ៖ %(two_addresses)s | Invalid email addresses: %(two_addresses)s | web |
| ⏳ à relire | ខ្សែវាលមិនត្រឹមត្រូវ | Invalid field chain | web |
| ⏳ à relire | វាលមិនត្រឹមត្រូវ | Invalid fields | web |
| ⏳ à relire | ចន្លោះម៉ោងមិនត្រឹមត្រូវ | Invalid time range | web |
| ⏳ à relire | មិនបង្ហាញ៖ | Invisible: | web |
| ⏳ à relire | អញ្ជើញ | Invite | web |
| ⏳ à relire | អញ្ជើញអ្នកប្រើថ្មី | Invite New Users | web |
| ⏳ à relire | កំពុងអញ្ជើញ... | Inviting... | web |
| ⏳ à relire | ជាផ្លូវគេហទំព័រ | Is a website path | web |
| ⏳ à relire | ហាក់ដូចជារកមិនឃើញកំណត់ត្រាដែលមាន ID %s ទេ។ ប្រហែលជាកំណត់ត្រាទាំងនោះត្រូវបានលុបហើយ។ | It seems the records with IDs %s cannot be found. They might have been deleted. | web |
| ⏳ à relire | ឧទាហរណ៍ Kanban | Kanban Examples | web |
| ⏳ à relire | Kanban៖ គ្មានសកម្មភាពសម្រាប់ប្រភេទ៖ %(type)s | Kanban: no action for type: %(type)s | web |
| ⏳ à relire | ការជ្រើសរើសជាស្លាកអក្សរ | Label Selection | web |
| ⏳ à relire | វាលស្លាកអក្សរ | Label field | web |
| ⏳ à relire | ស្លាកអក្សរ៖ | Label: | web |
| ⏳ à relire | ខ្វះគំនិត? | Lack of inspiration? | web |
| ⏳ à relire | ធំ | Large | web |
| ⏳ à relire | កាលបរិច្ឆេទចុងក្រោយបំផុតដែលទទួលយក | Latest accepted date | web |
| ⏳ à relire | គំនូសតាងខ្សែ | Line Chart | web |
| ⏳ à relire | ផ្ទុកទិន្នន័យសាកល្បង | Load demo data | web |
| ⏳ à relire | ផ្ទុកទាំងអស់ទោះយ៉ាងណាក៏ដោយ។ | Load everything anyway. | web |
| ⏳ à relire | កំពុងផ្ទុក | Loading | web |
| ⏳ à relire | ចូលគណនីជា superuser | Log in as superuser | web |
| ⏳ à relire | សកម្មភាពចម្បង | Main actions | web |
| ⏳ à relire | ធ្វើឱ្យសកម្មភាពបង្កប់នេះអាចប្រើបានសម្រាប់អ្នកប្រើផ្សេងទៀត | Make this embedded action available to other users | web |
| ⏳ à relire | គ្រប់គ្រងមូលដ្ឋានទិន្នន័យ | Manage Databases | web |
| ⏳ à relire | តម្លៃអតិបរមា | Max value | web |
| ⏳ à relire | វាលតម្លៃអតិបរមា | Max value field | web |
| ⏳ à relire | អតិបរមា៖ %(max)s | Max: %(max)s | web |
| ⏳ à relire | កម្រិតលម្អិតអតិបរមា | Maximal precision | web |
| ⏳ à relire | ប្រហែលជាអ្នកគួរផ្ទុកកម្មវិធីឡើងវិញដោយចុច F5... | Maybe you should consider reloading the application by pressing F5... | web |
| ⏳ à relire | រង្វាស់ | Measures | web |
| ⏳ à relire | មធ្យម | Medium | web |
| ⏳ à relire | ប្រធានបទកិច្ចប្រជុំ | Meeting Subject | web |
| ⏳ à relire | ម៉ឺនុយ | Menu | web |
| ⏳ à relire | វិធីសាស្ត្រ៖ | Method: | web |
| ⏳ à relire | កម្រិតលម្អិតអប្បបរមា | Minimal precision | web |
| ⏳ à relire | ចំនួនខ្ទង់អប្បបរមា | Minimum Digits | web |
| ⏳ à relire | ចំណងជើងពេលមិនត្រូវគ្នា | Mismatch title | web |
| ⏳ à relire | បាត់សកម្មភាព | Missing Action | web |
| ⏳ à relire | បាត់កំណត់ត្រា | Missing Record | web |
| ⏳ à relire | ខ្វះវាលដែលត្រូវបំពេញ | Missing required fields | web |
| ⏳ à relire | គាំទ្រទូរសព្ទចល័ត | Mobile support | web |
| ⏳ à relire | វាលម៉ូដែល | Model field | web |
| ⏳ à relire | វាលម៉ូដែល៖ | Model field: | web |
| ⏳ à relire | ម៉ូដែល៖ | Model: | web |
| ⏳ à relire | ច័ន្ទ | Mon | web |
| ⏳ à relire | រូបិយវត្ថុ | Monetary | web |
| ⏳ à relire | ខែ | Months | web |
| ⏳ à relire | ច្រើនទៀត | More | web |
| ⏳ à relire | ម៉ឺនុយបន្ថែម | More Menu | web |
| ⏳ à relire | ផ្លាស់ទៅ %s... | Move to %s... | web |
| ⏳ à relire | ផ្លាស់ទៅ %s បន្ទាប់ | Move to next %s | web |
| ⏳ à relire | អត្ថបទច្រើនបន្ទាត់ | Multiline Text | web |
| ⏳ à relire | គណនី Odoo.com របស់ខ្ញុំ | My Odoo.com Account | web |
| ⏳ à relire | ការកំណត់ផ្ទាល់ខ្លួនរបស់ខ្ញុំ | My Preferences | web |
| ⏳ à relire | ព្រឹត្តិការណ៍ថ្មី | New Event | web |
| ⏳ à relire | រចនាថ្មី | New design | web |
| ⏳ à relire | គំរូថ្មី | New template | web |
| ⏳ à relire | ថ្មី៖ | New: | web |
| ⏳ à relire | បន្ទាប់ (ព្រួញស្ដាំ) | Next (Right-Arrow) | web |
| ⏳ à relire | សតវត្សរ៍បន្ទាប់ | Next century | web |
| ⏳ à relire | ទសវត្សរ៍បន្ទាប់ | Next decade | web |
| ⏳ à relire | ខែបន្ទាប់ | Next month | web |
| ⏳ à relire | ឆ្នាំបន្ទាប់ | Next year | web |
| ⏳ à relire | គ្មានសិទ្ធិចូលប្រើ | No Access | web |
| ⏳ à relire | គ្មានលក្ខណៈសម្បត្តិ | No Properties | web |
| ⏳ à relire | រកមិនឃើញពាក្យបញ្ជា | No command found | web |
| ⏳ à relire | គ្មានទិន្នន័យ | No data | web |
| ⏳ à relire | គ្មានទិន្នន័យសម្រាប់បង្ហាញ | No data to display | web |
| ⏳ à relire | រកមិនឃើញឧបករណ៍ទេ។ | No device can be found. | web |
| ⏳ à relire | រកមិនឃើញអ្វីដែលត្រូវគ្នាទេ។ | No match found. | web |
| ⏳ à relire | រកមិនឃើញម៉ឺនុយ | No menu found | web |
| ⏳ à relire | រកមិនឃើញកំណត់ត្រា | No record found | web |
| ⏳ à relire | គ្មានកំណត់ត្រា | No records | web |
| ⏳ à relire | គ្មានរបាយការណ៍ទេ។ | No report available. | web |
| ⏳ à relire | រកមិនឃើញលទ្ធផល | No result found | web |
| ⏳ à relire | គ្មានលទ្ធផល | No results | web |
| ⏳ à relire | រកមិនឃើញការកំណត់ | No settings found | web |
| ⏳ à relire | មិនទាន់មានដំណាក់កាលនៅឡើយទេ តោះបង្កើតខ្លះ! | No stages yet, let's create some! | web |
| ⏳ à relire | រកមិនឃើញទិដ្ឋភាពប្រភេទ '%s' ក្នុងសកម្មភាពបច្ចុប្បន្នទេ។ | No view of type '%s' could be found in the current action. | web |
| ⏳ à relire | ចំនួនឯកសារ | Number of files | web |
| ⏳ à relire | វត្ថុ៖ | Object: | web |
| ⏳ à relire | កំហុសកម្មវិធី Odoo (client) | Odoo Client Error | web |
| ⏳ à relire | កំហុស Odoo | Odoo Error | web |
| ⏳ à relire | កំហុសបណ្ដាញ Odoo | Odoo Network Error | web |
| ⏳ à relire | ការជូនដំណឹង Push របស់ Odoo ត្រូវបានរារាំង។ សូមចូលទៅការកំណត់កម្មវិធីរុករករបស់អ្នក ដើម្បីអនុញ្ញាតវា។ | Odoo Push notifications have been blocked. Go to your browser settings to allow them. | web |
| ⏳ à relire | ការព្រមាន Odoo | Odoo Warning | web |
| ⏳ à relire | Odoo ត្រូវការការអនុញ្ញាតពីអ្នកជាមុនសិន។ | Odoo needs your authorization first. | web |
| ⏳ à relire | ក្នុងចំណោមកំណត់ត្រា %(selectedRecord)s ដែលបានជ្រើសរើស មានតែ %(firstRecords)s ដំបូងប៉ុណ្ណោះដែលត្រូវបានទុកក្នុងបណ្ណសារ/យកចេញពីបណ្ណសារ។ | Of the %(selectedRecord)s selected records, only the first %(firstRecords)s have been archived/unarchived. | web |
| ⏳ à relire | អូ៎ មានបញ្ហា! | Oh snap! | web |
| ⏳ à relire | តែវាលដែលអាចស្វែងរកបាន | Only searchable | web |
| ⏳ à relire | មានតែកំណត់ត្រា %(count)s ដំបូងប៉ុណ្ណោះដែលត្រូវបានលុប (ក្នុងចំណោម %(total)s ដែលបានជ្រើសរើស) | Only the first %(count)s records have been deleted (out of %(total)s selected) | web |
| ⏳ à relire | បើកក្នុងទិដ្ឋភាពទម្រង់ | Open in form view | web |
| ⏳ à relire | បើក៖ | Open: | web |
| ⏳ à relire | បើក៖ %s | Open: %s | web |
| ⏳ à relire | រចនាបថពេលលើស | Overflow style | web |
| ⏳ à relire | កម្មវិធីមើល PDF | PDF Viewer | web |
| ⏳ à relire | ឯកសារ PDF | PDF file | web |
| ⏳ à relire | ការបែងចែកទំព័រ | Pager | web |
| ⏳ à relire | ការអញ្ជើញដែលកំពុងរង់ចាំ៖ | Pending Invitations: | web |
| ⏳ à relire | ក្រាហ្វចំណិតភាគរយ | PercentPie | web |
| ⏳ à relire | ក្រាហ្វចំណិត | Pie Chart | web |
| ⏳ à relire | ក្រាហ្វចំណិតមិនអាចលាយលេខវិជ្ជមាន និងលេខអវិជ្ជមានបានទេ។ សូមប្ដូរលក្ខខណ្ឌតម្រង ដើម្បីបង្ហាញតែលទ្ធផលវិជ្ជមាន។ | Pie chart cannot mix positive and negative numbers. Try to change your domain to only display positive results | web |
| ⏳ à relire | ការកំណត់តារាងសង្ខេប | Pivot settings | web |
| ⏳ à relire | សូមរង់ចាំបន្តិច។ | Please be patient. | web |
| ⏳ à relire | សូមបញ្ចូលឈ្មោះបញ្ជីវាលដែលត្រូវរក្សាទុក | Please enter save field list name | web |
| ⏳ à relire | សូមរក្សាទុកការផ្លាស់ប្ដូររបស់អ្នកជាមុនសិន | Please save your changes first | web |
| ⏳ à relire | សូមជ្រើសរើសវាល ដើម្បីរក្សាទុកបញ្ជីនាំចេញ... | Please select fields to save export list... | web |
| ⏳ à relire | សូមស្កេនម្ដងទៀត! | Please, scan again! | web |
| ⏳ à relire | មិនអនុញ្ញាតឱ្យកែពណ៌ | Prevent color edition | web |
| ⏳ à relire | មើលរូបភាពជាមុន | Preview image | web |
| ⏳ à relire | មុន (ព្រួញឆ្វេង) | Previous (Left-Arrow) | web |
| ⏳ à relire | សតវត្សមុន | Previous century | web |
| ⏳ à relire | ទសវត្សមុន | Previous decade | web |
| ⏳ à relire | ខែមុន | Previous month | web |
| ⏳ à relire | ឆ្នាំមុន | Previous year | web |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍៖ %s | Print report: %s | web |
| ⏳ à relire | របារវឌ្ឍនភាព | Progress Bar | web |
| ⏳ à relire | ត្រីមាសទី 1 | Q1 | web |
| ⏳ à relire | ត្រីមាសទី 2 | Q2 | web |
| ⏳ à relire | ត្រីមាសទី 3 | Q3 | web |
| ⏳ à relire | ត្រីមាសទី 4 | Q4 | web |
| ⏳ à relire | ត្រីមាស | Quarter | web |
| ⏳ à relire | បន្ថែមរហ័ស | Quick add | web |
| ⏳ à relire | ស្វែងរករហ័ស៖ %s | Quick search: %s | web |
| ⏳ à relire | ប៊ូតុងជម្រើស | Radio | web |
| ⏳ à relire | ជួរតម្លៃ | Range | web |
| ⏳ à relire | អានបានតែប៉ុណ្ណោះ៖ | Readonly: | web |
| ⏳ à relire | តើអ្នកពិតជាចង់លុបកំណត់ត្រានេះមែនទេ? វានឹងបាត់ជារៀងរហូត! សូមគិតឱ្យបានច្បាស់ មុននឹងចុចប៊ូតុង «លុប»! | Ready to make your record disappear into thin air? Are you sure? It will be gone forever! Think twice before you click that 'Delete' button! | web |
| ⏳ à relire | ទំនាក់ទំនង៖ | Relation: | web |
| ⏳ à relire | តារាងទំនាក់ទំនង | Relational table | web |
| ⏳ à relire | ចំនួនថ្ងៃនៅសល់ | Remaining Days | web |
| ⏳ à relire | ដកវាលចេញ | Remove field | web |
| ⏳ à relire | ដកចេញពីចំណូលចិត្ត | Remove from Favorites | web |
| ⏳ à relire | ដកចំណូលចិត្តនេះចេញពីបញ្ជី | Remove this favorite from the list | web |
| ⏳ à relire | ដកអ្នកប្រើនេះចេញពីបញ្ជីប្ដូរអ្នកប្រើ | Remove user from switcher | web |
| ⏳ à relire | របាយការណ៍ | Report | web |
| ⏳ à relire | ចាំបាច់៖ | Required: | web |
| ⏳ à relire | កំណត់ឡើងវិញ | Reset | web |
| ⏳ à relire | កំណត់ការពង្រីកឡើងវិញ (0) | Reset Zoom (0) | web |
| ⏳ à relire | កំណត់លក្ខខណ្ឌឡើងវិញ | Reset domain | web |
| ⏳ à relire | កំណត់កន្សោមឡើងវិញ | Reset expression | web |
| ⏳ à relire | បង្ហាញតម្លៃ | Reveal value | web |
| ⏳ à relire | បង្វិល (r) | Rotate (r) | web |
| ⏳ à relire | ដំណើរការ Click Everywhere | Run Click Everywhere | web |
| ⏳ à relire | សៅរ៍ | Sat | web |
| ⏳ à relire | រក្សាទុក និងបិទ | Save & Close | web |
| ⏳ à relire | រក្សាទុក និងបង្កើតថ្មី | Save & New | web |
| ⏳ à relire | រក្សាទុកទិដ្ឋភាព | Save View | web |
| ⏳ à relire | រក្សាទុកជា៖ | Save as: | web |
| ⏳ à relire | រក្សាទុកការស្វែងរកនេះ | Save current search | web |
| ⏳ à relire | រក្សាទុកដោយដៃ | Save manually | web |
| ⏳ à relire | សូមរក្សាទុកកំណត់ត្រានេះ និងកំណត់ត្រាមេរបស់វា ដើម្បីបកប្រែ | Save this record and its parent to translate | web |
| ⏳ à relire | ស្កេនបាកូដ | Scan barcode | web |
| ⏳ à relire | ស្វែងរកកំណត់ត្រា... | Search a record... | web |
| ⏳ à relire | ស្វែងរកពាក្យបញ្ជា... | Search for a command... | web |
| ⏳ à relire | ស្វែងរកម៉ឺនុយ... | Search for a menu... | web |
| ⏳ à relire | ស្វែងរកបន្ថែម... | Search more... | web |
| ⏳ à relire | ស្វែងរកអ្នកប្រើ... | Search user... | web |
| ⏳ à relire | ស្វែងរកអ្នកប្រើ... | Search users... | web |
| ⏳ à relire | មើលឧទាហរណ៍ | See examples | web |
| ⏳ à relire | មើលព័ត៌មានលម្អិតបច្ចេកទេស | See technical details | web |
| ⏳ à relire | ជ្រើសរើសទាំងអស់ | Select all | web |
| ⏳ à relire | ជ្រើសរើសកំណត់ត្រាទាំងអស់ដែលត្រូវនឹងការស្វែងរក | Select all records matching the search | web |
| ⏳ à relire | ជ្រើសរើសសតវត្ស | Select century | web |
| ⏳ à relire | ជ្រើសរើសទសវត្ស | Select decade | web |
| ⏳ à relire | ជ្រើសរើសវាល | Select field | web |
| ⏳ à relire | ជ្រើសរើសខែ | Select month | web |
| ⏳ à relire | ជ្រើសរើសកំណត់ត្រា | Select records | web |
| ⏳ à relire | ជ្រើសរើសឆ្នាំ | Select year | web |
| ⏳ à relire | ជម្រើស | Selection | web |
| ⏳ à relire | ជម្រើស៖ | Selection: | web |
| ⏳ à relire | កំណត់ល្វែងម៉ោងសម្រាប់អ្នកប្រើរបស់អ្នក | Set a timezone on your user | web |
| ⏳ à relire | កំណត់វាលលេខគត់ ដើម្បីប្រើពណ៌ជាមួយផ្លាកសញ្ញា។ | Set an integer field to use colors with the badge. | web |
| ⏳ à relire | កំណត់វាលលេខគត់ ដើម្បីប្រើពណ៌ជាមួយស្លាក។ | Set an integer field to use colors with the tags. | web |
| ⏳ à relire | កំណត់ស្ថានភាព Kanban ជា %s | Set kanban state as %s | web |
| ⏳ à relire | កំណត់អាទិភាព... | Set priority... | web |
| ⏳ à relire | កំណត់ជា true ប្រសិនបើត្រូវបង្ហាញប្រអប់បញ្ចូលចន្លោះពេលពេញលេញតាមលំនាំដើម ទោះបីទទេក៏ដោយ។ | Set to true the full range input has to be display by default, even if empty. | web |
| ⏳ à relire | ផ្លូវកាត់ | Shortcuts | web |
| ⏳ à relire | បង្ហាញទិដ្ឋភាព %s | Show %s view | web |
| ⏳ à relire | បង្ហាញវិនាទី | Show seconds | web |
| ⏳ à relire | បង្ហាញវាលរង | Show sub-fields | web |
| ⏳ à relire | បង្ហាញម៉ោង | Show time | web |
| ⏳ à relire | បង្ហាញថ្ងៃចុងសប្ដាហ៍ | Show weekends | web |
| ⏳ à relire | ទំហំ | Size | web |
| ⏳ à relire | តូច | Small | web |
| ⏳ à relire | កំណត់ត្រាខ្លះមិនអាចចម្លងបានទេ | Some records could not be duplicated | web |
| ⏳ à relire | តម្រៀបក្រាហ្វ | Sort graph | web |
| ⏳ à relire | ពិសេស៖ | Special: | web |
| ⏳ à relire | ជង់ | Stacked | web |
| ⏳ à relire | វាលកាលបរិច្ឆេទចាប់ផ្ដើម | Start date field | web |
| ⏳ à relire | ម៉ោងចាប់ផ្ដើមត្រូវតែមុនម៉ោងបញ្ចប់ | Start time should be before end time | web |
| ⏳ à relire | សូមវាយបញ្ចូល %s តួអក្សរ | Start typing %s characters | web |
| ⏳ à relire | ចាប់ផ្ដើមវាយ... | Start typing... | web |
| ⏳ à relire | ព័ត៌មានស្ថិតិ | Stat Info | web |
| ⏳ à relire | របារស្ថានភាព | Statusbar | web |
| ⏳ à relire | នៅទំព័រនេះ | Stay Here | web |
| ⏳ à relire | នៅទំព័រនេះ | Stay here | web |
| ⏳ à relire | នៅតែកំពុងផ្ទុក... | Still loading... | web |
| ⏳ à relire | កំហុសរចនាប័ទ្ម | Style error | web |
| ⏳ à relire | សរុប | Sum | web |
| ⏳ à relire | អាទិត្យ | Sun | web |
| ⏳ à relire | ប្ដូរក្រុមហ៊ុន | Switch Company | web |
| ⏳ à relire | គន្លឹះ | TIP | web |
| ⏳ à relire | សូមចំណាយពេលមួយភ្លែតផឹកកាហ្វេ, | Take a minute to get a coffee, | web |
| ⏳ à relire | គំរូ៖ | Template: | web |
| ⏳ à relire | អត្ថបទ | Text | web |
| ⏳ à relire | ឯកសារអត្ថបទ | Text file | web |
| ⏳ à relire | រកមិនឃើញតម្លៃបំពេញស្វ័យប្រវត្តិសម្រាប់ %(field)s ទេ៖ កំណត់ត្រាដែលមាន id %(id)s ហាក់ដូចជាមិនមានទេ | The autocomplete value for %(field)s has not been found: the record with id %(id)s doesn't seem to exist | web |
| ⏳ à relire | ឯកសារនេះមិនមែនជារូបភាពទេ មិនអាចប្ដូរទំហំបានទេ | The file is not an image, resizing is not possible | web |
| ⏳ à relire | សំណើដែលបានផ្ញើទៅម៉ាស៊ីនមេធំពេក | The request sent to the server was too large | web |
| ⏳ à relire | ការប្ដូរទំហំរូបភាពបានបរាជ័យ | The resizing of the image failed | web |
| ⏳ à relire | ឯកសារដែលបានជ្រើស (%(size)sB) ធំជាងទំហំអតិបរមាដែលអនុញ្ញាត (%(maxSize)sB)។ | The selected file (%(size)sB) is larger than the maximum allowed file size (%(maxSize)sB). | web |
| ⏳ à relire | ការចងក្រងរចនាប័ទ្មបានបរាជ័យ។ នេះជាកំហុសរបស់អ្នកគ្រប់គ្រង ឬអ្នកអភិវឌ្ឍ ដែលត្រូវតែកែសម្រាប់មូលដ្ឋានទិន្នន័យទាំងមូល មុននឹងបន្តការងារ។ សូមមើលកុងសូលកម្មវិធីរុករក ឬកំណត់ហេតុម៉ាស៊ីនមេ សម្រាប់ព័ត៌មានលម្អិត។ | The style compilation failed. This is an administrator or developer error that must be fixed for the entire database before continuing working. See browser console or server logs for details. | web |
| ⏳ à relire | មានទិន្នន័យច្រើនពេក។ ក្រាហ្វបង្ហាញតែគំរូមួយផ្នែកប៉ុណ្ណោះ។ សូមប្រើតម្រង ដើម្បីបង្រួមលទ្ធផល។ | There are too many data. The graph only shows a sample. Use the filters to refine the scope. | web |
| ⏳ à relire | មានបញ្ហាពេលផ្ទុកឯកសាររបស់អ្នកឡើង។ | There was a problem while uploading your file. | web |
| ⏳ à relire | កាលបរិច្ឆេទនេះស្ថិតនៅពេលអនាគត | This date is in the future | web |
| ⏳ à relire | លក្ខខណ្ឌនេះមិនត្រូវបានគាំទ្រទេ។ | This domain is not supported. | web |
| ⏳ à relire | សកម្មភាពបង្កប់នេះជាសកម្មភាពរួម ហើយនឹងត្រូវដកចេញសម្រាប់អ្នកទាំងអស់គ្នា។ | This embedded action is global and will be removed for everyone. | web |
| ⏳ à relire | កន្សោមនេះមិនត្រូវបានគាំទ្រទេ។ | This expression is not supported. | web |
| ⏳ à relire | កំណត់ត្រានេះជាកម្មសិទ្ធិរបស់កំណត់ត្រាមេផ្សេង ដូច្នេះអ្នកមិនអាចប្ដូរលក្ខណៈនេះបានទេ។ | This record belongs to a different parent so you can not change this property. | web |
| ⏳ à relire | ការធ្វើបច្ចុប្បន្នភាពនេះនឹងគិតតែកំណត់ត្រានៅទំព័របច្ចុប្បន្នប៉ុណ្ណោះ។ | This update will only consider the records of the current page. | web |
| ⏳ à relire | ព្រហស្បតិ៍ | Thu | web |
| ⏳ à relire | ម៉ោង | Time | web |
| ⏳ à relire | ចន្លោះពេល | Time interval | web |
| ⏳ à relire | ល្វែងម៉ោងមិនត្រូវគ្នា៖ ល្វែងម៉ោងនេះខុសពីល្វែងម៉ោងនៃកម្មវិធីរុករករបស់អ្នក។ សូមកំណត់ល្វែងម៉ោងដូចគ្នានឹងកម្មវិធីរុករករបស់អ្នក ដើម្បីជៀសវាងម៉ោងខុសគ្នាក្នុងប្រព័ន្ធ។ | Timezone Mismatch : This timezone is different from that of your browser. Please, set the same timezone as your browser's to avoid time discrepancies in your system. | web |
| ⏳ à relire | វាលគម្លាតល្វែងម៉ោង | Timezone offset field | web |
| ⏳ à relire | បិទ/បើក | Toggle | web |
| ⏳ à relire | បិទ/បើកផ្ទាំងស្វែងរក | Toggle Search Panel | web |
| ⏳ à relire | បិទ/បើករបៀបចន្លោះកាលបរិច្ឆេទ | Toggle date range mode | web |
| ⏳ à relire | បិទ/បើកម៉ឺនុយ | Toggle menu | web |
| ⏳ à relire | ព័ត៌មានជំនួយ | Tooltip | web |
| ⏳ à relire | បកប្រែ៖ %s | Translate: %s | web |
| ⏳ à relire | សាកល្បងស្វែងរកដោយពាក្យគន្លឹះផ្សេង | Try searching for another keyword | web |
| ⏳ à relire | សូមបន្ថែមកំណត់ត្រា ឬពិនិត្យថាគ្មានតម្រងសកម្ម នៅក្នុងរបារស្វែងរកទេ។ | Try to add some records, or make sure that there is no active filter in the search bar. | web |
| ⏳ à relire | អង្គារ | Tue | web |
| ⏳ à relire | វាយឈ្មោះម៉ូដែលនៅទីនេះ... | Type a model here... | web |
| ⏳ à relire | ការស្វែងរកពេលវាយ | Typeahead search | web |
| ⏳ à relire | មិនអាចចូលប្រើកាមេរ៉ាបានទេ | Unable to access camera | web |
| ⏳ à relire | រកមិនឃើញ Wkhtmltopdf នៅលើប្រព័ន្ធនេះទេ។ របាយការណ៍នឹងបង្ហាញជា html។%(link)s | Unable to find Wkhtmltopdf on this system. The report will be shown in html.%(link)s | web |
| ⏳ à relire | មិនអាចរក្សាទុកបានទេ។ សូមកែបញ្ហា ឬបោះបង់ការផ្លាស់ប្ដូរទាំងអស់ | Unable to save. Correct the issue or discard all changes | web |
| ⏳ à relire | មិនបានកំណត់ | Undefined | web |
| ⏳ à relire | ការផ្លាស់ប្ដូរមិនទាន់រក្សាទុក | Unsaved changes | web |
| ⏳ à relire | មិនជ្រើសទាំងអស់ | Unselect All | web |
| ⏳ à relire | ប្ដូរទៅជា៖ | Update to: | web |
| ⏳ à relire | ដំឡើងកំណែឥឡូវ | Upgrade now | web |
| ⏳ à relire | ដំឡើងទៅកំណែថ្មីៗនាពេលអនាគត | Upgrade to future versions | web |
| ⏳ à relire | ផ្ទុកឯកសាររបស់អ្នកឡើង | Upload your file | web |
| ⏳ à relire | កំហុសពេលផ្ទុកឡើង | Uploading error | web |
| ⏳ à relire | កំពុងផ្ទុកឡើង... | Uploading... | web |
| ⏳ à relire | ប្រើវាសម្រាប់ Kanban របស់ខ្ញុំ | Use This For My Kanban | web |
| ⏳ à relire | ប្រើទម្រង់ងាយអាន (ឧ. 500G ជំនួសឱ្យ 500,000,000,000)។ | Use a human readable format (e.g.: 500G instead of 500,000,000,000). | web |
| ⏳ à relire | ប្រើអ្នកប្រើផ្សេង | Use another user | web |
| ⏳ à relire | ប្រើវាជាមួយជម្រើស «ទម្រង់ងាយអាន» ដើម្បីកែសម្រួលទម្រង់បង្ហាញ។ | Use it with the 'User-friendly format' option to customize the formatting. | web |
| ⏳ à relire | ប្រើសញ្ញា "+=", "-=", "*=" និង "/=" ដើម្បីកែតម្លៃបច្ចុប្បន្ន។ | Use the operators "+=", "-=", "*=" and "/=" to update the current value. | web |
| ⏳ à relire | ប្រើតម្រងនេះតាមលំនាំដើម ពេលបើកទិដ្ឋភាពនេះ | Use this filter by default when opening this view | web |
| ⏳ à relire | ប្រើដើម្បីជំនួសតម្លៃដែលបង្ហាញ (ឧ. ប្រសិនបើរបារវឌ្ឍនភាពរបស់អ្នកជាភាគរយដែលគណនា ប៉ុន្តែអ្នកចង់បង្ហាញតម្លៃពិតរបស់វាលវិញ)។ | Use to override the display value (e.g. if your progress bar is a computed percentage but you want to display the actual field value instead). | web |
| ⏳ à relire | ទម្រង់ងាយអាន | User-friendly format | web |
| ⏳ à relire | តម្លៃ៖ %(value)s | Value: %(value)s | web |
| ⏳ à relire | តម្លៃដែលកំណត់នៅទីនេះ គឺសម្រាប់តែក្រុមហ៊ុននីមួយៗ។ | Values set here are company-specific. | web |
| ⏳ à relire | វីដេអូ | Video | web |
| ⏳ à relire | ប៊ូតុងមើល | View Button | web |
| ⏳ à relire | មើលឯកសារណែនាំ | View Documentation | web |
| ⏳ à relire | មើលឯកសារពាក់ព័ន្ធ | View related documents | web |
| ⏳ à relire | កម្មវិធីមើល | Viewer | web |
| ⏳ à relire | ព្រមានសម្រាប់កាលបរិច្ឆេទនាពេលអនាគត | Warning for future dates | web |
| ⏳ à relire | ពុធ | Wed | web |
| ⏳ à relire | លេខសប្ដាហ៍ | Week numbers | web |
| ⏳ à relire | ល្អណាស់! | Well Done! | web |
| ⏳ à relire | តើត្រូវសរសេរអ្វី ប្រសិនបើវាលទទេ | What should we write if the field is empty | web |
| ⏳ à relire | ធាតុក្រាហ្វិក៖ | Widget: | web |
| ⏳ à relire | តើអ្នកចង់រក្សាទុកការផ្លាស់ប្ដូររបស់អ្នកទេ? | Would you like to save your changes? | web |
| ⏳ à relire | រុំ html ដើមនៅក្នុង iframe | Wrap raw html within an iframe | web |
| ⏳ à relire | សរសេរលក្ខខណ្ឌ ដើម្បីអនុញ្ញាតឱ្យបង្កើតកំណត់ត្រាតាមលក្ខខណ្ឌ។ | Write a domain to allow the creation of records conditionnally. | web |
| ⏳ à relire | ឆ្នាំ | Years | web |
| ⏳ à relire | អ្នកប្រហែលជាមិនជឿ, | You may not believe it, | web |
| ⏳ à relire | អ្នកត្រូវជ្រើសរើសម៉ូដែលជាមុនសិន មុននឹងបើកឧបករណ៍ជ្រើសរើសកន្លែងដាក់តម្លៃថាមវន្ត។ | You need to select a model before opening the dynamic placeholder selector. | web |
| ⏳ à relire | អ្នកត្រូវចាប់ផ្ដើម Odoo ដោយមាន worker យ៉ាងតិច 2 ដើម្បីបោះពុម្ពរបាយការណ៍ជា pdf។ | You need to start Odoo with at least two workers to print a pdf version of the reports. | web |
| ⏳ à relire | អ្នកគួរដំឡើង Wkhtmltopdf ទៅកំណែយ៉ាងតិច 0.12.0 ដើម្បីឱ្យក្បាលទំព័រ និងបាតទំព័របង្ហាញត្រឹមត្រូវ និងអាចបំបែកតារាងរវាងទំព័របាន។%(link)s | You should upgrade your version of Wkhtmltopdf to at least 0.12.0 in order to get a correct display of headers and footers as well as support for table-breaking between pages.%(link)s | web |
| ⏳ à relire | Wkhtmltopdf ដែលបានដំឡើងហាក់ដូចជាខូច។ របាយការណ៍នឹងបង្ហាញជា html។%(link)s | Your installation of Wkhtmltopdf seems to be broken. The report will be shown in html.%(link)s | web |
| ⏳ à relire | ពង្រីក (+) | Zoom In (+) | web |
| ⏳ à relire | បង្រួម (-) | Zoom Out (-) | web |
| ⏳ à relire | ពេលពន្យារមុនពង្រីក | Zoom delay | web |
| ⏳ à relire | នៅ | at | web |
| ⏳ à relire | ព្រោះវាកំពុងផ្ទុក... | because it's loading... | web |
| ⏳ à relire | ប៉ុន្តែកម្មវិធីពិតជាកំពុងផ្ទុកមែន... | but the application is actually loading... | web |
| ⏳ à relire | ទទេ | empty | web |
| ⏳ à relire | ម៉ោង | hour | web |
| ⏳ à relire | វានៅតែកំពុងផ្ទុក... | it's still loading... | web |
| ⏳ à relire | ម៉ឺនុយ | menus | web |
| ⏳ à relire | នាទី | minute | web |
| ⏳ à relire | ផ្ទាំងថ្មី | new tab | web |
| ⏳ à relire | គ្មានការពិពណ៌នា | no description provided | web |
| ⏳ à relire | នៅលើអេក្រង់ណាមួយ ដើម្បីបង្ហាញផ្លូវកាត់ និង | on any screen to show shortcut overlays and | web |
| ⏳ à relire | ទៀត) | remaining) | web |
| ⏳ à relire | ស្វែងរក | search | web |
| ⏳ à relire | បានជ្រើសរើស | selected | web |
| ⏳ à relire | ដើម្បីប្រើផ្លូវកាត់។ | to trigger a shortcut. | web |
| ⏳ à relire | — ចុច | — press | web |
| ⏳ à relire | — ស្វែងរក | — search for | web |
| ⏳ à relire | ស្ថានភាព | State | account |
| ⏳ à relire | កំណត់ពេល | Schedule | mail |
| ⏳ à relire | ការផ្ញើ | Sending | point_of_sale |
| ⏳ à relire | ចំនួន | Count | web |
| ⏳ à relire | បាតកថា | Footer | web |
| ⏳ à relire | ស្តុក | Inventory | point_of_sale |
