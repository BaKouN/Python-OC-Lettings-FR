Technologies
============

.. list-table::
   :header-rows: 1
   :widths: 30 70

   * - Outil
     - Usage
   * - Python 3.13
     - Langage du site (3.10 minimum).
   * - Django 5.2 (LTS)
     - Framework web : modèles, vues, gabarits, administration.
   * - SQLite
     - Base de données, fichier ``oc-lettings-site.sqlite3``.
   * - HTML, CSS (Bootstrap)
     - Gabarits Django et feuille de style du thème.
   * - Gunicorn
     - Serveur WSGI de production.
   * - WhiteNoise
     - Sert les fichiers statiques en production, avec un nom contenant
       leur empreinte pour la mise en cache.
   * - python-dotenv
     - Charge ``.env`` en développement.
   * - Sentry
     - Remontée des erreurs et des journaux.
   * - pytest, pytest-django, pytest-cov
     - Tests et mesure de couverture.
   * - flake8
     - Lint (PEP 8, lignes de 99 caractères).
   * - Docker, Docker Hub
     - Image de production et registre.
   * - GitHub Actions
     - Pipeline : tests, image, déploiement.
   * - Render
     - Hébergement du site.
   * - Sphinx, Read the Docs
     - Cette documentation.
