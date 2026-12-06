"""Captures d'écran des guides utilisateur (lot 22, D109), prises sur la démo pharmacie locale avec Playwright.

Lancé par scripts/guides_pharmacie.sh --captures [rôle…] (réglages de la démo dans l'environnement).
Chaque capture est faite dans les deux langues des guides (anglais, khmer ; GUIDES_LANGUES=en pour une seule) : la
langue de l'utilisateur de démo est changée le temps des captures, puis remise. Le code de double authentification
est lu dans Mailpit. Les captures modifient la démo (ouverture et clôture de caisse, ventes, pointages).
"""
import html
import json
import os
import re
import sys
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import Error as ErreurPlaywright, sync_playwright

BASE = f"https://localhost:{os.environ.get('HTTPS_PORT', '8444')}"
MAILPIT = f"http://localhost:{os.environ.get('MAILPIT_PORT', '8026')}"
RACINE = Path(__file__).resolve().parents[2]
CAPTURES = RACINE / "docs/pharmacy/guides/captures"
LANGUES = {"en": "en_US", "km": "km_KH"}
LARGEUR, HAUTEUR = 1440, 900

ADMIN = "admin"
ADRESSES = {ADMIN: "admin@example.com"}  # adresse du courriel de double authentification, si ce n'est pas le login
MANAGER = "manager@demo.example"
PHARMACIEN = "pharmacist@demo.example"
CAISSIER = "cashier@demo.example"
CAISSE_PNH, CAISSE_REP = 1, 3
FENETRE = ".modal .modal-content"  # capture d'une fenêtre seule (lisible dans le PDF)
KHMER = str.maketrans("០១២៣៤៥៦៧៨៩", "0123456789")


def code_2fa(login, depuis):
    """Code à six chiffres du dernier courriel de double authentification envoyé à ce login après « depuis »."""
    for _essai in range(30):
        with urllib.request.urlopen(f"{MAILPIT}/api/v1/search?query=to:{login}&limit=1") as reponse:
            messages = json.load(reponse)["messages"]
        if messages and messages[0]["Created"] >= depuis:
            with urllib.request.urlopen(f"{MAILPIT}/api/v1/message/{messages[0]['ID']}") as reponse:
                codes = re.findall(r"\b\d{6}\b", json.load(reponse)["Text"])
            if codes:
                return codes[0]
        time.sleep(1)
    raise RuntimeError(f"Pas de code de double authentification pour {login} dans Mailpit.")


