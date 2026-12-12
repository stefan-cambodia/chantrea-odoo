"""Seconde langue des documents imprimés et du ticket de caisse.

Chaque libellé est imprimé en khmer, puis dans la langue du client :
- client en français → khmer + français ;
- client en russe → khmer + russe ;
- client en chinois → khmer + chinois ;
- client en anglais, en khmer, sans langue, ou vente sans client → khmer + anglais.

Les gabarits gardent le texte anglais (référence, et ce que lit scripts/relecture_km.py) ;
LIBELLES donne sa traduction. Un texte absent de LIBELLES reste en anglais.
Les montants et les dates de la seconde ligne restent au format anglais (1,234.50 ;
26/11/2026), comme la ligne khmère qui les recopie chiffre pour chiffre.

Traductions françaises, russes et chinoises faites avec l'IA, pas encore relues.
"""

LANGUES_SECONDES = ("en", "fr", "ru", "zh")

# Code de langue Odoo pour lire les données (noms de produits, unités, taxes).
CODES_ODOO = {"en": "en_US", "fr": "fr_FR", "ru": "ru_RU", "zh": "zh_CN"}


def langue_seconde(code_langue):
    """« fr_FR » → « fr », « ru_RU » → « ru », « zh_CN » → « zh » ; tout le reste → « en »."""
    prefixe = (code_langue or "")[:2]
    return prefixe if prefixe in LANGUES_SECONDES else "en"


