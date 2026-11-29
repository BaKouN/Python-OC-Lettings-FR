Base de données et modèles
==========================

La base est un fichier SQLite, ``oc-lettings-site.sqlite3``, livré avec des
données de démonstration.

Structure
---------

.. code-block:: text

   lettings_address  1 ──── 1  lettings_letting
   auth_user         1 ──── 1  profiles_profile

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Table
     - Contenu
   * - ``lettings_address``
     - Adresse au format américain : numéro, rue, ville, État, code postal,
       code pays ISO.
   * - ``lettings_letting``
     - Location : titre, et une adresse (clé unique vers
       ``lettings_address``, suppression en cascade).
   * - ``profiles_profile``
     - Profil : ville préférée, et un compte (clé unique vers ``auth_user``,
       suppression en cascade).
   * - ``auth_user``
     - Comptes Django : nom, prénom, e-mail, mot de passe haché.

Modèles
-------

.. automodule:: lettings.models
   :members:

.. automodule:: profiles.models
   :members:
