"""Textes d'Odoo vus par le personnel des pharmacies, à traduire en khmer (lot 22).

À lancer dans un shell Odoo sur la démo pharmacie (lecture seule), après une mise à jour d'Odoo ou de nos écrans :

    CHANTREA_ENV=.env.pharmacie bash -c '. scripts/lib/env.sh; docker compose run --rm -T \
        -v <dossier>:/sortie odoo odoo shell -d "$ODOO_DB_NAME" --no-http' < scripts/lib/textes_odoo_pharmacie.py

Écrit /sortie/km.po et /sortie/km_contexte.po : les fichiers addons/chantrea_pharmacie/i18n_clients/ à jour
(traductions existantes reprises), avec les nouveaux textes à traduire (msgstr vide) à remplir avant de les remplacer.

Retenus, d'après les .pot des modules d'Odoo installés :
- back-office : pour le caissier, le pharmacien et le manager de la démo (leurs droits, leurs sociétés),
  chaque menu atteint, son action, les vues de l'action (textes de la vue telle que l'utilisateur la
  reçoit, groupes appliqués ; réglages : bloc de la caisse seul), les champs affichés de ces vues
  (libellé, aide, valeurs), les actions et impressions de la barre d'outils ; plus quelques écrans de l'administrateur décrits dans son guide ;
- caisse : textes du code JavaScript de l'application de caisse (point_of_sale, pos_hr, pos_loyalty) ;
- client web : textes JavaScript communs (recherche, listes, formulaires, fenêtres, champs, messagerie,
  activités), sans les outils de développeur ni le sélecteur d'émojis ;
- connexion et double authentification ; borne de pointage.
Un texte déjà traduit en khmer par Odoo est laissé à Odoo, sauf si sa traduction est fausse (CORRECTIONS).
Traductions reprises si elles existent déjà dans un fichier i18n_clients (même module, même texte), sinon dans
nos modules (même texte).
"""
import glob
import logging
import os
import re

import polib
from lxml import etree

from odoo.tools.safe_eval import safe_eval
from odoo.tools.translate import xml_translate

_logger = logging.getLogger("textes_odoo_pharmacie")

ADDONS = [p for p in __import__("odoo").addons.__path__]
LOGINS = ["cashier@demo.example", "pharmacist@demo.example", "manager@demo.example"]
VUES_ADMIN = [  # écrans du guide de l'administrateur
    ("res.users", "base.view_users_form"), ("hr.employee", "hr.view_employee_form"),
    ("res.config.settings", "point_of_sale.res_config_settings_view_form"),
    ("res.lang", "base.res_lang_tree"),
]
MENUS_ADMIN = [  # menus du guide de l'administrateur (son menu complet couvre tout Odoo : non récolté)
    "base.menu_administration", "base.menu_users", "base.menu_action_res_users", "point_of_sale.menu_pos_global_settings",
    "point_of_sale.menu_point_config_product", "point_of_sale.menu_point_of_sale_list", "base.menu_translation",
    "base.menu_res_lang_act_window", "hr.menu_hr_root", "hr.menu_open_view_employee_list_my",
]
# Code JavaScript retenu : module → préfixes de chemin sous static/src/ (None : tout le module).
JS = {
    "point_of_sale": ["app/"],
    "pos_hr": None, "pos_loyalty": ["app/"], "pos_discount": None,
    "web": None, "mail": ["chatter/", "core/common/", "core/web/", "activity/", "views/web/", "web/"],
    "stock": None, "purchase": None, "purchase_stock": None, "product": None, "product_expiry": None,
    "hr_attendance": None, "hr": None, "barcodes": None, "barcodes_gs1_nomenclature": None,
    "auth_totp": None, "auth_totp_mail": None, "account": ["components/", "views/"],
    "base_import": None,  # import des médicaments et du stock d'ouverture (administrateur)
}
JS_EXCLUS = ["web/static/src/core/emoji_picker", "web/static/src/core/debug", "web/static/src/webclient/debug",
             "web/static/src/views/debug_items", "web/static/src/core/tree_editor",
             "web/static/src/core/model_field_selector", "web/static/src/core/pwa",
             "web/static/src/core/install_scoped_app", "web/static/src/core/signature",
             "web/static/src/core/color_picker", "web/static/src/views/fields/html",
             "web/static/src/core/code_editor", "web/static/src/libs", "mail/static/src/core/web/discuss",
             "/tests/", "point_of_sale/static/src/app/customer_display", "hr_attendance/static/src/views/hr_attendance_dashboard",
             "web/static/src/views/fields/properties", "web/static/src/views/fields/domain",
             "web/static/src/views/fields/signature", "web/static/src/views/kanban/kanban_cover_image",
             "web/static/src/webclient/actions/debug_items", "web/static/src/core/colorlist",
             "web/static/src/webclient/res_user_group_ids_field", "point_of_sale/static/src/app/utils/debug",
             "point_of_sale/static/src/app/screens/scale_screen", "mail/static/src/core/common/settings_model",
             "mail/static/src/discuss/", "mail/static/src/core/common/im_status"]
