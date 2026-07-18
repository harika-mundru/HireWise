from flask_mail import Message
from flask import flash
from extensions import mail
from flask import Blueprint, request, render_template, redirect, url_for 
from utils.recommender import get_recommendations 
import joblib 
from .utils import parse_experience, save_results, load_results 
from db_models.application import Application
from db_models import db
from db_models.saved_jobs import SavedJob
from flask import session
from db_models.user_profile import UserProfile
model = joblib.load("models/job_recommendation_model.pkl") 
tfidf_matrix = joblib.load("models/tfidf_matrix.pkl") 
data = joblib.load("models/jobs_data.pkl") 
vectorizer=joblib.load("models/vectorizer.pkl")
 
job_bp = Blueprint('job', __name__) 
@job_bp.route('/') 
def home(): 
    open_modal = request.args.get('open_modal') 
    return render_template("main.html", open_modal=open_modal) 
@job_bp.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")
 
@job_bp.route('/jobs') 
def jobs_home(): 
    return render_template( 
        "index.html", 
        results=[], 
        jobs=[], 
        current_page=1, 
        total_pages=0, 
        filters={   
            "experience": "", 
            "work_type": "", 
            "country": "", 
            "sector": "", 
            "qualification": "" 
        }, 
        result_id=None) 
 
@job_bp.route('/recommend', methods=['POST']) 
def recommend(): 
    skills = request.form.get("skills", "") 
    qualifications = request.form.get("qualification", "") 
    experience = request.form.get("experience", "") 
    user_input = qualifications + skills + experience 
    if not user_input: 
        return render_template( 
            "index.html", 
            results=[], 
            jobs=[], 
            current_page=1, 
            total_pages=0, 
            filters={   
                "experience": "", 
                "work_type": "", 
                "country": "", 
                "sector": "", 
                "qualification": "" 
            }, 
            result_id=None 
        ) 
    recommended_jobs = get_recommendations(user_input,vectorizer, tfidf_matrix, data) 
    print("total recommendations:",len(recommended_jobs))
    print(recommended_jobs.head())
    results = recommended_jobs.to_dict(orient="records")[:50] 
    print(results[0])
    print(results[0].keys())
    for idx, job in enumerate(results): 
        job['job_id'] = idx 
    result_id = save_results(results) 
    return redirect(url_for('job.filter_jobs', id=result_id,)) 
 
@job_bp.route('/filter') 
def filter_jobs(): 
    result_id = request.args.get("id") 
    if not result_id: 
        return render_template( 
            "index.html", 
            results=[], 
            jobs=[], 
            current_page=1, 
            total_pages=0, 
            result_id=None, 
            filters={}  
        ) 
    results = load_results(result_id) 
    for idx, job in enumerate(results): 
        job['job_id'] = idx 
    # Get filter inputs 
    filter_experience = request.args.get("filter_experience", "") 
    filter_work_type = request.args.get("filter_work_type", "").lower() 
    filter_country = request.args.get("filter_country", "").lower() 
    filter_sector = request.args.get("filter_sector", "").lower() 
    qualification = request.args.get("filter_qualification") 
    # Apply filters 
    filtered_results = [] 
    for job in results: 
        job_exp = parse_experience(job.get("Experience", "")) 
        job_work_type = job.get("Work Type", "").lower() 
        job_country = job.get("Country", "").lower() 
        job_sector = job.get("Sector", "").lower() 
 
        if filter_experience: 
            if filter_experience == "10+" and job_exp < 10: 
                continue 
            elif filter_experience != "10+": 
                try: 
                    min_exp, max_exp = map(int, filter_experience.split("-")) 
                    if job_exp < min_exp or job_exp > max_exp: 
 
                        continue 
                except: 
                    continue 
        if filter_work_type and filter_work_type not in job_work_type: 
            continue 
        if filter_country and filter_country not in job_country: 
            continue 
        if filter_sector and filter_sector not in job_sector: 
            continue 
        if qualification and qualification.lower() not in job.get("Qualifications", "").lower(): 
            continue 
        filtered_results.append(job) 
    # Pagination 
    page = request.args.get('page', 1, type=int) 
    per_page = 10 
    total_pages = (len(filtered_results) + per_page - 1) // per_page 
    start = (page - 1) * per_page 
    end = start + per_page 
    jobs_paginated = filtered_results[start:end] 
    print("Filtered Results:",len(filtered_results))
    print("Jobs Paginated:",len(jobs_paginated))
    return render_template( 
        'index.html', 
        results=filtered_results, 
        jobs=jobs_paginated, 
        current_page=page, 
        total_pages=total_pages, 
        result_id=result_id, 
        filters={ 
            "experience": filter_experience, 
            "work_type": filter_work_type, 
            "country": filter_country, 
            "sector": filter_sector, 
            "qualification": qualification 
        }) 
@job_bp.route("/contact", methods=["POST"])
def contact():
    from flask import request, redirect

    name = request.form.get("name")
    email = request.form.get("email")
    subject = request.form.get("subject")
    message = request.form.get("message")

    msg = Message(
        subject=f"HireWise Contact - {subject}",
        sender="officialhirewise@gmail.com",
        recipients=["officialhirewise@gmail.com"]
    )
    msg.body = f"""
Name: {name}
Email: {email}

Message:
{message}
"""

    mail.send(msg)

    return redirect("/")

@job_bp.route("/apply/<int:job_id>")
def apply_job(job_id):

    profile = UserProfile.query.filter_by(
        user_id=session["user_id"]
    ).first()

    if not profile:
        flash("Please complete your profile first.")
        return redirect(url_for("dashboard.dashboard"))

    existing = Application.query.filter_by(
        profile_id=profile.id,
        job_id=job_id
    ).first()

    if existing:
        flash("You have already applied for this job.")
    else:
        application = Application(
            profile_id=profile.id,
            job_id=job_id,
            status="Applied"
        )
        db.session.add(application)
        db.session.commit()
        flash("Application submitted successfully.")

    return redirect(request.referrer or url_for("job.home"))

@job_bp.route("/save/<int:job_id>")
def save_job(job_id):

    profile = UserProfile.query.filter_by(
        user_id=session["user_id"]
    ).first()

    existing = SavedJob.query.filter_by(
        profile_id=profile.id,
        job_id=job_id
    ).first()

    if existing:
        flash("Job already saved.")
    else:
        saved = SavedJob(
            profile_id=profile.id,
            job_id=job_id
        )

        db.session.add(saved)
        db.session.commit()
        flash("Job saved successfully.")

    return redirect(request.referrer or url_for("job.home"))