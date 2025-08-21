# Smart Job Recommendation Web App

A Flask web application with a **MySQL** backend and a **TF-IDF + cosine similarity** ML model that recommends jobs based on user-entered skills and preferences.

## Features
- Flask web UI with search and recommendations
- MySQL database using SQLAlchemy (with optional SQLite fallback for quick testing)
- Simple ML recommender (TF-IDF + cosine similarity) over job descriptions/tags
- Seed script with sample Bay Area jobs
- Clean, readable code structure

## Project Structure
```
smart-job-recommender/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── routes.py
│   ├── recommender.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── jobs.html
│   │   └── recommend.html
│   └── static/
│       └── style.css
├── data/
│   └── jobs.csv
├── seed_data.py
├── wsgi.py
├── requirements.txt
├── .env.example
└── README.md
```
## Quick Start (Local Dev)

1. **Create and fill `.env`**:
   ```bash
   cp .env.example .env
   # edit DATABASE_URL to your MySQL credentials, e.g.:
   # DATABASE_URL=mysql+pymysql://root:password@localhost:3306/jobsdb
   ```

2. **Create MySQL database** (once):  
   ```sql
   CREATE DATABASE jobsdb CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   ```

3. **Create virtual env & install deps**:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

4. **Seed sample data**:
   ```bash
   python seed_data.py
   ```

5. **Run the app**:
   ```bash
   flask --app wsgi run --debug
   # App at http://127.0.0.1:5000
   ```

## Docker (optional)
Create a `jobsdb` MySQL instance and run the app container that uses `DATABASE_URL`:
```bash
docker run -d --name jobsdb -e MYSQL_ROOT_PASSWORD=password -e MYSQL_DATABASE=jobsdb -p 3306:3306 mysql:8
# then set DATABASE_URL=mysql+pymysql://root:password@host.docker.internal:3306/jobsdb in .env
docker build -t smart-job-recommender .
docker run --env-file .env -p 5000:5000 smart-job-recommender
```

## How the Recommender Works
- Builds a text corpus from each job: `title + company + location + tags + description`
- Uses `TfidfVectorizer` to transform text into vectors
- Computes cosine similarity between user query and all jobs
- Returns the top-K jobs by similarity score

## Notes
- For production use, consider persisting the fitted vectorizer and matrix, and add authentication + user profiles.
- This demo intentionally keeps things simple to showcase **Flask + MySQL + ML integration**.
