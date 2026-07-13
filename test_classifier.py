from src.models.classifier import predict_category

sample = """
Python
Machine Learning
SQL
Pandas
NumPy
Data Analysis
"""

print("Prediction:")
print(predict_category(sample))