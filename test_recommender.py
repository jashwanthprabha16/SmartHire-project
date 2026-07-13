from src.models.recommender import recommend_jobs

sample = """
Python
Machine Learning
SQL
Pandas
NumPy
Data Analysis
"""

jobs = recommend_jobs(sample)

print(jobs.head())