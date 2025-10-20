# InternFinder

A small demo web service to help university students find internship opportunities matching their technical skills.

This repo contains:
- backend/: FastAPI backend (Python) with endpoints to create users, add internships, and get recommendations.
- frontend/: Minimal React (Vite) app to interact with the backend.

## Quick start (Windows PowerShell)

1) Backend - create virtualenv and install dependencies

```powershell
cd backend
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Database options
1) PostgreSQL (recommended)

Install PostgreSQL (e.g., from https://www.postgresql.org/download/) and create a database and user. Example (psql):

```sql
CREATE DATABASE internfinder;
CREATE USER internuser WITH PASSWORD 'strongpassword';
GRANT ALL PRIVILEGES ON DATABASE internfinder TO internuser;
```

Then set the `DATABASE_URL` environment variable in PowerShell before running the backend. Example:

```powershell
$env:DATABASE_URL = 'postgresql://internuser:strongpassword@localhost:5432/internfinder'
# now run the backend (same virtualenv as below)
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

2) SQLite (fallback, quick local dev)

If you don't set `DATABASE_URL`, the app will create/use a local SQLite file `internfinder.db` in the `backend/` folder.

Run the backend (after installing dependencies):

```powershell
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

2) Frontend - install and run

```powershell
cd frontend
npm install
npm run dev
```

Open the frontend at http://localhost:3000 (Vite default)

## API
- POST /users -> register user with JSON { name: str, skills: [str] }
- POST /internships -> add an internship { title, description, tags: [str] }
- GET /recommendations/{user_id} -> returns top 3 internships for the user
- GET /seed -> convenience endpoint to add sample internships

## Matching logic
We use scikit-learn's TF-IDF vectorizer + cosine similarity.
- Each internship is represented by the concatenation of its title, description, and tags.
- The user's skill list is joined into a single text document.
- We fit TF-IDF on the internships (plus the user text) and compute cosine similarity between the user vector and each internship vector.
- Top 3 internships with highest similarity are returned (score in 0..1).

This is fast, lightweight, and easy to run locally. For higher-quality semantic matching, replacing TF-IDF with sentence-transformers (BERT) or spaCy vectors is straightforward.

## Architecture (simple ascii)

Client (React frontend)
  ⇅ HTTP
FastAPI backend
  ⇅ SQLAlchemy
SQLite database (internfinder.db)

Flow: User creates account -> internships present in DB -> GET /recommendations/{user_id} computes TF-IDF similarity and returns best matches.

## Next steps / improvements
- Add user authentication
- Improve frontend UX and add list of internships and users
- Replace TF-IDF with sentence-transformers for semantic matching
- Add unit tests