class Session:
    """Un utilisateur de la démo dans un navigateur, dans une langue."""

    def __init__(self, navigateur, login, langue, captures_connexion=False):
        self.login, self.langue, self.langue_avant = login, langue, None
        self.captures_connexion = captures_connexion
        self.contexte = navigateur.new_context(
            ignore_https_errors=True, viewport={"width": LARGEUR, "height": HAUTEUR},
            locale="km-KH" if langue == "km" else "en-US", timezone_id="Asia/Phnom_Penh")
        self.page = self.contexte.new_page()
        self.page.set_default_timeout(45000)
        (CAPTURES / langue).mkdir(parents=True, exist_ok=True)

    def __enter__(self):
        return self.connecter(self.captures_connexion)

    def __exit__(self, exc_type, *_exc):
        if exc_type:  # écran au moment de l'erreur, pour la comprendre
            try:
                self.capturer("_erreur")
                print("  fenêtres :", self.fenetres())
            except Exception:  # noqa: BLE001 - la capture ne doit pas masquer l'erreur d'origine
                pass
        self.fermer()

    def connecter(self, captures=False):
        """Connexion avec le code de double authentification ; « captures » : écrans de connexion et du code."""
        page = self.page
        mot_de_passe = os.environ["ADMIN_LOCAL_PASSWORD" if self.login == ADMIN else "DEMO_CLIENT_PASSWORD"]
        depuis = time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - 5))
        page.goto(f"{BASE}/web/login")
        page.fill("input[name=login]", self.login)
        page.fill("input[name=password]", mot_de_passe)
        if captures:
            self.capturer("connexion")
        page.click("button[type=submit]")
        page.wait_for_load_state("load")
        if "/web/login/totp" in page.url:
            page.fill("input[name=totp_token]", code_2fa(ADRESSES.get(self.login, self.login), depuis))
            if captures:
                self.capturer("connexion_code")
            page.click("button[type=submit]")
            page.wait_for_load_state("load")
        infos = self.infos()
        self.uid = infos["uid"]
        self.langue_avant = infos["user_context"]["lang"]
        self.appeler("res.users", "write", [[self.uid], {"lang": LANGUES[self.langue]}])
        # Toutes les sociétés de l'utilisateur cochées (Odoo 19 lit le cookie « cids », pas l'adresse).
        societes = sorted(infos["user_companies"]["allowed_companies"], key=int)
        self.contexte.add_cookies([{"name": "cids", "value": "-".join(societes), "url": BASE}])
        return self

    def infos(self):
        return self.page.evaluate("() => fetch('/web/session/get_session_info', {method: 'POST', headers: "
                                  "{'Content-Type': 'application/json'}, body: '{}'}).then(r => r.json())"
                                  ".then(r => r.result)")

    def appeler(self, modele, methode, args, kwargs=None):
        corps = {"jsonrpc": "2.0", "method": "call", "params": {
            "model": modele, "method": methode, "args": args, "kwargs": kwargs or {}}}
        resultat = self.page.evaluate(
            "([url, corps]) => fetch(url, {method: 'POST', headers: {'Content-Type': 'application/json'}, "
            "body: JSON.stringify(corps)}).then(r => r.json())",
            [f"/web/dataset/call_kw/{modele}/{methode}", corps])
        if "error" in resultat:
            raise RuntimeError(f"{modele}.{methode} : {resultat['error']['data']['message']}")
        return resultat["result"]

    def aller(self, chemin, attente=1.5):
        self.page.goto(f"{BASE}{chemin}")
        self.page.wait_for_load_state("load")
        if chemin.startswith("/odoo"):
            # Le client web dessine l'action après « load » ; une fois (serveur chargé), l'écran est resté vide :
            # attendre l'action, et recharger la page si elle n'est pas venue.
            try:
                self.page.locator(".o_action_manager .o_action, .modal .modal-content").first.wait_for(timeout=20000)
            except ErreurPlaywright:
                self.page.reload()
                self.page.locator(".o_action_manager .o_action, .modal .modal-content").first.wait_for(timeout=30000)
        time.sleep(attente)

    def menu(self, xmlid, attente=2.5):
        """Ouvre un menu du back-office par son identifiant XML (menus visibles de l'utilisateur)."""
        if not getattr(self, "menus", None):
            menus = self.page.evaluate("() => fetch('/web/webclient/load_menus').then(r => r.json())")
            self.menus = {m["xmlid"]: m["actionID"] for m in menus.values() if isinstance(m, dict) and m.get("xmlid")}
        if not self.menus.get(xmlid):
            raise RuntimeError(f"Menu {xmlid} absent pour {self.login}")
        self.aller(f"/odoo/action-{self.menus[xmlid]}", attente)

    def fiche(self, modele, domaine, attente=2.5):
        """Ouvre la fiche du premier enregistrement qui répond au domaine (/odoo/<modèle>/<id>)."""
        ids = self.appeler(modele, "search", [domaine], {"limit": 1})
        if not ids:
            raise RuntimeError(f"Aucun {modele} pour {domaine}")
        self.aller(f"/odoo/{modele}/{ids[0]}", attente)
        return ids[0]

    def ligne(self, numero=0, attente=2.0):
        """Ouvre la n-ième ligne d'une liste."""
        self.page.locator(".o_data_row").nth(numero).locator(".o_data_cell").first.click()
        time.sleep(attente)

    def filtre(self, modele, nom, attente=1.5):
        """Coche le filtre « nom » de la vue de recherche, par son libellé traduit (lu dans la vue)."""
        vues = self.appeler(modele, "get_views", [[[False, "search"]]], {})
        arch = vues["views"]["search"]["arch"]
        libelle = re.search(rf'<filter[^>]*name="{nom}"[^>]*string="([^"]+)"', arch) or \
            re.search(rf'<filter[^>]*string="([^"]+)"[^>]*name="{nom}"', arch)
        if not libelle:
            raise RuntimeError(f"Filtre {nom} absent de la recherche de {modele}")
        self.page.locator(".o_searchview_dropdown_toggler").first.click()
        time.sleep(0.8)
        self.page.locator(".o_search_bar_menu .o-dropdown-item, .o_search_bar_menu .dropdown-item",
                          has_text=html.unescape(libelle.group(1))).first.click()
        time.sleep(attente)
        self.page.keyboard.press("Escape")
        time.sleep(0.3)

    def onglet(self, nom, attente=1.0):
        """Onglet d'une fiche, par le nom de sa page (attribut « name » de la vue)."""
        self.page.locator(f".o_notebook .nav-link[name='{nom}']").click()
        time.sleep(attente)

    def capturer(self, nom, cible=None):
        """Capture JPEG (légère dans les PDF) de la page ou d'un élément."""
        self.page.mouse.move(LARGEUR - 2, HAUTEUR - 2)  # pas d'infobulle laissée par le dernier clic
        time.sleep(0.5)  # animations des fenêtres
        chemin = CAPTURES / self.langue / f"{nom}.jpg"
        # Dernier élément trouvé : pour une fenêtre, celle du dessus.
        (self.page.locator(cible).last if cible else self.page).screenshot(path=str(chemin), type="jpeg", quality=72)
        print(f"  {self.langue}/{nom}.jpg")

    def fenetres(self):
        return self.page.locator(".modal").all_inner_texts()

    def fermer(self):
        try:
            if self.langue_avant:
                self.appeler("res.users", "write", [[self.uid], {"lang": self.langue_avant}])
        finally:
            self.contexte.close()

    # --- Caisse -------------------------------------------------------------------------------------------------
    def caisse(self, config_id, employe, pin, captures=None):
        """Ouvre la caisse et connecte l'employé (PIN). « captures » : noms des captures de l'accueil, du choix du
        caissier et du PIN ({"accueil": …, "choix": …, "pin": …})."""
        captures = captures or {}
        page = self.page
        self.aller(f"/pos/ui?config_id={config_id}")
        page.locator(".fa-shopping-basket, .login-overlay .select-cashier, .pos-topheader").first.wait_for()
        time.sleep(2)
        if page.locator(".login-overlay .select-cashier").count() == 0:
            if captures.get("accueil"):
                self.capturer(captures["accueil"])
            page.locator(".btn:has(.fa-shopping-basket), button:has(.fa-shopping-basket)").first.click()
            time.sleep(1.5)
        page.locator(".login-overlay .select-cashier").click()
        time.sleep(1)
        if captures.get("choix"):
            self.capturer(captures["choix"])
        page.locator(".selection-item", has_text=employe).first.click()
        time.sleep(1)
        self.pave(pin)
        if captures.get("pin"):
            self.capturer(captures["pin"], FENETRE)
        page.locator(".modal .btn-primary").first.click()
        time.sleep(2.5)

    def pave(self, chiffres):
        for chiffre in chiffres:
            self.page.locator(".modal div.numpad button", has_text=re.compile(f"^{chiffre}$")).first.click()

    def produit(self, nom, attente=1.5):
        self.page.locator("article.product", has_text=nom).first.click()
        time.sleep(attente)

    def fenetre_ouverte(self, classe):
        return self.page.locator(f".modal {classe}").count() > 0

    def changer_employe(self, employe, pin, capture=None):
        """Cadenas de la barre du haut : un autre employé se connecte (PIN)."""
        page = self.page
        page.locator(".pos-topheader .fa-unlock, .pos-topheader .fa-unlock-alt").first.click()
        time.sleep(1.5)
        if page.locator(".login-overlay .select-cashier").count() == 0:  # écran « Unlock Register »
            page.locator(".fa-shopping-basket").first.click()
            time.sleep(1.5)
        page.locator(".login-overlay .select-cashier").click()
        time.sleep(1)
        page.locator(".selection-item", has_text=employe).first.click()
        time.sleep(1)
        self.pave(pin)
        if capture:
            self.capturer(capture, FENETRE)
        page.locator(".modal .btn-primary").first.click()
        time.sleep(2.5)
        if self.fenetres():  # proposition de pointer : pas ici
            self.fenetre_fermer()

    def cloturer(self, captures=None):
        """Menu ☰ › Close Register : compte exact en dollars et en riels, puis clôture."""
        captures = captures or {}
        page = self.page
        page.locator(".pos-topheader .fa-bars").first.click()
        time.sleep(1)
        if captures.get("menu"):
            self.capturer(captures["menu"])
        page.keyboard.press("Escape")
        # Ce que fait « Close Register » du menu (élément sans classe, texte traduit) : même action.
        page.evaluate("() => posmodel.closeSession()")
        time.sleep(2)
        dollars = page.locator(".chantrea-cloture-dollars span").last.inner_text()
        riels = page.locator(".chantrea-cloture-riels span").last.inner_text()
        chiffres = lambda texte: re.sub(r"[^0-9.]", "", texte.translate(KHMER))  # noqa: E731
        page.locator(".chantrea-compte-usd").fill(chiffres(dollars))
        page.locator(".chantrea-compte-khr").fill(chiffres(riels).split(".")[0])
        page.keyboard.press("Tab")  # le compté d'Odoo se recalcule en quittant le champ
        time.sleep(0.5)
        if captures.get("comptage"):
            page.locator(".chantrea-comptage").scroll_into_view_if_needed()
            self.capturer(captures["comptage"], FENETRE)
        page.locator(".modal .modal-footer .btn-primary").first.click()
        time.sleep(4)
        try:
            restees = self.fenetres()  # écart à confirmer : jamais ici (compte exact)
        except ErreurPlaywright:
            restees = []  # la caisse est fermée et la page repart vers le back-office : rien à lire
        if restees:
            print("  fenêtres après la clôture :", restees)

    def fenetre_ok(self):
        self.page.locator(".modal .modal-footer .btn-primary").last.click()
        time.sleep(1)

    def fenetre_fermer(self):
        self.page.locator(".modal .modal-footer .btn-secondary").last.click()
        time.sleep(1)