# Clé : texte anglais du gabarit (ou clé distincte quand le genre change, ex. « CANCELLED invoice »).
LIBELLES = {
    # Titres et états
    "TAX INVOICE": {"fr": "FACTURE DE TVA", "ru": "СЧЁТ-ФАКТУРА С НДС", "zh": "增值税发票"},
    "COMMERCIAL INVOICE": {"fr": "FACTURE COMMERCIALE", "ru": "КОММЕРЧЕСКИЙ СЧЁТ", "zh": "商业发票"},
    "CREDIT NOTE": {"fr": "AVOIR", "ru": "КРЕДИТ-НОТА", "zh": "贷项通知单"},
    "PRO-FORMA INVOICE": {"fr": "FACTURE PRO FORMA", "ru": "СЧЁТ-ПРОФОРМА", "zh": "形式发票"},
    "SALES ORDER": {"fr": "BON DE COMMANDE", "ru": "ЗАКАЗ", "zh": "销售订单"},
    "QUOTATION": {"fr": "DEVIS", "ru": "КОММЕРЧЕСКОЕ ПРЕДЛОЖЕНИЕ", "zh": "报价单"},
    "ON-SITE SERVICE REPORT": {"fr": "RAPPORT D'INTERVENTION SUR SITE", "ru": "ОТЧЁТ О ВЫЕЗДНОМ ОБСЛУЖИВАНИИ", "zh": "现场服务报告"},
    "DRAFT": {"fr": "BROUILLON", "ru": "ЧЕРНОВИК", "zh": "草稿"},
    "CANCELLED": {"fr": "ANNULÉ", "ru": "АННУЛИРОВАНО", "zh": "已取消"},
    "CANCELLED invoice": {"fr": "ANNULÉE", "ru": "АННУЛИРОВАНО", "zh": "已作废"},
    "NOT COMPLETED": {"fr": "NON TERMINÉE", "ru": "НЕ ЗАВЕРШЕНО", "zh": "未完成"},
    # Vendeur et client
    "VATTIN": {"fr": "N° de TVA", "ru": "Номер плательщика НДС", "zh": "增值税税号"},
    "Company or customer name": {"fr": "Société ou nom du client", "ru": "Компания или имя клиента", "zh": "公司或客户名称"},
    "Address": {"fr": "Adresse", "ru": "Адрес", "zh": "地址"},
    "Telephone No.": {"fr": "Téléphone", "ru": "Телефон", "zh": "电话"},
    "Page": {"fr": "Page", "ru": "Страница", "zh": "页"},
    # Cartouche
    "Invoice No.": {"fr": "Facture n°", "ru": "Счёт №", "zh": "发票编号"},
    "Credit note No.": {"fr": "Avoir n°", "ru": "Кредит-нота №", "zh": "贷项通知单编号"},
    "Order No.": {"fr": "Commande n°", "ru": "Заказ №", "zh": "订单编号"},
    "Quotation No.": {"fr": "Devis n°", "ru": "Предложение №", "zh": "报价单编号"},
    "Report No.": {"fr": "Rapport n°", "ru": "Отчёт №", "zh": "报告编号"},
    "Date": {"fr": "Date", "ru": "Дата", "zh": "日期"},
    "Due date": {"fr": "Date d'échéance", "ru": "Срок оплаты", "zh": "付款截止日期"},
    "Valid until": {"fr": "Valable jusqu'au", "ru": "Действительно до", "zh": "有效期至"},
    "Original invoice": {"fr": "Facture d'origine", "ru": "Исходный счёт", "zh": "原发票"},
    "Reference": {"fr": "Référence", "ru": "Основание", "zh": "参考"},
    "Site": {"fr": "Lieu", "ru": "Место", "zh": "地点"},
    "Arrival": {"fr": "Arrivée", "ru": "Прибытие", "zh": "到达时间"},
    "End": {"fr": "Fin", "ru": "Окончание", "zh": "结束时间"},
    "Technician": {"fr": "Technicien", "ru": "Техник", "zh": "技术人员"},
    "Ticket": {"fr": "Demande d'assistance", "ru": "Заявка", "zh": "服务请求"},
    # Lignes
    "No.": {"fr": "N°", "ru": "№", "zh": "序号"},
    "Description": {"fr": "Désignation", "ru": "Наименование", "zh": "品名"},
    "Quantity": {"fr": "Quantité", "ru": "Количество", "zh": "数量"},
    "Unit price": {"fr": "Prix unitaire", "ru": "Цена за единицу", "zh": "单价"},
    "Discount %": {"fr": "Remise %", "ru": "Скидка %", "zh": "折扣 %"},
    "Amount": {"fr": "Montant", "ru": "Сумма", "zh": "金额"},
    # Totaux et taux
    "Sub-total": {"fr": "Sous-total", "ru": "Промежуточный итог", "zh": "小计"},
    "Grand total": {"fr": "Total", "ru": "Итого", "zh": "总计"},
    "Sub-total in riels": {"fr": "Sous-total en riels", "ru": "Промежуточный итог в риелях", "zh": "瑞尔小计"},
    "Tax in riels": {"fr": "Taxes en riels", "ru": "Налог в риелях", "zh": "瑞尔税额"},
    "Grand total in riels": {"fr": "Total en riels", "ru": "Итого в риелях", "zh": "瑞尔总计"},
    "Grand total in US dollars": {"fr": "Total en dollars américains", "ru": "Итого в долларах США", "zh": "美元总计"},
    "Exchange rate": {"fr": "Taux de change", "ru": "Курс", "zh": "汇率"},
    "manual entry": {"fr": "saisie manuelle", "ru": "введён вручную", "zh": "手动输入"},
    "Provisional rate, for information only": {
        "fr": "Taux provisoire, à titre indicatif",
        "ru": "Предварительный курс, только для информации",
        "zh": "临时汇率，仅供参考",
    },
    "Official exchange rate not yet available": {
        "fr": "Taux de change officiel pas encore disponible",
        "ru": "Официальный обменный курс пока недоступен",
        "zh": "官方汇率尚未公布",
    },
    # Paiement
    "Payment reference": {"fr": "Référence de paiement", "ru": "Назначение платежа", "zh": "付款参考号"},
    "Bank account": {"fr": "Compte bancaire", "ru": "Банковский счёт", "zh": "银行账户"},
    "Scan to pay with KHQR": {"fr": "Scannez pour payer avec KHQR", "ru": "Отсканируйте для оплаты через KHQR", "zh": "扫描 KHQR 付款"},
    # Signatures et mentions
    "Customer's signature and name": {"fr": "Signature et nom du client", "ru": "Подпись и имя покупателя", "zh": "买方签名及姓名"},
    "Seller's signature and name": {"fr": "Signature et nom du vendeur", "ru": "Подпись и имя продавца", "zh": "卖方签名及姓名"},
    "Customer's signature, name and date (accepted)": {
        "fr": "Signature, nom et date du client (bon pour accord)",
        "ru": "Подпись, имя и дата покупателя (согласовано)",
        "zh": "买方签名、姓名及日期（同意）",
    },
    "Note: original for the customer, copy for the seller": {
        "fr": "Remarque : original pour le client, copie pour le vendeur",
        "ru": "Примечание: оригинал для покупателя, копия для продавца",
        "zh": "注：正本交买方，副本交卖方",
    },
    "Customer's signature": {"fr": "Signature du client", "ru": "Подпись клиента", "zh": "客户签名"},
    "Not signed yet": {"fr": "Pas encore signé", "ru": "Ещё не подписано", "zh": "尚未签署"},
    # Rapport d'intervention
    "Equipment concerned": {"fr": "Équipements concernés", "ru": "Обслуживаемое оборудование", "zh": "相关设备"},
    "Equipment": {"fr": "Équipement", "ru": "Оборудование", "zh": "设备"},
    "Brand and model": {"fr": "Marque et modèle", "ru": "Марка и модель", "zh": "品牌和型号"},
    "Serial number": {"fr": "Numéro de série", "ru": "Серийный номер", "zh": "序列号"},
    "Work requested": {"fr": "Travaux demandés", "ru": "Запрошенные работы", "zh": "申请的工作"},
    "Work done": {"fr": "Travaux réalisés", "ru": "Выполненные работы", "zh": "已完成的工作"},
    # Ticket de caisse
    "Receipt": {"fr": "Ticket", "ru": "Чек", "zh": "收据"},
    "Served by:": {"fr": "Servi par :", "ru": "Кассир:", "zh": "收银员："},
    "Total": {"fr": "Total", "ru": "Итого", "zh": "总计"},
    "Rounding": {"fr": "Arrondi", "ru": "Округление", "zh": "舍入"},
    "To pay": {"fr": "À payer", "ru": "К оплате", "zh": "应付"},
    "Change": {"fr": "Monnaie", "ru": "Сдача", "zh": "找零"},
    "Change given": {"fr": "Rendu", "ru": "Выдано", "zh": "已找零"},
    "Discount": {"fr": "Remise", "ru": "Скидка", "zh": "折扣"},
    "Discounts": {"fr": "Remises", "ru": "Скидки", "zh": "折扣"},
    "Free": {"fr": "Gratuit", "ru": "Бесплатно", "zh": "免费"},
    "Need an invoice?": {"fr": "Besoin d'une facture ?", "ru": "Нужен счёт?", "zh": "需要发票吗？"},
    "Code:": {"fr": "Code :", "ru": "Код:", "zh": "代码："},
    "Expected delivery:": {"fr": "Livraison prévue :", "ru": "Ожидаемая доставка:", "zh": "预计交货："},
    "VATTIN:": {"fr": "N° de TVA :", "ru": "Номер плательщика НДС:", "zh": "增值税税号："},
    "Tel.:": {"fr": "Tél. :", "ru": "Тел.:", "zh": "电话："},
    "Total in riels": {"fr": "Total en riels", "ru": "В риелях", "zh": "瑞尔总计"},
    "Received": {"fr": "Reçu", "ru": "Получено", "zh": "已收"},
    "on": {"fr": "sur", "ru": "на", "zh": "基数"},
    # Ticket de pharmacie (chantrea_pharmacie_pos)
    "Licence No.": {"fr": "N° de licence", "ru": "№ лицензии", "zh": "许可证号"},
    "Prescription": {"fr": "Ordonnance", "ru": "Рецепт", "zh": "处方"},
    "Prescriber": {"fr": "Prescripteur", "ru": "Врач", "zh": "开方医生"},
    "Pharmacist": {"fr": "Pharmacien", "ru": "Фармацевт", "zh": "药剂师"},
    "Dispensed without prescription": {"fr": "Délivré sans ordonnance", "ru": "Отпущено без рецепта",
                                       "zh": "无处方发药"},
    # Reçu d'un règlement de dette (chantrea_pharmacie_clients, lot 30)
    "Debt payment": {"fr": "Règlement de dette", "ru": "Погашение долга", "zh": "还款"},
    "Credit sales not yet invoiced": {"fr": "Ventes à crédit pas encore facturées",
                                      "ru": "Продажи в кредит, ещё не выставленные в счёт", "zh": "尚未开票的赊销"},
    "paid": {"fr": "payé", "ru": "оплачено", "zh": "已付"},
    "still due": {"fr": "reste dû", "ru": "остаток", "zh": "尚欠"},
    "Still owed in total": {"fr": "Reste dû au total", "ru": "Общий остаток долга", "zh": "总计尚欠"},
    # Noms de taxes du plan comptable cambodgien (l10n_kh) qu'Odoo ne traduit pas dans toutes ces langues.
    "VAT 10%": {"fr": "TVA 10 %", "ru": "НДС 10%", "zh": "增值税 10%"},
}


def traduire(texte, langue, cle=None):
    """Texte anglais d'un gabarit → sa traduction dans la langue seconde (sinon l'anglais)."""
    if langue == "en":
        return texte
    return LIBELLES.get(cle or texte, {}).get(langue) or texte


class Libelles:
    """Objet « tr » des gabarits : tr('Sub-total'), tr('CANCELLED', 'CANCELLED invoice'),
    tr.nom(enregistrement) pour un nom de donnée (taxe, unité) dans la langue seconde."""

    def __init__(self, env, partenaire=None):
        self.env = env
        self.langue = langue_seconde(partenaire.lang if partenaire else None)

    def __call__(self, texte, cle=None):
        return traduire(texte, self.langue, cle)

    def nom(self, enregistrement, champ="name"):
        if not enregistrement:
            return ""
        nom = enregistrement.with_context(lang=CODES_ODOO[self.langue])[champ] or ""
        return traduire(nom, self.langue)