# Traductions khmères d'Odoo fausses, relevées en traduisant (lot 22) : remplacées par les nôtres.
CORRECTIONS_EXACTES = {
    "Archive": "ទុកក្នុងបណ្ណសារ", "Duplicate": "ចម្លង", "Apply": "អនុវត្ត", "Loading": "កំពុងផ្ទុក",
    "Group By": "ដាក់ជាក្រុមតាម", "Barcode": "បាកូដ", "Accounting": "គណនេយ្យ", "Portal": "វិបផតថល",
    "Properties": "លក្ខណៈសម្បត្តិ", "Image": "រូបភាព", "Cost": "ថ្លៃដើម", "Move Line": "ជួរចលនាស្តុក",
    "REFUND": "ការសងប្រាក់វិញ", "Payment Methods": "វិធីទូទាត់", "Tags": "ស្លាក", "Tag": "ស្លាក",
    "Department": "ផ្នែក", "Post": "ចុះបញ្ជី", "Activity Type": "ប្រភេទសកម្មភាព", "Accounting Date": "កាលបរិច្ឆេទគណនេយ្យ",
    "Subtotal": "សរុបរង", "Manual": "ដោយដៃ", "Unpublished": "មិនបានផ្សាយ", "Access Token": "សញ្ញាសម្គាល់ចូលប្រើ",
    "Alias Name": "ឈ្មោះអាសយដ្ឋានអ៊ីមែល", "Invoice Lines": "ជួរវិក្កយបត្រ", "Untaxed Amount": "ចំនួនមិនរួមពន្ធ",
    "Portal User Config": "ការកំណត់អ្នកប្រើវិបផតថល", "Product Moves (Stock Move Line)": "ចលនាផលិតផល (ជួរចលនាស្តុក)",
    "VAT Number": "លេខ អតប",
}
CORRECTIONS_FRAGMENTS = [  # fautes d'orthographe ou mots faux à l'intérieur d'une traduction
    ("ធែក", "ស្លាក"), ("តំណែងសារពើពន្ធ", "របបសារពើពន្ធ"), ("ទិនានុប្បវត្តិ", "ទិន្នានុប្បវត្តិ"), ("ចាក់សោរ", "ចាក់សោ"),
    ("វិយបត្រ", "វិក្កយបត្រ"), ("ពត៌មាន", "ព័ត៌មាន"), ("ព្រិត្តិការណ៍", "ព្រឹត្តិការណ៍"), ("ការប្រជំុ", "ការប្រជុំ"),
    ("លក្ខ័ណ", "លក្ខខណ្ឌ"), ("តំលៃ", "តម្លៃ"), ("វិក័យប័ត្រ", "វិក្កយបត្រ"), ("វិកយបត្រ", "វិក្កយបត្រ"),
    ("ផលតិផល", "ផលិតផល"),
]