def preparer_demo(navigateur):
    """État de départ des captures : pas de vente en cours aux caisses, employés de démo dépointés (sauf la
    pharmacienne de Phnom Penh)."""
    with Session(navigateur, ADMIN, "en") as admin:
        brouillons = admin.appeler("pos.order", "search", [[("state", "=", "draft")]])
        if brouillons:
            admin.appeler("pos.order", "unlink", [brouillons])
        ouverts = admin.appeler("hr.attendance", "search", [[("check_out", "=", False)]])
        if ouverts:
            admin.appeler("hr.attendance", "write", [ouverts, {"check_out": time.strftime("%Y-%m-%d %H:%M:%S",
                                                                                          time.gmtime())}])
        sokha = admin.appeler("hr.employee", "search", [[("name", "=", "Sokha Chan (DEMO)")]])
        admin.appeler("hr.attendance", "create", [[{"employee_id": sokha[0], "check_in": time.strftime(
            "%Y-%m-%d %H:%M:%S", time.gmtime(time.time() + 1))}]])


# ----------------------------------------------------------------------------------------------------------------
# Scénarios : un par guide ; les noms des captures sont ceux des sources HTML (captures/<langue>/<nom>.jpg).
# ----------------------------------------------------------------------------------------------------------------
def caissier(navigateur, langue):
    with Session(navigateur, CAISSIER, langue) as s:
        page = s.page
        s.caisse(CAISSE_PNH, "Dara", "2222", {"accueil": "caisse_accueil", "choix": "caisse_choix", "pin": "caisse_pin"})
        if s.fenetre_ouverte(".chantrea-fond-usd"):
            page.locator(".chantrea-fond-usd").fill("50")
            page.locator(".chantrea-fond-khr").fill("100000")
            s.capturer("caisse_fond", FENETRE)
            page.locator(".modal:has(.chantrea-fond-usd) .btn-primary").first.click()
            time.sleep(2)
        if s.fenetres():  # « Dara n'est pas pointée : pointer maintenant ? »
            s.capturer("caisse_pointage_question", FENETRE)
            s.fenetre_ok()
            page.locator("#chantrea_pointage_code").fill("222222")
            s.capturer("caisse_pointage", FENETRE)
            page.locator(".modal .chantrea-pointer").click()
            time.sleep(2)
        s.produit("Paracetamol 500 mg (DEMO)")
        for chiffre in "20":  # quantité (mode « Qty » du pavé)
            page.locator(".product-screen .numpad button", has_text=re.compile(f"^{chiffre}$")).first.click()
        time.sleep(0.5)
        s.capturer("caisse_vente")
        # Médicament sur ordonnance : la pharmacienne approuve avec son code.
        s.produit("Azithromycin 250 mg (DEMO)")
        for champ, valeur in (("chantrea_patient_nom", "Sok Pisey"), ("chantrea_patient_age", "34"),
                              ("chantrea_prescripteur", "Dr Chea Sovann"),
                              ("chantrea_etablissement", "Calmette Hospital"), ("chantrea_numero", "RX-2041")):
            page.locator(f"#{champ}").fill(valeur)
        page.locator("#chantrea_date").fill(time.strftime("%Y-%m-%d", time.localtime(time.time() - 86400)))
        page.locator("#chantrea_pin").fill("111111")
        s.capturer("caisse_ordonnance", FENETRE)
        page.locator(".modal .modal-footer .btn-primary").first.click()
        time.sleep(2)
        s.capturer("caisse_ordonnance_ligne")
        # Lot rappelé ou périmé : pas de vente.
        s.produit("Amoxicillin 500 mg (DEMO)")
        s.capturer("caisse_lot_indisponible", FENETRE)
        s.fenetre_ok()
        # Paiement en espèces, dollars et riels, monnaie rendue.
        page.locator(".product-screen .pay-order-button").click()
        time.sleep(1.5)
        s.capturer("caisse_paiement")
        page.locator(".paymentmethods .chantrea-especes-riels").click()
        time.sleep(1)
        page.locator("#chantrea_usd").fill("5")
        page.locator("#chantrea_khr").fill("2000")
        time.sleep(0.5)
        s.capturer("caisse_especes", FENETRE)
        page.locator(".modal .modal-footer .btn-primary").first.click()
        time.sleep(1.5)
        s.capturer("caisse_rendu")
        page.locator(".payment-screen .button.next.validation, .payment-screen .validation-button").first.click()
        time.sleep(3)
        s.capturer("caisse_ticket")
        page.locator("button[name=done], .btn-switchpane[name=done]").first.click()
        time.sleep(1.5)
        # Actions : pointage, remises…
        page.locator(".product-screen .more-btn").first.click()
        time.sleep(1)
        s.capturer("caisse_actions", FENETRE)
        page.keyboard.press("Escape")
        time.sleep(0.5)
        # Fin de journée : la pharmacienne (accès manager de la caisse) prend la caisse et la clôture.
        s.changer_employe("Sokha", "1111", capture="caisse_changer_employe")
        s.cloturer({"menu": "caisse_menu", "comptage": "caisse_cloture"})
    # Angkor : personne n'est pointé, la vente d'un médicament sur ordonnance demande l'accord d'un manager. Le
    # caissier de démo n'a que Phnom Penh : la caisse est ouverte avec le compte du manager, Sreymom s'y connecte.
    with Session(navigateur, MANAGER, langue) as s:
        page = s.page
        s.caisse(CAISSE_REP, "Sreymom", "4444")
        if s.fenetre_ouverte(".chantrea-fond-usd"):
            page.locator(".chantrea-fond-usd").fill("30")
            page.locator(".chantrea-fond-khr").fill("50000")
            page.locator(".modal:has(.chantrea-fond-usd) .btn-primary").first.click()
            time.sleep(2)
        if s.fenetres():
            s.fenetre_fermer()  # ne pas pointer : la caisse reste sans pharmacien
        s.capturer("caisse_sans_pharmacien_bouton")
        s.produit("Azithromycin 250 mg (DEMO)", attente=2.5)
        page.locator("#chantrea_sans_pharmacien_motif").fill("Emergency, the pharmacist is on the way")
        s.capturer("caisse_sans_pharmacien", FENETRE)
        page.locator(".modal .modal-footer .btn-secondary").last.click()
        time.sleep(1)
        s.changer_employe("Vanna", "3333")
        s.cloturer()


