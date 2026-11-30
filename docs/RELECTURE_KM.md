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

**0 / 1243 textes relus.**

## 1. Documents imprimés et pages Chantrea

Libellés des devis, factures, rapports d'intervention, tickets de caisse et pages du parc matériel ; mois et format des dates écrites en khmer. À corriger dans le gabarit XML du module indiqué (les mois : `chantrea_kh/outils_km.py` ; « Free » du ticket de caisse : `chantrea_caisse/static/src/js/caisse.js`).

0 / 103 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | បង្កាន់ដៃ | Receipt | chantrea_caisse |
| ⏳ à relire | អ្នកលក់ | Served by: | chantrea_caisse |
| ⏳ à relire | បញ្ចុះតម្លៃ | Discount | chantrea_caisse |
| ⏳ à relire | សរុប | Sub-total | chantrea_caisse, chantrea_kh_facture |
| ⏳ à relire | អាករ | (valeur variable : chantreaGroupeTaxe(tax_group)) | chantrea_caisse |
| ⏳ à relire | សរុបរួម | Total | chantrea_caisse |
| ⏳ à relire | ការបង្គត់ | Rounding | chantrea_caisse |
| ⏳ à relire | ត្រូវបង់ | To pay | chantrea_caisse |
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
| ⏳ à relire | វិក្កយបត្របណ្ដោះអាសន្ន | PRO-FORMA INVOICE | chantrea_kh_facture |
| ⏳ à relire | ប័ណ្ណបញ្ជាទិញ | SALES ORDER | chantrea_kh_facture |
| ⏳ à relire | សម្រង់តម្លៃ | QUOTATION | chantrea_kh_facture |
| ⏳ à relire | បានលុបចោល | CANCELLED | chantrea_kh_facture |
| ⏳ à relire | លេខប័ណ្ណបញ្ជាទិញ | Order No. | chantrea_kh_facture |
| ⏳ à relire | លេខសម្រង់តម្លៃ | Quotation No. | chantrea_kh_facture |
| ⏳ à relire | កាលបរិច្ឆេទ | Date | account, chantrea_kh_facture, contract, helpdesk_mgmt_timesheet, home |
| ⏳ à relire | មានសុពលភាពរហូតដល់ | Valid until | chantrea_kh_facture |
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
| ⏳ à relire | បញ្ចប់ | End | chantrea_parc |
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

0 / 580 textes relus.

