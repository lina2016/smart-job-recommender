from typing import List, Tuple
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from .models import Job
from . import db

_vectorizer = None
_matrix = None
_job_ids = None
_last_count = -1

def _build():
    global _vectorizer, _matrix, _job_ids, _last_count
    jobs = Job.query.order_by(Job.id).all()
    texts = [j.to_text() for j in jobs]
    _job_ids = [j.id for j in jobs]
    if not texts:
        _vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9, min_df=1)
        _matrix = _vectorizer.fit_transform([''])
        _last_count = 0
        return
    _vectorizer = TfidfVectorizer(stop_words='english', max_df=0.9, min_df=1, ngram_range=(1,2))
    _matrix = _vectorizer.fit_transform(texts)
    _last_count = len(texts)

def _ensure_built():
    global _last_count
    count = db.session.query(Job).count()
    if _vectorizer is None or _matrix is None or _job_ids is None or count != _last_count:
        _build()

def recommend(query: str, topk: int = 10) -> List[Tuple[Job, float]]:
    """Return top-k (Job, score) pairs for a user query."""
    _ensure_built()
    if not query or query.strip() == '':
        # Return recent jobs if no query
        recent = Job.query.order_by(Job.posted_at.desc()).limit(topk).all()
        return [(j, 0.0) for j in recent]
    q_vec = _vectorizer.transform([query])
    sims = cosine_similarity(q_vec, _matrix).flatten()
    # Get top indices
    top_idx = sims.argsort()[-topk:][::-1]
    id_to_job = {j.id: j for j in Job.query.filter(Job.id.in_([_job_ids[i] for i in top_idx])).all()}
    results = [(id_to_job[_job_ids[i]], float(sims[i])) for i in top_idx if _job_ids[i] in id_to_job]
    return results
