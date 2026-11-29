## Résumé

Site web d'Orange County Lettings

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