| Statut | Khmer | Anglais | Module(s) |
|---|---|---|---|
| ⏳ à relire | ទាញយករបាយការណ៍ (PDF) | Download the report (PDF) | home |
| ⏳ à relire | ម៉ាក | Brand | home |
| ⏳ à relire | ប្រភេទ | Category | account, helpdesk_mgmt, home |
| ⏳ à relire | កិច្ចសន្យា | Contract | contract, home |
| ⏳ à relire | អតិថិជន | Customer | account, helpdesk_mgmt, home |
| ⏳ à relire | ហត្ថលេខាអតិថិជន | Customer signature | home |
| ⏳ à relire | ឈ្មោះសំរាប់បង្ហាញ | Display Name | home |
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
| ⏳ à relire | %(product)s ជាឱសថ៖ ត្រូវតាមដានក្នុងស្តុក តាមឡូត៍ និងមានកាលបរិច្ឆេទផុតកំណត់។ | %(product)s is a medicine: it must be tracked in stock, by lot, with an expiry date. | home |
| ⏳ à relire | 2–8 °C (ខ្សែសង្វាក់ត្រជាក់) | 2–8 °C (cold chain) | home |
| ⏳ à relire | ៖ សូមបន្តសុពលភាព។ | : renew it. | home |
| ⏳ à relire | ការលក់ថ្ងៃនេះ | Sales today | home |
| ⏳ à relire | ស្តុក | Stock | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណបានផុតកំណត់ហើយ។ | The licence has expired. | home |
| ⏳ à relire | អាជ្ញាប័ណ្ណមិនអាចផុតកំណត់មុនថ្ងៃចេញបានទេ។ | A licence cannot expire before it is issued. | home |
| ⏳ à relire | លេខកូដ ATC | ATC code | home |
| ⏳ à relire | ត្រូវការសកម្មភាព | Action Needed | home |
| ⏳ à relire | សកម្ម | Active | home |
| ⏳ à relire | សកម្មភាព | Activities | home |
| ⏳ à relire | ការតុបតែងករណីលើកលែងនៃសកម្មភាព | Activity Exception Decoration | home |
| ⏳ à relire | ស្ថានភាពសកម្មភាព | Activity State | home |
| ⏳ à relire | រូបតំណាងប្រភេទសកម្មភាព | Activity Type Icon | home |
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
| ⏳ à relire | បានទុកក្នុងបណ្ណសារ | Archived | home |
| ⏳ à relire | ជំនួយការ / អ្នកគិតលុយ | Assistant / Cashier | home |
| ⏳ à relire | ចំនួនឯកសារភ្ជាប់ | Attachment Count | home |
| ⏳ à relire | ក្រោម 25 °C | Below 25 °C | home |
| ⏳ à relire | រារាំង | Blocking | home |
| ⏳ à relire | ឈាម និងសរីរាង្គបង្កើតឈាម | Blood and blood forming organs | home |
| ⏳ à relire | សាខា | Branch | home |
| ⏳ à relire | សាខារបស់ក្រុមហ៊ុនដែលដំណើរការឱសថស្ថាននេះ។ បង្កើតជាមួយឱសថស្ថាន។ | Branch of the company that runs this pharmacy. Created with the pharmacy. | home |
| ⏳ à relire | អាចអនុម័តវេជ្ជបញ្ជា និងការលើកលែងនៅបញ្ជរគិតប្រាក់ដោយប្រើលេខ PIN។ | Can approve prescriptions and dispensing exceptions at the till with their PIN. | home |
| ⏳ à relire | គ្រាប់ថ្នាំកន្សោម | Capsule | home |
| ⏳ à relire | ប្រព័ន្ធបេះដូង និងសរសៃឈាម | Cardiovascular system | home |
| ⏳ à relire | ក្រុង | City | home |
| ⏳ à relire | កូដ | Code | home |
| ⏳ à relire | ខ្សែសង្វាក់ត្រជាក់ | Cold chain | home |
| ⏳ à relire | ក្រុមហ៊ុន | Companies | home |
| ⏳ à relire | លក្ខខណ្ឌ ការត្រួតពិនិត្យ… | Conditions, inspections… | home |
| ⏳ à relire | កំណត់រចនាសម្ព័ន្ធ | Config Settings | home |
| ⏳ à relire | កំណត់ផ្លាស់ប្តូរ | Configuration | home |
| ⏳ à relire | ថ្នាំក្អក និងផ្តាសាយ | Cough and cold preparations | home |
| ⏳ à relire | ប្រទេស | Country | account, home, portal |
| ⏳ à relire | ប្រទេសដើម | Country of origin | home |
| ⏳ à relire | ក្រែម | Cream | home |
| ⏳ à relire | បង្កើតឱសថដំបូងរបស់អ្នក | Create your first medicine | home |
| ⏳ à relire | បង្កើតឱសថស្ថានដំបូងរបស់អ្នក | Create your first pharmacy | home |
| ⏳ à relire | បង្កើតដោយ | Created by | home |
| ⏳ à relire | បង្កើតនៅ | Created on | home |
| ⏳ à relire | រូបិយវត្ថុ | Currency | home |
| ⏳ à relire | បញ្ជីតម្លៃលំនាំដើមនៃបញ្ជរគិតប្រាក់របស់ឱសថស្ថាននេះ។ | Default pricelist of the tills of this pharmacy. | home |
| ⏳ à relire | ឃ្លាំងឱសថ ក | Depot A | home |
| ⏳ à relire | ឃ្លាំងឱសថ ខ | Depot B | home |
| ⏳ à relire | ឱសថរោគស្បែក | Dermatologicals | home |
| ⏳ à relire | ការផ្តល់ឱសថ | Dispensing | home |
| ⏳ à relire | ទម្រង់ឱសថ | Dosage form | home |
| ⏳ à relire | ទម្រង់ឱសថ | Dosage forms | home |
| ⏳ à relire | ថ្នាំព្យាបាលបញ្ហាអាស៊ីតក្រពះ | Drugs for acid related disorders | home |
| ⏳ à relire | ថ្នាំព្យាបាលជំងឺទឹកនោមផ្អែម | Drugs used in diabetes | home |
| ⏳ à relire | ឱសថស្ថាននីមួយៗមានសាខា ឃ្លាំង និងបញ្ជរគិតប្រាក់ផ្ទាល់ខ្លួន។ | Each pharmacy gets its own branch, warehouse and tills. | home |
| ⏳ à relire | ថ្នាំដាក់ត្រចៀក | Ear drops | home |
| ⏳ à relire | គ្រាប់ថ្នាំពុះ | Effervescent tablet | home |
| ⏳ à relire | អុីម៉ែល | Email | home |
| ⏳ à relire | បុគ្គលិក | Employee | helpdesk_mgmt_timesheet, home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលឱសថការីអាចធ្វើ បូករួមទាំងឱសថស្ថាន អាជ្ញាប័ណ្ណ ឱសថ និងការកំណត់ ក្នុងគ្រប់ឱសថស្ថានដែលខ្លួនមានសិទ្ធិចូល។ | Everything a pharmacist can do, plus pharmacies, licences, medicines and settings, in every pharmacy they have access to. | home |
| ⏳ à relire | អ្វីៗទាំងអស់ដែលជំនួយការអាចធ្វើ បូករួមទាំងវេជ្ជបញ្ជា ការលើកលែង ឡូត៍ ការទទួលទំនិញ និងការផ្ទេរ នៃឱសថស្ថានដែលខ្លួនត្រូវបានចាត់តាំង។ | Everything an assistant can do, plus prescriptions, dispensing exceptions, lots, receptions and transfers of the pharmacies they are assigned to. | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ ឬត្រូវបានប្រមូលមកវិញ។ នៅក្រៅស្តុកនៃបញ្ជរគិតប្រាក់៖ មិនដែលលក់ពីទីនេះទេ។ | Expired or recalled lots. Outside the stock of the tills: they never sell from it. | home |
| ⏳ à relire | ផុតកំណត់នៅ | Expires on | home |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ដែលបានផ្ញើការរំលឹករួច។ កាលបរិច្ឆេទថ្មីនឹងមានការរំលឹកថ្មី។ | Expiry date for which the renewal reminder was sent; a new date gets a new reminder. | home |
| ⏳ à relire | ថ្នាំដាក់ភ្នែក | Eye drops | home |
| ⏳ à relire | ឈ្មោះឯកសារ | File name | home |
| ⏳ à relire | គ្រាប់ថ្នាំស្រោប | Film-coated tablet | home |
| ⏳ à relire | អ្នកតាមដាន | Followers | home |
| ⏳ à relire | អ្នកតាមដាន (ដៃគូ) | Followers (Partners) | home |
| ⏳ à relire | រូបតំណាង Font Awesome ឧ. fa-tasks | Font awesome icon e.g. fa-tasks | home |
| ⏳ à relire | កក | Frozen | home |
| ⏳ à relire | ឈ្មោះពេញ | Full name | home |
| ⏳ à relire | ជែល | Gel | home |
| ⏳ à relire | ឈ្មោះទូទៅ (INN) | Generic name (INN) | home |
| ⏳ à relire | ប្រព័ន្ធប្រដាប់បន្តពូជ ផ្លូវទឹកនោម និងអរម៉ូនភេទ | Genito-urinary system and sex hormones | home |
| ⏳ à relire | មានសារ | Has Message | home |
| ⏳ à relire | រូបតំណាង | Icon | home |
| ⏳ à relire | រូបតំណាងសម្រាប់បង្ហាញសកម្មភាពលើកលែង។ | Icon to indicate an exception activity. | home |
| ⏳ à relire | អត្តសញ្ញាណ | Identification | home |
| ⏳ à relire | បើធីក សារថ្មីត្រូវការការយកចិត្តទុកដាក់ពីអ្នក។ | If checked, new messages require your attention. | home |
| ⏳ à relire | បើធីក សារខ្លះមានបញ្ហាក្នុងការផ្ញើ។ | If checked, some messages have a delivery error. | home |
| ⏳ à relire | ស្រូប | Inhalation | home |
| ⏳ à relire | ឧបករណ៍ស្រូបថ្នាំ | Inhaler | home |
| ⏳ à relire | ថ្នាំចាក់ | Injection | home |
| ⏳ à relire | ឈ្មោះទូទៅអន្តរជាតិ ឧ. Amoxicillin។ | International non-proprietary name, e.g. Amoxicillin. | home |
| ⏳ à relire | ចាក់តាមសាច់ដុំ | Intramuscular | home |
| ⏳ à relire | ចាក់តាមសរសៃឈាមវ៉ែន | Intravenous | home |
| ⏳ à relire | ជាអ្នកតាមដាន | Is Follower | home |
| ⏳ à relire | ចេញនៅ | Issued on | home |
| ⏳ à relire | កែប្រែចុងក្រោយដោយ | Last Updated by | home |
| ⏳ à relire | កែប្រែចុងក្រោយនៅ | Last Updated on | home |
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
| ⏳ à relire | អ្នកផលិត | Manufacturer | home |
| ⏳ à relire | ឱសថ | Medicine | home |
| ⏳ à relire | ឱសថលក់ដោយគ្មានលេខចុះបញ្ជីត្រឹមត្រូវពីក្រសួងសុខាភិបាល។ ការកំណត់រួមសម្រាប់គ្រប់ឱសថស្ថានរបស់ក្រុមហ៊ុន។ | Medicine sold without a valid Ministry of Health registration number. Shared by every pharmacy of the company. | home |
| ⏳ à relire | ឱសថ | Medicines | home |
| ⏳ à relire | ឱសថត្រូវបានរក្សាទុកក្នុងស្តុក តាមដានតាមឡូត៍ដែលមានកាលបរិច្ឆេទផុតកំណត់ ហើយលក់តាមលំដាប់ «ផុតកំណត់មុន លក់មុន»។ | Medicines are stored, tracked by lot with an expiry date, and sold first-expiry-first-out. | home |
| ⏳ à relire | ឱសថត្រូវបានតាមដានតាមឡូត៍ដែលមានកាលបរិច្ឆេទផុតកំណត់ ហើយលក់តាមលំដាប់ «ផុតកំណត់មុន លក់មុន»។ | Medicines are tracked by lot with an expiry date and sold first-expiry-first-out. | home |
| ⏳ à relire | បញ្ហាក្នុងការផ្ញើសារ | Message Delivery error | home |
| ⏳ à relire | សារ | Messages | home |
| ⏳ à relire | លេខចុះបញ្ជីឱសថនៅក្រសួងសុខាភិបាល។ | Ministry of Health registration number of the medicine. | home |
| ⏳ à relire | ការចុះបញ្ជីនៅក្រសួង (វីសា) | Ministry registration (visa) | home |
| ⏳ à relire | ការត្រួតពិនិត្យការចុះបញ្ជីនៅក្រសួង | Ministry registration check | home |
| ⏳ à relire | គ្មាន | Missing | home |
| ⏳ à relire | ប្រព័ន្ធសាច់ដុំ និងឆ្អឹង | Musculo-skeletal system | home |
| ⏳ à relire | ថ្ងៃកំណត់សកម្មភាពរបស់ខ្ញុំ | My Activity Deadline | home |
| ⏳ à relire | ឈ្មោះ | Name | account, auth_passkey_portal, auth_signup, base, contract, fieldservice_portal, home |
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
| ⏳ à relire | គ្មានអាជ្ញាប័ណ្ណ | No licence | home |
| ⏳ à relire | កំណត់សម្គាល់ | Notes | home |
| ⏳ à relire | ចំនួនសកម្មភាព | Number of Actions | home |
| ⏳ à relire | ចំនួនថ្ងៃមុនអាជ្ញាប័ណ្ណផុតកំណត់ ដែលឱសថការីទទួលខុសត្រូវទទួលបានការរំលឹក។ | Number of days before a pharmacy licence expires when the responsible pharmacist receives a reminder. | home |
| ⏳ à relire | ចំនួនកំហុស | Number of errors | home |
| ⏳ à relire | ចំនួនសារដែលត្រូវការសកម្មភាព | Number of messages requiring action | home |
| ⏳ à relire | ចំនួនសារដែលមានបញ្ហាក្នុងការផ្ញើ | Number of messages with delivery error | home |
| ⏳ à relire | ថ្នាំខាប់សម្រាប់លាប | Ointment | home |
| ⏳ à relire | មានក្នុងស្តុក | On hand | home |
| ⏳ à relire | មានតែអ្នកគ្រប់គ្រងឱសថស្ថានប៉ុណ្ណោះដែលអាចបង្កើតឱសថស្ថានបាន។ | Only a pharmacies manager can create a pharmacy. | home |
| ⏳ à relire | លុះត្រាតែឱសថស្ថាននេះបានចុះបញ្ជីអាករលើតម្លៃបន្ថែម។ បោះពុម្ពលើបង្កាន់ដៃ និងវិក្កយបត្រ។ | Only if this pharmacy is registered for VAT. Printed on receipts and invoices. | home |
| ⏳ à relire | វគ្គកំពុងបើក | Open sessions | home |
| ⏳ à relire | ម៉ោងបើក | Opening hours | home |
| ⏳ à relire | តាមភ្នែក | Ophthalmic | home |
| ⏳ à relire | តាមមាត់ | Oral | home |
| ⏳ à relire | សូលុយស្យុងសម្រាប់លេប | Oral solution | home |
| ⏳ à relire | ថ្នាំរាវព្យួរសម្រាប់លេប | Oral suspension | home |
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
| ⏳ à relire | តាមវេជ្ជបញ្ជា | Prescription only | home |
| ⏳ à relire | បញ្ជីតម្លៃ | Pricelist | home |
| ⏳ à relire | បោះពុម្ពលើបង្កាន់ដៃ និងឯកសារ ពីលើឈ្មោះជាភាសាអង់គ្លេស។ | Printed on receipts and documents, above the English name. | home |
| ⏳ à relire | ផលិតផល | Product | home |
| ⏳ à relire | ខេត្ត | Province | home |
| ⏳ à relire | ថ្នាំជំរុញចិត្ត | Psychoanaleptics | home |
| ⏳ à relire | ថ្នាំបន្ធូរចិត្ត | Psycholeptics | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | Quarantine | home |
| ⏳ à relire | ទីតាំងដាក់ដាច់ដោយឡែក | Quarantine location | home |
| ⏳ à relire | ទទួលការរំលឹកអំពីអាជ្ញាប័ណ្ណ និងការផុតកំណត់។ | Receives the licence and expiry reminders. | home |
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
| ⏳ à relire | បញ្ហាក្នុងការផ្ញើ SMS | SMS Delivery error | home |
| ⏳ à relire | កញ្ចប់ | Sachet | home |
| ⏳ à relire | ការលក់របស់ %s | Sales of %s | home |
| ⏳ à relire | ការរក្សាទុកនឹងបង្កើតសាខារបស់ឱសថស្ថាននេះ ឃ្លាំងរបស់វា (ផុតកំណត់មុន លក់មុន) និងទីតាំងដាក់ដាច់ដោយឡែក។ | Saving creates the branch of this pharmacy, its warehouse (first-expiry-first-out) and its quarantine location. | home |
| ⏳ à relire | ច្បាប់ស្កេននៃអាជ្ញាប័ណ្ណ | Scan of the licence | home |
| ⏳ à relire | លក់នៅបញ្ជរគិតប្រាក់។ ឱសថតាមវេជ្ជបញ្ជាលុះត្រាតែមានលេខ PIN របស់ឱសថការី។ | Sells at the till. Prescription medicines only with the PIN of a pharmacist. | home |
| ⏳ à relire | សរីរាង្គញ្ញាណ | Sensory organs | home |
| ⏳ à relire | លំដាប់ | Sequence | home |
| ⏳ à relire | វគ្គរបស់ %s | Sessions of %s | home |
| ⏳ à relire | ការកំណត់ | Settings | home |
| ⏳ à relire | លេខកូដខ្លី (យ៉ាងច្រើន 5 តួអក្សរ)៖ លេខកូដឃ្លាំង និងបុព្វបទនៃបញ្ជរគិតប្រាក់។ | Short code (5 characters at most): code of the warehouse and prefix of its tills. | home |
| ⏳ à relire | បុគ្គលិក | Staff | home |
| ⏳ à relire | ចំនួនបុគ្គលិក | Staff count | home |
| ⏳ à relire | បុគ្គលិករបស់ %s | Staff of %s | home |
| ⏳ à relire | ស្ថានភាព | Status | account, home |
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
| ⏳ à relire | អាជ្ញាប័ណ្ណផុតកំណត់នៅ | The licence expires on | home |
| ⏳ à relire | ការរំលឹកបន្តអាជ្ញាប័ណ្ណមិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | The licence renewal alert cannot be negative. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវនឹងទទួលការរំលឹកមុនពេលផុតកំណត់។ | The responsible pharmacist is reminded before it expires. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលសកម្មភាពមួយ ចំនួនថ្ងៃនេះមុនអាជ្ញាប័ណ្ណផុតកំណត់។ | The responsible pharmacist receives an activity this many days before a licence expires. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ %(till)s ត្រូវលក់ពីឃ្លាំងរបស់ %(pharmacy)s (%(warehouse)s)។ | The till %(till)s must sell from the warehouse of %(pharmacy)s (%(warehouse)s). | home |
| ⏳ à relire | ឃ្លាំងរបស់ %(pharmacy)s ត្រូវតែជារបស់សាខារបស់វា។ | The warehouse of %(pharmacy)s must belong to its branch. | home |
| ⏳ à relire | ថ្នាក់ព្យាបាល | Therapeutic class | home |
| ⏳ à relire | ថ្នាក់ព្យាបាល | Therapeutic classes | home |
| ⏳ à relire | សាខានេះមានឱសថស្ថានរួចហើយ។ | This branch already has a pharmacy. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់នេះមិនមែនជារបស់ឱសថស្ថានណាមួយទេ៖ សូមបង្កើតវាពីឱសថស្ថាន (ប៊ូតុង «បញ្ជរគិតប្រាក់ថ្មី») ដើម្បីឱ្យវាលក់ពីស្តុករបស់ឱសថស្ថាន។ | This till belongs to no pharmacy: create it from the pharmacy (button « New till ») so that it sells from the pharmacy's own stock. | home |
| ⏳ à relire | ធីកសម្រាប់ថ្នាក់ព្យាបាល J01 (ថ្នាំប្រឆាំងបាក់តេរី)៖ តាមវេជ្ជបញ្ជាជាលំនាំដើម។ | Ticked for the therapeutic classes J01 (antibacterials); prescription only by default. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ %s | Till %s | home |
| ⏳ à relire | ចំនួនបញ្ជរគិតប្រាក់ | Till count | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ | Tills | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់របស់ %s | Tills of %s | home |
| ⏳ à relire | ត្រូវបន្ត | To renew | home |
| ⏳ à relire | លាបលើស្បែក | Topical | home |
| ⏳ à relire | ប្រភេទ | Type | account, base, fieldservice_portal, home |
| ⏳ à relire | ប្រភេទសកម្មភាពលើកលែងលើកំណត់ត្រា។ | Type of the exception activity on record. | home |
| ⏳ à relire | លេខអត្តសញ្ញាណកម្មសារពើពន្ធ (VATTIN) | VAT number (VATTIN) | home |
| ⏳ à relire | តាមទ្វារមាស | Vaginal | home |
| ⏳ à relire | មានសុពលភាព | Valid | home |
| ⏳ à relire | ផ្សេងៗ | Various | home |
| ⏳ à relire | វីតាមីន | Vitamins | home |
| ⏳ à relire | លេខកូដ ATC (កាយវិភាគសាស្ត្រ ការព្យាបាល និងគីមី) របស់អង្គការសុខភាពពិភពលោក ឧ. J01។ | WHO Anatomical Therapeutic Chemical code, e.g. J01. | home |
| ⏳ à relire | ឃ្លាំង | Warehouse | home |
| ⏳ à relire | ព្រមាន | Warning | home |
| ⏳ à relire | សារវែបសាយ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងវែបសាយ | Website communication history | home |
| ⏳ à relire | អ្វីដែលកើតឡើងពេលលក់ឱសថដែលគ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)៖ គ្មានអ្វីសោះ មានការព្រមាន ឬការលក់ត្រូវបានបដិសេធ។ | What happens when a medicine without a valid Ministry of Health registration (visa) is sold: nothing, a warning, or the sale is refused. | home |
| ⏳ à relire | លេខកូដប្រៃសណីយ៍ | Zip | home |
| ⏳ à relire | ថ្ងៃ | days | home |
| ⏳ à relire | ឧ. 1234 MoH/PHD | e.g. 1234 MoH/PHD | home |
| ⏳ à relire | ឧ. 500 mg | e.g. 500 mg | home |
| ⏳ à relire | ឧ. 500 mg, 250 mg/5 ml។ | e.g. 500 mg, 250 mg/5 ml. | home |
| ⏳ à relire | ឧ. Amoxicillin | e.g. Amoxicillin | home |
| ⏳ à relire | ឧ. Phnom Penh Central Pharmacy | e.g. Phnom Penh Central Pharmacy | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់, | till(s), | home |
| ⏳ à relire | ថ្ងៃនេះ | today | home |
| ⏳ à relire | ឱសថស្ថាន… | ឱសថស្ថាន… | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង %(allergies)s។ នៅតែលក់ %(product)s ឬ? | %(patient)s is allergic to %(allergies)s. Sell %(product)s anyway? | home |
| ⏳ à relire | %(patient)s មានប្រតិកម្មអាឡែស៊ីនឹង៖ %(details)s។ នៅតែបញ្ជាក់ការលក់ឬ? | %(patient)s is allergic to: %(details)s. Validate the sale anyway? | home |
| ⏳ à relire | %(product)s៖ ឡូត៍ %(lot)s បានផុតកំណត់នៅពេលលក់។ | %(product)s: lot %(lot)s was expired when sold. | home |
| ⏳ à relire | %(product)s៖ មិនស្គាល់ឡូត៍ %(lot)s។ | %(product)s: unknown lot %(lot)s. | home |
| ⏳ à relire | %s គ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)។ | %s has no valid Ministry of Health registration (visa). | home |
| ⏳ à relire | %s គ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួងសុខាភិបាល (វីសា)។ នៅតែលក់ឬ? | %s has no valid Ministry of Health registration (visa). Sell it anyway? | home |
| ⏳ à relire | %s៖ ការផ្តល់ឱសថមិនត្រូវបានឱសថការីអនុម័ត។ | %s: dispensing not approved by a pharmacist. | home |
| ⏳ à relire | %s៖ ការលើកលែងគ្មានមូលហេតុ។ | %s: exception without a reason. | home |
| ⏳ à relire | %s៖ សូមផ្តល់ដំបូន្មានរបស់ឱសថការី។ | %s: give the pharmacist's advice. | home |
| ⏳ à relire | %s៖ វេជ្ជបញ្ជាមិនពេញលេញ។ | %s: incomplete prescription. | home |
| ⏳ à relire | %s៖ សារធាតុញៀន ឬចិត្តសាស្ត្រ ត្រូវបានលក់ដោយការលើកលែង។ | %s: narcotic or psychotropic sold on an exception. | home |
| ⏳ à relire | %s៖ ឱសថតាមវេជ្ជបញ្ជាត្រូវបានលក់ដោយគ្មានវេជ្ជបញ្ជា ឬការលើកលែងដែលបានអនុម័ត។ | %s: prescription medicine sold without a prescription or an approved exception. | home |
| ⏳ à relire | %s៖ ត្រូវបានលក់ដោយគ្មានការចុះបញ្ជីត្រឹមត្រូវនៅក្រសួង (វីសា)។ | %s: sold without a valid Ministry registration (visa). | home |
| ⏳ à relire | ការផ្តល់ឱសថដែលមាន uuid នេះមានរួចហើយ។ | A dispensing with this uuid already exists. | home |
| ⏳ à relire | ឱសថការីត្រូវអនុម័តឱសថនេះ ប៉ុន្តែគ្មានឱសថការីត្រូវបានកំណត់នៅបញ្ជរគិតប្រាក់នេះទេ (បុគ្គលិកដែលធីក «ឱសថការី» ហើយបើក «ចូលដោយបុគ្គលិក»)។ | A pharmacist must approve this medicine, but no pharmacist is set up on this till (employees with « Pharmacist » ticked, and « Log in with Employees » enabled). | home |
| ⏳ à relire | អាយុ | Age | home |
| ⏳ à relire | អាឡែស៊ី (ឈ្មោះទូទៅ) | Allergies (generic names) | home |
| ⏳ à relire | អាឡែស៊ី (ថ្នាក់ព្យាបាល) | Allergies (therapeutic classes) | home |
| ⏳ à relire | អាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergies (till) | home |
| ⏳ à relire | អាឡែស៊ី | Allergy | home |
| ⏳ à relire | កូនសោអាឡែស៊ី (បញ្ជរគិតប្រាក់) | Allergy keys (till) | home |
| ⏳ à relire | វេជ្ជបញ្ជាផ្សេងទៀត… | Another prescription… | home |
| ⏳ à relire | អនុម័ត | Approve | home |
| ⏳ à relire | អនុម័តដោយ | Approved by | home |
| ⏳ à relire | អនុម័តដោយឱសថការី | Approved by pharmacist | home |
| ⏳ à relire | អនុម័តនៅ | Approved on | home |
| ⏳ à relire | ទាមទារលេខ PIN របស់ឱសថការីដើម្បីអនុម័តវេជ្ជបញ្ជា ទោះបីបុគ្គលិកដែលចូលបញ្ជរគិតប្រាក់ជាឱសថការីក៏ដោយ។ | Ask for a pharmacist's PIN to approve a prescription even when the employee logged in at the till is a pharmacist. | home |
| ⏳ à relire | លេខសម្គាល់គណនី Bakong | Bakong account ID | home |
| ⏳ à relire | គណនី Bakong របស់ឱសថស្ថាននេះ (ឧ. pharmacy@aclb)។ «កំណត់ KHQR» បង្កើតទិនានុប្បវត្តិធនាគារ និងមធ្យោបាយទូទាត់ KHQR (ដុល្លារ និងរៀល) សម្រាប់បញ្ជរគិតប្រាក់របស់វា។ | Bakong account of this pharmacy (e.g. pharmacy@aclb). « Set up KHQR » creates its bank journal and the KHQR payment methods (dollars and riels) of its tills. | home |
| ⏳ à relire | ពុម្ពអក្សរទាំងពីរត្រូវបានបញ្ចូលក្នុងបញ្ជរគិតប្រាក់ ដូច្នេះបង្កាន់ដៃបោះពុម្ពដូចគ្នានៅលើគ្រប់ឧបករណ៍។ | Both fonts are embedded in the till, so receipts print the same on every device. | home |
| ⏳ à relire | ប្រអប់ / បន្ទះ | Box / blister | home |
| ⏳ à relire | តាមលំនាំដើម ឱសថការីដែលបានចូលបញ្ជរគិតប្រាក់ អនុម័តវេជ្ជបញ្ជាដោយមិនចាំបាច់វាយលេខ PIN ម្តងទៀត។ | By default, a pharmacist logged in at the till approves prescriptions without typing their PIN again. | home |
| ⏳ à relire | បោះបង់ | Cancel | auth_passkey, auth_totp, home, mail, portal, sale, web |
| ⏳ à relire | ពិនិត្យការលក់ %s | Check the sale %s | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថការីដែលអនុម័ត។ | Choose the pharmacist who approves. | home |
| ⏳ à relire | ជំងឺរ៉ាំរ៉ៃ ការមានផ្ទៃពោះ ការព្យាបាលបច្ចុប្បន្ន… | Chronic conditions, pregnancy, current treatments… | home |
| ⏳ à relire | ឈ្មោះទូទៅបំបែកដោយក្បៀស ឧ. amoxicillin, aspirin។ បញ្ជរគិតប្រាក់ព្រមានមុនពេលលក់។ | Comma-separated generic names, e.g. amoxicillin, aspirin. The till warns before selling them. | home |
| ⏳ à relire | ក្រុមហ៊ុន | Company | home |
| ⏳ à relire | បានយល់ព្រមនៅ | Consent given on | home |
| ⏳ à relire | យល់ព្រមឱ្យរក្សាទុកទិន្នន័យសុខភាព | Consent to keep health data | home |
| ⏳ à relire | ទំនាក់ទំនង | Contact | account, contract, home, portal |
| ⏳ à relire | ចំនួនការផ្តល់ឱសថ | Dispensing count | home |
| ⏳ à relire | ការលើកលែង | Dispensing exception | home |
| ⏳ à relire | ការផ្តល់ឱសថ | Dispensings | home |
| ⏳ à relire | ការផ្តល់ឱសថរបស់ %s | Dispensings of %s | home |
| ⏳ à relire | វេជ្ជ. … | Dr … | home |
| ⏳ à relire | សូមបញ្ចូលលេខសម្គាល់ Bakong របស់ឱសថស្ថាន ឧ. pharmacy@aclb។ | Enter the Bakong account ID of the pharmacy, e.g. pharmacy@aclb. | home |
| ⏳ à relire | សូមបញ្ចូលទីក្រុងរបស់ឱសថស្ថាន៖ កូដ KHQR បង្ហាញវាដល់អតិថិជន។ | Enter the city of the pharmacy: KHQR codes show it to the customer. | home |
| ⏳ à relire | សូមបញ្ចូលឈ្មោះអ្នកជំងឺ។ | Enter the patient's name. | home |
| ⏳ à relire | សូមបញ្ចូលវេជ្ជបណ្ឌិតដែលចេញវេជ្ជបញ្ជា។ | Enter the prescriber. | home |
| ⏳ à relire | សូមបញ្ចូលកាលបរិច្ឆេទវេជ្ជបញ្ជា។ | Enter the prescription date. | home |
| ⏳ à relire | សូមបញ្ចូលលេខវេជ្ជបញ្ជា។ | Enter the prescription number. | home |
| ⏳ à relire | ការលើកលែង | Exception | home |
| ⏳ à relire | ការលើកលែងដោយគ្មានវេជ្ជបញ្ជា | Exception without prescription | home |
| ⏳ à relire | ការលើកលែង – %s | Exception – %s | home |
| ⏳ à relire | ឱសថផុតកំណត់ | Expired medicine | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ | Fixed till rate | home |
| ⏳ à relire | ពុម្ពអក្សរដែលបញ្ចូលក្នុងបញ្ជរគិតប្រាក់សម្រាប់អក្សរខ្មែរលើបង្កាន់ដៃ (D14)។ | Font embedded in the till for the Khmer text of receipts (D14). | home |
| ⏳ à relire | សូមបញ្ជាក់មូលហេតុនៃការលើកលែង។ | Give the reason for the exception. | home |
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
| ⏳ à relire | ឡូត៍ %(lot)s នៃ %(product)s បានផុតកំណត់៖ មិនអាចលក់បានទេ។ | Lot %(lot)s of %(product)s has expired: it cannot be sold. | home |
| ⏳ à relire | ឡូត៍ %(lot)s នៃ %(product)s មិនមាននៅក្នុងស្តុករបស់ឱសថស្ថាននេះទេ។ | Lot %(lot)s of %(product)s is not in the stock of this pharmacy. | home |
| ⏳ à relire | ឡូត៍ត្រូវបានបដិសេធ | Lot refused | home |
| ⏳ à relire | ឡូត៍/លេខស៊េរី | Lot/Serial | home |
| ⏳ à relire | ការចុះបញ្ជីនៅក្រសួង | Ministry registration | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ តែងតែត្រូវការវេជ្ជបញ្ជាដែលឱសថការីអនុម័ត ទោះបីការកំណត់សម្រាប់ឱសថតាមវេជ្ជបញ្ជាយ៉ាងណាក៏ដោយ។ | Narcotics and psychotropics always need a prescription approved by a pharmacist, whatever the setting for prescription-only medicines. | home |
| ⏳ à relire | សារធាតុញៀន និងចិត្តសាស្ត្រ៖ វេជ្ជបញ្ជាដែលឱសថការីអនុម័ត គ្មានការលើកលែង។ | Narcotics and psychotropics: prescription approved by a pharmacist, no exception. | home |
| ⏳ à relire | សារធាតុញៀន៖ ត្រូវមានវេជ្ជបញ្ជាជានិច្ច | Narcotics: prescription always required | home |
| ⏳ à relire | មិនអនុញ្ញាតការលើកលែងសម្រាប់សារធាតុញៀន ឬចិត្តសាស្ត្រទេ៖ ត្រូវមានវេជ្ជបញ្ជា។ | No exception is allowed for a narcotic or psychotropic: a prescription is required. | home |
| ⏳ à relire | គ្មានឡូត៍ | No lot available | home |
| ⏳ à relire | គ្មានឡូត៍ណាមួយនៃ %s អាចលក់បាននៅឱសថស្ថាននេះទេ (មិនរាប់ឡូត៍ផុតកំណត់)។ | No lot of %s can be sold in this pharmacy (expired lots are excluded). | home |
| ⏳ à relire | គ្មានឱសថការី | No pharmacist | home |
| ⏳ à relire | មិនសួរ | Not asked | home |
| ⏳ à relire | លេខអាជ្ញាប័ណ្ណដែលកំពុងមានសុពលភាព បោះពុម្ពលើបង្កាន់ដៃ។ | Number of the licence in force, printed on receipts. | home |
| ⏳ à relire | អត្រាផ្លូវការប្រចាំថ្ងៃ | Official rate of the day | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស ដូចនៅលើវិក្កយបត្រ។ អត្រាថេរ៖ អត្រាដែលបិទនៅហាង ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC), as on invoices. Fixed rate: the rate posted in the shop, for example 4,000 riels per dollar. | home |
| ⏳ à relire | អត្រាផ្លូវការ៖ អត្រា USD/KHR ចុងក្រោយដែលអគ្គនាយកដ្ឋានពន្ធដារ (ឬធនាគារជាតិ) បានប្រកាស។ អត្រាថេរ៖ អត្រាដែលបិទនៅឱសថស្ថាន ឧ. 4,000 រៀលក្នុង 1 ដុល្លារ។ | Official rate: the last USD/KHR rate published by the GDT (or NBC). Fixed rate: the rate posted in the pharmacy, for example 4,000 riels per dollar. | home |
| ⏳ à relire | ស្រេចចិត្ត | Optional | home |
| ⏳ à relire | ការបញ្ជាទិញ | Order | home |
| ⏳ à relire | បន្ទាត់ការបញ្ជាទិញ | Order lines | home |
| ⏳ à relire | PIN សូម្បីតែឱសថការីដែលបានចូល | PIN even for the logged-in pharmacist | home |
| ⏳ à relire | អ្នកជំងឺ | Patient | home |
| ⏳ à relire | ទូរស័ព្ទអ្នកជំងឺ | Patient phone | home |
| ⏳ à relire | ឱសថការីបានចូលបញ្ជរគិតប្រាក់ | Pharmacist logged in at the till | home |
| ⏳ à relire | លេខ PIN របស់ឱសថការី | Pharmacist's PIN | home |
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
| ⏳ à relire | ឱសថតាមវេជ្ជបញ្ជា | Prescription-only medicines | home |
| ⏳ à relire | វេជ្ជបញ្ជា | Prescriptions | home |
| ⏳ à relire | វេជ្ជបញ្ជា និងការលើកលែង | Prescriptions and exceptions | home |
| ⏳ à relire | មូលហេតុនៃការលើកលែង | Reason for the exception | home |
| ⏳ à relire | សូមកត់ត្រាការយល់ព្រមរបស់ %s មុនរក្សាទុកទិន្នន័យសុខភាព។ | Record the consent of %s before keeping their health data. | home |
| ⏳ à relire | ចាំបាច់ | Required | home |
| ⏳ à relire | ចាំបាច់៖ ការលក់ត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ ស្រេចចិត្ត៖ បញ្ជរគិតប្រាក់ស្នើឱ្យកត់ត្រាវេជ្ជបញ្ជា ការលក់អាចបន្តដោយគ្មានវា។ មិនសួរ៖ គ្មានអ្វីនៅបញ្ជរគិតប្រាក់ទេ។ | Required: the sale needs a prescription or an exception approved by a pharmacist. Optional: the till offers to record the prescription, the sale can go on without it. Not asked: nothing at the till. | home |
| ⏳ à relire | អត្រាប្រាក់រៀល | Riel rate | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀល | Riel rounding | home |
| ⏳ à relire | ប្រាក់រៀលនៅបញ្ជរគិតប្រាក់ | Riels at the till | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ពេលអត្រាថេរ។ | Riels for 1 US dollar when the rate is fixed. | home |
| ⏳ à relire | ចំនួនរៀលក្នុង 1 ដុល្លារអាមេរិក ប្រើពេលអត្រាបញ្ជរគិតប្រាក់ថេរ។ | Riels for 1 US dollar, used when the till rate is fixed. | home |
| ⏳ à relire | ការលក់ត្រូវបានបដិសេធ | Sale refused | home |
| ⏳ à relire | វេជ្ជបញ្ជាដដែល៖ | Same prescription: | home |
| ⏳ à relire | លក់តាម | Sell by | home |
| ⏳ à relire | លក់ដោយគ្មានវេជ្ជបញ្ជា | Sell without prescription | home |
| ⏳ à relire | កំណត់ KHQR | Set up KHQR | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ។ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង ប្រាក់អាប់ជារៀលត្រូវបង្គត់ទៅជិតបំផុត។ | Smallest riel note given back. Amounts to pay in riels are rounded up to it, change in riels to the nearest. | home |
| ⏳ à relire | ក្រដាសប្រាក់រៀលតូចបំផុតដែលអាប់ឱ្យ៖ ចំនួនត្រូវបង់ជារៀលត្រូវបង្គត់ឡើង។ | Smallest riel note given back: amounts to pay in riels are rounded up to it. | home |
| ⏳ à relire | អត្រាថេររបស់បញ្ជរគិតប្រាក់ត្រូវធំជាងសូន្យ។ | The fixed till rate must be greater than zero. | home |
| ⏳ à relire | អ្នកជំងឺយល់ព្រមឱ្យឱសថស្ថានរក្សាទុកអាឡែស៊ី និងកំណត់ចំណាំសុខភាពរបស់ខ្លួន។ | The patient agrees that the pharmacy keeps their allergies and health notes. | home |
| ⏳ à relire | ការបង្គត់ប្រាក់រៀលត្រូវធំជាងសូន្យ។ | The riel rounding must be greater than zero. | home |
| ⏳ à relire | ប្រអប់ដែលបានស្កេនបានផុតកំណត់នៅ %s៖ មិនអាចលក់បានទេ។ | The scanned box expired on %s: it cannot be sold. | home |
| ⏳ à relire | បញ្ជរគិតប្រាក់ព្រមានមុនលក់ឱសថនៃថ្នាក់ទាំងនេះ (ឬថ្នាក់រង) ដល់អ្នកជំងឺនេះ។ | The till warns before selling a medicine of these classes (or their sub-classes) to this patient. | home |
| ⏳ à relire | ឱសថទាំងនេះត្រូវការវេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត៖ %s។ សូមដកចេញ ហើយបន្ថែមម្តងទៀតដើម្បីបញ្ចូល។ | These medicines need a prescription or an exception approved by a pharmacist: %s. Remove them and add them again to enter it. | home |
| ⏳ à relire | ឱសថការីនេះគ្មានលេខ PIN ទេ៖ សូមកំណត់នៅលើបុគ្គលិក (ផ្ទាំងការកំណត់ធនធានមនុស្ស)។ | This pharmacist has no PIN: set it on the employee (HR Settings tab). | home |
| ⏳ à relire | ត្រូវពិនិត្យ | To check | home |
| ⏳ à relire | ឯកតា | Unit | home |
| ⏳ à relire | លេខ PIN មិនត្រឹមត្រូវ។ | Wrong PIN. | home |
| ⏳ à relire | ឧ. amoxicillin, aspirin | e.g. amoxicillin, aspirin | home |
| ⏳ à relire | ឧ. បន្តការព្យាបាលរយៈពេលវែង ភ្លេចយកវេជ្ជបញ្ជាមក | e.g. renewal of a long-term treatment, prescription forgotten | home |
| ⏳ à relire | — សារធាតុញៀន ឬចិត្តសាស្ត្រ៖ ត្រូវមានវេជ្ជបញ្ជា គ្មានការលើកលែង។ | — narcotic or psychotropic: prescription required, no exception. | home |
| ⏳ à relire | — ឱសថតាមវេជ្ជបញ្ជា៖ សូមកត់ត្រាវេជ្ជបញ្ជា ប្រសិនបើអ្នកជំងឺមាន។ | — prescription medicine: record the prescription if the patient has one. | home |
| ⏳ à relire | — តាមវេជ្ជបញ្ជា៖ វេជ្ជបញ្ជា ឬការលើកលែងដែលឱសថការីអនុម័ត។ | — prescription only: prescription, or exception approved by a pharmacist. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក ផុតកំណត់នៅ %(date)s។ | %(qty)s in stock, expires on %(date)s. | home |
| ⏳ à relire | %(qty)s នៅក្នុងស្តុក។ សូមដាក់ដាច់ដោយឡែក៖ មិនអាចលក់បានទៀតទេ។ | %(qty)s in stock. Move it to quarantine; it can no longer be sold. | home |
| ⏳ à relire | សូមបន្ថែមឱសថយ៉ាងតិចមួយ ជាមួយបរិមាណ។ | Add at least one medicine with a quantity. | home |
| ⏳ à relire | មាននៅប្រភព | Available at the source | home |
| ⏳ à relire | សមតុល្យ | Balance | home |
| ⏳ à relire | សូមជ្រើសរើសឱសថស្ថានពីរផ្សេងគ្នា។ | Choose two different pharmacies. | home |
| ⏳ à relire | បង្កើតការដឹកជញ្ជូនពីឱសថស្ថានប្រភព (ឡូត៍ផុតកំណត់មុន យកមុន) និងការទទួលនៅទីនេះ។ | Creates the delivery at the source pharmacy (lots picked first-expiry-first-out) and the receipt here. | home |
| ⏳ à relire | ចំនួនថ្ងៃមុនផុតកំណត់ | Days before expiry | home |
| ⏳ à relire | ថ្ងៃនៅសល់ | Days left | home |
| ⏳ à relire | ឯកតារង្វាស់លំនាំដើមសម្រាប់ប្រតិបត្តិការស្តុកទាំងអស់។ | Default unit of measure used for all stock operations. | home |
| ⏳ à relire | របៀបប្រើ | Dosage | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ ឡូត៍ផុតកំណត់ត្រូវបានផ្លាស់ពីស្តុករបស់ឱសថស្ថាននីមួយៗ ទៅទីតាំងដាក់ដាច់ដោយឡែក។ | Every day, expired lots are moved from the stock of each pharmacy to its quarantine location. | home |
| ⏳ à relire | រៀងរាល់ថ្ងៃ ឡូត៍ផុតកំណត់ត្រូវបានផ្លាស់ពីស្តុករបស់ឱសថស្ថាន ទៅទីតាំងដាក់ដាច់ដោយឡែក។ | Every day, expired lots are moved from the stock of the pharmacy to its quarantine location. | home |
| ⏳ à relire | ការលើកលែង | Exceptions | home |
| ⏳ à relire | បញ្ជីការលើកលែង | Exceptions journal | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ | Expired lots | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់នៅក្នុងស្តុក | Expired lots in stock | home |
| ⏳ à relire | ដាក់ឡូត៍ផុតកំណត់ដាច់ដោយឡែកដោយស្វ័យប្រវត្តិ | Expired lots to quarantine automatically | home |
| ⏳ à relire | ផុតកំណត់៖ %(product)s ឡូត៍ %(lot)s (%(pharmacy)s) | Expired: %(product)s, lot %(lot)s (%(pharmacy)s) | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល %(days)s ថ្ងៃ៖ %(product)s ឡូត៍ %(lot)s (%(pharmacy)s) | Expires in %(days)s days: %(product)s, lot %(lot)s (%(pharmacy)s) | home |
| ⏳ à relire | ការផុតកំណត់ | Expiries | home |
| ⏳ à relire | ជិតផុតកំណត់ | Expiring soon | home |
| ⏳ à relire | ផុតកំណត់ក្នុងរយៈពេល %s ថ្ងៃ | Expiring within %s days | home |
| ⏳ à relire | ការផុតកំណត់ | Expiry | home |
| ⏳ à relire | ការជូនដំណឹងផុតកំណត់មិនអាចជាចំនួនអវិជ្ជមានបានទេ។ | Expiry alerts cannot be negative. | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់បានផ្ញើ | Expiry reminder sent | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់ | Expiry reminders | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់លើកទី១ (ថ្ងៃ) | First expiry alert (days) | home |
| ⏳ à relire | ពី | From | home |
| ⏳ à relire | ពីឱសថស្ថាន | From pharmacy | home |
| ⏳ à relire | ចូល | In | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | In quarantine | home |
| ⏳ à relire | ជាឯកតារបស់ឱសថ (គ្រាប់ កន្សោម…)។ | In the unit of the medicine (tablets, capsules…). | home |
| ⏳ à relire | ទីតាំង | Location | fieldservice, fieldservice_portal, home |
| ⏳ à relire | ឡូត៍ | Lot | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | Lots expiring soon | home |
| ⏳ à relire | ឱសថដែលបានផ្តល់ | Medicines dispensed | home |
| ⏳ à relire | ខែ | Month | home |
| ⏳ à relire | ដាក់ដាច់ដោយឡែក | Move to quarantine | home |
| ⏳ à relire | បញ្ជីសារធាតុញៀន | Narcotics register | home |
| ⏳ à relire | បញ្ជីសារធាតុញៀន (PDF) | Narcotics register (PDF) | home |
| ⏳ à relire | គ្មានការលើកលែង | No dispensing exception | home |
| ⏳ à relire | គ្មានលេខ | No number | home |
| ⏳ à relire | មិនទាន់មានវេជ្ជបញ្ជា | No prescription yet | home |
| ⏳ à relire | កំណត់ចំណាំ | Notes | home |
| ⏳ à relire | ចេញ | Out | home |
| ⏳ à relire | ក្រៅកន្លែងដាក់ដាច់ដោយឡែក | Outside quarantine | home |
| ⏳ à relire | ឱសថស្ថានដែលអាចផ្ញើស្តុកមកឱសថស្ថាននេះ (ការផ្ទេរ វិធានបំពេញស្តុក)។ | Pharmacies that can send stock to this one (transfers, reordering rules). | home |
| ⏳ à relire | ឱសថស្ថាន៖ ការរំលឹកផុតកំណត់ និងការដាក់ដាច់ដោយឡែក | Pharmacies: expiry reminders and quarantine | home |
| ⏳ à relire | របាយការណ៍ការបញ្ជាទិញនៃផ្ទាំងលក់ | Point of Sale Orders Report | home |
| ⏳ à relire | ឱសថតាមវេជ្ជបញ្ជាដែលលក់ដោយគ្មានវេជ្ជបញ្ជា ដោយមានការអនុម័តពីឱសថការី បង្ហាញនៅទីនេះជាមួយមូលហេតុ។ | Prescription medicines sold without a prescription, approved by a pharmacist, appear here with their reason. | home |
| ⏳ à relire | វេជ្ជបញ្ជាដែលកត់ត្រានៅបញ្ជរគិតប្រាក់ បង្ហាញនៅទីនេះ ជាមួយឱសថដែលបានផ្តល់។ | Prescriptions recorded at the till appear here, with the medicines dispensed. | home |
| ⏳ à relire | បោះពុម្ព | Print | home |
| ⏳ à relire | បោះពុម្ពបញ្ជីសារធាតុញៀន | Print the narcotics register | home |
| ⏳ à relire | ចំនួនប៉ុន្មាន | Quants | home |
| ⏳ à relire | ការរំលឹកបានផ្ញើរួចហើយ។ | Reminder already sent. | home |
| ⏳ à relire | របាយការណ៍ | Reporting | home |
| ⏳ à relire | ស្នើសុំ | Request | home |
| ⏳ à relire | ស្នើសុំស្តុក | Request stock | home |
| ⏳ à relire | ស្នើសុំស្តុកពីឱសថស្ថានផ្សេង | Request stock from another pharmacy | home |
| ⏳ à relire | បំពេញស្តុកដោយ | Resupplied by | home |
| ⏳ à relire | ការលក់ | Sale | home |
| ⏳ à relire | ចំនួនការលក់ | Sale count | home |
| ⏳ à relire | ការលក់ | Sales | home |
| ⏳ à relire | ការលក់តាមឱសថស្ថាន | Sales by pharmacy | home |
| ⏳ à relire | ការរំលឹកផុតកំណត់លើកទី២ (ថ្ងៃ) | Second expiry alert (days) | home |
| ⏳ à relire | ការរំលឹកលើកទី២ ជិតកាលបរិច្ឆេទផុតកំណត់។ 0៖ គ្មានការរំលឹកលើកទី២។ | Second reminder, closer to the expiry date. 0: no second alert. | home |
| ⏳ à relire | វគ្គ | Session | home |
| ⏳ à relire | ស្តុក និងបញ្ជី | Stock and registers | home |
| ⏳ à relire | ចលនាស្តុក | Stock movement | home |
| ⏳ à relire | ស្តុកនៃឡូត៍នេះនៅឱសថស្ថាន បន្ទាប់ពីចលនា។ | Stock of this lot in the pharmacy after the movement. | home |
| ⏳ à relire | តម្លៃស្តុក | Stock value | home |
| ⏳ à relire | តម្លៃស្តុកតាមឱសថស្ថាន | Stock value by pharmacy | home |
| ⏳ à relire | ចុងរយៈពេលនៅមុនដើមរយៈពេល។ | The end of the period is before its start. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលការរំលឹក ពេលឡូត៍ក្នុងស្តុកនឹងផុតកំណត់ក្នុងចំនួនថ្ងៃនេះ។ 0៖ គ្មានការរំលឹក។ | The responsible pharmacist is reminded when a lot in stock expires within this many days. 0: no alert. | home |
| ⏳ à relire | ឱសថការីទទួលខុសត្រូវទទួលសកម្មភាពមួយ ពេលឡូត៍ក្នុងស្តុកដល់កម្រិតនីមួយៗ ហើយពេលវាផុតកំណត់។ | The responsible pharmacist receives an activity when a lot in stock reaches each threshold, then when it has expired. | home |
| ⏳ à relire | ទៅ | To | home |
| ⏳ à relire | ទៅឱសថស្ថាន | To pharmacy | home |
| ⏳ à relire | សរុប | Total | account, home, sale |
| ⏳ à relire | ការផ្ទេរ | Transfer | home |
| ⏳ à relire | ការផ្ទេរ %s | Transfer %s | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន | Transfer between pharmacies | home |
| ⏳ à relire | ការផ្ទេររវាងឱសថស្ថាន៖ បន្ទាត់ | Transfer between pharmacies: line | home |
| ⏳ à relire | សារពីគេហទំព័រ | Website Messages | home |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនងតាមគេហទំព័រ | Website communication history | home |
| ⏳ à relire | ថ្ងៃ, | days, | home |
| ⏳ à relire | ឡូត៍ផុតកំណត់ក្នុងស្តុក | expired lot(s) in stock | home |
| ⏳ à relire | ឡូត៍ជិតផុតកំណត់ | lot(s) expiring soon | home |
| ⏳ à relire | វគ្គកំពុងបើក | open session(s) | home |
| ⏳ à relire | សួស្តី Dara , យើងបានទទួលសំណើរបស់លោកអ្នក Printer out of order ក្រោមលេខ HT00001 ហើយ។ អ្នកបច្ចេកទេសនឹងឆ្លើយតបទៅលោកអ្នកឆាប់ៗនេះ។ លោកអ្នកអាចតាមដានសំណើនេះ និងឆ្លើយតបនៅក្នុងតំបន់អតិថិជនរបស់លោកអ្នក។ មើលសំណើរបស់ខ្ញុំ Chantrea Systems | Hello Dara , We have received your request Printer out of order under number HT00001 . A technician will get back to you as soon as possible. You can follow this request and reply to it in your customer area. View my request Chantrea Systems | home |
| ⏳ à relire | ការបម្រុងទុក និងទិន្នន័យ | Backup and data | home |
| ⏳ à relire | ផ្នែកជំនួយ Chantrea Systems | Chantrea Systems support | home |
| ⏳ à relire | អ៊ីមែល និងគណនីអ្នកប្រើប្រាស់ | Email and user accounts | home |
| ⏳ à relire | ផ្នែករឹង និងឧបករណ៍ | Hardware and devices | home |
| ⏳ à relire | ការចុះទិន្នានុប្បរត្ត | Journal Entry | home |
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

