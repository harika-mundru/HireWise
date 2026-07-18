import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.neighbors import NearestNeighbors
import os

# Create models folder if it doesn't exist
os.makedirs("models", exist_ok=True)

# Load dataset
df = pd.read_csv("data/naukri_com-job_sample.csv")

# Fill missing values
df = df.fillna("")

# Combine useful columns
df["combined"] = (
    df["jobtitle"].astype(str) + " " +
    df["jobdescription"].astype(str) + " " +
    df["industry"].astype(str) + " " +
    df["education"].astype(str) + " " +
    df["experience"].astype(str)
)

# TF-IDF
vectorizer = TfidfVectorizer(stop_words="english")
tfidf_matrix = vectorizer.fit_transform(df["combined"])

# Train recommendation model
model = NearestNeighbors(metric="cosine", algorithm="brute")
model.fit(tfidf_matrix)

# Save files
joblib.dump(model, "models/job_recommendation_model.pkl")
joblib.dump(vectorizer, "models/vectorizer.pkl")
joblib.dump(tfidf_matrix, "models/tfidf_matrix.pkl")
joblib.dump(df, "models/jobs_data.pkl")

print("✅ All model files generated successfully!")