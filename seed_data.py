import csv, os
from datetime import datetime, timedelta
from app import create_app, db
from app.models import Job


def seed_from_csv(path='data/jobs_large.csv'):
    with open(path, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    # wipe existing
    Job.query.delete()
    db.session.commit()

    base_date = datetime.now()
    for i, r in enumerate(rows):
        j = Job(
            title=r['title'],
            company=r['company'],
            location=r['location'],
            tags=r.get('tags',''),
            description=r['description'],
            posted_at=base_date - timedelta(days=i)
        )
        db.session.add(j)
    db.session.commit()
    print(f"Seeded {len(rows)} jobs.")

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        seed_from_csv()
