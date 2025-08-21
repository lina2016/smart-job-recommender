from flask import Blueprint, render_template, request
from .models import Job
from . import db
from .recommender import recommend

main_bp = Blueprint('main', __name__)

@main_bp.get('/')
def index():
    return render_template('index.html')

@main_bp.get('/jobs')
def jobs():
    q = request.args.get('q', '', type=str)
    loc = request.args.get('location', '', type=str)
    query = Job.query
    if q:
        like = f"%{q}%"
        query = query.filter((Job.title.ilike(like)) | (Job.description.ilike(like)) | (Job.tags.ilike(like)))
    if loc:
        query = query.filter(Job.location.ilike(f"%{loc}%"))
    items = query.order_by(Job.posted_at.desc()).limit(100).all()
    return render_template('jobs.html', jobs=items, q=q, location=loc)

@main_bp.get('/recommend')
def recommend_view():
    skills = request.args.get('skills', '', type=str)
    desired = request.args.get('desired_title', '', type=str)
    loc = request.args.get('location', '', type=str)

    # Build query text
    query_text = ' '.join(p for p in [skills, desired, loc] if p)
    recs = recommend(query_text, topk=10)
    return render_template('recommend.html', recs=recs, skills=skills, desired=desired, location=loc)