def pharmacien(navigateur, langue):
    with Session(navigateur, PHARMACIEN, langue, captures_connexion=True) as s:
        pp = s.appeler("res.company", "search", [[("name", "like", "Phnom Penh")]])[0]
        s.menu("chantrea_pharmacie_tableau.menu_tableau_de_bord", attente=5)
        s.capturer("pharmacien_tableau")
        s.menu("chantrea_pharmacie_registres.menu_ventes_a_verifier")
        s.capturer("pharmacien_ventes_a_verifier")
        s.ligne(0)
        s.capturer("pharmacien_vente_a_verifier")
        s.menu("chantrea_pharmacie_registres.menu_delivrances")
        s.capturer("pharmacien_delivrances")
        # Une ordonnance de la démo (celle des captures de la caisse se répète à chaque passage).
        s.fiche("chantrea.ordonnance", [("numero", "!=", "RX-2041"), ("photo", "!=", False)]) if s.appeler(
            "chantrea.ordonnance", "search_count", [[("numero", "!=", "RX-2041"), ("photo", "!=", False)]]) else \
            s.fiche("chantrea.ordonnance", [("numero", "!=", "RX-2041")])
        s.capturer("pharmacien_ordonnance")
        s.fiche("res.partner", [("chantrea_consentement_sante", "=", True)])
        s.onglet("chantrea_sante")
        s.capturer("pharmacien_patient")
        # Réception d'un fournisseur : lots et dates de péremption (pas validée : la démo la garde).
        s.fiche("stock.picking", [("picking_type_code", "=", "incoming"), ("state", "=", "assigned"),
                                  ("company_id", "=", pp)])
        s.capturer("pharmacien_reception")
        s.menu("chantrea_pharmacie_registres.menu_couverture_stock")
        s.capturer("pharmacien_couverture")
        s.menu("chantrea_pharmacie_registres.menu_bientot_perimes")
        s.capturer("pharmacien_bientot_perimes")
        s.menu("chantrea_pharmacie_registres.menu_rappels")
        s.ligne(0)
        s.capturer("pharmacien_rappel")
        s.menu("chantrea_pharmacie_registres.menu_destructions")
        s.ligne(0)
        s.capturer("pharmacien_destruction")
        s.menu("chantrea_pharmacie_registres.menu_registre_stupefiants")
        s.capturer("pharmacien_registre_stupefiants")
        s.menu("chantrea_pharmacie_registres.menu_inventaires")
        s.ligne(0)
        s.capturer("pharmacien_comptage")
        s.menu("chantrea_pharmacie_registres.menu_effets_indesirables")
        s.ligne(0)
        s.capturer("pharmacien_effet_indesirable")
        s.menu("chantrea_pharmacie_distance.menu_distance")
        s.capturer("pharmacien_commandes_distance")
        s.menu("chantrea_pharmacie_registres.menu_depots_banque")
        s.ligne(0)
        s.capturer("pharmacien_depot_banque")
        s.menu("chantrea_pharmacie_equipes.menu_creneaux")
        s.capturer("pharmacien_planning")


