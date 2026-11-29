Problèmes fréquents
===================

Chaque cas indique le message exact, sa cause et la correction.

Installation et démarrage local
-------------------------------

``ModuleNotFoundError: No module named 'dotenv'`` (ou ``'django'``)
   **Cause** : l'environnement virtuel n'est pas activé, ou les dépendances
   ne sont pas installées.

   **Correction** : ``source venv/bin/activate`` puis
   ``pip install -r requirements-dev.txt``. ``which python`` doit pointer
   dans ``venv/``.

``ImproperlyConfigured: Set the SECRET_KEY environment variable``
   **Cause** : pas de fichier ``.env``, ou ``SECRET_KEY=`` vide.

   **Correction** : voir :doc:`installation`, « Créer son fichier .env ».

``CommandError: You must set settings.ALLOWED_HOSTS if DEBUG is False.``
   **Cause** : ``DEBUG`` absent de ``.env``, donc le site part en mode
   production.

   **Correction** : en local, ajouter ``DEBUG=True`` dans ``.env``.

Page « Server Error (500) » et ``Missing staticfiles manifest entry`` dans le terminal
   **Cause** : mode production (``DEBUG`` absent) sans fichiers statiques
   collectés. En production, les noms des fichiers CSS contiennent leur
   empreinte, calculée par ``collectstatic``.

   **Correction** : en local, ``DEBUG=True``. Pour tester le mode
   production : ``python manage.py collectstatic --noinput``, puis relancer.

``400 Bad Request`` et ``Invalid HTTP_HOST header`` dans le terminal
   **Cause** : le nom tapé dans le navigateur n'est pas dans
   ``ALLOWED_HOSTS`` (par exemple ``127.0.0.1`` alors que seul
   ``localhost`` y figure).

   **Correction** : utiliser un nom de la liste, ou l'y ajouter.

``ValueError: Unable to configure root logger``
   **Cause** : ``LOG_LEVEL`` inconnu (``verbose``, faute de frappe).

   **Correction** : ``LOG_LEVEL=INFO``.

``sentry_sdk.utils.BadDsn``
   **Cause** : ``SENTRY_DSN`` mal copié.

   **Correction** : recopier le DSN depuis Sentry (*Settings > Projects >
   oc-lettings > Client Keys*), ou vider la variable pour couper Sentry.

``Error: That port is already in use.``
   **Cause** : un autre serveur tourne déjà sur le port 8000.

   **Correction** : l'arrêter (``Ctrl+C`` dans son terminal), ou
   ``python manage.py runserver 8001``.

Tests
-----

Les tests ignorent mon ``.env``
   **C'est voulu** : ils utilisent ``oc_lettings_site/settings_test.py``,
   pour donner le même résultat sur toutes les machines et en CI, et ne
   jamais envoyer d'erreur de test à Sentry.

``FAIL Required test coverage of 80.0% not reached``
   **Cause** : du code ajouté sans test.

   **Correction** : ``pytest --cov`` liste, colonne *Missing*, les lignes
   jamais exécutées. Les tester, dans le dossier ``tests/`` de leur
   application.

Docker
------

``WARNING: The requested image's platform (linux/amd64) does not match the detected host platform``
   **Cause** : Mac Apple Silicon. L'image est construite pour les serveurs
   (amd64).

   **Correction** : sans conséquence, l'image tourne en émulation. Ajouter
   ``--platform linux/amd64`` à ``docker run`` fait taire l'avertissement.

La connexion admin est refusée dans le conteneur
   **Cause** : ``ADMIN_PASSWORD`` absent (le journal du conteneur affiche
   ``ADMIN_PASSWORD is not set: admin login is disabled``). Le mot de passe
   de démonstration ``Abc1234!`` ne fonctionne jamais dans l'image.

   **Correction** : relancer avec ``-e ADMIN_PASSWORD=<mot-de-passe>``.

Le conteneur s'arrête aussitôt avec ``CommandError: This password is too short``
   **Cause** : ``ADMIN_PASSWORD`` refusé par les règles de mot de passe de
   Django.

   **Correction** : au moins 8 caractères, pas uniquement des chiffres, pas
   un mot de passe courant.

L'image construite sur un Mac échoue sur Render
   **Cause** : ``docker build`` sur Apple Silicon produit une image arm64 ;
   Render exécute de l'amd64.

   **Correction** : ``docker buildx build --platform linux/amd64 ...``. Le
   pipeline, lui, construit déjà en amd64.

Production et pipeline
----------------------

Le site met environ 50 secondes à répondre
   **Cause** : l'offre gratuite de Render met le service en veille après une
   période d'inactivité ; la première requête le réveille.

   **Correction** : attendre, ou passer à une offre payante. Avant une
   démonstration, ouvrir le site une première fois.

``403 CSRF verification failed`` à la connexion admin en production
   **Cause** : le site est servi sous un domaine absent de
   ``CSRF_TRUSTED_ORIGINS``, ou le proxy n'indique pas que la requête est en
   HTTPS.

   **Correction** : ajouter l'adresse complète, avec ``https://``, à
   ``CSRF_TRUSTED_ORIGINS`` sur Render, puis *Manual Deploy*.

Sur une branche, les étapes « Build » et « Deploy » sont *skipped*
   **C'est voulu** : seul ``master`` construit l'image et déploie. Les autres
   branches ne lancent que le lint et les tests.

L'étape « Deploy to Render » échoue
   **Cause** : secret ``RENDER_DEPLOY_HOOK_URL`` absent ou périmé (le hook a
   été régénéré sur Render).

   **Correction** : recopier le hook (*Settings > Deploy Hook* sur Render)
   dans les secrets GitHub, puis relancer le pipeline (*Re-run jobs*).

La connexion à Docker Hub ou l'étape « Push » échoue (``unauthorized`` ou ``denied``)
   **Cause** : ``DOCKERHUB_TOKEN`` expiré ou révoqué, ou sans le droit
   *Write*.

   **Correction** : créer un nouveau jeton *Read & Write* sur Docker Hub et
   remplacer le secret GitHub.

Documentation
-------------

Le build Read the Docs échoue alors que la page s'affiche en local
   **Cause** : Read the Docs traite chaque avertissement Sphinx comme une
   erreur (``fail_on_warning``).

   **Correction** : reproduire en local avec
   ``sphinx-build -W -b html docs docs/_build/html`` et corriger
   l'avertissement affiché.
