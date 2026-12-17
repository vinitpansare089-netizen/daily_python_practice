from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
import joblib

X = [
    "No water in hostel",
    "Water supply stopped",
    "Electricity is not working",
    "Power cut in classroom",
    "Classroom is dirty",
    "Garbage is not collected"
]

y = [
    "Water", "Water",
    "Electricity", "Electricity",
    "Cleanliness", "Cleanliness"
]

model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression())
])

model.fit(X, y)

joblib.dump(model, "model.joblib")