def manager(navigateur, langue):
    with Session(navigateur, MANAGER, langue) as s:
        s.menu("chantrea_pharmacie_tableau.menu_tableau_de_bord", attente=5)
        s.capturer("manager_tableau")
        for nom, menu in (
                ("manager_ventes", "chantrea_pharmacie_registres.menu_ventes_pharmacies"),
                ("manager_heures_affluence", "chantrea_pharmacie_registres.menu_heures_affluence"),
                ("manager_ecarts_caisse", "chantrea_pharmacie_registres.menu_ecarts_caisse"),
                ("manager_remises_retours", "chantrea_pharmacie_registres.menu_remises_retours"),
                ("manager_prix_fournisseurs", "chantrea_pharmacie_achats.menu_prix_fournisseurs"),
                ("manager_marges_faibles", "chantrea_pharmacie_achats.menu_marges_faibles"),
                ("manager_avoirs", "chantrea_pharmacie_achats.menu_avoirs_fournisseur"),
                ("manager_risque_peremption", "chantrea_pharmacie_registres.menu_risque_peremption"),
                ("manager_planning", "chantrea_pharmacie_equipes.menu_creneaux"),
                ("manager_pointages", "chantrea_pharmacie_equipes.menu_pointages"),
                ("manager_periodes", "chantrea_pharmacie_equipes.menu_periodes"),
                ("manager_prises_en_charge", "chantrea_pharmacie_tiers_payant.menu_prises_en_charge"),
                ("manager_clients_pros", "chantrea_pharmacie_clients.menu_clients_pros"),
                ("manager_declarations", "chantrea_kh_declarations.menu_declarations"),
                ("manager_taux", "chantrea_kh_facture.menu_taux_khr"),
                ("manager_sessions", "point_of_sale.menu_pos_session_all")):
            s.menu(menu)
            s.capturer(nom)
        for nom, menu in (("manager_achat_groupe", "chantrea_pharmacie_achats.menu_achats_groupes"),
                          ("manager_commande", "chantrea_pharmacie_achats.menu_commandes"),
                          ("manager_bordereau", "chantrea_pharmacie_tiers_payant.menu_bordereaux"),
                          ("manager_organisme", "chantrea_pharmacie_tiers_payant.menu_organismes"),
                          ("manager_fidelite", "chantrea_pharmacie_fidelite.menu_fidelite"),
                          ("manager_rappel", "chantrea_pharmacie_registres.menu_rappels")):
            s.menu(menu)
            s.ligne(0)
            s.capturer(nom)
        # Assistants : fenêtres ouvertes puis fermées sans rien faire.
        for nom, menu in (("manager_recopie", "chantrea_pharmacie_equipes.menu_recopie"),
                          ("manager_couverture", "chantrea_pharmacie_equipes.menu_couverture"),
                          ("manager_releve", "chantrea_pharmacie_equipes.menu_releve")):
            s.menu(menu)
            s.capturer(nom, FENETRE if s.page.locator(".modal").count() else None)


