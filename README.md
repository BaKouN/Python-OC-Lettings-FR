## Résumé

Site web d'Orange County Lettings

Documentation technique (installation, variables d'environnement, problèmes fréquents, déploiement) : https://oc-lettings-bakoon.readthedocs.io/fr/latest/

## Développement local

### Prérequis

- Compte GitHub avec accès en lecture à ce repository
- Git CLI
- SQLite3 CLI
- Interpréteur Python, version 3.10 à 3.13 (Django 5.2)

Dans le reste de la documentation sur le développement local, il est supposé que la commande `python` de votre OS shell exécute l'interpréteur Python ci-dessus (à moins qu'un environnement virtuel ne soit activé).

### macOS / Linux

#### Cloner le repository

- `cd /path/to/put/project/in`
- `git clone https://github.com/OpenClassrooms-Student-Center/Python-OC-Lettings-FR.git`

#### Créer l'environnement virtuel

- `cd /path/to/Python-OC-Lettings-FR`
- `python -m venv venv`
- `apt-get install python3-venv` (Si l'étape précédente comporte des erreurs avec un paquet non trouvé sur Ubuntu)
- Activer l'environnement `source venv/bin/activate`
- Confirmer que la commande `python` exécute l'interpréteur Python dans l'environnement virtuel
`which python`
- Confirmer que la version de l'interpréteur Python est la version 3.10 ou supérieure `python --version`
- Confirmer que la commande `pip` exécute l'exécutable pip dans l'environnement virtuel, `which pip`
- Pour désactiver l'environnement, `deactivate`

#### Exécuter le site

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pip install --requirement requirements-dev.txt` (dépendances du site, plus les outils de lint et de test)
- `cp .env.example .env`, puis renseigner `SECRET_KEY` dans `.env` (la commande pour en générer une est dans le fichier). Sans `SECRET_KEY`, le site refuse de démarrer ; sans `DEBUG=True`, il tourne en mode production.
- `python manage.py runserver`
- Aller sur `http://localhost:8000` dans un navigateur.
- Confirmer que le site fonctionne et qu'il est possible de naviguer (vous devriez voir plusieurs profils et locations).

#### Linting

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `flake8`

#### Tests unitaires

- `cd /path/to/Python-OC-Lettings-FR`
- `source venv/bin/activate`
- `pytest`
- Couverture (80 % minimum, tests et migrations exclus) : `pytest --cov`

#### Base de données

- `cd /path/to/Python-OC-Lettings-FR`
- Ouvrir une session shell `sqlite3`
- Se connecter à la base de données `.open oc-lettings-site.sqlite3`
- Afficher les tables dans la base de données `.tables`
- Afficher les colonnes dans le tableau des profils, `pragma table_info(profiles_profile);`
- Lancer une requête sur la table des profils, `select user_id, favorite_city from
  profiles_profile where favorite_city like 'B%';`
- `.quit` pour quitter

#### Panel d'administration

- Aller sur `http://localhost:8000/admin`
- Connectez-vous avec l'utilisateur `admin`, mot de passe `Abc1234!`

### Windows

Utilisation de PowerShell, comme ci-dessus sauf :

- Pour activer l'environnement virtuel, `.\venv\Scripts\Activate.ps1` 
- Remplacer `which <my-command>` par `(Get-Command <my-command>).Path`

## Surveillance (Sentry) et journalisation

Les erreurs non gérées remontent dans Sentry comme *issues*, et les journaux de niveau `INFO` et plus comme *logs*. Sans DSN, Sentry reste désactivé : les tests et la CI n'envoient rien.

### Configuration

1. Créer un projet Django sur [sentry.io](https://sentry.io) et copier son DSN (*Settings > Projects > <projet> > Client Keys*).
2. En local : `cp .env.example .env`, puis renseigner `SENTRY_DSN` dans `.env` (fichier ignoré par git). `manage.py`, `wsgi.py` et `asgi.py` le chargent au démarrage.
3. En production : définir `SENTRY_DSN` comme variable d'environnement chez l'hébergeur.

| Variable | Rôle | Défaut |
|---|---|---|
| `SENTRY_DSN` | Projet Sentry qui reçoit les erreurs et les journaux | vide (Sentry désactivé) |
| `LOG_LEVEL` | Niveau minimal des journaux (console et Sentry) | `INFO` |

### Ce qui est journalisé

- `ERROR` : toute exception non gérée (page 500), capturée automatiquement par l'intégration Django.
- `WARNING` : une location ou un profil demandé qui n'existe pas (page 404), avec l'identifiant demandé.
- Les pages servies normalement ne sont pas journalisées.

### Vérifier

`python manage.py runserver`, puis ouvrir `http://localhost:8000/lettings/999/` : le journal `Letting not found: letting_id=999` apparaît dans la console et dans *Explore > Logs* sur Sentry.

## Déploiement

### Vue d'ensemble

Le pipeline GitHub Actions (`.github/workflows/ci-cd.yml`) tourne à chaque push et à chaque pull request :

1. **Tests** (toutes les branches) : `flake8`, puis `pytest --cov` avec 80 % de couverture minimum.
2. **Conteneurisation** (`master` seulement, si les tests passent) : construction de l'image Docker, test de fumée de l'image (`scripts/smoke_test.sh` : pages, 404, fichiers statiques, connexion admin), puis envoi sur Docker Hub avec deux tags, le hash du commit et `latest`.
3. **Déploiement** (`master` seulement, si l'image est publiée) : appel du *deploy hook* Render avec l'image de ce commit.

Un échec à une étape arrête les suivantes : une branche ne déploie jamais, et un code qui ne passe pas les tests ne produit pas d'image.

Render ne redéploie jamais de lui-même : le service est créé depuis une image Docker, pas depuis le dépôt git, donc seul le pipeline (ou un déploiement manuel) le met à jour.

- Site : https://oc-lettings-bakoon.onrender.com
- Image : https://hub.docker.com/r/bakoon/oc-lettings
- Pipeline : https://github.com/BaKouN/Python-OC-Lettings-FR/actions

### Services externes et accès

GitHub, Docker Hub, Render, Sentry et Read the Docs : rôle de chacun et variables utilisées dans la [documentation](https://oc-lettings-bakoon.readthedocs.io/fr/latest/deploiement.html#services-externes). Pour les accès aux comptes et les valeurs des secrets, demander l'accès au coffre 1Password du projet à l'administrateur.

### Configuration requise

Secrets du dépôt GitHub (*Settings > Secrets and variables > Actions*) :

| Secret | Rôle |
|---|---|
| `DOCKERHUB_USERNAME` | Compte Docker Hub qui reçoit l'image |
| `DOCKERHUB_TOKEN` | Jeton d'accès Docker Hub, droits *Read & Write* |
| `RENDER_DEPLOY_HOOK_URL` | Deploy hook du service Render (*Settings > Deploy Hook*) |

Variables d'environnement du service Render :

| Variable | Rôle |
|---|---|
| `SECRET_KEY` | Clé secrète Django, propre à la production |
| `ALLOWED_HOSTS` | Nom de domaine du service, par exemple `oc-lettings-bakoon.onrender.com` |
| `CSRF_TRUSTED_ORIGINS` | Même domaine avec `https://`. Filet de sécurité pour l'admin : Render transmet `X-Forwarded-Proto`, mais un autre domaine ou un autre proxy en aurait besoin |
| `ADMIN_PASSWORD` | Mot de passe appliqué au compte `admin` au démarrage ; sans lui, la connexion admin est désactivée |
| `SENTRY_DSN` | Projet Sentry (optionnel) |

`DEBUG` reste absent : le site tourne alors en mode production.

### Déployer pour la première fois

1. Créer un jeton sur Docker Hub (*Account settings > Personal access tokens*, droits *Read & Write*).
2. Construire et publier une première image (Render a besoin d'une image existante pour créer le service). Depuis un Mac Apple Silicon, préciser la plateforme :
   `docker buildx build --platform linux/amd64 -t <compte>/oc-lettings:latest --push .`
3. Sur Render : *New > Web Service > Existing Image*, `docker.io/<compte>/oc-lettings:latest`, puis renseigner les variables d'environnement ci-dessus.
4. Copier le deploy hook du service, puis ajouter les trois secrets GitHub.
5. Remplacer `IMAGE` dans `.github/workflows/ci-cd.yml` par `<compte>/oc-lettings`.

Ensuite, chaque merge sur `master` déploie automatiquement. Pour suivre un déploiement : onglet *Actions* sur GitHub, puis *Events* et *Logs* sur Render.

### Lancer l'image de production en local

Une seule commande récupère la dernière image et la lance :

```bash
docker run --pull always --rm -p 8000:8000 --platform linux/amd64 -e SECRET_KEY=local-test -e ALLOWED_HOSTS=localhost -e ADMIN_PASSWORD=<mot-de-passe> bakoon/oc-lettings
```

Puis ouvrir `http://localhost:8000` : `localhost` et non `127.0.0.1`, seul nom autorisé par `ALLOWED_HOSTS`. L'admin fonctionne en HTTP sur `localhost` seulement, car les cookies de session sont réservés au HTTPS et les navigateurs traitent `localhost` comme sûr.
