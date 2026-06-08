# Fitness Agent

Livrable 1 : socle Railway + FastAPI.

## Installation locale

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

## URLs locales

- http://127.0.0.1:8000/
- http://127.0.0.1:8000/health
- http://127.0.0.1:8000/app

## Déploiement Railway

1. Pousser ce repo sur GitHub.
2. Créer un projet Railway depuis le repo.
3. Ajouter les variables :
   - `APP_NAME=fitness-agent`
   - `APP_ENV=production`
   - `APP_VERSION=0.1.0`
4. Déployer.

## Validation

Le livrable est validé si :
- `/health` retourne HTTP 200
- `/` retourne `status=running`
- `/app` affiche la page HTML
