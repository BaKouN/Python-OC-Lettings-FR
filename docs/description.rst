Description du projet
=====================

Orange County Lettings loue des biens immobiliers. Son site public présente :

- la liste des locations et le détail de chacune (titre, adresse) ;
- la liste des profils utilisateurs et le détail de chacun (nom, e-mail, ville
  préférée) ;
- une interface d'administration pour gérer ces données.

Le code est découpé en trois applications Django :

``oc_lettings_site``
   Le projet : réglages, routes racines, page d'accueil, pages d'erreur 404
   et 500, commande ``set_admin_password``.

``lettings``
   Les locations et leurs adresses.

``profiles``
   Les profils, rattachés aux comptes utilisateurs de Django.

Chaque application possède ses modèles, vues, routes, gabarits et tests.

Le site est livré en image Docker, testé et déployé par un pipeline GitHub
Actions, surveillé par Sentry.
