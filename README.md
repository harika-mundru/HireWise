# HireWise – AI-Powered Job Recommendation Platform

HireWise is an AI-powered job recommendation system developed using Flask, Machine Learning, and NLP. It helps job seekers discover personalized job opportunities based on their skills, interests, and qualifications. The platform provides an easy-to-use interface for searching jobs, managing profiles, uploading resumes, and receiving intelligent job recommendations.

## Features

- User Registration and Login
- Secure Authentication
- User Dashboard
- Profile Management
- Resume Upload
- AI-Based Job Recommendation
- Job Search and Filtering
- Apply for Jobs
- Save Jobs
- Contact Form
- Responsive User Interface

## Tech Stack

### Frontend
- HTML5
- CSS3
- Bootstrap 5
- JavaScript

### Backend
- Python
- Flask

### Machine Learning
- Scikit-learn
- TF-IDF Vectorizer
- Cosine Similarity
- Natural Language Processing (NLP)

### Database
- SQLite

### Libraries Used
- Flask
- Pandas
- NumPy
- Scikit-learn
- Pickle
- Werkzeug


## Project Structure

```
HireWise/
│── backend/
│── frontend/
│── static/
│── templates/
│── models/
│── data/
│── app.py
│── requirements.txt
│── README.md
```

---

## How It Works

1. User creates an account or logs in.
2. User updates profile and uploads resume.
3. User enters skills or interests.
4. The AI model processes the input using NLP.
5. TF-IDF vectorization converts text into numerical features.
6. Cosine Similarity matches user skills with job descriptions.
7. The system recommends the most relevant jobs.
8. Users can save or apply for jobs directly.


## Machine Learning Workflow

- Data Collection
- Data Cleaning
- Text Preprocessing
- TF-IDF Feature Extraction
- Cosine Similarity Calculation
- Job Recommendation Generation

## Dataset

The project uses a job dataset containing:
- Job Title
- Skills
- Company
- Location
- Experience
- Job Description


## Installation

Clone the repository:

bash
git clone https://github.com/harika-mundru/HireWise.git


Move into the project directory:

bash
cd HireWise


Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

## Future Enhancements

- Resume Parsing
- Email Notifications
- Company Dashboard
- Admin Panel
- Advanced AI Recommendations
- Interview Preparation Module

---

## Author

**Harika Mundru**

B.Tech Computer Science and Engineering

RGUKT Ongole

GitHub: https://github.com/harika-mundru

---

## License

This project is developed for educational and academic purposes.

---

## Acknowledgements

- Flask
- Scikit-learn
- Bootstrap
- Python
- Open Source Community

---

⭐ If you found this project useful, consider giving it a Star on GitHub.