RIEN_A_TRADUIRE = {  # marques, sigles, variables seules, noms techniques : laissés tels quels
    '%(name)s <%(email)s>', '%(partner_name)s <%(partner_email)s>', '%(vatLabel)s: %(vatId)s',
    '(%(mbLoaded)s/%(mbTotal)sMB)', '--<br/>Mitchell Admin', '31/01/%s', '4 x 12', '<small>AI</small>',
    '<span class="o_form_label oe_inline" invisible="amount_type == \'fixed\'">%</span>',
    '<span class="o_stat_value">%</span>', '<span>1</span>', '<span>=</span>', 'Ace Editor', 'Adyen', 'CMD', 'CTRL',
    'Codice Fiscale', 'Codice Univoco Unità Organizzativa iPA', 'Dymo', 'Enter', 'Enterprise', 'GLN',
    'Gmail', 'Incoterm', 'Indirizzo di Posta Elettronica Certificata', 'IoT Box', 'Jan 31, %s', 'Json', 'KB',
    'Kennziffer des Unternehmensregisters', 'MailDeliveryException', 'Many2OneBarcode', 'Many2OneReference',
    'Many2OneReferenceInteger', 'Many2one', 'Marc Demo', 'Mb', 'Mercado Pago', 'Odoo', 'Odoo Enterprise',
    'Odoo S.A.', 'Outlook', 'PIN', 'Peppol ID', 'Pine Labs', 'PosBox', 'Pricer', 'QFPay', 'Razorpay', 'S.W.I.F.T',
    'Stripe', 'URL', 'Viva.com', 'csv', 'http://www.example.com', 'info@yourcompany.com', 'kMGTPE',
    'option.label', 'optionScope.label', 'pdf', 'props.placeholder', 'stock.method_action_picking_tree_incoming',
    'stock.method_action_picking_tree_internal', 'stock.method_action_picking_tree_outgoing', 'x', 'xlsx', '“%s”',
}


def corriger(msgid, msgstr):
    """Traduction d'Odoo corrigée, ou None si elle est juste."""
    if msgid in CORRECTIONS_EXACTES:
        return CORRECTIONS_EXACTES[msgid] if CORRECTIONS_EXACTES[msgid] != msgstr else None
    corrige = msgstr
    for faux, juste in CORRECTIONS_FRAGMENTS:
        corrige = corrige.replace(faux, juste)
    return corrige if corrige != msgstr else None


# Modèles de vues (QWeb) retenus en entier : connexion, double authentification, borne.
VUES_ENTIERES = re.compile(r"arch_db:(web\.login|web\.login_layout|web\.frontend_layout|auth_totp\.|auth_totp_mail\.|"
                           r"auth_signup\.reset_password|hr_attendance\.public_kiosk|hr_attendance\.kiosk)")


def lire_pots(env):
    """{module : pofile} des modules d'Odoo installés (pas les nôtres)."""
    installes = env["ir.module.module"].search([("state", "=", "installed")]).mapped("name")
    pots = {}
    for module in installes:
        if module.startswith("chantrea_"):
            continue
        for chemin in ADDONS:
            fichier = os.path.join(chemin, module, "i18n", f"{module}.pot")
            if os.path.exists(fichier):
                pots[module] = polib.pofile(fichier)
                break
    return pots


# Page des réglages : seuls les blocs que le personnel et l'administrateur utilisent (le reste : autres applications).
REGLAGES_RETENUS = ("point_of_sale",)
CACHE = ("1", "True", "true")


def vue_visible(modele, arch):
    """Arch réduit à ce qui est vu (réglages : blocs retenus) et (modèle, champ) des champs affichés."""
    racine = etree.fromstring(arch)
    if modele == "res.config.settings":
        for app in racine.iter("app"):
            if app.get("name") not in REGLAGES_RETENUS and not (app.get("name") or "").startswith("chantrea"):
                app.getparent().remove(app)
    champs = set()

    def parcourir(noeud, modele):
        for enfant in noeud:
            if not isinstance(enfant.tag, str):
                continue
            sous_modele = modele
            if enfant.tag == "field":
                if enfant.get("invisible") in CACHE or enfant.get("column_invisible") in CACHE:
                    continue
                champ = env[modele]._fields.get(enfant.get("name")) if modele in env else None  # noqa: F821
                if champ is not None:
                    champs.add((modele, champ.name))
                    sous_modele = champ.comodel_name or modele
            elif enfant.get("invisible") in CACHE:
                continue
            parcourir(enfant, sous_modele)

    parcourir(racine, modele)
    return etree.tostring(racine, encoding="unicode"), champs


