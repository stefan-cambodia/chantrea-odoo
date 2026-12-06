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
et sur l'accueil), puis la partie 3.

**0 / 3019 textes relus.**

## 1. Documents imprimés et pages Chantrea

Libellés des devis, factures, rapports d'intervention, tickets de caisse et pages du parc matériel ; mois et format des dates écrites en khmer. À corriger dans le gabarit XML du module indiqué (les mois : `chantrea_kh/outils_km.py` ; « Free » du ticket de caisse : `chantrea_caisse/static/src/js/caisse.js`).

0 / 104 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | បង្កាន់ដៃ | Receipt | chantrea_caisse |
| ⏳ à relire | អ្នកលក់ | Served by: | chantrea_caisse |
| ⏳ à relire | បញ្ចុះតម្លៃ | Discount | chantrea_caisse |
| ⏳ à relire | សរុប | Sub-total | chantrea_caisse, chantrea_kh_facture |
| ⏳ à relire | អាករ | (valeur variable : chantreaGroupeTaxe(tax_group)) | chantrea_caisse |
| ⏳ à relire | សរុបរួម | Total | chantrea_caisse |
| ⏳ à relire | ការបង្គត់ | Rounding | chantrea_caisse |
| ⏳ à relire | ត្រូវបង់ | To pay | chantrea_caisse, home |
| ⏳ à relire | ប្រាក់អាប់ | Change | chantrea_caisse |
| ⏳ à relire | បញ្ចុះតម្លៃ | Discounts | chantrea_caisse |
| ⏳ à relire | ត្រូវការវិក្កយបត្រ? | Need an invoice? | chantrea_caisse |
| ⏳ à relire | លេខកូដ | Code: | chantrea_caisse |
| ⏳ à relire | ថ្ងៃដឹកជញ្ជូន | Expected delivery: | chantrea_caisse |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្ម អតប | VATTIN: | chantrea_caisse |
| ⏳ à relire | ទូរស័ព្ទលេខ | Tel.: | chantrea_caisse |
| ⏳ à relire | សរុបរួមជាប្រាក់រៀល | Total in riels | chantrea_caisse |
| ⏳ à relire | អត្រាប្តូរប្រាក់ | Exchange rate | chantrea_caisse, chantrea_kh_facture |
| ⏳ à relire | ប្រាក់ទទួល | Received | chantrea_caisse |
| ⏳ à relire | ប្រាក់អាប់ | Change given | chantrea_caisse |
| ⏳ à relire | វិក្កយបត្រអេឡិចត្រូនិក CamInv — ស្កេនដើម្បីផ្ទៀងផ្ទាត់ | CamInv e-invoice — scan to verify | chantrea_kh_caminv |
| ⏳ à relire | វិក្កយបត្របណ្ដោះអាសន្ន | PRO-FORMA INVOICE | chantrea_kh_facture |
| ⏳ à relire | ប័ណ្ណបញ្ជាទិញ | SALES ORDER | chantrea_kh_facture |
| ⏳ à relire | សម្រង់តម្លៃ | QUOTATION | chantrea_kh_facture |
| ⏳ à relire | បានលុបចោល | CANCELLED | chantrea_kh_facture |
| ⏳ à relire | លេខប័ណ្ណបញ្ជាទិញ | Order No. | chantrea_kh_facture |
| ⏳ à relire | លេខសម្រង់តម្លៃ | Quotation No. | chantrea_kh_facture |
| ⏳ à relire | កាលបរិច្ឆេទ | Date | account, chantrea_kh_facture, contract, helpdesk_mgmt_timesheet, home |
| ⏳ à relire | មានសុពលភាពរហូតដល់ | Valid until | chantrea_kh_facture, home |
| ⏳ à relire | ឯកសារយោង | Reference | account, account_payment, chantrea_kh_facture, contract, home |
| ⏳ à relire | ល.រ | No. | chantrea_kh_facture |
| ⏳ à relire | បរិយាយមុខទំនិញ | Description | chantrea_kh_facture |
| ⏳ à relire | បរិមាណ | Quantity | account, chantrea_kh_facture, contract, home, sale |
| ⏳ à relire | ថ្លៃឯកតា | Unit price | chantrea_kh_facture |
| ⏳ à relire | បញ្ចុះតម្លៃ % | Discount % | chantrea_kh_facture |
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
| ⏳ à relire | អាសយដ្ឋាន | Address | chantrea_kh_facture, home |
| ⏳ à relire | ទូរស័ព្ទលេខ | Telephone No. | chantrea_kh_facture |
| ⏳ à relire | អាករ | (valeur variable : tr.nom(doc.env['account.tax.group'].browse(groupe['id'])) or groupe['group_name']) | chantrea_kh_facture |
| ⏳ à relire | សរុបរួម | Grand total | chantrea_kh_facture |
| ⏳ à relire | សរុបមិនរួមអាករ ជាប្រាក់រៀល | Sub-total in riels | chantrea_kh_facture |
| ⏳ à relire | អាករ ជាប្រាក់រៀល | Tax in riels | chantrea_kh_facture |
| ⏳ à relire | សរុបរួមជាប្រាក់រៀល | Grand total in riels | chantrea_kh_facture |
| ⏳ à relire | សរុបរួមជាប្រាក់ដុល្លារអាមេរិក | Grand total in US dollars | chantrea_kh_facture |
| ⏳ à relire | អគ្គនាយកដ្ឋានពន្ធដារ | GDT | chantrea_kh_facture |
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
| ⏳ à relire | លេខអាជ្ញាប័ណ្ណ | Licence No. | chantrea_pharmacie_pos, home |
| ⏳ à relire | ការលើកលែង | Dispensed without prescription | chantrea_pharmacie_pos |
| ⏳ à relire | វេជ្ជបញ្ជា | Prescription | chantrea_pharmacie_pos, home |
| ⏳ à relire | វេជ្ជបណ្ឌិត | Prescriber | chantrea_pharmacie_pos |
| ⏳ à relire | ឱសថការី | Pharmacist | chantrea_pharmacie_pos, home |
| ⏳ à relire | កញ្ចប់ថែទាំព័ត៌មានវិទ្យាប្រចាំខែ (#START# – #END#) | Monthly IT maintenance plan | chantrea_portail |
| ⏳ à relire | អាសយដ្ឋាននេះទទួលតែអ៊ីមែលពីអ្នកទំនាក់ទំនងដែលបានចុះឈ្មោះជាមួយ Chantrea Systems ប៉ុណ្ណោះ ដូច្នេះសាររបស់លោកអ្នកមិនត្រូវបានបញ្ជូនទៅដល់យើងទេ។ ប្រសិនបើលោកអ្នកជាអតិថិជន សូមសរសេរពីអាសយដ្ឋានអ៊ីមែលដែលលោកអ្នកបានផ្តល់ឱ្យយើង ឬផ្ញើសំណើរបស់លោកអ្នកពីតំបន់អតិថិជនរបស់លោកអ្នក។ | This address only accepts emails from contacts registered with Chantrea Systems, so your message was not delivered. If you are a customer, please write from the email address you gave us, or send your request from your customer area. | chantrea_portail |
| ⏳ à relire | ឥតគិតថ្លៃ | Free | chantrea_caisse |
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

0 / 2377 textes relus.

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
| ⏳ à relire | សម្អាត | Clear | home |
| ⏳ à relire | កំណត់ចំណាំពេលបិទ | Closing note | home |
| ⏳ à relire | របាយការណ៍បិទម៉ាស៊ីនគិតលុយ | Closing report | home |
| ⏳ à relire | របាយការណ៍បិទជាភាសាខ្មែរ និងអង់គ្លេស | Closing report in Khmer and English | home |
| ⏳ à relire | ការកំណត់ | Config Settings | home |
| ⏳ à relire | បញ្ជាក់ | Confirm | home, portal |
| ⏳ à relire | បានបញ្ជាក់ដោយអ្នកគិតលុយ | Confirmed by the cashier | home |
| ⏳ à relire | ការតភ្ជាប់ទៅម៉ាស៊ីនមេបានដាច់។ សូមពិនិត្យការតភ្ជាប់អ៊ីនធឺណិត។ | Connection to the server has been lost. Please check your internet connection. | home |
| ⏳ à relire | បានរាប់ជាដុល្លារ និងរៀល | Counted in dollars and riels | home |
| ⏳ à relire | បង្កើតដោយ | Created by | home |
| ⏳ à relire | បង្កើតនៅ | Created on | home |
| ⏳ à relire | រូបិយប័ណ្ណ | Currency | home |
| ⏳ à relire | គម្លាតជាដុល្លារ | Difference in dollars | home |
| ⏳ à relire | គម្លាតជារៀល | Difference in riels | home |
| ⏳ à relire | គម្លាតដែលត្រូវពន្យល់ | Difference to explain | home |
| ⏳ à relire | គម្លាត៖ | Difference: | home |
| ⏳ à relire | បោះបង់ | Discard | account, auth_passkey_portal, auth_totp, home, portal |
| ⏳ à relire | ឈ្មោះបង្ហាញ | Display Name | home |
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
| ⏳ à relire | មិនអាចបង្កើតកូដ QR សម្រាប់ទូទាត់បានទេ | Failure to generate Payment QR Code | home |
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
| ⏳ à relire | កែប្រែចុងក្រោយនៅ | Last Updated on | home |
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
| ⏳ à relire | ការទូទាត់ | Payment | home |
| ⏳ à relire | វិធីទូទាត់ | Payment method | home |
| ⏳ à relire | បានទទួលការទូទាត់ | Payment received | home |
| ⏳ à relire | ការកំណត់ចំណុចលក់ | Point of Sale Configuration | home |
| ⏳ à relire | ការបញ្ជាទិញនៅចំណុចលក់ | Point of Sale Orders | home |
| ⏳ à relire | វិធីទូទាត់នៅចំណុចលក់ | Point of Sale Payment Methods | home |
| ⏳ à relire | ការទូទាត់នៅចំណុចលក់ | Point of Sale Payments | home |
| ⏳ à relire | វគ្គចំណុចលក់ | Point of Sale Session | home |
| ⏳ à relire | បោះពុម្ពរបាយការណ៍បិទ | Print the closing report | home |
| ⏳ à relire | ផលិតផល | Product | home |
| ⏳ à relire | ឯកតារង្វាស់ផលិតផល | Product Unit of Measure | home |
| ⏳ à relire | កូដ QR ជារៀល | QR code in riels | home |
| ⏳ à relire | អត្រានៃប្រាក់ដើមគ្រា | Rate of the opening float | home |
| ⏳ à relire | អត្រាដែលម៉ាស៊ីនគិតលុយប្រើថ្ងៃនេះ។ អានឡើងវិញរាល់ពេលបើកម៉ាស៊ីនគិតលុយ។ | Rate the till uses today. Read again each time the till is opened. | home |
| ⏳ à relire | ស្លាកបង្កាន់ដៃ | Receipt labels | home |
| ⏳ à relire | ឈ្មោះលើបង្កាន់ដៃ | Receipt names | home |
| ⏳ à relire | បានទទួល | Received | home, sale_stock |
| ⏳ à relire | នៅសល់ត្រូវបង់ | Remaining | home |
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
| ⏳ à relire | វគ្គ | Session | home |
| ⏳ à relire | ទំហំនៃគម្លាត ខ្វះ ឬលើស៖ ពេលបូកបញ្ចូលគ្នា ការខ្វះ និងការលើសមិនទូទាត់គ្នាទេ។ | Size of the difference, missing or extra: added up, shortages and surpluses do not cancel out. | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ។ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើងតាមនេះ ប្រាក់អាប់ជារៀលត្រូវបង្គត់ទៅជិតបំផុត។ | Smallest riel note given back. Amounts to pay in riels are rounded up to it, change in riels to the nearest. | home |
| ⏳ à relire | ក្រុមពន្ធ | Tax Group | home |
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
| ⏳ à relire | និង | and | home |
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
| ⏳ à relire | ក្រុមហ៊ុន | Companies | home |
| ⏳ à relire | សូមភ្ជាប់ក្រុមហ៊ុនទៅ CamInv ជាមុនសិន (ការកំណត់ › CamInv)។ | Connect the company to CamInv first (Settings › CamInv). | home |
| ⏳ à relire | ភ្ជាប់ទៅ CamInv | Connect to CamInv | home |
| ⏳ à relire | បានភ្ជាប់ទៅ CamInv | Connected to CamInv | home |
| ⏳ à relire | ការភ្ជាប់ | Connection | home |
| ⏳ à relire | ទំនាក់ទំនង | Contact | account, contract, home, portal |
| ⏳ à relire | ព័ត៌មានសម្គាល់ | Credentials | home |
| ⏳ à relire | នៅពេលភ្ជាប់រួច វិក្កយបត្រ និងវិក្កយបត្រឥណទានរបស់អតិថិជនដែលមានលេខ អតប ត្រូវបានផ្ញើទៅ CamInv រៀងរាល់ 15 នាទី កូដ QR ផ្ទៀងផ្ទាត់ត្រូវបានបោះពុម្ពលើវិក្កយបត្រ។ | Customer invoices and credit notes of customers with a VAT number are sent to CamInv every 15 minutes once connected; the verification QR code is printed on the invoice. | home |
| ⏳ à relire | ផ្តាច់ | Disconnect | home |
| ⏳ à relire | ឈ្មោះសំរាប់បង្ហាញ | Display Name | home |
| ⏳ à relire | សូមបញ្ចូលលេខសម្គាល់ និងលេខសម្ងាត់អតិថិជន CamInv ក្នុងការកំណត់ជាមុនសិន។ | Enter the CamInv client ID and secret in the settings first. | home |
| ⏳ à relire | បំភ្លេចការភ្ជាប់ CamInv? វិក្កយបត្រនឹងលែងត្រូវបានផ្ញើ។ | Forget the CamInv connection? Invoices are no longer sent. | home |
| ⏳ à relire | ផ្តល់ដោយអគ្គនាយកដ្ឋានសេដ្ឋកិច្ចឌីជីថល នៅពេលក្រុមហ៊ុនចុះឈ្មោះលើ CamInv។ បើគ្មាន គ្មានអ្វីត្រូវបានផ្ញើទេ។ | Given by the GDDE (General Department of Digital Economy) once the company is registered on CamInv. Without them, nothing is sent. | home |
| ⏳ à relire | ផ្តល់ដោយអគ្គនាយកដ្ឋានសេដ្ឋកិច្ចឌីជីថល ជាមួយព័ត៌មានសម្គាល់។ | Given by the GDDE with the credentials. | home |
| ⏳ à relire | លេខសម្គាល់អតិថិជននៅលើ CamInv (KHUID…) ប្រសិនបើដឹង៖ វិក្កយបត្រត្រូវបានបញ្ជូនទៅប្រអប់សំបុត្រ CamInv របស់គេ។ | Identifier of the customer on CamInv (KHUID…), if known: invoices are delivered to its CamInv inbox. | home |
| ⏳ à relire | ការចុះទិន្នានុប្បរត្ត | Journal Entry | home |
| ⏳ à relire | គ្មានចម្លើយពី CamInv សម្រាប់ឯកសារនេះទេ។ | No answer from CamInv for this document. | home |
| ⏳ à relire | គ្មានអ្វីត្រូវផ្ញើទៅ CamInv ទេ៖ មានតែវិក្កយបត្រ និងវិក្កយបត្រឥណទានដែលបានប្រកាស របស់អតិថិជនដែលមានលេខ អតប ដែលមិនទាន់ផ្ញើ។ | Nothing to send to CamInv: only posted customer invoices and credit notes of customers with a VAT number, not sent yet. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងប្រព័ន្ធប៉ុណ្ណោះ ដែលអាចភ្ជាប់ក្រុមហ៊ុនទៅ CamInv។ | Only an administrator can connect the company to CamInv. | home |
| ⏳ à relire | ផលិតកម្ម | Production | home |
| ⏳ à relire | តម្លៃចៃដន្យនៃការភ្ជាប់កំពុងដំណើរការ (ប្រឆាំងការក្លែង)។ | Random value of the connection under way (anti-forgery). | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ CamInv | Refused by CamInv | home |
| ⏳ à relire | ត្រូវបានបដិសេធដោយ CamInv៖ %s | Refused by CamInv: %s | home |
| ⏳ à relire | ផ្ញើទៅ CamInv | Send to CamInv | home |
| ⏳ à relire | បានផ្ញើ | Sent | home |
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
| ⏳ à relire | សាខា | Branches | home |
| ⏳ à relire | លិខិតប្រកាសពន្ធកម្ពុជា | Cambodian tax return | home |
| ⏳ à relire | លិខិតប្រកាសពន្ធកម្ពុជា | Cambodian tax returns | home |
| ⏳ à relire | កូដ | Code | home |
| ⏳ à relire | ក្រុមហ៊ុន | Company | home |
| ⏳ à relire | គណនា | Compute | home |
| ⏳ à relire | គណនាម្តងទៀត | Compute again | home |
| ⏳ à relire | គណនានៅ | Computed on | home |
| ⏳ à relire | សេចក្តីព្រាង | Draft | home |
| ⏳ à relire | ទទេ៖ ក្រុមហ៊ុនទាំងមូល។ | Empty: the whole company. | home |
| ⏳ à relire | ប្រអប់ដែលបញ្ចូល (រៀល) | Entered boxes (KHR) | home |
| ⏳ à relire | ការកត់ត្រា | Entries | home |
| ⏳ à relire | លេខយោងការដាក់ ការបង់ប្រាក់ កំណត់សម្គាល់… | Filing reference, payment, remarks… | home |
| ⏳ à relire | អ្នកតាមដាន | Followers | home |
| ⏳ à relire | អ្នកតាមដាន (ដៃគូ) | Followers (Partners) | home |
| ⏳ à relire | ទម្រង់ | Form | home |
| ⏳ à relire | ជួរនៃទម្រង់ | Form line | home |
| ⏳ à relire | ពី | From | home |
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
| ⏳ à relire | បោះពុម្ព | Print | home |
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
| ⏳ à relire | លំដាប់ | Sequence | home |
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
| ⏳ à relire | ទៅ | To | home |
| ⏳ à relire | ផលរបរ (រៀល) | Turnover (KHR) | home |
| ⏳ à relire | ផលរបរ (ដុល្លារ) | Turnover (USD) | home |
| ⏳ à relire | អត្រា USD/KHR នៃថ្ងៃចុងក្រោយនៃខែ៖ សមមូលជាដុល្លារនៃប្រអប់ដែលបញ្ចូលជារៀល។ | USD/KHR rate on the last day of the month: dollar equivalent of the boxes entered in riels. | home |
| ⏳ à relire | បញ្ជាក់ | Validate | home |
| ⏳ à relire | បានបញ្ជាក់ | Validated | home |
| ⏳ à relire | បញ្ជាក់ដោយ | Validated by | home |
| ⏳ à relire | បញ្ជាក់នៅ | Validated on | home |
| ⏳ à relire | WT003 – ពន្ធកាត់ទុក | WT003 – Withholding tax | home |
| ⏳ à relire | សារវែបសាយ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងវែបសាយ | Website communication history | home |
| ⏳ à relire | ទាញយករបាយការណ៍ (PDF) | Download the report (PDF) | home |
| ⏳ à relire | ម៉ាក | Brand | home |
| ⏳ à relire | ប្រភេទ | Category | account, helpdesk_mgmt, home |
| ⏳ à relire | កិច្ចសន្យា | Contract | contract, home |
| ⏳ à relire | អតិថិជន | Customer | account, helpdesk_mgmt, home |
| ⏳ à relire | ហត្ថលេខាអតិថិជន | Customer signature | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល ៦០ ថ្ងៃ | Ends within 60 days | home |
| ⏳ à relire | ផុតកំណត់ | Expired | home, sale |
| ⏳ à relire | ជញ្ជាំងភ្លើង (Firewall) | Firewall | home |
| ⏳ à relire | ការចុះជួសជុល | Interventions | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ | License | home |
| ⏳ à relire | ម៉ូដែល | Model | home |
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
| ⏳ à relire | ស្តុក | Stock | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណបានផុតកំណត់ហើយ។ | The licence has expired. | home |
| ⏳ à relire | ត្រូវធ្វើមុនពេលបើក ៖ | To do before opening: | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណមិនអាចផុតកំណត់មុនថ្ងៃចេញបានទេ។ | A licence cannot expire before it is issued. | home |
| ⏳ à relire | លេខកូដ ATC | ATC code | home |
| ⏳ à relire | សកម្ម | Active | home |
| ⏳ à relire | សកម្មភាព | Activities | home |
| ⏳ à relire | ការតុបតែងករណីលើកលែងនៃសកម្មភាព | Activity Exception Decoration | home |
| ⏳ à relire | ស្ថានភាពសកម្មភាព | Activity State | home |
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
| ⏳ à relire | ការលាប | Application | home |
| ⏳ à relire | បានទុកក្នុងបណ្ណសារ | Archived | home |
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
| ⏳ à relire | សាច់ប្រាក់ | Cash | home |
| ⏳ à relire | សាច់ប្រាក់ %s | Cash %s | home |
| ⏳ à relire | សូមជ្រើសរើសឯកសារដែលត្រូវនាំចូល។ | Choose the file to import. | home |
| ⏳ à relire | ជ្រើសរើសឱសថការីទទួលខុសត្រូវ (ផ្ទាំងបុគ្គលិក)។ | Choose the responsible pharmacist (Staff tab). | home |
| ⏳ à relire | ក្រុង | City | home |
| ⏳ à relire | ថ្នាក់ A | Class A | home |
| ⏳ à relire | ថ្នាក់ B | Class B | home |
| ⏳ à relire | ខ្សែសង្វាក់ត្រជាក់ | Cold chain | home |
| ⏳ à relire | លក្ខខណ្ឌ ការត្រួតពិនិត្យ… | Conditions, inspections… | home |
| ⏳ à relire | កំណត់រចនាសម្ព័ន្ធ | Config Settings | home |
| ⏳ à relire | កំណត់ផ្លាស់ប្តូរ | Configuration | home |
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
| ⏳ à relire | អុីម៉ែល | Email | home |
| ⏳ à relire | បុគ្គលិក | Employee | helpdesk_mgmt_timesheet, home |
| ⏳ à relire | កំហុស | Error | home |
| ⏳ à relire | កំហុស | Errors | home |
| ⏳ à relire | ល្ងាច | Evening | home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលឱសថការីអាចធ្វើ បូករួមទាំងឱសថស្ថាន អាជ្ញាប័ណ្ណ ឱសថ និងការកំណត់ ក្នុងគ្រប់ឱសថស្ថានដែលខ្លួនមានសិទ្ធិចូល។ | Everything a pharmacist can do, plus pharmacies, licences, medicines and settings, in every pharmacy they have access to. | home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលជំនួយការអាចធ្វើ បូករួមទាំងវេជ្ជបញ្ជា ការលើកលែង ឡូត៍ ការទទួលទំនិញ និងការផ្ទេរ នៃឱសថស្ថានដែលខ្លួនត្រូវបានចាត់តាំង។ | Everything an assistant can do, plus prescriptions, dispensing exceptions, lots, receptions and transfers of the pharmacies they are assigned to. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ៖ វាត្រូវដាក់ក្នុងកន្លែងដាច់ដោយឡែកភ្លាម។ | Expired lot: it goes straight to quarantine. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ | Expired lots | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ឬត្រូវបានប្រមូលមកវិញ។ នៅក្រៅស្តុកនៃបញ្ជរគិតប្រាក់៖ មិនដែលលក់ពីទីនេះទេ។ | Expired or recalled lots. Outside the stock of the tills: they never sell from it. | home |
| ⏳ à relire | ផុតកំណត់នៅ | Expires on | home |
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
| ⏳ à relire | រូបតំណាង | Icon | home |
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
| ⏳ à relire | ព្រឹក | Morning | home |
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
| ⏳ à relire | ថ្ងៃកំណត់សកម្មភាពបន្ទាប់ | Next Activity Deadline | home |
| ⏳ à relire | សេចក្តីសង្ខេបសកម្មភាពបន្ទាប់ | Next Activity Summary | home |
| ⏳ à relire | ប្រភេទសកម្មភាពបន្ទាប់ | Next Activity Type | home |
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
| ⏳ à relire | ទូរស័ព្ទ | Phone | home, portal |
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
| ⏳ à relire | អ្នកប្រើប្រាស់ទទួលខុសត្រូវ | Responsible User | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវ | Responsible pharmacist | home |
| ⏳ à relire | សីតុណ្ហភាពបន្ទប់ | Room temperature | home |
| ⏳ à relire | ផ្លូវប្រើ | Route | home |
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
| ⏳ à relire | ការកំណត់ | Settings | home |
| ⏳ à relire | ចំណុចត្រូវរៀបចំ | Setup points | home |
| ⏳ à relire | លេខកូដខ្លី (យ៉ាងច្រើន 5 តួអក្សរ)៖ លេខកូដឃ្លាំង និងបុព្វបទនៃបញ្ជរគិតប្រាក់។ | Short code (5 characters at most): code of the warehouse and prefix of its tills. | home |
| ⏳ à relire | បុគ្គលិក | Staff | home |
| ⏳ à relire | ចំនួនបុគ្គលិក | Staff count | home |
| ⏳ à relire | បុគ្គលិករបស់ %s | Staff of %s | home |
| ⏳ à relire | ស្ថានភាពផ្អែកលើសកម្មភាព ហួសកំណត់៖ ថ្ងៃកំណត់បានកន្លងផុតហើយ ថ្ងៃនេះ៖ សកម្មភាពនៅថ្ងៃនេះ គ្រោងទុក៖ សកម្មភាពនាពេលអនាគត។ | Status based on activities Overdue: Due date is already passed Today: Activity date is today Planned: Future activities. | home |
| ⏳ à relire | ស្តុកត្រូវបានរក្សាជាឯកតាតូចបំផុតដែលផ្តល់ (គ្រាប់ កន្សោម អំពូល…)។ បន្ទះ និងប្រអប់ ជាកញ្ចប់នៃឯកតានោះ (ផ្ទាំងព័ត៌មានទូទៅ)៖ ការស្កេនប្រអប់នៅបញ្ជរគិតប្រាក់នឹងបន្ថែម ចំនួនឯកតាដែលត្រូវគ្នា។ | Stock is kept in the smallest unit dispensed (tablet, capsule, ampoule…). Blisters and boxes are packagings of that unit (General Information tab): scanning a box at the till adds the corresponding number of units. | home |
| ⏳ à relire | ស្តុករបស់ %s | Stock of %s | home |
| ⏳ à relire | ការរក្សាទុក | Storage | home |
| ⏳ à relire | ផ្លូវ | Street | home |
| ⏳ à relire | ផ្លូវ ២… | Street 2… | home |
| ⏳ à relire | ផ្លូវ ២ | Street2 | home |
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
| ⏳ à relire | ប្រភេទសកម្មភាពលើកលែងលើកំណត់ត្រា។ | Type of the exception activity on record. | home |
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
| ⏳ à relire | ឃ្លាំង | Warehouse | home |
| ⏳ à relire | ព្រមាន | Warning | home |
| ⏳ à relire | អ្វីដែលកើតឡើងពេលលក់ឱសថដែលគ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)៖ គ្មានអ្វីសោះ មានការព្រមាន ឬការលក់ត្រូវបានបដិសេធ។ | What happens when a medicine without a valid Ministry of Health registration (visa) is sold: nothing, a warning, or the sale is refused. | home |
| ⏳ à relire | ពេលបាយ | With meals | home |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ | Zip | home |
| ⏳ à relire | ថ្ងៃ | days | home |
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
| ⏳ à relire | ឥណទានដែលនៅរង់ចាំក្នុងចំនួនថ្ងៃនេះ បន្ទាប់ពីទំនិញត្រូវបានប្រគល់ទៅអ្នកផ្គត់ផ្គង់វិញ នឹងត្រូវរំលឹកទៅអ្នកទទួលបន្ទុកទិញនៃការបញ្ជាទិញដើម (ឬឱសថការីទទួលខុសត្រូវ)។ 0៖ គ្មានការរំលឹក។ | A credit still expected this many days after the goods went back to the supplier is reminded to the buyer of the original order (or the responsible pharmacist). 0: no reminder. | home |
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
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ផ្សេងទៀតថោកជាងសម្រាប់ឱសថខ្លះ (ជួរឈរ « អ្នកផ្គត់ផ្គង់ថោកជាង »)៖ មើល | Another supplier is cheaper for some medicines (column "Cheaper supplier"): see | home |
| ⏳ à relire | ការមកដល់ឱសថស្ថាននៃចំណែករបស់វាពីការទិញរួម៖ វាយតម្លៃតាមតម្លៃទិញក្នុងមួយឯកតានេះ (រូបិយប័ណ្ណរបស់ក្រុមហ៊ុន) មិនមែនតាមតម្លៃដើមរបស់ឱសថស្ថានទេ។ | Arrival in a pharmacy of its share of a grouped purchase: valued at this purchase price per unit (currency of the company), not at the cost of the pharmacy. | home |
| ⏳ à relire | តាមតម្លៃដើម | At cost | home |
| ⏳ à relire | តម្លៃមធ្យម (12 ខែ) | Average price (12 months) | home |
| ⏳ à relire | តម្លៃមូលដ្ឋាននៃតារាងតម្លៃរបស់អ្នកផ្គត់ផ្គង់ ក្នុងមួយឯកតា។ | Base price of the supplier's price list, per unit. | home |
| ⏳ à relire | ក្រោមប្រាក់ចំណេញដុលនេះលើតម្លៃលក់សាធារណៈ ជួរនៃការបញ្ជាទិញត្រូវបានសម្គាល់ ហើយអ្នកគ្រប់គ្រងទទួលយកតម្លៃនៅពេលបញ្ជាក់។ 0 %៖ តែនៅពេលតម្លៃទិញស្មើតម្លៃលក់ប៉ុណ្ណោះ។ | Below this margin on the public sale price, a purchase order line is flagged and a manager accepts the prices when confirming. 0 %: only when the purchase price reaches the sale price. | home |
| ⏳ à relire | តម្លៃល្អបំផុតផ្សេងទៀត | Best other price | home |
| ⏳ à relire | តម្លៃល្អបំផុត | Best price | home |
| ⏳ à relire | តម្លៃល្អបំផុតរបស់អ្នកផ្គត់ផ្គង់នេះ | Best price of this supplier | home |
| ⏳ à relire | បានទិញ (12 ខែ) | Bought (12 months) | home |
| ⏳ à relire | បានទិញក្នុង 12 ខែ | Bought in 12 months | home |
| ⏳ à relire | ទិញសម្រាប់ឱសថស្ថានច្រើនក្នុងពេលតែមួយ | Buy for several pharmacies at once | home |
| ⏳ à relire | អ្នកទទួលបន្ទុកទិញ | Buyer | home |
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
| ⏳ à relire | ឯកតារង្វាស់លំនាំដើមសម្រាប់ប្រតិបត្តិការស្តុកទាំងអស់។ | Default unit of measure used for all stock operations. | home |
| ⏳ à relire | ការដឹកជញ្ជូន | Delivery | home |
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
| ⏳ à relire | ជាឱសថ | Is a medicine | home |
| ⏳ à relire | តម្លៃចុងក្រោយ | Last price | home |
| ⏳ à relire | ការទិញចុងក្រោយ | Last purchase | home |
| ⏳ à relire | យឺត | Late | home |
| ⏳ à relire | ជួរនៃ %s | Lines of %s | home |
| ⏳ à relire | ជួរដែលមានប្រាក់ចំណេញដុលទាប | Lines with a low margin | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ | Lot recalls | home |
| ⏳ à relire | ឡូត៍/លេខស៊េរី | Lot/Serial | home |
| ⏳ à relire | ឡូត៍ | Lots | home |
| ⏳ à relire | ឱសថដែលមានប្រាក់ចំណេញដុលទាប | Low margin medicines | home |
| ⏳ à relire | តម្លៃទាបបំផុតក្នុងមួយឯកតា ក្នុងចំណោមអ្នកផ្គត់ផ្គង់ទាំងអស់នៃឱសថនេះ សម្រាប់ឱសថស្ថាននេះ។ | Lowest price per unit among all the suppliers of this medicine, for this pharmacy. | home |
| ⏳ à relire | តម្លៃទាបបំផុតក្នុងមួយឯកតារបស់អ្នកផ្គត់ផ្គង់ផ្សេងទៀត៖ ការទិញចុងក្រោយក្នុង 12 ខែចុងក្រោយ ឬតារាងតម្លៃ។ | Lowest price per unit of another supplier: last purchase in the last 12 months or price list. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុល (%) | Margin (%) | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលនៃតម្លៃលក់ធៀបនឹងតម្លៃចុងក្រោយរបស់អ្នកផ្គត់ផ្គង់នេះ (តារាងតម្លៃ បើមិនទាន់មានការទិញ)។ | Margin of the sale price over the last price of this supplier (price list without purchase). | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈ មិនរួមពន្ធ។ | Margin on the public sale price, excluding taxes. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលទាបពេក | Margin too low | home |
| ⏳ à relire | ឱសថដែលតម្លៃទិញចុងក្រោយពីអ្នកផ្គត់ផ្គង់ ទុកប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមាក្នុងការកំណត់។ | Medicines whose last purchase price from a supplier leaves a margin on the public sale price below the minimum of the settings. | home |
| ⏳ à relire | ប្រាក់ចំណេញដុលអប្បបរមាលើការទិញ (%) | Minimum margin on purchases (%) | home |
| ⏳ à relire | តម្រូវការ | Need | home |
| ⏳ à relire | ថ្មី | New | account, fieldservice, helpdesk_mgmt, home, mail, sale |
| ⏳ à relire | គ្មានឱសថណាទាបជាងប្រាក់ចំណេញដុលអប្បបរមាទេ | No medicine below the minimum margin | home |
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
| ⏳ à relire | បានបញ្ជាទិញ | Ordered | home |
| ⏳ à relire | ការបញ្ជាទិញ | Orders | home |
| ⏳ à relire | ការបញ្ជាទិញ (12 ខែ) | Orders (12 months) | home |
| ⏳ à relire | ការបញ្ជាទិញបានបញ្ជាក់៖ %s | Orders confirmed: %s | home |
| ⏳ à relire | ការបញ្ជាទិញត្រូវបញ្ជាក់ | Orders to confirm | home |
| ⏳ à relire | បានទទួលមួយផ្នែក | Partly received | home |
| ⏳ à relire | ក្នុងមួយ | Per | home |
| ⏳ à relire | ឱសថស្ថាន៖ រំលឹកឥណទានពីអ្នកផ្គត់ផ្គង់ដែលយឺត | Pharmacies: remind of late supplier credits | home |
| ⏳ à relire | តារាងតម្លៃ | Price list | home |
| ⏳ à relire | តម្លៃក្នុងមួយឯកតា | Price per unit | home |
| ⏳ à relire | តម្លៃក្នុងមួយឯកតានៃការបញ្ជាទិញចុងក្រោយដែលបានបញ្ជាក់ (12 ខែ)។ | Price per unit of the last confirmed order (12 months). | home |
| ⏳ à relire | តម្លៃត្រូវបានទទួលយកដោយ | Prices accepted by | home |
| ⏳ à relire | តម្លៃត្រូវបានទទួលយកនៅថ្ងៃ | Prices accepted on | home |
| ⏳ à relire | តម្លៃបានមកពីការបញ្ជាទិញដែលបានបញ្ជាក់ក្នុង 12 ខែចុងក្រោយ និងពីតារាងតម្លៃរបស់អ្នកផ្គត់ផ្គង់ ក្នុងមួយឯកតានៃឱសថ (គ្រាប់ គ្រាប់ក្បាលកាប់…)។ អ្នកផ្គត់ផ្គង់ថោកបំផុតមានពណ៌បៃតង ពណ៌ក្រហម៖ ប្រាក់ចំណេញដុលលើតម្លៃលក់សាធារណៈទាបជាងអប្បបរមា។ | Prices come from the purchase orders confirmed in the last 12 months and from the supplier price lists, per unit of the medicine (tablet, capsule…). The cheapest supplier is in green; red: the margin on the public sale price is below the minimum. | home |
| ⏳ à relire | វ៉ារ្យ៉ង់ផលិតផល | Product Variant | home |
| ⏳ à relire | តម្លៃលក់សាធារណៈនៃឱសថក្នុងមួយឯកតា មិនរួមពន្ធ។ | Public sale price of the medicine per unit, excluding taxes. | home |
| ⏳ à relire | តម្លៃលក់សាធារណៈ មិនរួមពន្ធ។ | Public sale price, excluding taxes. | home |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase Order | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញ | Purchase Order Line | home |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase order | home |
| ⏳ à relire | ជួរនៃការបញ្ជាទិញ | Purchase order line | home |
| ⏳ à relire | ការបញ្ជាទិញ | Purchase orders | home |
| ⏳ à relire | តម្លៃទិញនៃការបញ្ជាទិញដើម ក្នុងមួយឯកតា (តម្លៃដើម បើគ្មាន)។ | Purchase price of the original order, per unit (cost if none). | home |
| ⏳ à relire | តម្លៃទិញក្នុងមួយឯកតានៃឱសថ (គ្រាប់ គ្រាប់ក្បាលកាប់…) បន្ទាប់ពីដកការបញ្ចុះតម្លៃ គិតជារូបិយប័ណ្ណរបស់ក្រុមហ៊ុន។ | Purchase price per unit of the medicine (tablet, capsule…), discount deducted, in the currency of the company. | home |
| ⏳ à relire | តម្លៃទិញត្រូវបានទទួលយកដោយ %(user)s ទោះបីប្រាក់ចំណេញដុលទាប៖ %(lines)s | Purchase prices accepted by %(user)s despite a low margin: %(lines)s | home |
| ⏳ à relire | ការកំណត់ការទិញមិនអាចអវិជ្ជមានបានទេ។ | Purchase settings cannot be negative. | home |
| ⏳ à relire | ការទិញ | Purchases | home |
| ⏳ à relire | មូលហេតុ | Reason | home |
| ⏳ à relire | មូលហេតុនៃការលុបចោល | Reason for writing off | home |
| ⏳ à relire | បានទទួល (មិនរួមពន្ធ) | Received (excl. tax) | home |
| ⏳ à relire | ទទួលដោយ | Received by | home |
| ⏳ à relire | បានទទួលសម្រាប់ឱសថស្ថាននេះ | Received for this pharmacy | home |
| ⏳ à relire | រំលឹកឥណទានពីអ្នកផ្គត់ផ្គង់បន្ទាប់ពី (ថ្ងៃ) | Remind of a supplier credit after (days) | home |
| ⏳ à relire | បានរំលឹកនៅថ្ងៃ | Reminded on | home |
| ⏳ à relire | ការរំលឹក នៅពេលឥណទានពីអ្នកផ្គត់ផ្គង់នៅរង់ចាំក្នុងចំនួនថ្ងៃនេះ បន្ទាប់ពីការប្រគល់វិញ។ 0៖ គ្មានការរំលឹក។ | Reminder when a credit from a supplier is still expected this many days after a return. 0: no reminder. | home |
| ⏳ à relire | សំណើសុំតម្លៃត្រូវបានបង្កើត៖ %s | Requests for quotation created: %s | home |
| ⏳ à relire | ការប្រគល់វិញ | Return | home |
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
| ⏳ à relire | ការផ្ទេរ | Transfer | home |
| ⏳ à relire | ការផ្ទេរ | Transfers | home |
| ⏳ à relire | ការផ្ទេរទៅឱសថស្ថាន | Transfers to pharmacies | home |
| ⏳ à relire | ឯកតា | Unit | home |
| ⏳ à relire | ហេតុអ្វីបានជាអ្នកផ្គត់ផ្គង់មិនផ្តល់ឥណទាននេះ… | Why the supplier will not give this credit… | home |
| ⏳ à relire | លុបចោល | Write off | home |
| ⏳ à relire | ការលុបចោល | Write-off | home |
| ⏳ à relire | បានលុបចោល | Written off | home |
| ⏳ à relire | អ្នកមិនមានសិទ្ធិចូលប្រើ %s ទេ។ | You have no access to %s. | home |
| ⏳ à relire | %(amount)s ជាឥណទាន ច្រើនជាងអ្វីដែល %(name)s បានយល់ព្រម (%(approved)s)។ | %(amount)s on credit, more than what %(name)s approved (%(approved)s). | home |
| ⏳ à relire | %s មិនមានសិទ្ធិទិញជាឥណទានទេ៖ មានតែអតិថិជនអាជីព ដែលមានដែនកំណត់ឥណទាន កំណត់ដោយអ្នកគ្រប់គ្រងឱសថស្ថាន។ | %s is not allowed credit: only professional customers with a credit limit, set by a pharmacies manager. | home |
| ⏳ à relire | ជូនចំពោះអតិថិជន វិក្កយបត្រមួយនៃគណនីរបស់អ្នកនៅឱសថស្ថានរបស់យើងបានហួសកំណត់។ សូមមើលរបាយការណ៍គណនីរបស់អ្នកដែលភ្ជាប់មកជាមួយ។ សូមអរគុណសម្រាប់ការទូទាត់ចំនួនទឹកប្រាក់ដែលហួសកំណត់ ឬទាក់ទងមកយើងខ្ញុំប្រសិនបើមានអ្វីមិនច្បាស់។ — | Dear customer, An invoice of your account with our pharmacies is overdue. Please find your statement of account attached. Thank you for paying the overdue amount, or for contacting us if anything is unclear. — | home |
| ⏳ à relire | ការលក់ជាឥណទានឱ្យអតិថិជនដែលមានវិក្កយបត្រយឺតលើសពីនេះ ត្រូវការការយល់ព្រមពីឱសថការី (0៖ មិនពិនិត្យ)។ | A credit sale to a customer with an invoice overdue by more than this needs a pharmacist's approval (0: no check). | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជាឥណទានដែលឱសថការីបានយល់ព្រម (ចុះហត្ថលេខាដោយសញ្ញាសម្គាល់)។ | Amount on credit approved by the pharmacist (signed by the token). | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់ជំពាក់ | Amount owed | home |
| ⏳ à relire | វិក្កយបត្រមួយរបស់អតិថិជននេះហួសកាលកំណត់។ | An invoice of this customer is overdue. | home |
| ⏳ à relire | អនុវត្តនៅម៉ាស៊ីនគិតលុយនៃឱសថស្ថាននីមួយៗ នៅពេលជ្រើសរើសអតិថិជននេះ (ដូចគ្នាគ្រប់សាខា)។ | Applied at the till of every pharmacy when this customer is chosen (the same in all branches). | home |
| ⏳ à relire | យល់ព្រមបន្ទាប់ពី | Approval after | home |
| ⏳ à relire | ជ្រើសរើសអតិថិជនអាជីពដែលទិញជាឥណទាន។ | Choose the professional customer who buys on credit. | home |
| ⏳ à relire | គ្លីនិក | Clinic | home |
| ⏳ à relire | គ្លីនិក អង្គការក្រៅរដ្ឋាភិបាល ក្រុមហ៊ុន និងឱសថស្ថានផ្សេងទៀត។ ផ្តល់ឱ្យពួកគេនូវតារាងតម្លៃអាជីព ដែលអនុវត្តនៅម៉ាស៊ីនគិតលុយ នៅពេលជ្រើសរើស និងដែនកំណត់ឥណទាន ដើម្បីឱ្យពួកគេទិញលើគណនីអតិថិជន។ | Clinics, NGOs, companies and other pharmacies. Give them a professional pricelist, applied at the till when they are chosen, and a credit limit to let them buy on the customer account. | home |
| ⏳ à relire | គ្លីនិក អង្គការក្រៅរដ្ឋាភិបាល ក្រុមហ៊ុន និងឱសថស្ថានផ្សេងទៀត៖ តារាងតម្លៃផ្ទាល់ខ្លួននៅម៉ាស៊ីនគិតលុយ ហើយបើមានដែនកំណត់ឥណទាន ការលក់ជាឥណទានលើគណនីអតិថិជន។ កំណត់ដោយអ្នកគ្រប់គ្រងឱសថស្ថាន។ | Clinics, NGOs, companies and other pharmacies: their own pricelist at the till and, with a credit limit, credit sales on the customer account. Set by a pharmacies manager. | home |
| ⏳ à relire | អនុញ្ញាតឥណទាន | Credit allowed | home |
| ⏳ à relire | ការយល់ព្រមឥណទានបានពិនិត្យដោយម៉ាស៊ីនមេ | Credit approval checked by the server | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការយល់ព្រមឥណទាន | Credit approval token | home |
| ⏳ à relire | ឥណទានយល់ព្រមដោយ | Credit approved by | home |
| ⏳ à relire | ឥណទានយល់ព្រមដោយ %s ដោយម៉ាស៊ីនមេមិនបានពិនិត្យលេខកូដផ្ទៀងផ្ទាត់ (គ្មានអ៊ីនធឺណិត ឬគ្មានលេខកូដ)។ | Credit approved by %s without the server checking their validation code (offline, or no code). | home |
| ⏳ à relire | ឥណទានបានយល់ព្រមរហូតដល់ | Credit approved up to | home |
| ⏳ à relire | ដែនកំណត់ឥណទាន | Credit limit | home |
| ⏳ à relire | លើសដែនកំណត់ឥណទាន %(limit)s៖ ជំពាក់ %(owed)s បូក %(sale)s លើការលក់នេះ។ | Credit limit of %(limit)s exceeded: %(owed)s owed plus %(sale)s on this sale. | home |
| ⏳ à relire | ការលក់ជាឥណទាន | Credit sale | home |
| ⏳ à relire | ការលក់ជាឥណទាន ដោយគ្មានការយល់ព្រមពីឱសថការី៖ %s | Credit sale without a pharmacist's approval: %s | home |
| ⏳ à relire | ការលក់ជាឥណទាន | Credit sales | home |
| ⏳ à relire | ការលក់ជាឥណទានសម្រាប់តែអតិថិជនអាជីពដែលមានដែនកំណត់ឥណទាន។ លើសដែនកំណត់ ឬមានវិក្កយបត្រយឺតលើសពីនេះ ឱសថការីយល់ព្រមដោយលេខកូដផ្ទៀងផ្ទាត់ (0៖ មិនពិនិត្យវិក្កយបត្រយឺត)។ | Credit sales are for professional customers with a credit limit. Above the limit, or with an invoice overdue for longer than this, a pharmacist approves with their validation code (0: no check on overdue invoices). | home |
| ⏳ à relire | ការលក់ជាឥណទានរបស់ %s មិនទាន់ចេញវិក្កយបត្រ | Credit sales of %s not invoiced | home |
| ⏳ à relire | ចំនួនថ្ងៃយឺត | Days overdue | home |
| ⏳ à relire | ចំនួនថ្ងៃចាប់ពីថ្ងៃផុតកំណត់នៃវិក្កយបត្រមិនទាន់បង់ចាស់ជាងគេ (0៖ គ្មានការយឺត)។ | Days since the due date of the oldest unpaid invoice (0: none overdue). | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន | Each credit sale | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន៖ ចេញវិក្កយបត្រភ្លាម។ ប្រចាំខែ៖ នៅថ្ងៃទី១ វិក្កយបត្រមួយសម្រាប់អតិថិជន និងម៉ាស៊ីនគិតលុយនីមួយៗ សម្រាប់ការលក់ជាឥណទាននៃខែមុន។ | Each credit sale: invoiced at once. Monthly: on the 1st, one invoice per customer and till for the credit sales of the past month. | home |
| ⏳ à relire | រាល់ការលក់ជាឥណទាន៖ វិក្កយបត្រចេញភ្លាម តាមលក្ខខណ្ឌទូទាត់របស់អតិថិជន។ ប្រចាំខែ៖ នៅថ្ងៃទី១ វិក្កយបត្រមួយសម្រាប់អតិថិជន និងម៉ាស៊ីនគិតលុយនីមួយៗ ប្រមូលការលក់ជាឥណទាននៃខែមុន។ | Each credit sale: the invoice is made at once, on the customer's payment terms. Monthly: on the 1st, one invoice per customer and till groups the credit sales of the past month. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ អតិថិជនអាជីពដែលមានវិក្កយបត្រយឺតតាមចំនួនថ្ងៃទាំងនេះ ទទួលបានរបាយការណ៍គណនីតាមអ៊ីមែល (បើមានអាសយដ្ឋាន) ហើយឱសថការីទទួលខុសត្រូវទទួលបានសកម្មភាព (0៖ គ្មានការរំលឹកនៅកម្រិតនេះ)។ | Each day, a professional customer with an invoice overdue by these numbers of days receives their statement of account by email (if they have an address) and the responsible pharmacist an activity (0: no reminder at this level). | home |
| ⏳ à relire | ការរំលឹកលើកទី១ (ថ្ងៃយឺត) | First reminder (days overdue) | home |
| ⏳ à relire | ជារូបិយប័ណ្ណរបស់ឱសថស្ថាន។ 0៖ មិនលក់ជាឥណទាន។ លើសពីនេះ ឬមានវិក្កយបត្រយឺតយូរ ការលក់ជាឥណទានត្រូវការការយល់ព្រមពីឱសថការី។ | In the currency of the pharmacies. 0: no credit sales. Above it, or with an invoice long overdue, a credit sale needs a pharmacist's approval. | home |
| ⏳ à relire | ចេញវិក្កយបត្រការលក់ជាឥណទាន | Invoice credit sales | home |
| ⏳ à relire | ចេញវិក្កយបត្រឥឡូវនេះ សម្រាប់ការលក់ជាឥណទានទាំងអស់របស់អតិថិជននេះ ដែលមិនទាន់ចេញវិក្កយបត្រ? | Invoice now all the credit sales of this customer not yet invoiced? | home |
| ⏳ à relire | វិក្កយបត្រយឺត %(days)s ថ្ងៃ។ របាយការណ៍ %(sent)s ។ ទូរស័ព្ទទៅអតិថិជន។ | Invoice overdue by %(days)s days. Statement %(sent)s; call the customer. | home |
| ⏳ à relire | វិក្កយបត្រយឺត %s ថ្ងៃ។ | Invoice overdue by %s days. | home |
| ⏳ à relire | វិក្កយបត្រ | Invoices | account, home |
| ⏳ à relire | ការចេញវិក្កយបត្រការលក់ជាឥណទាន | Invoicing of credit sales | home |
| ⏳ à relire | ការរំលឹកចុងក្រោយ | Last reminder | home |
| ⏳ à relire | ការរំលឹកចុងក្រោយ (ថ្ងៃយឺត) | Last reminder (days overdue) | home |
| ⏳ à relire | ផ្ទុកដោយម៉ាស៊ីនគិតលុយនៃឱសថស្ថាន ហើយអនុវត្តនៅពេលជ្រើសរើសអតិថិជនអាជីពដែលមានវា (ផ្ទាំងលក់ និងទិញ របស់អតិថិជន តារាងតម្លៃអាជីព)។ មិនផ្តល់ជូនអតិថិជនផ្សេងទៀតទេ។ | Loaded by the pharmacy tills and applied when a professional customer who has it (Sales & Purchase tab of the customer, Professional pricelist) is chosen. Not offered to other customers. | home |
| ⏳ à relire | ប្រចាំខែ វិក្កយបត្រមួយក្នុងមួយអតិថិជន | Monthly, one invoice per customer | home |
| ⏳ à relire | អង្គការក្រៅរដ្ឋាភិបាល | NGO | home |
| ⏳ à relire | គ្មានការលក់ជាឥណទានត្រូវចេញវិក្កយបត្រទេ។ | No credit sale to invoice. | home |
| ⏳ à relire | មិនទាន់មានអតិថិជនអាជីពនៅឡើយ | No professional customer yet | home |
| ⏳ à relire | ជាឥណទាន | On credit | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចចេញវិក្កយបត្រការលក់ជាឥណទាន។ | Only a pharmacies manager can invoice the credit sales. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេ ដែលអាចកំណត់អតិថិជនអាជីព ឬដែនកំណត់ឥណទានរបស់វា។ | Only a pharmacies manager can set a professional customer or its credit limit. | home |
| ⏳ à relire | ផ្សេងៗ | Other | home |
| ⏳ à relire | វិក្កយបត្រយឺត៖ យល់ព្រមបន្ទាប់ពី (ថ្ងៃ) | Overdue invoices: approval after (days) | home |
| ⏳ à relire | ផ្នែកនៃការលក់ដែលបង់លើគណនីអតិថិជន។ | Part of the sale paid on the customer account. | home |
| ⏳ à relire | ការរំលឹកការទូទាត់ %(level)s៖ %(customer)s | Payment reminder %(level)s: %(customer)s | home |
| ⏳ à relire | ការរំលឹកការទូទាត់ | Payment reminders | home |
| ⏳ à relire | ការរំលឹកដែលបានផ្ញើសម្រាប់វិក្កយបត្រយឺតបច្ចុប្បន្ន (0៖ គ្មាន)។ | Payment reminders sent for the current overdue invoices (0: none). | home |
| ⏳ à relire | ឱសថស្ថាន៖ វិក្កយបត្រប្រចាំខែនៃការលក់ជាឥណទាន | Pharmacies: monthly invoices of credit sales | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរំលឹកការទូទាត់របស់អតិថិជនអាជីព | Pharmacies: payment reminders of professional customers | home |
| ⏳ à relire | ឱសថការីដែលបានយល់ព្រមការលក់ជាឥណទានលើសដែនកំណត់របស់អតិថិជន ឬមានវិក្កយបត្រយឺតយូរ។ | Pharmacist who approved a credit sale above the customer's limit or with an invoice long overdue. | home |
| ⏳ à relire | ការកំណត់រចនាសម្ព័ន្ធម៉ាស៊ីនគិតលុយ | Point of Sale Configuration | home |
| ⏳ à relire | ការបញ្ជាទិញនៅម៉ាស៊ីនគិតលុយ | Point of Sale Orders | home |
| ⏳ à relire | តារាងតម្លៃ | Pricelist | home |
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
| ⏳ à relire | របាយការណ៍គណនី | Statement of account | home |
| ⏳ à relire | របាយការណ៍គណនី – {{ object.name }} | Statement of account – {{ object.name }} | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយគ្មានអ៊ីនធឺណិត៖ មិនអាចពិនិត្យបំណុលរបស់អតិថិជនបានទេ។ | The till is offline: the customer's debt cannot be checked. | home |
| ⏳ à relire | ការលក់នេះលើសដែនកំណត់ឥណទានរបស់អតិថិជន។ | This sale goes over the customer's credit limit. | home |
| ⏳ à relire | សមតុល្យមិនទាន់បង់នៃគណនីអតិថិជននៅគ្រប់ឱសថស្ថាន បូកការលក់ជាឥណទាននៃវគ្គដែលមិនទាន់បិទ។ | Unpaid balance of the customer account in every pharmacy, plus the credit sales of sessions not yet closed. | home |
| ⏳ à relire | អតិថិជនដើរចូល | a walk-in customer | home |
| ⏳ à relire | ថ្ងៃយឺត | days overdue | home |
| ⏳ à relire | មិនបានផ្ញើ (គ្មានអ៊ីមែល) | not sent (no email) | home |
| ⏳ à relire | បានផ្ញើតាមអ៊ីមែល | sent by email | home |
| ⏳ à relire | %(file)s ជារបស់ឯកសារផ្សេង៖ សូមផ្ទុកឯកសារនេះឡើងម្ដងទៀតនៅលើ %(name)s។ | %(file)s belongs to another document: upload the file again on %(name)s. | home |
| ⏳ à relire | %(name)s រួចរាល់ហើយ៖ %(amount)s និងកូដ KHQR ត្រូវបានផ្ញើទៅអ្នកជំងឺ។ | %(name)s is ready: %(amount)s and the KHQR code are sent to the patient. | home |
| ⏳ à relire | %(name)s រួចរាល់ហើយ៖ %(amount)s ត្រូវបង់ពេលប្រគល់។ | %(name)s is ready: %(amount)s to pay at handover. | home |
| ⏳ à relire | %(patient)s មានការបញ្ជាទិញពីចម្ងាយកំពុងដំណើរការ %(count)s រួចហើយ។ | %(patient)s already has %(count)s remote orders under way. | home |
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
| ⏳ à relire | បិទ | Close | account, account_payment, home, portal, sale, web |
| ⏳ à relire | ការកក់អ្នកដឹកជញ្ជូន | Courier booking | home |
| ⏳ à relire | សេវាដឹកជញ្ជូន | Courier service | home |
| ⏳ à relire | បង្កើតបូតជាមួយ @BotFather ក្នុង Telegram ហើយបិទភ្ជាប់ token របស់វានៅទីនេះ។ សារត្រូវបានអានរៀងរាល់នាទី។ | Create the bot with @BotFather in Telegram and paste its token here. Messages are read every minute. | home |
| ⏳ à relire | បានដឹកដល់ | Delivered | home |
| ⏳ à relire | ដឹកដោយ | Delivered by | home |
| ⏳ à relire | ការដឹកជញ្ជូន | Deliveries | home |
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
| ⏳ à relire | បញ្ចុះតម្លៃ (%) | Discount (%) | account, contract, home |
| ⏳ à relire | ឯកសារដែលអ្នកជំងឺបានផ្ញើ៖ %s | Document sent by the patient: %s | home |
| ⏳ à relire | ឯកសារ | Documents | home, sale |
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
| ⏳ à relire | ភាសា | Language | home |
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
| ⏳ à relire | ការបញ្ជាទិញ | Order | home |
| ⏳ à relire | ការបញ្ជាទិញ %(name)s ត្រូវបានប្រគល់ហើយ។ សូមឱ្យឆាប់បានជាសះស្បើយ! | Order %(name)s handed over. Get well soon! | home |
| ⏳ à relire | ការបញ្ជាទិញរួចរាល់ | Order ready | home |
| ⏳ à relire | ការបញ្ជាទិញដែលអ្នកជំងឺផ្ញើទៅបូត Telegram របស់ឱសថស្ថាន ឬបញ្ចូលនៅទីនេះសម្រាប់ការបញ្ជាទិញដែលទទួលបានតាម ទូរស័ព្ទ Facebook ឬ WhatsApp។ ពួកវាត្រូវរៀបចំនៅម៉ាស៊ីនគិតលុយ។ | Orders sent by patients to the Telegram bot of the pharmacies, or entered here for orders received by phone, Facebook or WhatsApp. They are prepared at the till. | home |
| ⏳ à relire | កំពុងដឹកជញ្ជូន | Out for delivery | home |
| ⏳ à relire | បានបង់ %(amount)s តាម KHQR៖ សូមសងប្រាក់ឱ្យអ្នកជំងឺវិញពីកម្មវិធីធនាគារ។ | Paid %(amount)s by KHQR: refund the patient from the banking app. | home |
| ⏳ à relire | បានបង់តាម KHQR | Paid by KHQR | home |
| ⏳ à relire | បានបង់នៅថ្ងៃ | Paid on | home |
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
| ⏳ à relire | ការរៀបចំ | Preparation | home |
| ⏳ à relire | រៀបចំ | Prepare | home |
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
| ⏳ à relire | រួចរាល់ | Ready | home |
| ⏳ à relire | រួចរាល់ %s ថ្ងៃហើយ តែមិនទាន់មកយក។ | Ready for %s days and not collected. | home |
| ⏳ à relire | រួចរាល់នៅថ្ងៃ | Ready on | home |
| ⏳ à relire | ការបញ្ជាទិញរួចរាល់ដែលមិនទាន់មកយក៖ អ្នកជំងឺត្រូវបានរំលឹក បន្ទាប់មកការបោះបង់ត្រូវបានស្នើទៅឱសថការីទទួលខុសត្រូវ។ | Ready orders not collected: the patient is reminded, then cancellation is proposed to the responsible pharmacist. | home |
| ⏳ à relire | ធ្វើឱ្យថ្មី | Refresh | home |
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
| ⏳ à relire | ការលក់ | Sale | home |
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
| ⏳ à relire | ជំហាន | Step | home |
| ⏳ à relire | បូត Telegram | Telegram bot | home |
| ⏳ à relire | Token របស់បូត Telegram | Telegram bot token | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅ Telegram បានទេ៖ %s | Telegram cannot be reached: %s | home |
| ⏳ à relire | ការជជែក Telegram | Telegram chat | home |
| ⏳ à relire | ការសន្ទនា Telegram | Telegram conversation | home |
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
| ⏳ à relire | វត្តមាន | Attendance | home |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាន | Attendance kiosk | home |
| ⏳ à relire | វត្តមាន | Attendances | home |
| ⏳ à relire | វត្តមានគ្មានម៉ោងចេញ | Attendances without check-out | home |
| ⏳ à relire | សាខានៃក្រុមហ៊ុនដែលដំណើរការឱសថស្ថាននេះ។ បង្កើតជាមួយឱសថស្ថាន។ | Branch of the company that runs this pharmacy. Created with the pharmacy. | home |
| ⏳ à relire | អាចអនុម័តវេជ្ជបញ្ជា និងការលើកលែងនៃការផ្តល់ឱសថនៅបេឡាដោយប្រើលេខ PIN របស់ខ្លួន។ | Can approve prescriptions and dispensing exceptions at the till with their PIN. | home |
| ⏳ à relire | ចុះវត្តមានចូល | Check in | home |
| ⏳ à relire | ចុះវត្តមានចេញ | Check out | home |
| ⏳ à relire | ការចេញដែលភ្លេច ឬបិទដោយស្វ័យប្រវត្តិ៖ ត្រូវកែមុនពេលបើកប្រាក់ខែ។ | Check-outs forgotten or closed automatically: to correct before the payroll. | home |
| ⏳ à relire | ពិនិត្យរៀងរាល់ 15 នាទី៖ បេឡាបើក ខណៈគ្មានឱសថការីនៃឱសថស្ថានចុះវត្តមាន។ | Checked every 15 minutes: a till open while no pharmacist of the pharmacy is checked in. | home |
| ⏳ à relire | បានចុះវត្តមាន | Checked in | home |
| ⏳ à relire | សូមជ្រើសរើសសប្តាហ៍ពីរផ្សេងគ្នា។ | Choose two different weeks. | home |
| ⏳ à relire | ចម្លង | Copy | auth_totp_portal, home, sale |
| ⏳ à relire | ចម្លងសប្តាហ៍មួយ | Copy a week | home |
| ⏳ à relire | ចម្លងវេនរបស់សប្តាហ៍មួយ | Copy a week of shifts | home |
| ⏳ à relire | ចម្លងសប្តាហ៍មួយទៅសប្តាហ៍បន្ទាប់ដោយ « ចម្លងសប្តាហ៍មួយ » រួចពិនិត្យថាមានឱសថការីតាមផែនការពេញម៉ោងបើក ដោយ « ការគ្របដណ្តប់ដោយឱសថការី »។ | Copy a week to the next one with « Copy a week », then check that a pharmacist is planned during all the opening hours with « Pharmacist coverage ». | home |
| ⏳ à relire | ចម្លងសប្តាហ៍នៃ | Copy the week of | home |
| ⏳ à relire | ថ្ងៃ | Day | home |
| ⏳ à relire | ថ្ងៃធ្វើការ | Days worked | home |
| ⏳ à relire | បុគ្គលិក | Employees | home |
| ⏳ à relire | ទទេ៖ នៅតែគ្មានឱសថការី។ | Empty: still without a pharmacist. | home |
| ⏳ à relire | ការពន្យល់ | Explanation | home |
| ⏳ à relire | ម៉ោងបន្ថែម | Extra hours | home |
| ⏳ à relire | ផ្អែកលើវត្តមាន និងវេនប្រចាំខែ។ មិនគណនាប្រាក់ខែទេ (Odoo Payroll ជាកម្មវិធី Enterprise)៖ សូមផ្តល់របាយការណ៍នេះទៅអ្នកបើកប្រាក់ខែ។ | From the attendances and the shifts of the month. No payroll is computed (Odoo Payroll is an Enterprise app): give this statement to whoever pays the salaries. | home |
| ⏳ à relire | ម៉ោង | Hours | base, home, uom |
| ⏳ à relire | ម៉ោងតាមផែនការ | Hours planned | home |
| ⏳ à relire | របាយការណ៍ម៉ោងធ្វើការ | Hours statement | home |
| ⏳ à relire | ម៉ោងធ្វើការ | Hours worked | home |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមានត្រូវបានរារាំងរហូតដល់ | Kiosk blocked until | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពចុងក្រោយដោយ | Last Updated by | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពចុងក្រោយនៅ | Last Updated on | home |
| ⏳ à relire | មកយឺត | Late arrivals | home |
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
| ⏳ à relire | កំពុងបន្ត | Ongoing | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលរៀបចំវេន។ | Only a pharmacies manager plans the shifts. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានទេដែលអានរបាយការណ៍ម៉ោងធ្វើការ។ | Only a pharmacies manager reads the hours statement. | home |
| ⏳ à relire | មានតែអ្នកប្រើបេឡាទេដែលអាចធ្វើបាន។ | Only till users can do this. | home |
| ⏳ à relire | បើកដោយគ្មានឱសថការីចុះវត្តមាន | Open without a pharmacist checked in | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការី | Opening hours without a pharmacist | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការីនៅសប្តាហ៍ក្រោយ | Opening hours without a pharmacist next week | home |
| ⏳ à relire | ម៉ោងបើកដោយគ្មានឱសថការីតាមផែនការ | Opening hours without a pharmacist planned | home |
| ⏳ à relire | រយៈពេលគ្មានឱសថការី | Period without a pharmacist | home |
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
| ⏳ à relire | របាយការណ៍ | Statement | home |
| ⏳ à relire | ម៉ាស៊ីនចុះវត្តមាននៃឱសថស្ថានតែងតែសួរលេខ PIN របស់បុគ្គលិក។ | The attendance kiosk of a pharmacy always asks for the employee's PIN. | home |
| ⏳ à relire | វេននៃសប្តាហ៍ទីមួយត្រូវបានចម្លងទៅថ្ងៃដូចគ្នានៃសប្តាហ៍ទីពីរ ហើយវេនដែលជាន់វេនផ្សេងទៀតរបស់បុគ្គលិកត្រូវបានរំលង។ | The shifts of the first week are copied to the same days of the second one; a shift that would overlap another shift of the employee is skipped. | home |
| ⏳ à relire | អ្នកប្រើរបស់បុគ្គលិកនេះជាអ្នកគ្រប់គ្រងឱសថស្ថាន៖ គាត់អាចអនុញ្ញាតដោយលេខកូដផ្ទៀងផ្ទាត់ នូវការលក់ដែលត្រូវការឱសថការី នៅពេលគ្មានឱសថការីចុះវត្តមាន។ | The user of this employee is a pharmacies manager: they can allow, with their validation code, a sale that needs a pharmacist when none is checked in. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនអាចអនុញ្ញាតការលក់ដោយគ្មានឱសថការីបានទេ។ | This employee cannot allow a sale without a pharmacist. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនធ្វើការនៅឱសថស្ថាននេះទេ។ | This employee does not work in this pharmacy. | home |
| ⏳ à relire | បុគ្គលិកនេះគ្មានលេខកូដផ្ទៀងផ្ទាត់ទេ៖ សូមចុះវត្តមាននៅម៉ាស៊ីនចុះវត្តមាន។ | This employee has no validation code: check in at the attendance kiosk. | home |
| ⏳ à relire | បេឡានេះមិនមែនជាបេឡារបស់ឱសថស្ថានទេ។ | This till is not a pharmacy till. | home |
| ⏳ à relire | បេឡា %s | Till %s | home |
| ⏳ à relire | ដល់ | To | home |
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
| ⏳ à relire | រង្វាន់ភក្ដីភាព | Loyalty Reward | home |
| ⏳ à relire | ច្បាប់ភក្ដីភាព | Loyalty Rule | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃភក្ដីភាព %(discount)s លើផលិតផលមិនមែនឱសថ %(other)s៖ ឱសថត្រូវបានបញ្ចុះតម្លៃ។ | Loyalty discount of %(discount)s on %(other)s of products that are not medicines: medicines were discounted. | home |
| ⏳ à relire | កម្មវិធីភក្ដីភាព | Loyalty programs | home |
| ⏳ à relire | ឱសថត្រូវបានផ្ដល់ជារង្វាន់ភក្ដីភាព៖ %s។ | Medicine given as a loyalty reward: %s. | home |
| ⏳ à relire | មិនទាន់មានកម្មវិធីភក្ដីភាពនៅឡើយ | No loyalty program yet | home |
| ⏳ à relire | ពិន្ទុ និងរង្វាន់នៅម៉ាស៊ីនគិតលុយនៃឱសថស្ថាន។ ឱសថមិនដែលទទួលបានពិន្ទុ មិនដែលបញ្ចុះតម្លៃដោយ រង្វាន់ ហើយមិនដែលផ្តល់ឱ្យដោយឥតគិតថ្លៃទេ។ អតិថិជនអាជីពមិនសន្សំពិន្ទុទេ។ | Points and rewards at the pharmacy tills. Medicines never earn points, are never discounted by a reward and are never given away; professional customers do not earn points. | home |
| ⏳ à relire | ការសងប្រាក់វិញ %(count)s ដង សរុប %(amount)s ក្នុងរយៈពេល %(days)s ថ្ងៃ ធៀបនឹងការលក់ %(sales)s (ជូនដំណឹងលើសពី %(limit)s %%)។ សូមមើល របាយការណ៍ › ការបញ្ចុះតម្លៃ និងការសងប្រាក់វិញ។ | %(count)s refund(s) for %(amount)s in %(days)s days, against %(sales)s of sales (alert above %(limit)s %%). See Reporting › Discounts and refunds. | home |
| ⏳ à relire | %(order)s៖ %(amount)s, %(state)s | %(order)s: %(amount)s, %(state)s | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង %(allergies)s។ នៅតែលក់ %(product)s ឬ? | %(patient)s is allergic to %(allergies)s. Sell %(product)s anyway? | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង៖ %(details)s។ នៅតែបញ្ជាក់ការលក់ឬ? | %(patient)s is allergic to: %(details)s. Validate the sale anyway? | home |
| ⏳ à relire | %(product)s — %(price)s — មានក្នុងស្តុក %(stock)s | %(product)s — %(price)s — %(stock)s in stock | home |
| ⏳ à relire | %(product)s ៖ បានអនុម័តដោយ %(pharmacist)s ដោយម៉ាស៊ីនមេមិនបានពិនិត្យលេខកូដផ្ទៀងផ្ទាត់របស់គាត់ (គ្មានអ៊ីនធឺណិត ឬគ្មានលេខកូដ)។ | %(product)s: approved by %(pharmacist)s without the server checking their validation code (offline, or no code). | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s ត្រូវបានប្រមូលមកវិញ។ សូមប្រាប់អតិថិជនឱ្យយកវាមកវិញ។ | %(product)s: lot %(lot)s is recalled. Tell the customer to bring it back. | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s បានផុតកំណត់នៅពេលលក់។ | %(product)s: lot %(lot)s was expired when sold. | home |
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
| ⏳ à relire | (អ្នកជំងឺ ៣០ ថ្ងៃចុងក្រោយ) | (patient, last 30 days) | home |
| ⏳ à relire | លេខ 6 ដល់ 12 ខ្ទង់ ដែលឱសថការីវាយបញ្ចូលដើម្បីយល់ព្រមវេជ្ជបញ្ជា ឬការលើកលែងនៅម៉ាស៊ីនគិតលុយ និងដោយបុគ្គលិកណាម្នាក់ដែលបិទម៉ាស៊ីនគិតលុយដែលមានគម្លាតសាច់ប្រាក់។ ត្រូវបានផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេ មិនដែលផ្ញើទៅម៉ាស៊ីនគិតលុយទេ៖ ខុសពីលេខ PIN របស់ម៉ាស៊ីនគិតលុយ។ | 6 to 12 digits, typed by the pharmacist to approve a prescription or an exception at the till, and by any employee who closes a till with a cash difference. Checked by the server, never sent to the till: different from the till PIN. | home |
| ⏳ à relire | ៖ បុគ្គលិកដែលបិទម៉ាស៊ីនគិតលុយទទួលខុសត្រូវចំពោះវា។ គាត់បញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់។ | : the employee who closes the till is responsible for it. They confirm with their validation code. | home |
| ⏳ à relire | បានកំណត់លេខកូដផ្ទៀងផ្ទាត់។ គ្មានលេខកូដផ្ទៀងផ្ទាត់៖ ការយល់ព្រម និងការបិទម៉ាស៊ីនគិតលុយ មិនត្រូវបានផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេទេ។ | A validation code is set. No validation code: approvals and closings at the till are not checked by the server. | home |
| ⏳ à relire | ត្រូវពិនិត្យ៖ | To check: | home |
| ⏳ à relire | ការផ្តល់ឱសថដែលមាន uuid នេះមានរួចហើយ។ | A dispensing with this uuid already exists. | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃច្រើនជាងនេះលើជួរមួយ ត្រូវការការយល់ព្រមពីឱសថការីនៅម៉ាស៊ីនគិតលុយ។ 0៖ គ្មានការត្រួតពិនិត្យ។ | A larger discount on a line needs the approval of a pharmacist at the till. 0: no control. | home |
| ⏳ à relire | ឱសថការីត្រូវយល់ព្រមលើការបញ្ចុះតម្លៃ ឬការសងប្រាក់វិញនេះ ប៉ុន្តែគ្មានឱសថការីត្រូវបានកំណត់នៅម៉ាស៊ីនគិតលុយនេះទេ។ | A pharmacist must approve this discount or refund, but no pharmacist is set up on this till. | home |
| ⏳ à relire | ឱសថការីត្រូវអនុម័តឱសថនេះ ប៉ុន្តែគ្មានឱសថការីត្រូវបានកំណត់នៅបញ្ជរគិតប្រាក់នេះទេ (បុគ្គលិកដែលធីក «ឱសថការី» ហើយបើក «ចូលដោយបុគ្គលិក»)។ | A pharmacist must approve this medicine, but no pharmacist is set up on this till (employees with « Pharmacist » ticked, and « Log in with Employees » enabled). | home |
| ⏳ à relire | អាយុ | Age | home |
| ⏳ à relire | ការជូនដំណឹងដែលបានបញ្ជាក់ | Alerts confirmed | home |
| ⏳ à relire | អាឡែស៊ី (ឈ្មោះទូទៅ) | Allergies (generic names) | home |
| ⏳ à relire | អាឡែស៊ី (ថ្នាក់ព្យាបាល) | Allergies (therapeutic classes) | home |
| ⏳ à relire | អាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergies (till) | home |
| ⏳ à relire | អាឡែស៊ី | Allergy | home |
| ⏳ à relire | កូនសោអាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergy keys (till) | home |
| ⏳ à relire | ពិនិត្យដោយម៉ាស៊ីនមេជានិច្ច (មិនអនុម័តពេលគ្មានអ៊ីនធឺណិត) | Always verified by the server (no approval offline) | home |
| ⏳ à relire | វេជ្ជបញ្ជាផ្សេងទៀត… | Another prescription… | home |
| ⏳ à relire | ការយល់ព្រមបានពិនិត្យដោយម៉ាស៊ីនមេ | Approval checked by the server | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការយល់ព្រម | Approval token | home |
| ⏳ à relire | អនុម័ត | Approve | home |
| ⏳ à relire | យល់ព្រមនៅម៉ាស៊ីនគិតលុយដោយលេខកូដបញ្ជាក់របស់ឱសថការី ដូចវេជ្ជបញ្ជា។ ជួរដែលបានលុបពីការលក់ត្រូវបានកត់ត្រា។ | Approved at the till with a pharmacist's validation code, like prescriptions. Lines deleted from a sale are recorded. | home |
| ⏳ à relire | អនុម័តដោយ | Approved by | home |
| ⏳ à relire | អនុម័តដោយឱសថការី | Approved by pharmacist | home |
| ⏳ à relire | អនុម័តនៅ | Approved on | home |
| ⏳ à relire | បានយល់ព្រមរហូតដល់ | Approved up to | home |
| ⏳ à relire | ទាមទារលេខ PIN របស់ឱសថការីដើម្បីអនុម័តវេជ្ជបញ្ជា ទោះបីបុគ្គលិកដែលចូលបញ្ជរគិតប្រាក់ជាឱសថការីក៏ដោយ។ | Ask for a pharmacist's PIN to approve a prescription even when the employee logged in at the till is a pharmacist. | home |
| ⏳ à relire | លេខសម្គាល់គណនី Bakong | Bakong account ID | home |
| ⏳ à relire | គណនី Bakong របស់ឱសថស្ថាននេះ (ឧ. pharmacy@aclb)។ «កំណត់ KHQR» បង្កើតទិនានុប្បវត្តិធនាគារ និងមធ្យោបាយទូទាត់ KHQR (ដុល្លារ និងរៀល) សម្រាប់បញ្ជរគិតប្រាក់របស់វា។ | Bakong account of this pharmacy (e.g. pharmacy@aclb). « Set up KHQR » creates its bank journal and the KHQR payment methods (dollars and riels) of its tills. | home |
| ⏳ à relire | ពុម្ពអក្សរទាំងពីរត្រូវបានបញ្ចូលក្នុងបញ្ជរគិតប្រាក់ ដូច្នេះបង្កាន់ដៃបោះពុម្ពដូចគ្នានៅលើគ្រប់ឧបករណ៍។ | Both fonts are embedded in the till, so receipts print the same on every device. | home |
| ⏳ à relire | ប្រអប់ / បន្ទះ | Box / blister | home |
| ⏳ à relire | តាមលំនាំដើម ឱសថការីដែលបានចូលបញ្ជរគិតប្រាក់ អនុម័តវេជ្ជបញ្ជាដោយមិនចាំបាច់វាយលេខ PIN ម្តងទៀត។ | By default, a pharmacist logged in at the till approves prescriptions without typing their PIN again. | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ | Cash difference of | home |
| ⏳ à relire | គម្លាតសាច់ប្រាក់ %(value)s នៅ %(session)s | Cash difference of %(value)s at %(session)s | home |
| ⏳ à relire | អ្នកគិតលុយ | Cashiers | home |
| ⏳ à relire | ពិនិត្យមុនពេលលក់ | Check before selling | home |
| ⏳ à relire | ពិនិត្យការលក់ %s | Check the sale %s | home |
| ⏳ à relire | បានពិនិត្យ លក់ | Checked, sell | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថការីដែលអនុម័ត។ | Choose the pharmacist who approves. | home |
| ⏳ à relire | សូមជ្រើសរើសអ្នកបិទម៉ាស៊ីនគិតលុយ ហើយវាយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់។ | Choose who closes the till and type their validation code. | home |
| ⏳ à relire | ជំងឺរ៉ាំរ៉ៃ ការមានផ្ទៃពោះ ការព្យាបាលបច្ចុប្បន្ន… | Chronic conditions, pregnancy, current treatments… | home |
| ⏳ à relire | បិទដោយគ្មានលេខកូដ | Close without a code | home |
| ⏳ à relire | បិទដោយ | Closed by | home |
| ⏳ à relire | លេខកូដបានពិនិត្យដោយម៉ាស៊ីនមេ | Code checked by the server | home |
| ⏳ à relire | ឈ្មោះទូទៅបំបែកដោយក្បៀស ឧ. amoxicillin, aspirin។ បញ្ជរគិតប្រាក់ព្រមានមុនពេលលក់។ | Comma-separated generic names, e.g. amoxicillin, aspirin. The till warns before selling them. | home |
| ⏳ à relire | បញ្ជាក់ ហើយបិទ | Confirm and close | home |
| ⏳ à relire | បានបញ្ជាក់ដោយលេខកូដ | Confirmed by code | home |
| ⏳ à relire | បានបញ្ជាក់ដោយអ្នកគិតលុយ ប៉ុន្តែ Bakong មិនបង្ហាញទេ៖ សូមពិនិត្យក្នុងកម្មវិធីធនាគារ។ | Confirmed by the cashier, but Bakong does not show them: check them in the banking app. | home |
| ⏳ à relire | បានយល់ព្រមនៅ | Consent given on | home |
| ⏳ à relire | យល់ព្រមឱ្យរក្សាទុកទិន្នន័យសុខភាព | Consent to keep health data | home |
| ⏳ à relire | ករណីហាមប្រើ និងអន្តរកម្មឱសថ ដែលបង្ហាញនៅម៉ាស៊ីនគិតលុយ ហើយបានបញ្ជាក់មុនពេលលក់។ | Contraindications and drug interactions shown at the till and confirmed before the sale. | home |
| ⏳ à relire | ជួរដែលបានលុប | Deleted lines | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃ / ការសងប្រាក់វិញ យល់ព្រមដោយ | Discount / refund approved by | home |
| ⏳ à relire | បញ្ចុះតម្លៃលើសពី %(limit)s %%៖ %(products)s | Discount above %(limit)s %%: %(products)s | home |
| ⏳ à relire | ការបញ្ចុះតម្លៃដែលបានផ្តល់ | Discount given | home |
| ⏳ à relire | បញ្ចុះតម្លៃ %(discount)s %% ដោយគ្មានការយល់ព្រមពីឱសថការី (កម្រិត %(limit)s %%)។ | Discount of %(discount)s %% without a pharmacist's approval (limit %(limit)s %%). | home |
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
| ⏳ à relire | វេជ្ជ. … | Dr … | home |
| ⏳ à relire | រៀងរាល់សប្តាហ៍ បុគ្គលិកដែលការសងប្រាក់វិញលើសពីភាគរយនេះនៃការលក់របស់ខ្លួន ត្រូវបានរាយការណ៍ទៅអ្នកគ្រប់គ្រងឱសថស្ថាន។ 0៖ គ្មានការជូនដំណឹង។ | Each week, an employee whose refunds are above this share of their sales is reported to the pharmacies managers. 0: no alert. | home |
| ⏳ à relire | បុគ្គលិកដែលបានចូលម៉ាស៊ីនគិតលុយនៅពេលបិទ៖ ទទួលខុសត្រូវចំពោះគម្លាតសាច់ប្រាក់។ | Employee logged in at the till when it was closed: responsible for the cash difference. | home |
| ⏳ à relire | បុគ្គលិកដែលបានទទួលប្រាក់ក្នុងវគ្គនេះ។ | Employees who took payments during the session. | home |
| ⏳ à relire | បើក « Log in with Employees » នៅលើ %s ៖ ឱសថការីអនុម័តវេជ្ជបញ្ជាដោយប្រើលេខ PIN របស់ពួកគេ។ | Enable « Log in with Employees » on %s: the pharmacists approve prescriptions with their PIN. | home |
| ⏳ à relire | សូមបញ្ចូលលេខសម្គាល់ Bakong របស់ឱសថស្ថាន ឧ. pharmacy@aclb។ | Enter the Bakong account ID of the pharmacy, e.g. pharmacy@aclb. | home |
| ⏳ à relire | សូមបញ្ចូលទីក្រុងរបស់ឱសថស្ថាន៖ កូដ KHQR បង្ហាញវាដល់អតិថិជន។ | Enter the city of the pharmacy: KHQR codes show it to the customer. | home |
| ⏳ à relire | សូមបញ្ចូលឈ្មោះអ្នកជំងឺ។ | Enter the patient's name. | home |
| ⏳ à relire | សូមបញ្ចូលវេជ្ជបណ្ឌិតដែលចេញវេជ្ជបញ្ជា។ | Enter the prescriber. | home |
| ⏳ à relire | សូមបញ្ចូលកាលបរិច្ឆេទវេជ្ជបញ្ជា។ | Enter the prescription date. | home |
| ⏳ à relire | សូមបញ្ចូលលេខវេជ្ជបញ្ជា។ | Enter the prescription number. | home |
| ⏳ à relire | ឱសថស្មើគ្នា | Equivalents | home |
| ⏳ à relire | ឱសថស្មើនឹង %s ដែលមានក្នុងស្តុក | Equivalents of %s in stock | home |
| ⏳ à relire | ការសងប្រាក់វិញនីមួយៗនៅម៉ាស៊ីនគិតលុយ ត្រូវការការយល់ព្រមពីឱសថការី។ | Every refund at the till needs the approval of a pharmacist. | home |
| ⏳ à relire | ការលើកលែង | Exception | home |
| ⏳ à relire | ការលើកលែងដោយគ្មានវេជ្ជបញ្ជា | Exception without prescription | home |
| ⏳ à relire | ការលើកលែង – %s | Exception – %s | home |
| ⏳ à relire | ឱសថផុតកំណត់ | Expired medicine | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ | Fixed till rate | home |
| ⏳ à relire | ពុម្ពអក្សរដែលបញ្ចូលក្នុងបញ្ជរគិតប្រាក់សម្រាប់អក្សរខ្មែរលើបង្កាន់ដៃ (D14)។ | Font embedded in the till for the Khmer text of receipts (D14). | home |
| ⏳ à relire | សូមបញ្ជាក់មូលហេតុនៃការលើកលែង។ | Give the reason for the exception. | home |
| ⏳ à relire | សូមផ្តល់មូលហេតុ។ | Give the reason. | home |
| ⏳ à relire | មានលេខកូដផ្ទៀងផ្ទាត់ | Has a validation code | home |
| ⏳ à relire | សុខភាព | Health | home |
| ⏳ à relire | កំណត់ចំណាំសុខភាព | Health notes | home |
| ⏳ à relire | មន្ទីរពេទ្យ / គ្លីនិក | Hospital / clinic | home |
| ⏳ à relire | លេខសម្គាល់ | ID | home |
| ⏳ à relire | នៅកម្ពុជា ជាញឹកញាប់គេមិនបង្ហាញវេជ្ជបញ្ជាទេ៖ តាមលំនាំដើម បញ្ជរគិតប្រាក់ស្នើឱ្យកត់ត្រាវេជ្ជបញ្ជា ដោយមិនរារាំងការលក់។ | In Cambodia prescriptions are often not presented: by default the till offers to record one, without blocking the sale. | home |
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
| ⏳ à relire | ឱសថក្នុង ៣០ ថ្ងៃចុងក្រោយ (ម៉ាស៊ីនគិតលុយ) | Medicines of the last 30 days (till) | home |
| ⏳ à relire | ឱសថដែលបានលក់ឱ្យអ្នកជំងឺនេះក្នុងរយៈពេល ៣០ ថ្ងៃចុងក្រោយ៖ ម៉ាស៊ីនគិតលុយពិនិត្យអន្តរកម្មជាមួយពួកវា។ | Medicines sold to this patient in the last 30 days: the till checks drug interactions with them. | home |
| ⏳ à relire | ការចុះបញ្ជីនៅក្រសួង | Ministry registration | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ តែងតែត្រូវការវេជ្ជបញ្ជាដែលឱសថការីអនុម័ត ទោះបីការកំណត់សម្រាប់ឱសថតាមវេជ្ជបញ្ជាយ៉ាងណាក៏ដោយ។ | Narcotics and psychotropics always need a prescription approved by a pharmacist, whatever the setting for prescription-only medicines. | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ៖ វេជ្ជបញ្ជាដែលឱសថការីអនុម័ត គ្មានការលើកលែង។ | Narcotics and psychotropics: prescription approved by a pharmacist, no exception. | home |
| ⏳ à relire | សារធាតុញៀន៖ ត្រូវមានវេជ្ជបញ្ជាជានិច្ច | Narcotics: prescription always required | home |
| ⏳ à relire | លេខកូដថ្មី (6 ដល់ 12 ខ្ទង់) | New code (6 to 12 digits) | home |
| ⏳ à relire | គ្មានបុគ្គលិកណាម្នាក់នៃម៉ាស៊ីនគិតលុយនេះមានលេខកូដផ្ទៀងផ្ទាត់ទេ៖ គម្លាតនឹងត្រូវរាយការណ៍ថាមិនទាន់បញ្ជាក់។ | No employee of this till has a validation code: the difference will be reported as not confirmed. | home |
| ⏳ à relire | គ្មានឱសថស្មើនឹង %s ក្នុងស្តុកទេ។ | No equivalent of %s in stock. | home |
| ⏳ à relire | មិនអនុញ្ញាតការលើកលែងសម្រាប់សារធាតុញៀន ឬចិត្តសាស្ត្រទេ៖ ត្រូវមានវេជ្ជបញ្ជា។ | No exception is allowed for a narcotic or psychotropic: a prescription is required. | home |
| ⏳ à relire | គ្មានស្លាក | No labels | home |
| ⏳ à relire | គ្មានឡូត៍ | No lot available | home |
| ⏳ à relire | គ្មានឡូត៍ណាមួយនៃ %s អាចលក់បាននៅឱសថស្ថាននេះទេ (មិនរាប់បញ្ចូលឡូត៍ផុតកំណត់ និងឡូត៍ដែលត្រូវប្រមូលមកវិញ)។ | No lot of %s can be sold in this pharmacy (expired and recalled lots are excluded). | home |
| ⏳ à relire | មិនសួរ | Not asked | home |
| ⏳ à relire | ឡូត៍មិនគ្រប់គ្រាន់ ៖ បរិមាណត្រូវបានបែងចែកទៅឡូត៍បន្ទាប់ (ផុតកំណត់មុន លក់មុន)។ %s | Not enough left in the lot: split over the next lots (first to expire first). %s | home |
| ⏳ à relire | កំណត់ចំណាំ (ឧ. អង្រួនឱ្យល្អ) | Note (e.g. shake well) | home |
| ⏳ à relire | លេខអាជ្ញាប័ណ្ណដែលកំពុងមានសុពលភាព បោះពុម្ពលើបង្កាន់ដៃ។ | Number of the licence in force, printed on receipts. | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស ដូចនៅលើវិក្កយបត្រ។ អត្រាថេរ៖ អត្រាដែលបិទនៅហាង ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC), as on invoices. Fixed rate: the rate posted in the shop, for example 4,000 riels per dollar. | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស។ អត្រាថេរ៖ អត្រាដែលបិទនៅឱសថស្ថាន ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC). Fixed rate: the rate posted in the pharmacy, for example 4,000 riels per dollar. | home |
| ⏳ à relire | គ្មានអ៊ីនធឺណិត ៖ ម៉ាស៊ីនមេមិនអាចពិនិត្យលេខកូដផ្ទៀងផ្ទាត់បានទេ។ សូមវាយលេខ PIN បេឡារបស់ឱសថការីជំនួសវិញ ៖ ការចែកចាយនឹងត្រូវបានរាយការណ៍ដើម្បីត្រួតពិនិត្យ។ | Offline: the server cannot check the validation code. Enter the pharmacist's till PIN instead; the dispensing will be flagged for review. | home |
| ⏳ à relire | នៅលើម៉ាស៊ីនបោះពុម្ពស្លាក | On a label printer | home |
| ⏳ à relire | នៅលើម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ | On the receipt printer | home |
| ⏳ à relire | ស្លាកមួយសម្រាប់ឱសថនីមួយៗ បន្ទាប់ពីបង្កាន់ដៃ។ ម៉ាស៊ីនបោះពុម្ពបង្កាន់ដៃ៖ ក្រដាសរមូរដដែល កាត់មួយដងសម្រាប់ស្លាកនីមួយៗ។ ម៉ាស៊ីនបោះពុម្ពស្លាក៖ ម៉ាស៊ីនបោះពុម្ពរបស់កុំព្យូទ័រ បោះពុម្ពដោយកម្មវិធីរុករកតាមទំហំខាងក្រោម។ | One label per medicine after the receipt. Receipt printer: same roll, one cut per label. Label printer: printer of the computer, printed by the browser at the size below. | home |
| ⏳ à relire | ស្លាកមួយសម្រាប់ឱសថនីមួយៗ បន្ទាប់ពីបង្កាន់ដៃ៖ របៀបប្រើជាភាសាខ្មែរ និងអង់គ្លេស ជាមួយរូបតំណាង។ | One label per medicine after the receipt: posology in Khmer and English with pictograms. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចរៀបចំការទូទាត់ KHQR បាន។ | Only a pharmacies manager can set up KHQR payments. | home |
| ⏳ à relire | មានតែអ្នកប្រើប្រាស់បេឡាប៉ុណ្ណោះដែលអាចពិនិត្យលេខកូដរបស់ឱសថការីបាន។ | Only till users can check a pharmacist's code. | home |
| ⏳ à relire | ស្រេចចិត្ត | Optional | home |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញ | Order lines | home |
| ⏳ à relire | PIN សូម្បីតែឱសថការីដែលបានចូល | PIN even for the logged-in pharmacist | home |
| ⏳ à relire | ទូរស័ព្ទអ្នកជំងឺ | Patient phone | home |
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
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Order Lines | home |
| ⏳ à relire | ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Orders | home |
| ⏳ à relire | វគ្គនៃផ្ទាំងលក់ | Point of Sale Session | home |
| ⏳ à relire | វេជ្ជបណ្ឌិតចេញវេជ្ជបញ្ជា | Prescriber | home |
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
| ⏳ à relire | មូលហេតុនៃការបញ្ចុះតម្លៃ / ការសងប្រាក់វិញ | Reason for the discount / refund | home |
| ⏳ à relire | មូលហេតុនៃការលើកលែង | Reason for the exception | home |
| ⏳ à relire | ត្រូវប្រមូលមកវិញ | Recalled | home |
| ⏳ à relire | ត្រូវប្រមូលមកវិញដោយអ្នកផលិត ក្រសួង ឬអ្នកផ្គត់ផ្គង់៖ មិនលក់ទេ រក្សាទុកដាច់ដោយឡែក។ | Recalled by the manufacturer, the Ministry or the supplier: never sold, kept in quarantine. | home |
| ⏳ à relire | សូមកត់ត្រាការយល់ព្រមរបស់ %s មុនរក្សាទុកទិន្នន័យសុខភាព។ | Record the consent of %s before keeping their health data. | home |
| ⏳ à relire | ការសងប្រាក់វិញ | Refund | home |
| ⏳ à relire | ការសងប្រាក់វិញដោយគ្មានការយល់ព្រមពីឱសថការី។ | Refund without a pharmacist's approval. | home |
| ⏳ à relire | ជូនដំណឹងការសងប្រាក់វិញលើសពី (% នៃការលក់) | Refunds alert above (% of sales) | home |
| ⏳ à relire | ការសងប្រាក់វិញយល់ព្រមដោយឱសថការី | Refunds approved by a pharmacist | home |
| ⏳ à relire | ការសងប្រាក់វិញរបស់ %(employee)s៖ %(share)s %% នៃការលក់ | Refunds of %(employee)s: %(share)s %% of their sales | home |
| ⏳ à relire | ចាំបាច់ | Required | home |
| ⏳ à relire | ចាំបាច់៖ ការលក់ត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ ស្រេចចិត្ត៖ បញ្ជរគិតប្រាក់ស្នើឱ្យកត់ត្រាវេជ្ជបញ្ជា ការលក់អាចបន្តដោយគ្មានវា។ មិនសួរ៖ គ្មានអ្វីនៅបញ្ជរគិតប្រាក់ទេ។ | Required: the sale needs a prescription or an exception approved by a pharmacist. Optional: the till offers to record the prescription, the sale can go on without it. Not asked: nothing at the till. | home |
| ⏳ à relire | អ្នកទទួលខុសត្រូវ៖ %s មិនបានបញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់ទេ។ | Responsible: %s, not confirmed by a validation code. | home |
| ⏳ à relire | អត្រាប្រាក់រៀល | Riel rate | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀល | Riel rounding | home |
| ⏳ à relire | ប្រាក់រៀលនៅបញ្ជរគិតប្រាក់ | Riels at the till | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ពេលអត្រាថេរ។ | Riels for 1 US dollar when the rate is fixed. | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ប្រើពេលអត្រាបញ្ជរគិតប្រាក់ថេរ។ | Riels for 1 US dollar, used when the till rate is fixed. | home |
| ⏳ à relire | ការលក់ត្រូវបានបដិសេធ | Sale refused | home |
| ⏳ à relire | វេជ្ជបញ្ជាដដែល៖ | Same prescription: | home |
| ⏳ à relire | រក្សាទុក | Save | auth_passkey, home |
| ⏳ à relire | លក់តាម | Sell by | home |
| ⏳ à relire | លក់ដោយគ្មានវេជ្ជបញ្ជា | Sell without prescription | home |
| ⏳ à relire | កំណត់លេខកូដផ្ទៀងផ្ទាត់សម្រាប់ %s (ទម្រង់បុគ្គលិក) ៖ ការអនុម័តនៅបេឡាត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេ។ | Set a validation code for %s (employee form): approvals at the till are checked by the server. | home |
| ⏳ à relire | កំណត់ KHQR | Set up KHQR | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ។ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង ប្រាក់អាប់ជារៀលត្រូវបង្គត់ទៅជិតបំផុត។ | Smallest riel note given back. Amounts to pay in riels are rounded up to it, change in riels to the nearest. | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ៖ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង។ | Smallest riel note given back: amounts to pay in riels are rounded up to it. | home |
| ⏳ à relire | មិនអាចបោះពុម្ពស្លាកចេញឱសថបានទេ៖ %s | The dispensing labels could not be printed: %s | home |
| ⏳ à relire | បុគ្គលិកដែលបានបិទម៉ាស៊ីនគិតលុយបានបញ្ជាក់ដោយលេខកូដផ្ទៀងផ្ទាត់របស់គាត់ (ផ្ទៀងផ្ទាត់ដោយម៉ាស៊ីនមេ)។ បើមិនដូច្នោះទេ៖ បុគ្គលិកដែលបានចូលម៉ាស៊ីនគិតលុយ ដោយប្រើតែលេខ PIN ប៉ុណ្ណោះ។ | The employee who closed the till confirmed with their validation code (checked by the server). Otherwise: the employee logged in at the till, with the till PIN only. | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ត្រូវធំជាងសូន្យ។ | The fixed till rate must be greater than zero. | home |
| ⏳ à relire | អ្នកជំងឺយល់ព្រមឱ្យឱសថស្ថានរក្សាទុកអាឡែស៊ី និងកំណត់ចំណាំសុខភាពរបស់ខ្លួន។ | The patient agrees that the pharmacy keeps their allergies and health notes. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការីត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេពេលអនុម័ត។ មិនបានពិនិត្យ ៖ បានអនុម័តពេលគ្មានអ៊ីនធឺណិតដោយលេខ PIN បេឡា (ឬមុន D43)។ | The pharmacist's validation code was checked by the server when approving. Not checked: approved offline with the till PIN (or before D43). | home |
| ⏳ à relire | លេខកូដបញ្ជាក់របស់ឱសថការីត្រូវបានពិនិត្យដោយម៉ាស៊ីនមេ។ មិនបានពិនិត្យ៖ យល់ព្រមពេលគ្មានអ៊ីនធឺណិតដោយ PIN នៃម៉ាស៊ីនគិតលុយ។ | The pharmacist's validation code was checked by the server. Not checked: approved offline with the till PIN. | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀលត្រូវធំជាងសូន្យ។ | The riel rounding must be greater than zero. | home |
| ⏳ à relire | ប្រអប់ដែលបានស្កេនបានផុតកំណត់នៅ %s៖ មិនអាចលក់បានទេ។ | The scanned box expired on %s: it cannot be sold. | home |
| ⏳ à relire | មិនអាចភ្ជាប់ទៅម៉ាស៊ីនមេបានទេ ៖ ការអនុម័តត្រូវការម៉ាស៊ីនមេ (ការកំណត់)។ | The server cannot be reached: approvals need the server (setting). | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ព្រមានមុនលក់ឱសថនៃថ្នាក់ទាំងនេះ (ឬថ្នាក់រង) ដល់អ្នកជំងឺនេះ។ | The till warns before selling a medicine of these classes (or their sub-classes) to this patient. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ត្រូវមានពី 6 ដល់ 12 ខ្ទង់។ | The validation code must have 6 to 12 digits. | home |
| ⏳ à relire | ឱសថទាំងនេះត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត៖ %s។ សូមដកចេញ ហើយបន្ថែមម្តងទៀតដើម្បីបញ្ចូល។ | These medicines need a prescription or an exception approved by a pharmacist: %s. Remove them and add them again to enter it. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនអាចអនុម័តការចែកចាយនៅទីនេះបានទេ។ | This employee cannot approve dispensings here. | home |
| ⏳ à relire | បុគ្គលិកនេះមិនមានលេខកូដផ្ទៀងផ្ទាត់ទេ។ | This employee has no validation code. | home |
| ⏳ à relire | ឱសថការីនេះគ្មានលេខ PIN ទេ៖ សូមកំណត់នៅលើបុគ្គលិក (ផ្ទាំងការកំណត់ធនធានមនុស្ស)។ | This pharmacist has no PIN: set it on the employee (HR Settings tab). | home |
| ⏳ à relire | ឱសថការីនេះគ្មានលេខកូដផ្ទៀងផ្ទាត់ទេ ៖ សូមកំណត់វានៅលើទម្រង់បុគ្គលិក។ | This pharmacist has no validation code: set it on the employee form. | home |
| ⏳ à relire | វគ្គនេះត្រូវបានបិទរួចហើយ។ | This session is already closed. | home |
| ⏳ à relire | តែលេខ PIN បេឡាប៉ុណ្ណោះ (មិនណែនាំ) | Till PIN only (not recommended) | home |
| ⏳ à relire | លេខកូដខុសច្រើនដងពេក៖ បុគ្គលិកនេះត្រូវបានរារាំង 15 នាទី។ | Too many wrong codes: this employee is blocked for 15 minutes. | home |
| ⏳ à relire | លេខកូដខុសច្រើនពេក ៖ ឱសថការីនេះត្រូវបានបិទ 15 នាទី។ | Too many wrong codes: this pharmacist is blocked for 15 minutes. | home |
| ⏳ à relire | ការយល់ព្រមមិនស្គាល់។ | Unknown approval. | home |
| ⏳ à relire | ការអនុម័តត្រូវបានបិទរហូតដល់ | Validation blocked until | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ (hash) | Validation code (hash) | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់របស់ឱសថការីម្នាក់ៗ (ទម្រង់បុគ្គលិក) ពិនិត្យដោយម៉ាស៊ីនមេ និងមិនដែលផ្ញើទៅបេឡាទេ។ | Validation code of each pharmacist (employee form), checked by the server and never sent to the till. | home |
| ⏳ à relire | សញ្ញាសម្គាល់ការអនុម័ត | Validation token | home |
| ⏳ à relire | ពិនិត្យដោយម៉ាស៊ីនមេពេលបេឡាមានអ៊ីនធឺណិត | Verified by the server when the till is online | home |
| ⏳ à relire | អ្វីដែលឱសថការីបានយល់ព្រម៖ ការបញ្ចុះតម្លៃធំបំផុត (%) និងចំនួនប្រាក់ប្រគល់វិញ (មិនរួមពន្ធ) « បញ្ចុះតម្លៃ/ប្រគល់វិញ »។ | What the pharmacist approved: largest discount (%) and refunded amount (excl. tax), « discount/refund ». | home |
| ⏳ à relire | តើនរណាបិទម៉ាស៊ីនគិតលុយ? | Who closes the till? | home |
| ⏳ à relire | លេខ PIN មិនត្រឹមត្រូវ។ | Wrong PIN. | home |
| ⏳ à relire | លេខកូដផ្ទៀងផ្ទាត់ខុស | Wrong validation codes | home |
| ⏳ à relire | ឧ. amoxicillin, aspirin | e.g. amoxicillin, aspirin | home |
| ⏳ à relire | ឧ. អតិថិជនប្រចាំ ប្រអប់ខូច លក់ឱសថខុស | e.g. regular customer, damaged box, wrong medicine sold | home |
| ⏳ à relire | ឧ. បន្តការព្យាបាលរយៈពេលវែង ភ្លេចយកវេជ្ជបញ្ជាមក | e.g. renewal of a long-term treatment, prescription forgotten | home |
| ⏳ à relire | · ផុតកំណត់ | · Exp. | home |
| ⏳ à relire | ក្រោយបាយ | ក្រោយបាយ | home |
| ⏳ à relire | ពេលបាយ | ពេលបាយ | home |
| ⏳ à relire | មុនបាយ | មុនបាយ | home |
| ⏳ à relire | អ្នកជំងឺ / Patient: | អ្នកជំងឺ / Patient: | home |
| ⏳ à relire | — សារធាតុញៀន ឬចិត្តសាស្ត្រ៖ ត្រូវមានវេជ្ជបញ្ជា គ្មានការលើកលែង។ | — narcotic or psychotropic: prescription required, no exception. | home |
| ⏳ à relire | — ឱសថតាមវេជ្ជបញ្ជា៖ សូមកត់ត្រាវេជ្ជបញ្ជា ប្រសិនបើអ្នកជំងឺមាន។ | — prescription medicine: record the prescription if the patient has one. | home |
| ⏳ à relire | — តាមវេជ្ជបញ្ជា៖ វេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ | — prescription only: prescription, or exception approved by a pharmacist. | home |
| ⏳ à relire | — ឡូត៍មានស្រាប់ រក្សាកាលបរិច្ឆេទផុតកំណត់ដដែល៖ %s | — known lot, expiry kept: %s | home |
| ⏳ à relire | %(count)s នៃ %(pharmacy)s៖ គម្លាត %(nb)s តម្លៃ %(value).2f។ បញ្ជាក់ដោយ %(user)s។ | %(count)s of %(pharmacy)s: %(nb)s variance(s), value %(value).2f. Validated by %(user)s. | home |
| ⏳ à relire | %(lot)s មាននៅលើការរាប់ស្តុក %(count)s រួចហើយ៖ សូមបញ្ជាក់ ឬបោះបង់ការរាប់នោះជាមុនសិន។ | %(lot)s is already on the count %(count)s: validate or cancel that count first. | home |
| ⏳ à relire | %(lot)s៖ មានតែ %(qty)s ប៉ុណ្ណោះនៅទីតាំងនេះ។ | %(lot)s: only %(qty)s in this location. | home |
| ⏳ à relire | %(pharmacy)s៖ %(qty)s | %(pharmacy)s: %(qty)s | home |
| ⏳ à relire | %(picking)s៖ សូមបញ្ចូលកាលបរិច្ឆេទផុតកំណត់ដែលបោះពុម្ពលើប្រអប់។ ខ្វះ ឬមិនក្រោយថ្ងៃនេះ សម្រាប់៖ %(lots)s។ ឡូត៍ផុតកំណត់មិនអាចទទួលបានទេ។ | %(picking)s: enter the expiry date printed on the box. Missing, or not after today, for: %(lots)s. An expired lot cannot be received. | home |
| ⏳ à relire | %(picking)s៖ ឡូត៍ទាំងនេះនឹងផុតកំណត់ក្នុងរយៈពេល %(days)s ថ្ងៃ៖ %(lots)s។ ឱសថការីត្រូវយល់ព្រមទទួល (ប៊ូតុង « យល់ព្រមទទួលឡូត៍ជិតផុតកំណត់ ») ឬដកវាចេញពីការទទួល។ | %(picking)s: these lots expire within %(days)s days: %(lots)s. A pharmacist must accept them (button « Accept short-dated lots »), or remove them from the reception. | home |
| ⏳ à relire | %(product)s ឡូត៍ %(lot)s៖ មានតែ %(qty)s ប៉ុណ្ណោះនៅ %(location)s។ | %(product)s, lot %(lot)s: only %(qty)s in %(location)s. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក ផុតកំណត់នៅ %(date)s។ | %(qty)s in stock, expires on %(date)s. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក។ សូមដាក់ដាច់ដោយឡែក៖ មិនអាចលក់បានទៀតទេ។ | %(qty)s in stock. Move it to quarantine; it can no longer be sold. | home |
| ⏳ à relire | នៅសល់ %(qty)s នៃឡូត៍ដែលត្រូវប្រមូលមកវិញនៅក្នុងឱសថស្ថាន៖ សូមប្រគល់វិញ ឬបំផ្លាញ ឬផ្តល់មូលហេតុដើម្បីបិទទោះយ៉ាងណាក៏ដោយ។ | %(qty)s of the recalled lots is still in the pharmacies: send it back or destroy it, or give the reason for closing anyway. | home |
| ⏳ à relire | %(usd)s ជាដុល្លារ និង %(khr)s រៀល ចាប់តាំងពីការដាក់ប្រាក់ចុងក្រោយ (ជូនដំណឹងលើសពី %(limit)s)។ សូមកត់ត្រាការដាក់ប្រាក់ក្នុង ស្តុក និងបញ្ជី › ការដាក់ប្រាក់នៅធនាគារ។ | %(usd)s in dollars and %(khr)s riels since the last deposits (alert above %(limit)s). Record the deposit in Stock and registers › Bank deposits. | home |
| ⏳ à relire | បានបន្ថែមកូដ %s៖ | %s code(s) added: | home |
| ⏳ à relire | %s ត្រូវបានដាក់ដាច់ដោយឡែកក្នុង Odoo៖ សូមដកប្រអប់ចេញពីធ្នើឥឡូវនេះ ហើយប្រាប់អ្នកគិតលុយ។ ម៉ាស៊ីនគិតលុយបដិសេធឡូត៍ទាំងនេះ។ | %s is in quarantine in Odoo: take the boxes off the shelves now and tell the cashiers; the tills refuse these lots. | home |
| ⏳ à relire | %s មិនមែនជាទីតាំងរបស់ឱសថស្ថាននេះទេ។ | %s is not a location of this pharmacy. | home |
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
| ⏳ à relire | បរិមាណមិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | A quantity cannot be negative. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចបោះបង់បានទេ។ | A report sent to the Ministry cannot be cancelled. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចកែប្រែបានទេ។ | A report sent to the Ministry cannot be changed. | home |
| ⏳ à relire | របាយការណ៍ដែលបានផ្ញើទៅក្រសួងហើយ មិនអាចលុបបានទេ។ | A report sent to the Ministry cannot be deleted. | home |
| ⏳ à relire | ការប្រគល់ជូនអ្នកផ្គត់ផ្គង់វិញនឹងត្រូវរៀបចំនៅឱសថស្ថាននីមួយៗរបស់អ្នក ជាមួយស្តុកដែលត្រូវប្រមូលមកវិញ ដែលកំពុងដាក់ដាច់ដោយឡែក។ បន្តឬ? | A return to the supplier is prepared in each of your pharmacies with the recalled stock in quarantine. Continue? | home |
| ⏳ à relire | ការរាប់ស្តុកដែលគម្លាត (ខ្វះ និងលើសបូកបញ្ចូលគ្នា គិតតាមតម្លៃដើម) មានតម្លៃលើសពីនេះ ត្រូវការការអនុម័តពីអ្នកគ្រប់គ្រងឱសថស្ថាន។ គម្លាតលើសារធាតុញៀនតែងតែត្រូវការការអនុម័ត។ 0៖ គ្មានកម្រិត។ | A stock count whose variances (shortages and surpluses added up, at cost) are worth more than this needs the approval of a pharmacies manager. A variance on a narcotic always needs it. 0: no threshold. | home |
| ⏳ à relire | ការលក់នៅបញ្ជរគិតប្រាក់ដែលមិនគោរពច្បាប់ឱសថស្ថាន (ឱសថតាមវេជ្ជបញ្ជាលក់ដោយគ្មានវេជ្ជបញ្ជា ឡូត៍ផុតកំណត់ ឬ ត្រូវប្រមូលមកវិញ ការយល់ព្រមមិនបានផ្ទៀងផ្ទាត់…) ត្រូវបានរក្សាទុក ហើយបង្ហាញនៅទីនេះ ជាមួយមូលហេតុនៅលើការលក់។ | A till sale that breaks a pharmacy rule (prescription medicine without a prescription, expired or recalled lot, unchecked approval…) is kept and appears here, with the reason on the sale. | home |
| ⏳ à relire | ការរាប់ដែលបានបញ្ជាក់រួចមិនអាចបោះបង់បានទេ៖ ស្តុកត្រូវបានកែតម្រូវហើយ។ | A validated count cannot be cancelled: the stock has been adjusted. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ហើយ មិនអាចបោះបង់បានទេ៖ សូមកត់ត្រាការកែតម្រូវជំនួសវិញ។ | A validated deposit cannot be cancelled: record a correction instead. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ហើយ មិនអាចលុបបានទេ។ | A validated deposit cannot be deleted. | home |
| ⏳ à relire | ការបំផ្លាញដែលបានបញ្ជាក់រួចមិនអាចបោះបង់បានទេ៖ ទំនិញលែងមានហើយ។ | A validated destruction cannot be cancelled: the goods are gone. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់ហើយ មិនអាចកែប្រែបានទេ។ | A validated destruction report cannot be changed. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់រួចមិនអាចលុបបានទេ។ | A validated destruction report cannot be deleted. | home |
| ⏳ à relire | ការដាក់ប្រាក់ដែលបានបញ្ជាក់ ឬបានលុបចោលហើយ មិនអាចកែប្រែបានទេ។ | A validated or cancelled deposit cannot be changed. | home |
| ⏳ à relire | កំណត់ហេតុនៃការបំផ្លាញដែលបានបញ្ជាក់ ឬបានលុបចោលហើយ មិនអាចកែប្រែបានទេ។ | A validated or cancelled destruction report cannot be changed. | home |
| ⏳ à relire | ថ្នាក់ ABC | ABC class | home |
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
| ⏳ à relire | តាមតម្លៃដើមនៃផលិតផលក្នុងឱសថស្ថាន។ | At the cost of the product in the pharmacy. | home |
| ⏳ à relire | តំណាងអាជ្ញាធរ | Authority representative | home |
| ⏳ à relire | មាននៅប្រភព | Available at the source | home |
| ⏳ à relire | មធ្យមភាគនៃ 30 ថ្ងៃចុងក្រោយ ដកការប្រគល់មកវិញ។ | Average of the last 30 days, returns deducted. | home |
| ⏳ à relire | សមតុល្យ | Balance | home |
| ⏳ à relire | ធនាគារ | Bank | home |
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
| ⏳ à relire | មតិយោបល់ | Comment | home |
| ⏳ à relire | មានសារធាតុញៀន | Contains narcotics | home |
| ⏳ à relire | តម្លៃដើមនៃផលិតផលក្នុងសាខា កំណត់ជាស្ថាពរនៅពេលបញ្ជាក់។ | Cost of the product in the branch, fixed at validation. | home |
| ⏳ à relire | ថ្លៃដើមនៃផលិតផលនៅក្នុងសាខា។ | Cost of the product in the branch. | home |
| ⏳ à relire | ការរាប់លើក្រដាសដែលបញ្ចូលពេលក្រោយ៖ ម៉ោងដែលធ្នើត្រូវបានរាប់។ ទទេ៖ ជួរនីមួយៗត្រូវប្រៀបធៀបជាមួយស្តុកនៅម៉ោងដែលបរិមាណរបស់វាត្រូវបានបញ្ចូល។ | Count on paper keyed in later: time at which the shelves were counted. Empty: each line is compared with the stock at the time its quantity is entered. | home |
| ⏳ à relire | សន្លឹករាប់ស្តុក | Count sheet | home |
| ⏳ à relire | ការរាប់បានបញ្ជាក់ដោយ %(user)s៖ គម្លាត %(nb)s បានអនុវត្តលើស្តុក តម្លៃ %(value).2f។ | Count validated by %(user)s: %(nb)s variance(s) applied to the stock, value %(value).2f. | home |
| ⏳ à relire | បានរាប់ | Counted | home |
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
| ⏳ à relire | ថ្ងៃនៅសល់ | Days left | home |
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
| ⏳ à relire | ការបញ្ចុះតម្លៃ | Discounts | home |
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
| ⏳ à relire | ថ្ងៃសុក្រ | Friday | home |
| ⏳ à relire | ពីឱសថស្ថាន | From pharmacy | home |
| ⏳ à relire | តាមការលក់ | From sales | home |
| ⏳ à relire | តាមតម្លៃលក់គិតតាមតម្លៃដើមក្នុងរយៈពេល 90 ថ្ងៃ នៅពេលចាប់ផ្តើមរាប់៖ A = ផលិតផលដែលបង្កើតបាន 80 % នៃតម្លៃនោះ, B = 15 % បន្ទាប់, C = ផលិតផលដែលនៅសល់ និងផលិតផលដែលមិនបានលក់។ | From the value sold at cost in 90 days when the count was started: A = the products that make 80 % of it, B = the next 15 %, C = the rest and the products not sold. | home |
| ⏳ à relire | សូមផ្តល់មូលហេតុនៃគម្លាតរបស់សារធាតុញៀននីមួយៗ៖ %s។ | Give the reason for the variance of each narcotic: %s. | home |
| ⏳ à relire | ប្រគល់ឱ្យអាជ្ញាធរសុខាភិបាល | Handed to the health authority | home |
| ⏳ à relire | មានឡូត៍ដែលរកឃើញ | Has lots found | home |
| ⏳ à relire | ការសម្រាកពេទ្យ ឬបន្តការសម្រាកពេទ្យ | Hospitalisation or longer stay | home |
| ⏳ à relire | ម៉ោង | Hour | home |
| ⏳ à relire | របៀបទាក់ទងអ្នកជំងឺ អ្វីដែលបានព្រមព្រៀង (យកប្រអប់មកវិញ…)។ | How the patient was reached, what was agreed (bring the box back…). | home |
| ⏳ à relire | ចូល | In | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | In quarantine | home |
| ⏳ à relire | ក្នុងស្តុក | In stock | home |
| ⏳ à relire | ក្នុងស្តុក គ្មានការលក់ក្នុងរយៈពេល 90 ថ្ងៃ។ | In stock, no sale in 90 days. | home |
| ⏳ à relire | ក្នុងស្តុករបស់ឱសថស្ថាន មិនទាន់ផុតកំណត់ (មិនរាប់កន្លែងដាច់ដោយឡែក)។ | In the stock of the pharmacy, not expired (quarantine excluded). | home |
| ⏳ à relire | ជាឯកតារបស់ឱសថ (គ្រាប់ កន្សោម…)។ | In the unit of the medicine (tablets, capsules…). | home |
| ⏳ à relire | ដុតកម្ទេច | Incineration | home |
| ⏳ à relire | កំពុងមកដល់ | Incoming | home |
| ⏳ à relire | ការសម្រេចផ្ទៃក្នុង | Internal decision | home |
| ⏳ à relire | ការរាប់សារធាតុញៀនចុងក្រោយ | Last narcotics count | home |
| ⏳ à relire | ការលក់ចុងក្រោយ | Last sale | home |
| ⏳ à relire | ឆ្នាំមុន ការលក់នៃ 30 ថ្ងៃខាងមុខ ធៀបនឹង 30 ថ្ងៃកន្លងមក ៖ ការប្រែប្រួលនៃឱសថស្ថានទាំងមូល គុណនឹងការប្រែប្រួលនៃផលិតផលនេះនៅគ្រប់ឱសថស្ថាន។ រាប់តិចជាង នៅពេលការលក់ឆ្នាំមុនមានតិច ឬមិនទៀងទាត់ ៖ ចន្លោះ 0.5 និង 3 ៖ 1 ៖ គ្មានការលក់ឆ្នាំមុននៅពេលនោះ។ | Last year, sales of the coming 30 days compared with the past 30 days: change of the whole pharmacy, times the change of this product in all pharmacies. Counts less when last year's sales were few or irregular; between 0.5 and 3; 1: no sale last year at that time. | home |
| ⏳ à relire | ចាប់ផ្តើមការប្រមូលមកវិញ | Launch the recall | home |
| ⏳ à relire | ចាប់ផ្តើមដោយ | Launched by | home |
| ⏳ à relire | ចាប់ផ្តើមនៅ | Launched on | home |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូន | Lead time | home |
| ⏳ à relire | គំរាមកំហែងដល់អាយុជីវិត | Life-threatening | home |
| ⏳ à relire | ជួរ | Lines | home |
| ⏳ à relire | ម៉ោងក្នុងស្រុករបស់ឱសថស្ថាន។ | Local time of the pharmacy. | home |
| ⏳ à relire | ទីតាំង | Location | fieldservice, fieldservice_portal, home |
| ⏳ à relire | ទីតាំងដែលត្រូវរាប់ | Location to count | home |
| ⏳ à relire | ការខាតបង់ | Losses | home |
| ⏳ à relire | ការខាតបង់ (ការបំផ្លាញ) | Losses (destructions) | home |
| ⏳ à relire | ឡូត៍ %s ជារបស់ឱសថស្ថានផ្សេង។ | Lot %s belongs to another pharmacy. | home |
| ⏳ à relire | ឡូត៍ដែលរកឃើញ | Lot found | home |
| ⏳ à relire | ឡូត៍ដែលបោះពុម្ពលើប្រអប់ នៅពេលវាមិនមាននៅក្នុងបញ្ជី៖ បង្កើតនៅពេលបញ្ជាក់ការរាប់។ | Lot printed on the box when it is not in the list: created when the count is validated. | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ | Lot recall | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ៖ ការលក់ | Lot recall: sale | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ៖ ស្តុកដែលរកឃើញ | Lot recall: stock found | home |
| ⏳ à relire | ឡូត៍ដែលឱសថការីយល់ព្រមទទួល ទោះជាអាយុកាលនៅសល់ខ្លី (បច្ចេកទេស៖ ផលិតផល ឡូត៍ កាលបរិច្ឆេទ)។ | Lots accepted by a pharmacist despite a short shelf life (technical: product, lot, date). | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | Lots expiring soon | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនពេលលក់អស់ តាមល្បឿនលក់បច្ចុប្បន្ន (ផុតកំណត់មុន លក់មុន) ជាមួយតម្លៃតាមតម្លៃដើម។ គណនាឡើងវិញរៀងរាល់ព្រឹក។ « Sells faster » ៖ ឱសថស្ថានផ្សេងដែលអាចលក់ឡូត៍ទាន់ពេល។ | Lots that will expire before being sold at the current pace of sales (first-expiring lots sold first), with their value at cost. Recomputed every morning. « Sells faster »: another pharmacy that could sell the lot in time (Request stock from that pharmacy). | home |
| ⏳ à relire | ឡូត៍ដែលត្រូវរាប់ | Lots to count | home |
| ⏳ à relire | ប្រុស | Male | home |
| ⏳ à relire | សម្គាល់ថាបានផ្ញើទៅក្រសួង | Mark as sent to the Ministry | home |
| ⏳ à relire | បញ្ឈប់ឱសថ កាត់បន្ថយកម្រិតប្រើ បញ្ជូនទៅវេជ្ជបណ្ឌិត… | Medicine stopped, dose reduced, sent to a doctor… | home |
| ⏳ à relire | ឱសថដែលបានផ្តល់ | Medicines dispensed | home |
| ⏳ à relire | សម្រាប់ឱសថតែប៉ុណ្ណោះ ៖ តាមវេជ្ជបញ្ជា តាមការអនុញ្ញាតពិសេសរបស់ឱសថការី ឬគ្មានវេជ្ជបញ្ជា។ | Medicines only: on prescription, on a pharmacist's exception, or without prescription. | home |
| ⏳ à relire | វិធីសាស្ត្រ | Method | home |
| ⏳ à relire | ច្បាប់ស្តុកអប្បបរមា | Minimum Inventory Rule | home |
| ⏳ à relire | អប្បបរមា និងអតិបរមាគណនាតាមការលក់របស់ឱសថស្ថាន ធ្វើបច្ចុប្បន្នភាពរៀងរាល់សប្តាហ៍។ ច្បាប់ដែលធ្វើដោយដៃមិនដែលត្រូវបានកែប្រែទេ។ | Minimum and maximum computed from the sales of the pharmacy, updated every week. Rules made by hand are never changed. | home |
| ⏳ à relire | អាយុកាលនៅសល់អប្បបរមា | Minimum shelf life | home |
| ⏳ à relire | អាយុកាលនៅសល់អប្បបរមាពេលទទួល (ថ្ងៃ) | Minimum shelf life at reception (days) | home |
| ⏳ à relire | ក្រសួងសុខាភិបាល | Ministry of Health | home |
| ⏳ à relire | លេខយោងរបស់ក្រសួង | Ministry reference | home |
| ⏳ à relire | ខ្វះ | Missing | home |
| ⏳ à relire | ថ្ងៃច័ន្ទ | Monday | home |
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
| ⏳ à relire | គ្មានការបញ្ចុះតម្លៃ ការសងប្រាក់វិញ ឬជួរដែលបានលុបទេ | No discount, refund or deleted line | home |
| ⏳ à relire | គ្មានការលើកលែង | No dispensing exception | home |
| ⏳ à relire | គ្មានការប្រមូលឡូត៍មកវិញទេ | No lot recall | home |
| ⏳ à relire | គ្មានលេខ | No number | home |
| ⏳ à relire | មិនទាន់មានវេជ្ជបញ្ជា | No prescription yet | home |
| ⏳ à relire | គ្មានផលិតផលណាដល់ពេលត្រូវរាប់ទេ។ | No product is due for counting. | home |
| ⏳ à relire | គ្មានស្តុកដែលត្រូវប្រមូលមកវិញ ដែលកំពុងដាក់ដាច់ដោយឡែក ត្រូវបញ្ចេញនៅឱសថស្ថានរបស់អ្នកទេ។ | No recalled stock in quarantine to send out in your pharmacies. | home |
| ⏳ à relire | គ្មានការលក់ត្រូវពិនិត្យ | No sale to check | home |
| ⏳ à relire | គ្មានការរាប់ស្តុកត្រូវធ្វើទេ | No stock count to do | home |
| ⏳ à relire | គ្មានស្តុកនៅក្នុងឱសថស្ថានទេ | No stock in the pharmacies | home |
| ⏳ à relire | គ្មានគម្លាតក្នុងការរាប់ស្តុកដែលបានបញ្ជាក់ទេ | No variance in the validated stock counts | home |
| ⏳ à relire | គ្មានគម្លាតត្រូវរាប់ឡើងវិញទេ។ | No variance to recount. | home |
| ⏳ à relire | គ្មាននរណាត្រូវទូរស័ព្ទទៅទេ៖ សូមបិទសេចក្តីជូនដំណឹងនៅក្នុងឱសថស្ថាន។ | Nobody to call: put up a notice in the pharmacy. | home |
| ⏳ à relire | មិនបានបន្ថែម (ទុកក្នុងប្រអប់ខាងលើ)៖ | Not added (left in the box above): | home |
| ⏳ à relire | មិនទាន់ជាសះស្បើយ | Not recovered | home |
| ⏳ à relire | មិនធ្ងន់ធ្ងរ | Not serious | home |
| ⏳ à relire | កំណត់ចំណាំ | Note | home, mail |
| ⏳ à relire | កំណត់ចំណាំ… | Notes… | home |
| ⏳ à relire | មិនទាន់បានរាប់អ្វីនៅឡើយទេ។ | Nothing has been counted yet. | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? គ្មានឡូត៍មានហានិភ័យ ឬសូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ)។ | Nothing here? No lot at risk, or tick the pharmacies in the company switcher (top right). | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? សូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ)។ | Nothing here? Tick the pharmacies in the company switcher (top right). | home |
| ⏳ à relire | មិនឃើញអ្វីទេ? សូមធីកឱសថស្ថាននៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន (ខាងលើស្តាំ) ៖ ការលក់របស់ពួកវាត្រូវបានកត់ត្រានៅក្នុងសាខានៃឱសថស្ថាននីមួយៗ។ | Nothing here? Tick the pharmacies in the company switcher (top right): their sales are recorded in each pharmacy's branch. | home |
| ⏳ à relire | គ្មានស្តុកក្នុងវិសាលភាពនេះទេ។ | Nothing in stock in this scope. | home |
| ⏳ à relire | កាលបរិច្ឆេទសេចក្តីជូនដំណឹង | Notice date | home |
| ⏳ à relire | លេខយោងនៃសេចក្តីជូនដំណឹង | Notice reference | home |
| ⏳ à relire | ចំនួនការលក់ | Number of sales | home |
| ⏳ à relire | លេខ ឬលេខយោងនៃសេចក្តីជូនដំណឹងអំពីការប្រមូលមកវិញដែលបានទទួល។ | Number or reference of the recall notice received. | home |
| ⏳ à relire | ក្នុងនោះ | Of which | home |
| ⏳ à relire | តាមការអនុញ្ញាតពិសេស | On exception | home |
| ⏳ à relire | តាមវេជ្ជបញ្ជា | On prescription | home |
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
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចបញ្ជូនការរាប់ស្តុកត្រឡប់វិញបាន។ | Only a pharmacies manager can send a stock count back. | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចធ្វើបច្ចុប្បន្នភាពច្បាប់បំពេញស្តុកបាន។ | Only a pharmacies manager can update the reordering rules. | home |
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
| ⏳ à relire | ចេញ | Out | home |
| ⏳ à relire | លទ្ធផល | Outcome | home |
| ⏳ à relire | ក្រៅកន្លែងដាក់ដាច់ដោយឡែក | Outside quarantine | home |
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
| ⏳ à relire | ស្នើ៖ អ្នកផ្គត់ផ្គង់នៃការទទួលចុងក្រោយនៃឡូត៍ទាំងនេះ។ | Proposed: the supplier of the last reception of these lots. | home |
| ⏳ à relire | បរិមាណ និងការលក់ឱសថ តាមប្រភេទព្យាបាល ដែលលក់តាមវេជ្ជបញ្ជា តាមការអនុញ្ញាតពិសេសរបស់ឱសថការី ឬគ្មានវេជ្ជបញ្ជា។ តម្រង « ថ្នាំអង់ទីប៊ីយ៉ូទិក » អនុញ្ញាតឱ្យតាមដានថ្នាំអង់ទីប៊ីយ៉ូទិកដែលលក់ដោយគ្មានវេជ្ជបញ្ជា។ | Quantities and sales of medicines, by therapeutic class, sold on prescription, on a pharmacist's exception or without prescription. Use the « Antibiotics » filter to follow antibiotics sold without prescription. | home |
| ⏳ à relire | បរិមាណដែលបានបន្ថែម ឬដកចេញពីស្តុកនៅពេលបញ្ជាក់។ ការខ្វះត្រូវអនុវត្តតែមួយផ្នែក នៅពេលស្តុកត្រូវបានលក់ក្នុងពេលនោះ៖ ស្តុកមិនដែលធ្លាក់ក្រោមសូន្យទេ។ | Quantity added to or removed from the stock at validation. A shortage is applied in part when the stock was sold in the meantime: the stock never goes below zero. | home |
| ⏳ à relire | បរិមាណដែលរកឃើញ | Quantity found | home |
| ⏳ à relire | បរិមាណក្នុងស្តុករបស់ឱសថស្ថាននីមួយៗ (រួមទាំងទំនិញដាក់ដាច់ដោយឡែក) គុណនឹងថ្លៃដើមនៃផលិតផល នៅក្នុងសាខារបស់ឱសថស្ថាន។ | Quantity in the stock of each pharmacy (quarantine included) times the cost of the product in the pharmacy's branch. | home |
| ⏳ à relire | បរិមាណផលិតផលក្នុងស្តុកនេះ គិតជាឯកតារង្វាស់លំនាំដើមរបស់ផលិតផល | Quantity of products in this quant, in the default unit of measure of the product | home |
| ⏳ à relire | បរិមាណបានលក់ | Quantity sold | home |
| ⏳ à relire | បរិមាណដែលនៅសល់ក្នុងស្តុកនៅថ្ងៃផុតកំណត់ ប្រសិនបើការលក់បន្តតាមល្បឿនបច្ចុប្បន្ន (ផុតកំណត់មុន លក់មុន)។ | Quantity still in stock at the expiry date if sales go on at the current pace, first-expiring lots sold first. | home |
| ⏳ à relire | ចំនួនប៉ុន្មាន | Quants | home |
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
| ⏳ à relire | ឱសថស្ថានទទួល | Receiving pharmacy | home |
| ⏳ à relire | ការទទួល | Reception | home |
| ⏳ à relire | ការត្រួតពិនិត្យការទទួល | Reception check | home |
| ⏳ à relire | កំហុសពេលទទួលទំនិញ | Reception error | home |
| ⏳ à relire | ការទទួលពីអ្នកផ្គត់ផ្គង់ | Reception from suppliers | home |
| ⏳ à relire | ការទទួល និងការផ្ទេរដែលនឹងមកដល់។ | Receptions and transfers to come. | home |
| ⏳ à relire | គណនាឡើងវិញ | Recompute | home |
| ⏳ à relire | សូមកត់ត្រាការដាក់សាច់ប្រាក់នៅធនាគារនីមួយៗ ជាមួយបណ្ណរបស់វា៖ សាច់ប្រាក់ត្រូវដាក់ដែលបង្ហាញលើឱសថស្ថាន (រាប់នៅពេលបិទ ដកប្រាក់ដើមគ្រា) នឹងថយចុះ។ | Record each deposit of cash at the bank with its slip: the cash to deposit shown on the pharmacy (counted at closings, opening float deducted) goes down. | home |
| ⏳ à relire | កត់ត្រាការបំផ្លាញឱសថផុតកំណត់ ឬខូចខាត | Record the destruction of expired or damaged medicines | home |
| ⏳ à relire | រាប់គម្លាតឡើងវិញ | Recount the variances | home |
| ⏳ à relire | បានជាសះស្បើយ | Recovered | home |
| ⏳ à relire | ជាសះស្បើយ ប៉ុន្តែមានផលវិបាក | Recovered with sequelae | home |
| ⏳ à relire | កំពុងជាសះស្បើយ | Recovering | home |
| ⏳ à relire | លេខយោងដែលក្រសួងសុខាភិបាលផ្តល់ នៅពេលទទួលបានរបាយការណ៍។ | Reference given by the Ministry of Health when it received the report. | home |
| ⏳ à relire | លេខយោងដែលបោះពុម្ពលើបណ្ណដាក់ប្រាក់របស់ធនាគារ។ | Reference printed on the bank's deposit slip. | home |
| ⏳ à relire | ការសងប្រាក់វិញ | Refunds | home |
| ⏳ à relire | រំលឹកឱ្យដាក់ប្រាក់នៅពេលលើសពី | Remind to deposit above | home |
| ⏳ à relire | ការរំលឹកបានផ្ញើរួចហើយ។ | Reminder already sent. | home |
| ⏳ à relire | បំពេញស្តុកតាមការលក់ | Reorder from sales | home |
| ⏳ à relire | ការបំពេញស្តុកតាមការលក់ | Reordering from sales | home |
| ⏳ à relire | ច្បាប់គណនាតាមការលក់ 30 ថ្ងៃចុងក្រោយ ៖ អប្បបរមា = ការលក់ក្នុងរយៈពេលដឹកជញ្ជូន ៖ ការបញ្ជាទិញនាំស្តុកឡើងដល់អប្បបរមា បូកស្តុកដែលត្រូវរក្សាទុក។ | Reordering rules computed from the sales of the last 30 days: minimum = sales during the supplier lead time; an order brings the stock up to the minimum plus the stock to keep. | home |
| ⏳ à relire | ការបំពេញស្តុក | Replenishment | home |
| ⏳ à relire | ការបំពេញស្តុករបស់ %s | Replenishment of %s | home |
| ⏳ à relire | កាលបរិច្ឆេទរបាយការណ៍ | Report date | home |
| ⏳ à relire | រាយការណ៍ដោយ | Reported by | home |
| ⏳ à relire | របាយការណ៍ | Reporting | home |
| ⏳ à relire | ស្នើសុំស្តុក | Request stock | home |
| ⏳ à relire | ស្នើសុំស្តុកពីឱសថស្ថានផ្សេង | Request stock from another pharmacy | home |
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
| ⏳ à relire | ការលក់ | Sales | home |
| ⏳ à relire | ការលក់តាមម៉ោង និងតាមថ្ងៃនៃសប្តាហ៍ តាមម៉ោងក្នុងស្រុករបស់ឱសថស្ថាន ៖ ដើម្បីរៀបចំវត្តមានបុគ្គលិក និងឱសថការី។ | Sales by hour of the day and weekday, in the pharmacy's local time: plan staff and pharmacist presence. | home |
| ⏳ à relire | ការលក់តាមឱសថស្ថាន | Sales by pharmacy | home |
| ⏳ à relire | ការលក់របស់បេឡាគិតលុយនៃឱសថស្ថាននីមួយៗ ៖ តាមបេឡា វគ្គ អ្នកលក់ ខែ ៖ ចំណូល ប្រាក់ចំណេញ បរិមាណ។ | Sales of the tills of each pharmacy: by till, session, seller, month; revenue, margin, quantities. | home |
| ⏳ à relire | ការលក់ទៅអ្នកជំងឺ ឬអតិថិជនដែលស្គាល់ ដែលមិនទាន់ត្រូវបានជូនដំណឹង។ | Sales to a known patient or customer who has not been told yet. | home |
| ⏳ à relire | ការលក់ត្រូវពិនិត្យ | Sales to check | home |
| ⏳ à relire | ការលក់ដែលមានការបញ្ចុះតម្លៃ ការសងប្រាក់វិញ និងជួរដែលបានលុបមុនពេលទូទាត់ តាមបុគ្គលិក។ លើសពីកម្រិត ក្នុងការកំណត់ ឱសថការីយល់ព្រមនៅម៉ាស៊ីនគិតលុយ បើមិនដូច្នោះទេ ការលក់ត្រូវបានសម្គាល់ « ត្រូវពិនិត្យ »។ | Sales with a discount, refunds and lines deleted before payment, by employee. Above the limit of the settings, a pharmacist approves at the till; otherwise the sale is flagged « To check ». | home |
| ⏳ à relire | ការលក់ដែលគ្មានអ្នកជំងឺ | Sales without a patient | home |
| ⏳ à relire | ថ្ងៃសៅរ៍ | Saturday | home |
| ⏳ à relire | ស្កេនប្រអប់ | Scan boxes | home |
| ⏳ à relire | ស្កេនប្រអប់ចូលក្នុងការទទួល | Scan boxes into a reception | home |
| ⏳ à relire | ស្កេនប្រអប់នីមួយៗ (កូដ GS1 DataMatrix ឬ GS1-128 ដែលមានផលិតផល ឡូត៍ និងកាលបរិច្ឆេទផុតកំណត់)៖ មួយកូដក្នុងមួយបន្ទាត់។ ប្រអប់ត្រូវបានបន្ថែមទៅក្នុងការទទួល ដោយដាក់ជាក្រុមតាមផលិតផល និងឡូត៍។ | Scan each box (GS1 DataMatrix or GS1-128 code with product, lot and expiry date): one code per line. Boxes are added to the reception, grouped by product and lot. | home |
| ⏳ à relire | ស្កេនប្រអប់នៅទីនេះ… | Scan the boxes here… | home |
| ⏳ à relire | កូដដែលបានស្កេន | Scanned codes | home |
| ⏳ à relire | វិសាលភាព | Scope | home |
| ⏳ à relire | ទំនិញបោះចោល | Scrap | home |
| ⏳ à relire | ទំនិញបោះចោល | Scraps | home |
| ⏳ à relire | រដូវ | Season | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់លើកទី២ (ថ្ងៃ) | Second expiry alert (days) | home |
| ⏳ à relire | ការរំលឹកលើកទី២ ជិតកាលបរិច្ឆេទផុតកំណត់។ 0៖ គ្មានការរំលឹកលើកទី២។ | Second reminder, closer to the expiry date. 0: no second alert. | home |
| ⏳ à relire | សូមជ្រើសរើសឡូត៍ដែលមានក្នុងស្តុក។ | Select lots in stock. | home |
| ⏳ à relire | សូមជ្រើសរើសឡូត៍របស់ឱសថស្ថានតែមួយ។ | Select lots of a single pharmacy. | home |
| ⏳ à relire | ស្តុកអាចលក់បាន | Sellable stock | home |
| ⏳ à relire | ស្តុកអាចលក់បាន ចែកនឹងការលក់រំពឹងទុកក្នុងមួយថ្ងៃ។ ទទេ ៖ គ្មានការលក់ក្នុង 30 ថ្ងៃ។ | Sellable stock divided by the expected sales per day. Empty: no sale in 30 days. | home |
| ⏳ à relire | ស្តុកអាចលក់បានរបស់ឱសថស្ថាននីមួយៗ ធៀបនឹងការលក់ 30 ថ្ងៃចុងក្រោយ ៖ ចំនួនថ្ងៃគ្រប់គ្រាន់ ត្រូវបញ្ជាទិញ (ពណ៌ក្រហម) ស្តុកមិនមានចលនា (ពណ៌ប្រផេះ) ឡូត៍ផុតកំណត់ដែលនៅក្នុងស្តុក។ | Sellable stock of each pharmacy against its sales of the last 30 days: days of cover, what to order (in red), dormant stock (no sale in 90 days, in grey), expired lots still in stock. | home |
| ⏳ à relire | លក់លឿនជាង | Sells faster | home |
| ⏳ à relire | បញ្ជូនត្រឡប់វិញ | Send back | home |
| ⏳ à relire | បញ្ជូនត្រឡប់វិញដោយ %s៖ ត្រូវរាប់ឡើងវិញ ឬពន្យល់ មុនពេលបញ្ជាក់ម្តងទៀត។ | Sent back by %s: to recount or explain before validating again. | home |
| ⏳ à relire | បានផ្ញើនៅ | Sent on | home |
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
| ⏳ à relire | ថ្ងៃអាទិត្យ | Sunday | home |
| ⏳ à relire | រយៈពេលដឹកជញ្ជូនរបស់អ្នកផ្គត់ផ្គង់ (ថ្ងៃ) | Supplier lead time (days) | home |
| ⏳ à relire | អ្នកផ្គត់ផ្គង់ដែលទទួលយកស្តុកដែលត្រូវប្រមូលមកវិញ។ ស្នើ៖ អ្នកផ្គត់ផ្គង់នៃការទទួលចុងក្រោយនៃឡូត៍ទាំងនេះ។ | Supplier who takes the recalled stock back. Proposed: the supplier of the last reception of these lots. | home |
| ⏳ à relire | លើស | Surpluses | home |
| ⏳ à relire | ឱសថដែលសង្ស័យ | Suspected medicine | home |
| ⏳ à relire | ចុងរយៈពេលនៅមុនដើមរយៈពេល។ | The end of the period is before its start. | home |
| ⏳ à relire | ជួរនៃ %s មិនអាចកែប្រែបានទៀតទេ។ | The lines of %s can no longer be changed. | home |
| ⏳ à relire | ឡូត៍នឹងចេញពីស្តុកជាស្ថាពរ (បោះចោល)។ បញ្ជាក់នៅចំពោះមុខសាក្សី? | The lots leave the stock for good (scrap). Validate in front of the witness? | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយនឹងបដិសេធឡូត៍ទាំងនោះ ហើយស្តុករបស់វានឹងត្រូវដាក់ដាច់ដោយឡែកនៅគ្រប់ឱសថស្ថាន។ ចាប់ផ្តើមការប្រមូលមកវិញឬ? | The lots will be refused by the tills and their stock moved to quarantine in every pharmacy. Launch the recall? | home |
| ⏳ à relire | ឱសថ និងឡូត៍នៃការប្រមូលមកវិញដែលបានចាប់ផ្តើម មិនអាចកែប្រែបានទេ។ | The medicine and lots of a launched recall cannot be changed. | home |
| ⏳ à relire | សេចក្តីជូនដំណឹងប្រមូលគ្រប់ឡូត៍នៃឱសថនេះមកវិញ មិនថាលេខណាទេ។ | The notice recalls every lot of this medicine, whatever its number. | home |
| ⏳ à relire | ផលិតផលផ្សេងទៀត ទោះបានលក់ ឬមិនបានលក់។ 0៖ មិនរាប់ដោយការរាប់វិលជុំ។ | The other products, sold or not. 0: not counted by the rolling count. | home |
| ⏳ à relire | អ្នករាប់៖ ជំនួយការ ឬឱសថការី។ គាត់បញ្ចូលបរិមាណដោយមិនឃើញស្តុក។ | The person who counts: an assistant or a pharmacist. They enter the quantities without seeing the stock. | home |
| ⏳ à relire | ផលិតផល ឡូត៍ និងទីតាំងនៃជួរមួយក្នុងការរាប់ មិនអាចកែប្រែបានទេ។ | The product, lot and location of a line of the count cannot be changed. | home |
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
| ⏳ à relire | នេះជាកាលបរិច្ឆេទដែលទំនិញមានលេខស៊េរីនេះអាចក្លាយជាគ្រោះថ្នាក់ ហើយមិនត្រូវប្រើប្រាស់ទៀតទេ។ | This is the date on which the goods with this Serial Number may become dangerous and must not be consumed. | home |
| ⏳ à relire | ការប្រមូលមកវិញនេះបានចាប់ផ្តើមរួចហើយ។ | This recall has already been launched. | home |
| ⏳ à relire | ការប្រមូលមកវិញនេះមិនកំពុងដំណើរការទេ។ | This recall is not in progress. | home |
| ⏳ à relire | របាយការណ៍នេះបានផ្ញើ ឬបោះបង់រួចហើយ។ | This report has already been sent or cancelled. | home |
| ⏳ à relire | ការលក់នេះមាននៅលើការប្រមូលមកវិញរួចហើយ។ | This sale is already on the recall. | home |
| ⏳ à relire | ថ្ងៃព្រហស្បតិ៍ | Thursday | home |
| ⏳ à relire | គូសសម្រាប់ឡូត៍ដែលលែងមាននៅលើធ្នើ (បរិមាណ 0)។ | Tick it for a lot that is no longer on the shelf (quantity 0). | home |
| ⏳ à relire | ម៉ាស៊ីនគិតលុយ | Till | home |
| ⏳ à relire | ត្រូវអនុម័ត | To approve | home |
| ⏳ à relire | ត្រូវរាប់ | To count | home |
| ⏳ à relire | ត្រូវពន្យល់ | To explain | home |
| ⏳ à relire | ត្រូវបញ្ជាទិញ | To order | home |
| ⏳ à relire | ទៅឱសថស្ថាន | To pharmacy | home |
| ⏳ à relire | ត្រូវប្រគល់វិញ | To return | home |
| ⏳ à relire | ត្រូវបញ្ជាក់ | To validate | home |
| ⏳ à relire | បានជូនដំណឹង | Told | home |
| ⏳ à relire | ជូនដំណឹងដោយ | Told by | home |
| ⏳ à relire | ជូនដំណឹងនៅ | Told on | home |
| ⏳ à relire | ការផ្ទេរ %s | Transfer %s | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន | Transfer between pharmacies | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន៖ បន្ទាត់ | Transfer between pharmacies: line | home |
| ⏳ à relire | ចាប់ផ្តើមព្យាបាលនៅ | Treatment started on | home |
| ⏳ à relire | ថ្ងៃអង្គារ | Tuesday | home |
| ⏳ à relire | មិនអាចពន្យល់បាន | Unexplained | home |
| ⏳ à relire | តម្លៃដើមឯកតា | Unit cost | home |
| ⏳ à relire | មិនដឹង | Unknown | home |
| ⏳ à relire | ធ្វើបច្ចុប្បន្នភាពការលក់ | Update the sales | home |
| ⏳ à relire | បញ្ជាក់ការបំផ្លាញ | Validate the destruction | home |
| ⏳ à relire | តម្លៃ | Value | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើម | Value at cost | home |
| ⏳ à relire | តម្លៃគិតតាមតម្លៃដើមនៃឱសថដែលបានបំផ្លាញ តាមឱសថស្ថាន និងតាមខែ។ | Value at cost of the medicines destroyed, by pharmacy and month. | home |
| ⏳ à relire | តម្លៃមានហានិភ័យ | Value at risk | home |
| ⏳ à relire | គម្លាត | Variance | home |
| ⏳ à relire | តម្លៃគម្លាត | Variance value | home |
| ⏳ à relire | គម្លាត | Variances | home |
| ⏳ à relire | សារពីគេហទំព័រ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងតាមគេហទំព័រ | Website communication history | home |
| ⏳ à relire | ថ្ងៃពុធ | Wednesday | home |
| ⏳ à relire | ថ្ងៃនៃសប្តាហ៍ | Weekday | home |
| ⏳ à relire | ទម្ងន់ (គីឡូក្រាម) | Weight (kg) | home |
| ⏳ à relire | អ្វីដែលបានកើតឡើង នៅពេលណា រយៈពេលប៉ុន្មាន… | What happened, when, how long it lasted… | home |
| ⏳ à relire | នៅពេលអ្នកជំងឺរាយការណ៍ពីផលប៉ះពាល់ដែលមិនរំពឹងទុកនៃឱសថ សូមកត់ត្រានៅទីនេះ បោះពុម្ពរបាយការណ៍ ហើយផ្ញើទៅក្រសួងសុខាភិបាល។ | When a patient reports an unexpected effect of a medicine, record it here, print the report and send it to the Ministry of Health. | home |
| ⏳ à relire | នៅពេលអ្នកផលិត ក្រសួង ឬអ្នកផ្គត់ផ្គង់ប្រមូលឡូត៍មកវិញ សូមកត់ត្រាសេចក្តីជូនដំណឹងនៅទីនេះ។ នៅពេលចាប់ផ្តើម ម៉ាស៊ីនគិតលុយបដិសេធឡូត៍នោះ ហើយស្តុករបស់វាត្រូវដាក់ដាច់ដោយឡែកនៅគ្រប់ឱសថស្ថាន។ | When the manufacturer, the Ministry or a supplier recalls a lot, record the notice here. Once launched, the lot is refused by the tills and its stock goes to quarantine in every pharmacy. | home |
| ⏳ à relire | មូលហេតុដែលឡូត៍ត្រូវប្រមូលមកវិញ ដូចមានសរសេរក្នុងសេចក្តីជូនដំណឹង។ | Why the lots are recalled, as written in the notice. | home |
| ⏳ à relire | មូលហេតុដែលស្តុកខុសពីការរាប់។ ទទេ៖ មិនអាចពន្យល់បាន។ | Why the stock differs from the count. Empty: unexplained. | home |
| ⏳ à relire | នឹងផុតកំណត់មុនលក់អស់ | Will expire unsold | home |
| ⏳ à relire | មានគម្លាត | With a difference | home |
| ⏳ à relire | មានគម្លាត | With a variance | home |
| ⏳ à relire | ក្នុងរយៈពេល 90 ថ្ងៃ | Within 90 days | home |
| ⏳ à relire | គ្មានការយល់ព្រម | Without approval | home |
| ⏳ à relire | គ្មានវេជ្ជបញ្ជា | Without prescription | home |
| ⏳ à relire | សាក្សី | Witness | home |
| ⏳ à relire | អ្នកអាចបញ្ចូលបរិមាណបានតែលើការរាប់ដែលកំពុងដំណើរការ ហើយបានប្រគល់ឱ្យអ្នកប៉ុណ្ណោះ។ | You can only enter quantities on a count in progress that is assigned to you. | home |
| ⏳ à relire | ថ្ងៃ, | days, | home |
| ⏳ à relire | ថ្ងៃ, B រៀងរាល់ | days, B every | home |
| ⏳ à relire | ថ្ងៃ, C រៀងរាល់ | days, C every | home |
| ⏳ à relire | ថ្ងៃ, ស្តុកត្រូវរក្សាទុក | days, stock to keep | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ក្នុងស្តុក | expired lot(s) in stock | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | lot(s) expiring soon | home |
| ⏳ à relire | កូដនេះគ្មានឡូត៍ ឬកាលបរិច្ឆេទផុតកំណត់ទេ (សូមបញ្ចូលដោយដៃ) | no lot or expiry date in this code (enter them by hand) | home |
| ⏳ à relire | វគ្គកំពុងបើក | open session(s) | home |
| ⏳ à relire | របាយការណ៍ផ្សេងទៀតលើឡូត៍នេះ៖ សូមពិចារណាការប្រមូលមកវិញ។ | other report(s) on this lot: consider a recall. | home |
| ⏳ à relire | ផលិតផលក្នុងមួយសន្លឹក | products per sheet | home |
| ⏳ à relire | កូដមិនស្គាល់ | unknown code | home |
| ⏳ à relire | ផលិតផលមិនស្គាល់ %s | unknown product %s | home |
| ⏳ à relire | កាលបរិច្ឆេទ / Date | កាលបរិច្ឆេទ / Date | home |
| ⏳ à relire | លេខ / No. | លេខ / No. | home |
| ⏳ à relire | វិសាលភាព / Scope | វិសាលភាព / Scope | home |
| ⏳ à relire | អ្នករាប់ / Counted by | អ្នករាប់ / Counted by | home |
| ⏳ à relire | ការបិទម៉ាស៊ីនគិតលុយ %s ដែលមានគម្លាតត្រូវពន្យល់ | %s cash closing(s) with a difference to explain | home |
| ⏳ à relire | ការបិទម៉ាស៊ីនគិតលុយ %s ត្រូវពន្យល់ | %s closing(s) to explain | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ %s នៅក្នុងស្តុក ក្រៅកន្លែងដាក់ដាច់ដោយឡែក | %s expired lot(s) still in stock, outside quarantine | home |
| ⏳ à relire | ការប្រមូលឡូត៍មកវិញ %s កំពុងដំណើរការ | %s lot recall(s) in progress | home |
| ⏳ à relire | ឱសថ %s អស់ស្តុក | %s medicine(s) out of stock | home |
| ⏳ à relire | ការរាប់ស្តុក %s ត្រូវអនុម័ត | %s stock count(s) to approve | home |
| ⏳ à relire | ឱសថស្ថានទាំងអស់ | All pharmacies | home |
| ⏳ à relire | មធ្យមក្នុងមួយការលក់ | Average basket | home |
| ⏳ à relire | តាមឱសថស្ថាន | By pharmacy | home |
| ⏳ à relire | សាច់ប្រាក់ត្រូវដាក់ធនាគារ៖ %s | Cash to deposit at the bank: %s | home |
| ⏳ à relire | ធៀបនឹង៖ | Compared with: | home |
| ⏳ à relire | រាប់ពេលបិទម៉ាស៊ីនគិតលុយ គិតសុទ្ធ | Counted at closing, net | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង | Dashboard | home |
| ⏳ à relire | ផ្ទាំងគ្រប់គ្រង៖ ការលក់នៃខែមុន | Dashboard: sales of a past month | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃច័ន្ទ ម៉ោង 7:00 (ម៉ោងកម្ពុជា)៖ សប្តាហ៍មុន ធៀបនឹងសប្តាហ៍មុននោះ និងសប្តាហ៍ដូចគ្នាកាលពីឆ្នាំមុន។ អ្នកគ្រប់គ្រងទទួលបានឱសថស្ថានទាំងអស់របស់ខ្លួន ឱសថការីទទួលខុសត្រូវម្នាក់ៗទទួលបានឱសថស្ថានរបស់ខ្លួន ជាភាសារបស់ខ្លួន។ | Every Monday at 7:00 (Cambodia time): the past week compared with the week before and the same week last year. Managers receive all their pharmacies, each responsible pharmacist their own pharmacy, in their language. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃច័ន្ទ ម៉ោង 7:00 អ្នកគ្រប់គ្រងឱសថស្ថានទទួលបានសេចក្តីសង្ខេបនៃសប្តាហ៍មុនសម្រាប់ឱសថស្ថានទាំងអស់របស់ខ្លួន ហើយឱសថការីទទួលខុសត្រូវម្នាក់ៗទទួលបានសេចក្តីសង្ខេបនៃឱសថស្ថានរបស់ខ្លួន។ | Every Monday at 7:00, the pharmacy managers receive the summary of the past week for all their pharmacies, and each responsible pharmacist the one of their pharmacy. | home |
| ⏳ à relire | តួលេខគ្របដណ្តប់ឱសថស្ថានទាំងអស់របស់អ្នក។ ដើម្បីបើកព័ត៌មានលម្អិតនៃឱសថស្ថាននីមួយៗ សូមធីកវានៅក្នុងកម្មវិធីជ្រើសរើសក្រុមហ៊ុន។ | Figures cover all your pharmacies. To open the details of every pharmacy, tick them in the company selector. | home |
| ⏳ à relire | សូចនាករ | Indicator | home |
| ⏳ à relire | សប្តាហ៍មុន | Last week | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណ៖ %s | Licence: %s | home |
| ⏳ à relire | ការខាតបង់ដែលបានបំផ្លាញ | Losses destroyed | home |
| ⏳ à relire | ឡូត៍ដែលនឹងផុតកំណត់មុនពេលលក់អស់ | Lots that will expire before they are sold | home |
| ⏳ à relire | ប្រាក់ចំណេញដុល | Margin | home |
| ⏳ à relire | អត្រាប្រាក់ចំណេញដុល | Margin rate | home |
| ⏳ à relire | ឱសថដែលបានលក់ក្នុងរយៈពេល 90 ថ្ងៃចុងក្រោយ គ្មានស្តុកអាចលក់បាន | Medicines sold in the last 90 days, no sellable stock | home |
| ⏳ à relire | សារធាតុញៀនមិនបានរាប់លើសពីមួយខែ | Narcotics not counted for more than a month | home |
| ⏳ à relire | រយៈពេលបន្ទាប់ | Next period | home |
| ⏳ à relire | គ្មានអ្វីត្រូវរាយការណ៍ទេ។ | Nothing to report. | home |
| ⏳ à relire | ចំនួនទឹកប្រាក់មួយក្នុងមួយឱសថស្ថាន និងមួយខែ។ | One amount per pharmacy and month. | home |
| ⏳ à relire | បើកផ្ទាំងគ្រប់គ្រង | Open the dashboard | home |
| ⏳ à relire | អស់ស្តុក | Out of stock | home |
| ⏳ à relire | បង្កាន់ដៃដែលបានបង់ មិនរាប់ការសងប្រាក់វិញ | Paid tickets, refunds excluded | home |
| ⏳ à relire | រយៈពេល | Period | home |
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
| ⏳ à relire | ថ្ងៃនេះ | Today | home, mail |
| ⏳ à relire | ការរាប់ស្តុកដែលបានផ្ទៀងផ្ទាត់ គិតតាមតម្លៃដើម | Validated stock counts, at cost | home |
| ⏳ à relire | តម្លៃមានហានិភ័យផុតកំណត់ | Value at risk of expiry | home |
| ⏳ à relire | សប្តាហ៍ | Week | home |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំសប្តាហ៍តាមអ៊ីមែល | Weekly summary by email | home |
| ⏳ à relire | សេចក្តីសង្ខេបប្រចាំសប្តាហ៍នៃឱសថស្ថាន | Weekly summary of the pharmacies | home |
| ⏳ à relire | ឆ្នាំ | Year | home |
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
| ⏳ à relire | សម្គាល់ថាបានពិនិត្យ | Mark as checked | home |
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
| ⏳ à relire | បានបដិសេធ | Refused | home |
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
| ⏳ à relire | តារាងទូទាត់ | Statement | home |
| ⏳ à relire | តារាងទូទាត់ត្រូវបានផ្ញើទៅ %s។ | Statement sent to %s. | home |
| ⏳ à relire | តារាងទូទាត់ | Statements | home |
| ⏳ à relire | តារាងទូទាត់ផ្ញើទៅ | Statements sent to | home |
| ⏳ à relire | នៅជំពាក់ | Still due | home |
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
| ⏳ à relire | ភាគីទីបីដែលបង់ថ្លៃ | Third-party payer | home |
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
| ⏳ à relire | មិនទាន់បង់ | Unpaid | home |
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

