from fastapi import FastAPI
import pandas as pd

app = FastAPI()

# Load CSV
df = pd.read_csv("data/patient_vitals.csv")

@app.get("/")
def home():
    return {"message": "Patient Vitals API running!"}

@app.get("/vitals")
def get_all_vitals():
    return df.to_dict(orient="records")

@app.get("/vitals/{patient_id}")
def get_vitals_by_patient(patient_id: str):
    data = df[df["patient_id"] == patient_id]
    return data.to_dict(orient="records")

@app.get("/latest")
def get_latest():
    latest = df.sort_values("timestamp", ascending=False).head(5)
    return latest.to_dict(orient="records")