def termes_d_une_vue(arch):
    termes = set()
    xml_translate(lambda terme: termes.add(terme) or terme, arch)
    return termes


class _Annuler(Exception):
    pass


def action_fenetre(action, uenv):
    """Fenêtre ouverte par l'action du menu (dict d'ir.actions.act_window), comme le client web.

    Une action serveur (réceptions, inventaire dans Odoo 19) est exécutée en tant que l'utilisateur, puis
    annulée (point de sauvegarde) : seule l'action qu'elle renvoie compte.
    """
    if action._name == "ir.actions.act_window":
        return action.sudo().read()[0]
    if action._name != "ir.actions.server":
        return None
    resultat = None
    try:
        with uenv.cr.savepoint():
            resultat = action.with_env(uenv).run()
            raise _Annuler
    except _Annuler:
        pass
    except Exception as erreur:
        _logger.warning("Action %s ignorée : %s", action.name, erreur)
    if isinstance(resultat, dict) and resultat.get("type") == "ir.actions.act_window":
        return resultat
    return None


def recolter(env, pots):
    """Références (« type:modèle,champ:xmlid ») et textes de vue vus par les rôles."""
    references, termes, champs = set(), set(), set()  # champs : (modèle, champ)
    for login in LOGINS:
        utilisateur = env["res.users"].search([("login", "=", login)])
        if not utilisateur:
            _logger.warning("Utilisateur %s absent", login)
            continue
        uenv = env(user=utilisateur.id, context={"lang": "en_US", "allowed_company_ids": utilisateur.company_ids.ids})
        menus = uenv["ir.ui.menu"].load_menus(False)
        for menu in menus.values():
            if not isinstance(menu, dict) or not menu.get("xmlid"):
                continue
            references.add(f"model:ir.ui.menu,name:{menu['xmlid']}")
            if not menu.get("action_id") or not menu.get("action_model"):
                continue
            action = env[menu["action_model"]].browse(menu["action_id"]).exists()
            if not action:
                continue
            xmlid = action.get_external_id().get(action.id)
            if xmlid:
                references.add(f"model:{action._name},name:{xmlid}")
                references.add(f"model_terms:{action._name},help:{xmlid}")
            fenetre = action_fenetre(action, uenv)
            if not fenetre or fenetre.get("res_model") not in uenv:
                continue
            vues = [(vue_id or False, mode) for vue_id, mode in fenetre.get("views") or []]
            if not vues:
                vues = [(False, mode) for mode in (fenetre.get("view_mode") or "list,form").split(",")]
            if "form" not in {mode for _i, mode in vues}:
                vues.append((False, "form"))  # ouvert depuis la liste
            recherche = fenetre.get("search_view_id")
            vues.append(((recherche[0] if isinstance(recherche, (list, tuple)) else recherche) or False, "search"))
            contexte = fenetre.get("context") or {}
            if isinstance(contexte, str):
                try:
                    contexte = safe_eval(contexte, {"uid": utilisateur.id, "active_id": False, "context": {},
                                                    "allowed_company_ids": utilisateur.company_ids.ids})
                except Exception:
                    contexte = {}
            contexte = {k: v for k, v in contexte.items() if not k.startswith(("search_default", "default_"))}
            try:
                donnees = uenv[fenetre["res_model"]].with_context(**contexte).get_views(vues, {"toolbar": True})
            except Exception as erreur:
                _logger.warning("Vues de %s pour %s ignorées : %s", fenetre["res_model"], login, erreur)
                continue
            for vue in donnees["views"].values():
                arch, vus = vue_visible(fenetre["res_model"], vue["arch"])
                termes |= termes_d_une_vue(arch)
                champs |= vus
                for genre in ("action", "print"):
                    for element in vue.get("toolbar", {}).get(genre, []):
                        generique = env["ir.actions.actions"].browse(element["id"]).exists()
                        if not generique:
                            continue
                        precise = env[generique.type].browse(generique.id)
                        lien = precise.get_external_id().get(precise.id)
                        if lien:
                            references.add(f"model:{precise._name},name:{lien}")
    # Écrans de l'administrateur décrits dans son guide.
    references |= {f"model:ir.ui.menu,name:{xmlid}" for xmlid in MENUS_ADMIN}
    admin = env.ref("base.user_admin")
    aenv = env(user=admin.id, context={"lang": "en_US"})
    for modele, xmlid in VUES_ADMIN:
        vue = env.ref(xmlid, raise_if_not_found=False)
        if not vue:
            continue
        donnees = aenv[modele].get_views([(vue.id, vue.type)])
        for v in donnees["views"].values():
            arch, vus = vue_visible(modele, v["arch"])
            termes |= termes_d_une_vue(arch)
            champs |= vus
    return references, termes, champs


