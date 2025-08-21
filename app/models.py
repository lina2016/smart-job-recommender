from datetime import datetime
from . import db

class Job(db.Model):
    __tablename__ = 'jobs'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    company = db.Column(db.String(200), nullable=False)
    location = db.Column(db.String(200), nullable=False)
    tags = db.Column(db.String(400), nullable=True)
    description = db.Column(db.Text, nullable=False)
    posted_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_text(self):
        parts = [self.title or '', self.company or '', self.location or '', self.tags or '', self.description or '']
        return ' '.join(parts)

    def __repr__(self):
        return f"<Job {self.title} @ {self.company}>"
