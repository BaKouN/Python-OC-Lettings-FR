Démarrage rapide
================

Après l':doc:`installation` :

.. code-block:: bash

   source venv/bin/activate
   python manage.py runserver

Ouvrir http://localhost:8000 : l'accueil mène aux locations et aux profils.
L'administration est sur http://localhost:8000/admin, avec le compte de
démonstration ``admin`` / ``Abc1234!``.

Vérifier le code
----------------

.. code-block:: bash

   flake8              # lint
   pytest --cov        # tests, 80 % de couverture minimum

Construire cette documentation
------------------------------

.. code-block:: bash

   cd docs
   make html           # résultat dans docs/_build/html/index.html

Lancer l'image de production
----------------------------

Sans Python, avec Docker seulement :

.. code-block:: bash

   docker run --pull always --rm -p 8000:8000 --platform linux/amd64 \
     -e SECRET_KEY=local-test -e ALLOWED_HOSTS=localhost \
     -e ADMIN_PASSWORD=<mot-de-passe> bakoon/oc-lettings

Puis ouvrir http://localhost:8000 (``localhost``, seul nom autorisé ici).