0 / 538 textes relus.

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
| ⏳ à relire | ការពិពណ៌នា | Description | account, contract, fieldservice_portal, helpdesk_mgmt, helpdesk_mgmt_timesheet, portal |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រ | Invoice Date | account |
| ⏳ à relire | តម្លៃឯកតា | Unit Price | account, contract, sale |
| ⏳ à relire | ថ្ងៃផុតកំណត់៖ | Due Date: | account |
| ⏳ à relire | ថ្ងៃផុតកំណត់ | Due Date | account |
| ⏳ à relire | កាលបរិច្ឆេទវិក្កយបត្រ៖ | Invoice Date: | account |
| ⏳ à relire | ប្រភេទ៖ | Type: | account, base, mail |
| ⏳ à relire | អ្នកគ្រប់គ្រង | Administrator | account |
| ⏳ à relire | ចំនួនត្រូវបង់ | Amount Due | account |
| ⏳ à relire | វិក្កយបត្រទិញ | Bills | account |
| ⏳ à relire | ទីក្រុង | City | account, portal |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនង | Communication history | account, helpdesk_mgmt, sale |
| ⏳ à relire | កិច្ចសន្យា | Contracts | account, contract |
| ⏳ à relire | អតិថិជន៖ | Customer: | account, contract |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់យើង | Follow, download or pay our invoices | account |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់លោកអ្នក | Follow, download or pay your invoices | account |
| ⏳ à relire | ដាក់ជាក្រុមតាម | Group By | account |
| ⏳ à relire | វិក្កយបត្រលេខ | Invoice # | account |
| ⏳ à relire | វិក្កយបត្រ | Invoices & Bills | account, account_payment |
| ⏳ à relire | ស្លាកសញ្ញា | Logo | account, web |
| ⏳ à relire | គ្មាន | None | account, fieldservice_portal, helpdesk_mgmt, mail |
| ⏳ à relire | បើក | Open | account, fieldservice_portal, mail, portal |
| ⏳ à relire | វិក្កយបត្ររបស់យើង | Our Invoices | account |
| ⏳ à relire | បង់ប្រាក់ | Pay | account, account_payment |
| ⏳ à relire | ផលិតផល | Products | account, sale |
| ⏳ à relire | បរិមាណ៖ | Quantity: | account |
| ⏳ à relire | បដិសេធ | Reject | account, sale |
| ⏳ à relire | បានបដិសេធ | Rejected | account, helpdesk_mgmt |
| ⏳ à relire | អ្នកលក់ | Salesperson | account, sale |
| ⏳ à relire | ប្រធានបទ | Subject | account, helpdesk_mgmt |
| ⏳ à relire | តម្លៃឯកតា៖ | Unit Price: | account |
| ⏳ à relire | ឯកតា | Units | account, uom |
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
| ⏳ à relire | អ៊ីមែល | Email | auth_signup, portal, web |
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
| ⏳ à relire | ប្រវត្តិ | History | base, fieldservice_portal |
| ⏳ à relire | ចាកចេញពីឧបករណ៍ទាំងអស់ | Log out from all devices | base, portal |
| ⏳ à relire | ឈ្មោះ៖ | Name: | base |
| ⏳ à relire | ពាក្យសម្ងាត់ថ្មី | New Password | base |
| ⏳ à relire | ស្វែងរក | Search | base, portal |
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
| ⏳ à relire | អ្នកទទួលខុសត្រូវ | Responsible | contract |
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
| ⏳ à relire | កំពុងដំណើរការ | In Progress | helpdesk_mgmt |
| ⏳ à relire | បច្ចុប្បន្នភាពចុងក្រោយ | Last Stage Update | helpdesk_mgmt |
| ⏳ à relire | ផ្ញើសំណើជំនួយថ្មី | Send a new ticket | helpdesk_mgmt |
| ⏳ à relire | ផ្ញើសំណើ | Submit Ticket | helpdesk_mgmt |
| ⏳ à relire | សំណើជំនួយ {{object.number}} ត្រូវបានបិទហើយ។ | The ticket {{object.number}} has been closed. | helpdesk_mgmt |
| ⏳ à relire | សំណើជំនួយ {{object.number}} បានប្តូរដំណាក់កាល។ | The ticket {{object.number}} stage has changed. | helpdesk_mgmt |
| ⏳ à relire | ចំណងជើង | Title | helpdesk_mgmt |
| ⏳ à relire | កាលបរិច្ឆេទ៖ | Date: | mail, sale, sale_stock |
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
| ⏳ à relire | ព័ត៌មានលម្អិត | Details | portal |
| ⏳ à relire | បិទគណនីរបស់លោកអ្នក ដោយមិនអាចចូលបានទៀតឡើយ។ សកម្មភាពនេះមិនអាចត្រឡប់វិញបានទេ។ | Disable your account, preventing any further login. This action cannot be undone. | portal |
| ⏳ à relire | ត្រឡប់ក្រោយ | Go Back | portal |
| ⏳ à relire | ទំព័រដើម | Home | http_routing, portal |
| ⏳ à relire | គណនីរបស់ខ្ញុំ | My account | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ថ្មី៖ | New Password: | portal |
| ⏳ à relire | ពាក្យសម្ងាត់៖ | Password: | portal |
| ⏳ à relire | បិទវគ្គទាំងអស់ | Revoke All Sessions | portal |
| ⏳ à relire | រក្សាទុកអាសយដ្ឋាន | Save Address | portal |
| ⏳ à relire | ផ្ញើសារ | Send message | portal |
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
| ⏳ à relire | ចំនួនទឹកប្រាក់៖ | Amount: | sale |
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
| ⏳ à relire | បង្កើត | Create | auth_passkey, auth_passkey_portal |
| ⏳ à relire | បង្កើត Passkey | Create Passkey | auth_passkey_portal |
| ⏳ à relire | បានបង្កើត | Created | auth_passkey_portal |
| ⏳ à relire | ដាក់ឈ្មោះកូនសោរបស់លោកអ្នក | Name your key | auth_passkey_portal, portal |
| ⏳ à relire | ប្តូរឈ្មោះ | Rename | auth_passkey_portal |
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
| ⏳ à relire | បើកដំណើរការ | Activate | auth_totp_portal |
| ⏳ à relire | បានចម្លង! | Copied! | auth_totp_portal |
| ⏳ à relire | ប្រតិបត្តិការបរាជ័យដោយមិនដឹងមូលហេតុ។ | Operation failed for unknown reason. | auth_totp_portal |
| ⏳ à relire | ដកហូតទាំងអស់ | Revoke All | auth_totp_portal |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់ | Payment Terms | contract |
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
| ⏳ à relire | ធម្មតា | Normal | fieldservice |
| ⏳ à relire | បន្ទាន់ | Urgent | fieldservice |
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
| ⏳ à relire | លុប | Delete | mail, portal |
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
| ⏳ à relire | ទេ | No | mail |
| ⏳ à relire | បើកតំណ | Open Link | mail |
| ⏳ à relire | សូមរង់ចាំ ឯកសារកំពុងផ្ទុកឡើង។ | Please wait while the file is uploading. | mail |
| ⏳ à relire | មើលជាមុន | Preview | mail |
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
| ⏳ à relire | ហួសកំណត់ %s ថ្ងៃ | %s days overdue | portal |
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
| ⏳ à relire | បន្ទាប់ | Next | portal |
| ⏳ à relire | ស្លាកសញ្ញា Odoo | Odoo Logo | portal |
| ⏳ à relire | មានបញ្ហាកើតឡើង។ សូមផ្ទុកទំព័រឡើងវិញ ហើយចូលគណនីម្តងទៀត។ | Oops! Something went wrong. Try to reload the page and log in. | portal |
| ⏳ à relire | ពាក្យសម្ងាត់ត្រូវបានប្តូរហើយ! | Password Updated! | portal |
| ⏳ à relire | សូមបញ្ចូលពាក្យសម្ងាត់ ដើម្បីបញ្ជាក់ថាលោកអ្នកជាម្ចាស់គណនីនេះ | Please enter your password to confirm you own this account | portal |
| ⏳ à relire | មុន | Previous | portal |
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
| ⏳ à relire | បញ្ចុះ% | Disc.% | sale |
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
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាទិញ | Order Date | sale |
| ⏳ à relire | កាលបរិច្ឆេទបញ្ជាទិញ៖ | Order Date: | sale |
| ⏳ à relire | ការបញ្ជាទិញចុះហត្ថលេខាដោយ %s | Order signed by %s | sale |
| ⏳ à relire | បង់ការបញ្ជាទិញ | Pay Order | sale |
| ⏳ à relire | លក្ខខណ្ឌទូទាត់ | Payment terms | sale |
| ⏳ à relire | សម្រង់តម្លៃលេខ | Quotation # | sale |
| ⏳ à relire | កាលបរិច្ឆេទសម្រង់តម្លៃ | Quotation Date | sale |
| ⏳ à relire | សម្រង់តម្លៃបានផ្ញើ | Quotation Sent | sale |
| ⏳ à relire | ការបញ្ជាទិញ | Sales Order | sale |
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
| ⏳ à relire | បន្ថែមមួយ | Add one | sale_management |
| ⏳ à relire | ដកមួយ | Remove one | sale_management |
| ⏳ à relire | កំពុងរង់ចាំមកដល់ | Awaiting arrival | sale_stock |
| ⏳ à relire | កំពុងរៀបចំ | Preparation | sale_stock |
| ⏳ à relire | បានដឹកចេញ | Shipped | sale_stock |
| ⏳ à relire | បានដឹកជញ្ជូន | Delivered | sale_stock |
| ⏳ à relire | ការដឹកជញ្ជូនចុងក្រោយ | Last Delivery Orders | sale_stock |
| ⏳ à relire | មិនទាន់ដឹកជញ្ជូន | Not Delivered | sale_stock |
| ⏳ à relire | បានដឹកជញ្ជូនមួយផ្នែក | Partially Delivered | sale_stock |
| ⏳ à relire | ការបង្វិលត្រឡប់ | RETURN | sale_stock |
| ⏳ à relire | ការបង្វិលត្រឡប់ | Returns | sale_stock |
| ⏳ à relire | ស្ថានភាពដឹកជញ្ជូន | Shipping Status | sale_stock |
| ⏳ à relire | បានចាប់ផ្តើម | Started | sale_stock |
| ⏳ à relire | ថ្ងៃ | Days | uom |
| ⏳ à relire | ឡូ | Dozens | uom |
| ⏳ à relire | %s ឯកសារ | %s Files | web |
| ⏳ à relire | ទទួលយក និងចុះហត្ថលេខា | Adopt & Sign | web |
| ⏳ à relire | កំណត់ហត្ថលេខារបស់លោកអ្នក | Adopt Your Signature | web |
| ⏳ à relire | ការជូនដំណឹង | Alert | web |
| ⏳ à relire | មានកំហុសកើតឡើងពេលផ្ទុកឡើង។ | An error occured while uploading. | web |
| ⏳ à relire | ស្វ័យប្រវត្តិ | Auto | web |
| ⏳ à relire | ដោយចុច «ទទួលយក និងចុះហត្ថលេខា» ខ្ញុំយល់ព្រមថា ហត្ថលេខា ឬអក្សរកាត់ដែលបានជ្រើសរើស គឺជាតំណាងអេឡិចត្រូនិកដែលមានសុពលភាព នៃហត្ថលេខា ឬអក្សរកាត់សរសេរដោយដៃរបស់ខ្ញុំ សម្រាប់គ្រប់គោលបំណង នៅពេលប្រើលើឯកសារ រួមទាំងកិច្ចសន្យាដែលមានកាតព្វកិច្ចផ្លូវច្បាប់។ | By clicking Adopt & Sign, I agree that the chosen signature/initials will be a valid electronic representation of my hand-written signature/initials for all purposes when it is used on documents, including legally binding contracts. | web |
| ⏳ à relire | បោះបង់ការផ្ទុកឡើង | Cancel Upload | web |
| ⏳ à relire | Caps Lock កំពុងបើក! | Caps Lock is on! | web |
| ⏳ à relire | ឈ្មោះក្រុមហ៊ុន | Company name | web |
| ⏳ à relire | រក្សាសិទ្ធិ &copy; | Copyright &copy; | web |
| ⏳ à relire | តើលោកអ្នកពិតជាចង់បោះបង់ការផ្ទុកឡើង %s មែនទេ? | Do you really want to cancel the upload of %s? | web |
| ⏳ à relire | គូរ | Draw | web |
| ⏳ à relire | ឈ្មោះពេញ | Full Name | web |
| ⏳ à relire | ផ្ទុករូបភាព | Load | web |
| ⏳ à relire | ចាកចេញ | Log out | web |
| ⏳ à relire | ចូលគណនី | Login | web |
| ⏳ à relire | វគ្គប្រើប្រាស់ផុតកំណត់ | Odoo Session Expired | web |
| ⏳ à relire | យល់ព្រម | Ok | web |
| ⏳ à relire | ដំណើរការដោយ %s%s | Powered by %s%s | web |
| ⏳ à relire | ដំណើរការដោយ Odoo | Powered by Odoo | web |
| ⏳ à relire | កំពុងដំណើរការ... | Processing... | web |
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
| ⏳ à relire | វិក្កយបត្រ | Invoice | account |
| ⏳ à relire |  |  | auth_totp_portal, payment, portal |
| ⏳ à relire | ប្រសិនបើលោកអ្នកគិតថានេះជាកំហុស សូមទាក់ទងអ្នកគ្រប់គ្រងគេហទំព័រ។ | If you believe that it is an error, please contact the website administrator. | payment |
| ⏳ à relire | មើល %s | View %s | mail |
| ⏳ à relire | មើល | View | mail |
| ⏳ à relire | ឯកសាររបស់លោកអ្នក៖ | Your | mail |
| ⏳ à relire | មើលសម្រង់តម្លៃ | View Quotation | sale |
| ⏳ à relire | យល់ព្រម និងចុះហត្ថលេខាលើសម្រង់តម្លៃ | Accept & Sign Quotation | sale |
| ⏳ à relire | ចុះហត្ថលេខា និងបង់ប្រាក់សម្រង់តម្លៃ | Sign & Pay Quotation | sale |
| ⏳ à relire | យល់ព្រម និងបង់ប្រាក់សម្រង់តម្លៃ | Accept & Pay Quotation | sale |
| ⏳ à relire | សំណើជំនួយ | Helpdesk Ticket | helpdesk_mgmt |
| ⏳ à relire | ការចុះជួសជុល | Field Service Order | fieldservice |
| ⏳ à relire | ឧបករណ៍ | Field Service Equipment | fieldservice |
