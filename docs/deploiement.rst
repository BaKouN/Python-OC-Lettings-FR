Déploiement et gestion
======================

Fonctionnement
--------------

Le pipeline GitHub Actions (``.github/workflows/ci-cd.yml``) tourne à chaque
push :

1. **Tests**, sur toutes les branches : ``flake8`` puis ``pytest --cov``
   (80 % minimum).
2. **Conteneurisation**, sur ``master`` seulement et si les tests passent :
   construction de l'image, test de fumée (``scripts/smoke_test.sh``), envoi
   sur Docker Hub avec le hash du commit et ``latest`` comme tags.
3. **Déploiement**, sur ``master`` seulement et si l'image est publiée :
   le *deploy hook* Render lance l'image de ce commit.

Render ne redéploie jamais de lui-même : le service est créé depuis une
image, pas depuis le dépôt git.

- Site : https://oc-lettings-bakoon.onrender.com
- Image : https://hub.docker.com/r/bakoon/oc-lettings
- Pipeline : https://github.com/BaKouN/Python-OC-Lettings-FR/actions

Services externes
-----------------

GitHub
   Code source et pipeline (GitHub Actions).

   - **Secrets** : ``DOCKERHUB_USERNAME``, ``DOCKERHUB_TOKEN``,
     ``RENDER_DEPLOY_HOOK_URL`` (*Settings > Secrets and variables >
     Actions*).
   - **En cas de fuite** : remplacer le secret à sa source, puis ici.

Docker Hub
   Registre des images de production, ``bakoon/oc-lettings``.

   - **Secret** : ``DOCKERHUB_TOKEN``, jeton *Read & Write* sans droit de
     suppression.
   - **En cas de fuite** : révoquer le jeton, en créer un autre, le reporter
     dans GitHub.

Render
   Hébergement du site.

   - **Variables** : ``SECRET_KEY``, ``ADMIN_PASSWORD``, ``ALLOWED_HOSTS``,
     ``CSRF_TRUSTED_ORIGINS``, ``SENTRY_DSN``. **Secret** : le *deploy hook*.
   - **En cas de fuite** : *Regenerate hook* et le reporter dans GitHub ; pour
     une variable, la changer puis *Manual Deploy*.

Sentry
   Erreurs et journaux.

   - **Variable** : ``SENTRY_DSN``.
   - **En cas de fuite** : désactiver la clé (*Client Keys*), en créer une
     autre, la reporter dans Render.

Read the Docs
   Publication de cette documentation.

   - **Aucun secret** : reconstruite à chaque push grâce à l'application
     GitHub de Read the Docs.

Cette documentation dit quels services existent et quelles variables ils
utilisent. Les accès, les liens des tableaux de bord et les valeurs des
secrets sont dans le coffre 1Password du projet : demander l'accès à
l'administrateur.

Configuration requise
---------------------

Secrets GitHub (*Settings > Secrets and variables > Actions*) :
``DOCKERHUB_USERNAME``, ``DOCKERHUB_TOKEN`` (jeton *Read & Write*),
``RENDER_DEPLOY_HOOK_URL``.

Variables du service Render : ``SECRET_KEY``, ``ALLOWED_HOSTS``,
``CSRF_TRUSTED_ORIGINS``, ``ADMIN_PASSWORD``, ``SENTRY_DSN``. ``DEBUG`` reste
absent. Le rôle de chacune, et ce qui se passe si elle manque, est détaillé
dans :doc:`installation`. En cas d'échec : :doc:`depannage`.

Mettre en place
---------------

1. Créer un jeton Docker Hub (*Account settings > Personal access tokens*).
2. Publier une première image (Render en a besoin pour créer le service) :
   ``docker buildx build --platform linux/amd64 -t <compte>/oc-lettings:latest --push .``
3. Sur Render : *New > Web Service > Existing Image*, puis les variables
   ci-dessus.
4. Copier le *deploy hook* du service et ajouter les trois secrets GitHub.
5. Remplacer ``IMAGE`` dans ``.github/workflows/ci-cd.yml``.

Mettre en production
--------------------

Fusionner sur ``master`` et pousser. Suivre le déploiement dans l'onglet
*Actions* de GitHub, puis *Events* et *Logs* sur Render.

Revenir en arrière
------------------

Sur Render, *Events* > **Rollback** sur un déploiement précédent : chaque
image est gardée sur Docker Hub sous le hash de son commit.

Surveiller
----------

- Erreurs non gérées : *Issues* dans Sentry.
- Journaux ``INFO`` et plus (dont les 404 sur une location ou un profil) :
  *Explore > Logs* dans Sentry, et *Logs* sur Render.

Administrer
-----------

L'admin de production utilise le compte ``admin`` avec le mot de passe
``ADMIN_PASSWORD`` de Render. Pour le changer : modifier la variable, puis
*Manual Deploy*. Sans cette variable, la connexion admin est désactivée.
