"""Facture et avoir au format UBL 2.1 attendu par CamInv (lot 18, D94).

Ordre des éléments : celui du schéma UBL 2.1 (CamInv l'impose), éléments tirés des exemples de la documentation :
TVA en catégorie « S » (taux) ou « Z » (zéro) avec le schéma « VAT » ; devise de la facture (dollars) et taux vers le
riel (`TaxExchangeRate`, obligatoire hors riel) au taux fixé sur la facture (chantrea_kh_facture).
"""
import re

from lxml import etree

NS_FACTURE = "urn:oasis:names:specification:ubl:schema:xsd:Invoice-2"
NS_AVOIR = "urn:oasis:names:specification:ubl:schema:xsd:CreditNote-2"
NS_CAC = "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2"
NS_CBC = "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2"
TYPE_FACTURE_TVA, TYPE_FACTURE_COMMERCIALE = "388", "380"


# Caractères de contrôle interdits en XML (lxml refuserait tout le document) : retirés des textes (F4).
INTERDITS = re.compile("[\x00-\x08\x0b\x0c\x0e-\x1f\ufffe\uffff]")


def _texte(valeur):
    return INTERDITS.sub("", str(valeur))


def _cbc(parent, nom, valeur, **attributs):
    element = etree.SubElement(parent, f"{{{NS_CBC}}}{nom}", {k: _texte(v) for k, v in attributs.items()})
    element.text = _texte(valeur)
    return element


def _cac(parent, nom):
    return etree.SubElement(parent, f"{{{NS_CAC}}}{nom}")


def _montant(parent, nom, valeur, devise, decimales=2):
    return _cbc(parent, nom, f"{valeur:.{decimales}f}", currencyID=devise.name)


def _partie(parent, nom, partenaire, endpoint=None, tin=None):
    """AccountingSupplierParty / AccountingCustomerParty."""
    bloc = _cac(_cac(parent, nom), "Party")
    if endpoint:
        _cbc(bloc, "EndpointID", endpoint)
    _cbc(_cac(bloc, "PartyName"), "Name", partenaire.name)
    adresse = _cac(bloc, "PostalAddress")
    if partenaire.street:
        _cbc(adresse, "StreetName", partenaire.street)
    if partenaire.city:
        _cbc(adresse, "CityName", partenaire.city)
    _cbc(_cac(adresse, "Country"), "IdentificationCode", partenaire.country_id.code or "KH")
    numero = tin or partenaire.vat
    if numero:
        schema = _cac(bloc, "PartyTaxScheme")
        _cbc(schema, "CompanyID", numero)
        _cbc(_cac(schema, "TaxScheme"), "ID", "VAT")
    entite = _cac(bloc, "PartyLegalEntity")
    _cbc(entite, "RegistrationName", partenaire.name)
    if numero:
        _cbc(entite, "CompanyID", numero)
    if partenaire.phone or partenaire.email:
        contact = _cac(bloc, "Contact")
        if partenaire.phone:
            _cbc(contact, "Telephone", partenaire.phone)
        if partenaire.email:
            _cbc(contact, "ElectronicMail", partenaire.email)


def _categorie(parent, nom, taux):
    categorie = _cac(parent, nom)
    _cbc(categorie, "ID", "S" if taux else "Z")
    _cbc(categorie, "Percent", f"{taux:g}")
    _cbc(_cac(categorie, "TaxScheme"), "ID", "VAT")


def _taux_tva(ligne):
    """Taux de TVA d'une ligne (somme des taxes en pourcentage ; 0 sans taxe)."""
    return sum(t.amount for t in ligne.tax_ids if t.amount_type == "percent")


