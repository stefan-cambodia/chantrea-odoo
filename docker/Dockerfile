# Image Odoo 19.0 Community officielle, épinglée par empreinte.
# Pour mettre à jour : docker pull odoo:19.0, relever la nouvelle empreinte
# (docker image inspect odoo:19.0 --format '{{index .RepoDigests 0}}'),
# la reporter ici et dans docs/MODULES.md.
#
# Ordre des étapes : tout ce qui change rarement (polices, navigateur de test) vient AVANT la copie
# du code. Sans BuildKit (pas de docker buildx sur le poste), le constructeur classique construit
# toutes les étapes, « test » comprise : placé après le code, Chrome serait retéléchargé à chaque
# modification d'un module.
FROM odoo:19.0@sha256:03a47921f9eef2c225ded1167fe7828465d2b3177883f30d173bb1c3c792949b AS base

USER root

# Polices khmères pour les PDF (Noto Sans Khmer / Noto Serif Khmer).
RUN apt-get update \
    && apt-get install -y --no-install-recommends fonts-noto-core \
    && rm -rf /var/lib/apt/lists/* \
    && fc-cache -f

COPY docker/entrypoint-chantrea.sh /usr/local/bin/entrypoint-chantrea.sh
RUN chmod 755 /usr/local/bin/entrypoint-chantrea.sh

ENTRYPOINT ["/usr/local/bin/entrypoint-chantrea.sh"]
CMD ["odoo"]

# --- Variante « test » (scripts/tests.sh seulement, docker-compose.test.yml) ----------------
# Navigateur des tours de caisse (tests de bout en bout d'Odoo) : Chrome for Testing de Google,
# version épinglée et vérifiée par sa somme SHA-256 (Ubuntu 24.04 ne fournit Chromium qu'en snap),
# et le client websocket qu'Odoo utilise pour le piloter. Jamais dans l'image du serveur.
# Pour changer de version : https://googlechromelabs.github.io/chrome-for-testing/ (archive
# linux64 « chrome »), relever sa somme avec sha256sum.
FROM base AS test
ARG CHROME_VERSION=157.0.8103.78
ARG CHROME_SHA256=9223832977a13db3646201b1341c1f9cf08afa3ceae92540116d7b0c062364fb
# Reprises : le dépôt Ubuntu est parfois très lent depuis le Cambodge (index abandonnés).
RUN apt-get -o Acquire::Retries=5 update \
    && apt-get -o Acquire::Retries=5 install -y --no-install-recommends unzip python3-websocket \
       fonts-liberation libasound2t64 libatk-bridge2.0-0t64 libatk1.0-0t64 libatspi2.0-0t64 libcairo2 \
       libcups2t64 libdbus-1-3 libgbm1 libglib2.0-0t64 libgtk-3-0t64 libnspr4 libnss3 libpango-1.0-0 \
       libvulkan1 libxcomposite1 libxdamage1 libxkbcommon0 libxrandr2 \
    && curl -fsSL --retry 5 -o /tmp/chrome.zip \
       "https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chrome-linux64.zip" \
    && echo "${CHROME_SHA256}  /tmp/chrome.zip" | sha256sum -c - \
    && unzip -q /tmp/chrome.zip -d /opt \
    && ln -s /opt/chrome-linux64/chrome /usr/local/bin/google-chrome \
    && rm /tmp/chrome.zip \
    && apt-get purge -y unzip && rm -rf /var/lib/apt/lists/*
# Code : modules OCA (sous-modules git) et modules maison, comme dans l'image du serveur.
COPY oca /opt/chantrea/oca
COPY addons /opt/chantrea/addons
USER odoo

# --- Image du serveur (cible par défaut : la dernière étape) -------------------------------
FROM base AS chantrea
# Code : modules OCA (sous-modules git) et modules maison.
# En local, docker-compose.local.yml remplace ces copies par des montages.
COPY oca /opt/chantrea/oca
COPY addons /opt/chantrea/addons
USER odoo