def retenu(entree, references, termes, cles_champs):
    for reference, _ligne in entree.occurrences:
        if reference in references:
            return True
        if reference.startswith("model_terms:ir.ui.view,arch_db:") and (
                entree.msgid in termes or VUES_ENTIERES.search(reference)):
            return True
        if reference.startswith(("model:ir.model.fields,field_description:", "model:ir.model.fields,help:",
                                 "model:ir.model.fields.selection,name:")):
            cle = reference.split(":", 2)[2].split(".", 1)[-1]
            if cle in cles_champs:
                return True
        if reference.startswith("code:addons/") and "odoo-javascript" in entree.comment:
            chemin = reference[len("code:addons/"):]
            if any(exclu in chemin for exclu in JS_EXCLUS):
                continue
            module = chemin.split("/", 1)[0]
            if module in JS:
                prefixes = JS[module]
                sous = chemin.split("/static/src/", 1)[-1]
                if prefixes is None or any(sous.startswith(p) for p in prefixes):
                    return True
    return False


def cles_des_champs(env, champs):
    """Clés de référence des champs (field_<modèle>__<champ>, selection__<modèle>__<champ>__…)."""
    cles = set()
    for modele, nom in champs:
        base = modele.replace(".", "_")
        cles.add(f"field_{base}__{nom}")
        champ = env[modele]._fields.get(nom) if modele in env else None
        if champ is not None and champ.type == "selection" and isinstance(champ.selection, list):
            for valeur, _libelle in champ.selection:
                cles.add(f"selection__{base}__{nom}__{str(valeur).lower().replace('.', '_').replace('-', '_')}")
    return cles


def main(env):
    pots = lire_pots(env)
    references, termes, champs = recolter(env, pots)
    cles_champs = cles_des_champs(env, champs)
    # Traductions existantes : Odoo (laissées à Odoo), nos autres fichiers, nos modules.
    deja_odoo, reprises, textes, glossaire = {}, {}, {}, {}
    for module in pots:
        for chemin in ADDONS:
            km = os.path.join(chemin, module, "i18n", "km.po")
            if os.path.exists(km):
                deja_odoo.update({(module, e.msgctxt, e.msgid): e.msgstr for e in polib.pofile(km) if e.msgstr})
                break
    for chemin in ADDONS:
        # Le nôtre d'abord (chantrea_pharmacie) : en cas de doublon, sa traduction est reprise.
        for fichier in sorted(glob.glob(os.path.join(chemin, "chantrea_*/i18n_clients/km*.po")),
                              key=lambda f: "/chantrea_pharmacie/" not in f):
            for e in polib.pofile(fichier):
                # Textes de la base : par enregistrement (« State » : province dans une adresse, état ailleurs) ;
                # textes du code : par module.
                if not fichier.endswith("_contexte.po") and e.msgstr:
                    textes.setdefault((e.msgctxt, e.msgid), e.msgstr)  # même texte ailleurs : même traduction
                for reference, _ligne in e.occurrences:
                    if reference.startswith("model"):
                        reprises.setdefault((reference, e.msgctxt, e.msgid), e.msgstr)
                    elif reference.startswith("code:addons/"):
                        reprises.setdefault((reference.split("/")[1], e.msgctxt, e.msgid), e.msgstr)
        for fichier in glob.glob(os.path.join(chemin, "chantrea_*/i18n/km.po")):
            for e in polib.pofile(fichier):
                if e.msgstr and not e.msgctxt:
                    glossaire.setdefault(e.msgid, e.msgstr)
    entrees, compte = [], {}
    for module, pot in sorted(pots.items()):
        for entree in pot:
            cle = (module, entree.msgctxt, entree.msgid)
            if not retenu(entree, references, termes, cles_champs) or entree.msgid in RIEN_A_TRADUIRE:
                continue
            # Une unité par enregistrement (textes de la base), une pour le code du module.
            code = [o for o in entree.occurrences if not o[0].startswith("model")]
            unites = [([o], (o[0], entree.msgctxt, entree.msgid)) for o in entree.occurrences if o[0].startswith("model")]
            if code:
                unites.append((code, cle))
            for occurrences, cle_reprise in unites:
                if cle in deja_odoo:
                    traduction = reprises.get(cle_reprise) or corriger(entree.msgid, deja_odoo[cle])
                    if not traduction:
                        continue  # traduction d'Odoo juste : laissée à Odoo
                else:
                    traduction = (reprises.get(cle_reprise) or textes.get((entree.msgctxt, entree.msgid))
                                  or glossaire.get(entree.msgid, ""))
                entrees.append((module, entree, occurrences, traduction))
            compte[module] = compte.get(module, 0) + 1
    principal, contexte = regrouper(entrees)
    os.makedirs("/sortie", exist_ok=True)
    principal.save("/sortie/km.po")
    contexte.save("/sortie/km_contexte.po")
    print("TEXTES", sum(compte.values()), "(", len(principal), "+", len(contexte), "entrées ) à traduire :",
          sum(1 for e in list(principal) + list(contexte) if not e.msgstr))
    for module, nombre in sorted(compte.items(), key=lambda x: -x[1]):
        print(f"  {module:28} {nombre}")