0 / 560 textes relus.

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
| ⏳ à relire | ថ្មី | New | account, fieldservice, helpdesk_mgmt, mail, sale |
| ⏳ à relire | ចំនួនទឹកប្រាក់ | Amount | account, account_payment, sale |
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
| ⏳ à relire | បិទ | Close | account, account_payment, portal, sale, web |
| ⏳ à relire | ប្រវត្តិទំនាក់ទំនង | Communication history | account, helpdesk_mgmt, sale |
| ⏳ à relire | កិច្ចសន្យា | Contracts | account, contract |
| ⏳ à relire | អតិថិជន៖ | Customer: | account, contract |
| ⏳ à relire | បោះបង់ | Discard | account, auth_passkey_portal, auth_totp, portal |
| ⏳ à relire | បញ្ចុះតម្លៃ (%) | Discount (%) | account, contract |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់យើង | Follow, download or pay our invoices | account |
| ⏳ à relire | តាមដាន ទាញយក ឬបង់វិក្កយបត្ររបស់លោកអ្នក | Follow, download or pay your invoices | account |
| ⏳ à relire | ដាក់ជាក្រុមតាម | Group By | account |
| ⏳ à relire | វិក្កយបត្រលេខ | Invoice # | account |
| ⏳ à relire | វិក្កយបត្រ | Invoices & Bills | account, account_payment |
| ⏳ à relire | ស្លាកសញ្ញា | Logo | account, web |
| ⏳ à relire | គ្មាន | None | account, fieldservice_portal, helpdesk_mgmt, mail |
| ⏳ à relire | លេខ | Number | account, helpdesk_mgmt |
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
| ⏳ à relire | រួចរាល់ | Done | base, helpdesk_mgmt, mail |
| ⏳ à relire | បញ្ចូលពាក្យសម្ងាត់របស់លោកអ្នក | Enter your password | base, web |
| ⏳ à relire | កាលបរិច្ឆេទផុតកំណត់ | Expiration Date | base, portal |
| ⏳ à relire | ប្រវត្តិ | History | base, fieldservice_portal |
| ⏳ à relire | ម៉ោង | Hours | base, uom |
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
| ⏳ à relire | ចម្លង | Copy | auth_totp_portal, sale |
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
| ⏳ à relire | បានបង់ | Paid | account, account_payment, sale |
| ⏳ à relire | បានកែបញ្ច្រាស | Reversed | account, sale |
| ⏳ à relire | កំពុងដំណើរការការទូទាត់ | Processing Payment | account, account_payment |
| ⏳ à relire | បានបង់រួច៖ | Already Paid: | account |
| ⏳ à relire | បានផ្អាក | Blocked | account |
| ⏳ à relire | លិខិតឥណទានអតិថិជន | Customer Credit Note | account |
| ⏳ à relire | វិក្កយបត្រអតិថិជន | Customer Invoice | account |
| ⏳ à relire | ព្រាង | Draft | account |
| ⏳ à relire | កំពុងទូទាត់ | In Payment | account |
| ⏳ à relire | សញ្ញាសម្គាល់មិនត្រឹមត្រូវ | Invalid token | account |
| ⏳ à relire | វិក្កយបត្រ | Invoices | account |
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
| ⏳ à relire | រក្សាទុក | Save | auth_passkey |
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
| ⏳ à relire | កំពុងផ្ទុក… | Loading… | mail |
| ⏳ à relire | សារ | Message | mail |
| ⏳ à relire | បានចម្លងតំណសារ! | Message Link Copied! | mail |
| ⏳ à relire | ទេ | No | mail |
| ⏳ à relire | កំណត់ចំណាំ | Note | mail |
| ⏳ à relire | បើកតំណ | Open Link | mail |
| ⏳ à relire | សូមរង់ចាំ ឯកសារកំពុងផ្ទុកឡើង។ | Please wait while the file is uploading. | mail |
| ⏳ à relire | មើលជាមុន | Preview | mail |
| ⏳ à relire | ដកចេញ | Remove | mail |
| ⏳ à relire | ឆ្លើយតប | Reply | mail |
| ⏳ à relire | កំពុងឆ្លើយតបទៅ | Replying to | mail |
| ⏳ à relire | ផ្ញើ | Send | account, mail, portal, sale |
| ⏳ à relire | កំហុសម៉ាស៊ីនមេ | Server error | mail |
| ⏳ à relire | ប្រធានបទ៖ | Subject: | mail |
| ⏳ à relire | មិនទាន់មានសារនៅឡើយទេ។ | The conversation is empty. | mail |
| ⏳ à relire | សារខាងក្រោមមិនអាចទទួលបានដោយអាសយដ្ឋាន | The message below could not be accepted by the address | mail |
| ⏳ à relire | សារនេះត្រូវបានលុបចេញហើយ | This message has been removed | mail |
| ⏳ à relire | ថ្ងៃនេះ | Today | mail |
| ⏳ à relire | ឈប់តាមដាន | Unfollow | mail |
| ⏳ à relire | បានផ្ទុកឡើង | Uploaded | mail |
| ⏳ à relire | កំពុងផ្ទុកឡើង | Uploading | mail |
| ⏳ à relire | មើលប្រតិកម្ម | View Reactions | mail |
| ⏳ à relire | បាទ/ចាស | Yes | mail |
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
| ⏳ à relire | បញ្ជាក់ | Confirm | portal |
| ⏳ à relire | ព័ត៌មានទំនាក់ទំនង | Contact Details | portal |
| ⏳ à relire | មិនអាចរក្សាទុកឯកសារ %s បានទេ | Could not save file %s | portal |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូន | Delivery Address | portal |
| ⏳ à relire | អាសយដ្ឋានដឹកជញ្ជូន | Delivery address | portal |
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
| ⏳ à relire | ឯកសារ | Documents | sale |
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
| ⏳ à relire | បានទទួល | Received | sale_stock |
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