def document(facture):
    """(type de document CamInv, XML en octets) d'une facture ou d'un avoir client validé."""
    avoir = facture.move_type == "out_refund"
    devise, societe = facture.currency_id, facture.company_id.root_id
    racine = etree.Element(f"{{{NS_AVOIR if avoir else NS_FACTURE}}}{'CreditNote' if avoir else 'Invoice'}",
                           nsmap={None: NS_AVOIR if avoir else NS_FACTURE, "cac": NS_CAC, "cbc": NS_CBC})
    _cbc(racine, "UBLVersionID", "2.1")
    _cbc(racine, "ID", facture.name)
    _cbc(racine, "IssueDate", facture.invoice_date.isoformat())
    if not avoir:
        if facture.invoice_date_due:
            _cbc(racine, "DueDate", facture.invoice_date_due.isoformat())
        _cbc(racine, "InvoiceTypeCode",
             TYPE_FACTURE_TVA if facture.chantrea_type_facture == "tva" else TYPE_FACTURE_COMMERCIALE,
             listID="UN/ECE 1001 Subset")
    else:
        _cbc(racine, "Note", facture.ref or facture.invoice_origin or "Credit note")
    _cbc(racine, "DocumentCurrencyCode", devise.name)
    if avoir:
        origine = facture.reversed_entry_id
        reference = _cac(_cac(racine, "BillingReference"), "InvoiceDocumentReference")
        _cbc(reference, "ID", origine.name or facture.invoice_origin or "")
        if origine.chantrea_caminv_document_id:
            _cbc(reference, "UUID", origine.chantrea_caminv_document_id)
    _partie(racine, "AccountingSupplierParty", societe.partner_id, societe.chantrea_caminv_endpoint_id,
            societe.chantrea_caminv_tin or societe.vat)
    client = facture.partner_id.commercial_partner_id
    _partie(racine, "AccountingCustomerParty", client, client.chantrea_caminv_endpoint_id)
    if devise.name != "KHR":
        change = _cac(racine, "TaxExchangeRate")
        _cbc(change, "SourceCurrencyCode", devise.name)
        _cbc(change, "TargetCurrencyCode", "KHR")
        _cbc(change, "CalculationRate", f"{facture.chantrea_taux_khr:g}")

    lignes = facture.invoice_line_ids.filtered(lambda l: l.display_type == "product")
    # Totaux de TVA par taux.
    par_taux = {}
    for ligne in lignes:
        taux = _taux_tva(ligne)
        groupe = par_taux.setdefault(taux, {"base": 0.0, "taxe": 0.0})
        groupe["base"] += ligne.price_subtotal
        groupe["taxe"] += ligne.price_total - ligne.price_subtotal
    total_taxe = _cac(racine, "TaxTotal")
    _montant(total_taxe, "TaxAmount", facture.amount_tax, devise)
    for taux, groupe in sorted(par_taux.items()):
        sous_total = _cac(total_taxe, "TaxSubtotal")
        _montant(sous_total, "TaxableAmount", devise.round(groupe["base"]), devise)
        _montant(sous_total, "TaxAmount", devise.round(groupe["taxe"]), devise)
        _categorie(sous_total, "TaxCategory", taux)
    totaux = _cac(racine, "LegalMonetaryTotal")
    _montant(totaux, "LineExtensionAmount", facture.amount_untaxed, devise)
    _montant(totaux, "TaxExclusiveAmount", facture.amount_untaxed, devise)
    _montant(totaux, "TaxInclusiveAmount", facture.amount_total, devise)
    _montant(totaux, "PayableAmount", facture.amount_total, devise)

    for numero, ligne in enumerate(lignes, start=1):
        element = _cac(racine, "CreditNoteLine" if avoir else "InvoiceLine")
        _cbc(element, "ID", numero)
        _cbc(element, "CreditedQuantity" if avoir else "InvoicedQuantity", f"{ligne.quantity:g}",
             unitCode=ligne.product_uom_id.name or "none")
        _montant(element, "LineExtensionAmount", ligne.price_subtotal, devise)
        taxe_ligne = _cac(element, "TaxTotal")
        _montant(taxe_ligne, "TaxAmount", ligne.price_total - ligne.price_subtotal, devise)
        article = _cac(element, "Item")
        _cbc(article, "Description", ligne.name or ligne.product_id.display_name or "")
        _cbc(article, "Name", ligne.product_id.name or (ligne.name or "").split("\n")[0])
        _categorie(article, "ClassifiedTaxCategory", _taux_tva(ligne))
        prix = _cac(element, "Price")
        # Prix unitaire net de remise, 4 décimales : quantité × prix retombe sur le montant de la ligne.
        _montant(prix, "PriceAmount", ligne.price_subtotal / ligne.quantity if ligne.quantity else ligne.price_unit,
                 devise, decimales=4)
    return ("CREDIT_NOTE" if avoir else "INVOICE",
            etree.tostring(racine, xml_declaration=True, encoding="UTF-8", pretty_print=True))