def administrateur(navigateur, langue):
    with Session(navigateur, ADMIN, langue) as s:
        # Par le menu Réglages › Utilisateurs (formulaire complet, avec les droits).
        s.menu("base.menu_action_res_users")
        s.page.locator(".o_data_row", has_text=PHARMACIEN).first.locator(".o_data_cell").first.click()
        time.sleep(2.5)
        s.capturer("admin_utilisateur")
        s.fiche("hr.employee", [("name", "=", "Sokha Chan (DEMO)")])
        s.capturer("admin_employe")
        s.onglet("hr_settings")
        s.capturer("admin_employe_reglages")
        s.fiche("chantrea.pharmacie", [("code", "=", "PNH")])
        s.capturer("admin_pharmacie")
        s.menu("chantrea_pharmacie.menu_licences")
        s.capturer("admin_licences")
        s.menu("chantrea_pharmacie.menu_medicaments")
        s.ligne(0)
        s.capturer("admin_medicament")
        s.menu("chantrea_pharmacie.menu_reglages", attente=4)
        s.capturer("admin_reglages")
        s.menu("point_of_sale.menu_point_of_sale_list")
        s.capturer("admin_caisses")
        s.menu("point_of_sale.menu_pos_global_settings", attente=4)
        champ = s.page.locator("div[name=pos_config_id] input")
        champ.click()
        champ.fill("PNH")
        s.page.locator(".o-autocomplete--dropdown-item").first.click()
        time.sleep(3)
        s.capturer("admin_reglages_caisse")
        s.menu("chantrea_pharmacie_distance.menu_zones")
        s.capturer("admin_zones")
        s.aller("/odoo/action-base.res_lang_act_window", 2.5)  # menu visible en mode développeur seulement
        s.capturer("admin_langues")


SCENARIOS = {"caissier": caissier, "pharmacien": pharmacien, "manager": manager, "administrateur": administrateur}


def lancer(playwright, langue="en"):
    """Chrome du poste dans la langue des captures (champs de fichier et de date natifs) ; certificat local accepté
    aussi pour le service worker de la caisse (sinon erreur)."""
    return playwright.chromium.launch(channel="chrome", headless=True, args=[
        "--ignore-certificate-errors", f"--lang={'km' if langue == 'km' else 'en-US'}"])


def main(roles):
    roles = roles or list(SCENARIOS)
    inconnus = set(roles) - set(SCENARIOS)
    if inconnus:
        sys.exit(f"Rôles inconnus : {', '.join(sorted(inconnus))} (connus : {', '.join(SCENARIOS)})")
    langues = os.environ.get("GUIDES_LANGUES", "en km").split()
    with sync_playwright() as p:
        for langue in langues:
            navigateur = lancer(p, langue)
            preparer_demo(navigateur)
            for role in roles:
                print(f"Captures {role} ({langue})")
                SCENARIOS[role](navigateur, langue)
            navigateur.close()


if __name__ == "__main__":
    main(sys.argv[1:])
