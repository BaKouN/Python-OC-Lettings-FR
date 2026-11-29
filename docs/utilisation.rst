Guide d'utilisation
===================

Consulter les locations
-----------------------

1. Sur l'accueil, cliquer sur **Lettings**.
2. Cliquer sur une location pour voir son adresse.

Consulter un profil
-------------------

1. Sur l'accueil, cliquer sur **Profiles**.
2. Cliquer sur un nom pour voir son e-mail et sa ville préférée.

Ajouter une location
--------------------

1. Se connecter sur ``/admin/``.
2. **Addresses** > **Add address** : saisir l'adresse, enregistrer.
3. **Lettings** > **Add letting** : saisir le titre, choisir l'adresse,
   enregistrer.

La location apparaît aussitôt sur ``/lettings/``. Une adresse ne sert qu'à une
location.

Ajouter un profil
-----------------

1. **Users** > **Add user** : créer le compte (nom, mot de passe), puis
   renseigner prénom, nom et e-mail.
2. **Profiles** > **Add profile** : choisir ce compte, saisir la ville
   préférée.

Supprimer un compte supprime aussi son profil.

Lien vers une page qui n'existe pas
-----------------------------------

Une location ou un profil inconnu affiche la page 404 du site, et un
avertissement est journalisé (visible dans Sentry). Une erreur serveur affiche
la page 500 et remonte dans Sentry comme *issue*.