def regrouper(entrees):
    """Une entrée par texte, modules listés (« #. module: point_of_sale, web »), comme les .po d'Odoo.

    Un texte traduit différemment selon l'écran (« State » : province dans une adresse, état ailleurs) : la
    traduction la plus fréquente dans km.po, l'autre dans km_contexte.po (un .po n'a qu'une entrée par texte).
    """
    groupes = {}
    for module, entree, occurrences, traduction in entrees:
        groupes.setdefault((entree.msgctxt, entree.msgid), []).append((module, entree, occurrences, traduction))
    fichiers = []
    for titre in ("", " (sens propres à un module ou à un écran)"):
        po = polib.POFile(wrapwidth=0)
        po.metadata = {
            "Project-Id-Version": "Chantrea Systems – traductions khmères des textes Odoo vus par le personnel "
                                  "des pharmacies" + titre,
            "Language": "km", "Content-Type": "text/plain; charset=UTF-8", "Content-Transfer-Encoding": "8bit",
        }
        fichiers.append(po)
    for (msgctxt, msgid), liste in groupes.items():
        par_traduction = {}
        for module, entree, occurrences, traduction in liste:
            par_traduction.setdefault(traduction, []).append((module, entree, occurrences))
        ordre = sorted(par_traduction.items(), key=lambda x: (-len(x[1]), x[1][0][0]))
        if len(ordre) > 2:
            _logger.warning("%r : %s traductions différentes, une seule gardée en dehors de km.po", msgid, len(ordre))
        for rang, (traduction, membres) in enumerate(ordre[:2]):
            modules = list(dict.fromkeys(m for m, _e, _o in membres))
            occurrences = list(dict.fromkeys(o for _m, _e, liste_o in membres for o in liste_o))
            autres = list(dict.fromkeys(ligne for _m, e, _o in membres for ligne in e.comment.split("\n")
                                        if not ligne.startswith("module")))
            if not any(not o[0].startswith("model") for o in occurrences):
                autres = [ligne for ligne in autres if ligne not in ("odoo-python", "odoo-javascript")]
            fichiers[rang].append(polib.POEntry(
                msgid=msgid, msgctxt=msgctxt, msgstr=traduction, occurrences=occurrences,
                comment="\n".join(["module: " + ", ".join(modules)] + autres),
                flags=list(dict.fromkeys(f for _m, e, _o in membres for f in e.flags))))
    return fichiers


main(env)  # noqa: F821 (shell Odoo)
