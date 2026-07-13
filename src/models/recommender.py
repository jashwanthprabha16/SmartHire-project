import pandas as pd
import joblib

from sklearn.metrics.pairwise import cosine_similarity

# Load job dataset
job_df = pd.read_csv("data/processed/job_corpus.csv")

# Fill missing values
job_df["title"] = job_df["title"].fillna("")
job_df["job-description"] = job_df["job-description"].fillna("")
job_df["skills"] = job_df["skills"].fillna("")

# Create combined text
job_df["combined_text"] = (
    job_df["title"] + " " +
    job_df["job-description"] + " " +
    job_df["skills"]
)

# Load vectorizer
vectorizer = joblib.load("models/job_vectorizer.pkl")

# Vectorize all jobs
job_vectors = vectorizer.transform(job_df["combined_text"])


def recommend_jobs(resume_text, top_n=10):

    resume_vector = vectorizer.transform([resume_text])

    similarity = cosine_similarity(
        resume_vector,
        job_vectors
    ).flatten()

    top_indices = similarity.argsort()[-top_n:][::-1]

    recommendations = job_df.iloc[top_indices].copy()

    recommendations["Match Score"] = (
        similarity[top_indices] * 100
    )

    return recommendations[
        [
            "title",
            "company",
            "location",
            "experience",
            "salary",
            "Match Score"
        ]
    ]