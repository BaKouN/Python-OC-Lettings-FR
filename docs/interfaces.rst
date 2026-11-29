Interfaces de programmation
===========================

Le site n'expose pas d'API JSON : ses interfaces sont des pages HTML, une
commande d'administration et les variables d'environnement
(voir :doc:`installation`).

Routes
------

.. list-table::
   :header-rows: 1
   :widths: 30 25 45

   * - URL
     - Nom
     - Page
   * - ``/``
     - ``index``
     - Accueil
   * - ``/lettings/``
     - ``lettings:index``
     - Liste des locations
   * - ``/lettings/<letting_id>/``
     - ``lettings:letting``
     - Détail d'une location ; 404 si l'identifiant n'existe pas
   * - ``/profiles/``
     - ``profiles:index``
     - Liste des profils
   * - ``/profiles/<username>/``
     - ``profiles:profile``
     - Détail d'un profil ; 404 si le nom n'existe pas
   * - ``/admin/``
     - ``admin:index``
     - Administration Django

Dans le code et les gabarits, utiliser les noms :
``reverse('lettings:letting', args=[1])`` ou
``{% url 'profiles:profile' username %}``.

Vues
----

.. automodule:: oc_lettings_site.views
   :members:

.. automodule:: lettings.views
   :members:

.. automodule:: profiles.views
   :members:

Commande d'administration
-------------------------

``python manage.py set_admin_password`` applique ``ADMIN_PASSWORD`` au compte
``admin``. L'image Docker la lance à chaque démarrage.

.. automodule:: oc_lettings_site.management.commands.set_admin_password
   :members: Command
