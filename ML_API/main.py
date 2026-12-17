from fastapi import FastAPI
from pydantic import BaseModel
import joblib

app = FastAPI()

model = joblib.load("model.joblib")

class Complaint(BaseModel):
    text:str

### Predication Endpoint

@app.post('/complaint')
def predict(data:Complaint):
    
    prediction = model.predict([data.text])[0]

    return {
        'complaint':  data.text,
        'caetgory':   str(prediction)
    }