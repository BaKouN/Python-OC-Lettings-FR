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

.. code-block:: bash

   cp .env.example .env

Puis renseigner ``.env`` (ignoré par git) :

.. list-table::
   :header-rows: 1
   :widths: 25 50 25

   * - Variable
     - Rôle
     - Défaut
   * - ``SECRET_KEY``
     - Clé secrète Django. Obligatoire : sans elle, le site refuse de démarrer.
     - aucun
   * - ``DEBUG``
     - ``True`` en développement.
     - ``False``
   * - ``ALLOWED_HOSTS``
     - Noms d'hôte acceptés, séparés par des virgules.
     - vide
   * - ``CSRF_TRUSTED_ORIGINS``
     - Origines HTTPS de confiance, pour l'admin en production.
     - vide
   * - ``SENTRY_DSN``
     - Projet Sentry. Vide : Sentry désactivé.
     - vide
   * - ``LOG_LEVEL``
     - Niveau minimal des journaux.
     - ``INFO``
   * - ``ADMIN_PASSWORD``
     - Image Docker seulement : mot de passe du compte ``admin``.
     - vide

Pour générer une clé :

.. code-block:: bash

   python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
