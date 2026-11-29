Installation
============

Prérequis
---------

- Git
- Python 3.10 à 3.13
- SQLite3 (optionnel, pour consulter la base)
- Docker (optionnel, pour lancer l'image de production)

Installer le projet
-------------------

.. code-block:: bash

   git clone https://github.com/BaKouN/Python-OC-Lettings-FR.git
   cd Python-OC-Lettings-FR
   python -m venv venv
   source venv/bin/activate          # Windows : .\venv\Scripts\Activate.ps1
   pip install -r requirements-dev.txt

``requirements.txt`` contient les dépendances du site ;
``requirements-dev.txt`` y ajoute le lint, les tests et cette documentation.

Configurer l'environnement
--------------------------

Le site lit sa configuration dans des **variables d'environnement** : jamais
de secret dans le code.

D'où viennent les variables
~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Contexte
     - Source
   * - Développement local
     - Le fichier ``.env`` à la racine du projet, lu au démarrage par
       ``manage.py``, ``wsgi.py`` et ``asgi.py``. Il est ignoré par git :
       chaque développeur a le sien.
   * - Tests (``pytest``)
     - Jamais ``.env`` : ``oc_lettings_site/settings_test.py`` fournit une
       ``SECRET_KEY`` de test, Sentry reste coupé.
   * - Docker
     - Les options ``-e NOM=valeur`` de ``docker run``. Le fichier ``.env``
       n'est pas copié dans l'image.
   * - Render
     - *Environment* dans le tableau de bord du service.

Une variable déjà définie dans le terminal (``export LOG_LEVEL=WARNING``)
l'emporte sur la même variable dans ``.env``.

Créer son fichier ``.env``
~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Copier le modèle :

   .. code-block:: bash

      cp .env.example .env

2. Générer une clé secrète et la coller après ``SECRET_KEY=`` :

   .. code-block:: bash

      python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

3. Laisser ``DEBUG=True`` et ``ALLOWED_HOSTS=localhost,127.0.0.1`` tels
   quels pour travailler en local.

Le format est ``NOM=valeur``, une variable par ligne, sans espace autour du
``=`` ni guillemets.

Référence des variables
~~~~~~~~~~~~~~~~~~~~~~~

``SECRET_KEY`` (obligatoire)
   Clé qui signe les sessions et les jetons CSRF. Une clé différente par
   environnement, jamais partagée.

   - **Absente** : aucune commande ne démarre,
     ``ImproperlyConfigured: Set the SECRET_KEY environment variable``.
   - **Changée** : les utilisateurs connectés sont déconnectés.

``DEBUG`` (``True`` en local seulement)
   ``True``, ``1`` ou ``yes`` (sans tenir compte de la casse) active le mode
   développement : pages d'erreur détaillées, fichiers statiques servis
   directement. Toute autre valeur vaut ``False``.

   - **Absente** : mode production. En local, il faut alors renseigner
     ``ALLOWED_HOSTS`` et lancer ``python manage.py collectstatic``
     (voir :doc:`depannage`).
   - **En production**, à ``True`` : les pages d'erreur affichent le code et
     la configuration à n'importe quel visiteur. À ne jamais faire.

``ALLOWED_HOSTS`` (obligatoire hors ``DEBUG``)
   Noms de domaine auxquels le site répond, séparés par des virgules, sans
   ``http://`` ni port : ``localhost,127.0.0.1`` ou
   ``oc-lettings-bakoon.onrender.com``.

   - **Absente**, avec ``DEBUG=True`` : Django accepte ``localhost`` et
     ``127.0.0.1``.
   - **Absente**, sans ``DEBUG`` : ``runserver`` refuse de démarrer.
   - **Nom manquant** : les requêtes vers ce nom reçoivent
     ``400 Bad Request``.

``CSRF_TRUSTED_ORIGINS`` (recommandée en production)
   Origines de confiance pour les formulaires, avec le schéma :
   ``https://oc-lettings-bakoon.onrender.com``.

   - **Absente** : l'admin fonctionne quand même derrière un hébergeur qui
     transmet l'en-tête ``X-Forwarded-Proto`` (c'est le cas de Render).
   - **Utile** si le site est servi sous un autre domaine que celui de la
     requête, ou derrière un proxy qui n'envoie pas cet en-tête : sans elle,
     la connexion admin échoue en ``403 CSRF verification failed``.

``SENTRY_DSN`` (optionnelle)
   Adresse du projet Sentry qui reçoit erreurs et journaux.

   - **Absente** : Sentry est désactivé, sans message. Rien n'est envoyé.
   - **Mal copiée** : le site ne démarre pas,
     ``sentry_sdk.utils.BadDsn``.

``LOG_LEVEL`` (optionnelle, ``INFO`` par défaut)
   Niveau minimal des journaux : ``DEBUG``, ``INFO``, ``WARNING``, ``ERROR``
   ou ``CRITICAL`` (majuscules ou minuscules).

   - **Valeur inconnue** (``verbose``, faute de frappe) : le site ne démarre
     pas, ``ValueError: Unable to configure root logger``.

``ADMIN_PASSWORD`` (image Docker seulement)
   Mot de passe appliqué au compte ``admin`` à chaque démarrage du
   conteneur. En local, sans Docker, il n'est pas lu : le compte de
   démonstration garde ``Abc1234!``.

   - **Absente** : le conteneur démarre, mais la connexion admin par mot de
     passe est désactivée (journal : ``ADMIN_PASSWORD is not set``).
   - **Trop faible** (moins de 8 caractères, trop courant, que des
     chiffres) : le conteneur s'arrête au démarrage avec la raison.
