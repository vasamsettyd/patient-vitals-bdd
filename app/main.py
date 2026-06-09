from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import random
import time

app = FastAPI(title="Patient Vitals API", version="1.0.0")

# In-memory store for patient vitals
patients: dict = {}

ALERT_THRESHOLDS = {
    "heart_rate": {"low": 40, "high": 120},
    "spo2": {"low": 90},
    "systolic_bp": {"low": 80, "high": 180},
    "diastolic_bp": {"low": 50, "high": 120},
}


class VitalsReading(BaseModel):
    heart_rate: Optional[float] = None
    spo2: Optional[float] = None
    systolic_bp: Optional[float] = None
    diastolic_bp: Optional[float] = None


class PatientVitals(BaseModel):
    patient_id: str
    heart_rate: float
    spo2: float
    systolic_bp: float
    diastolic_bp: float
    timestamp: float
    alerts: list[dict]


def evaluate_alerts(vitals: dict) -> list[dict]:
    alerts = []
    hr = vitals.get("heart_rate")
    spo2 = vitals.get("spo2")
    sbp = vitals.get("systolic_bp")
    dbp = vitals.get("diastolic_bp")

    if hr is not None:
        if hr > ALERT_THRESHOLDS["heart_rate"]["high"]:
            alerts.append({"type": "TACHYCARDIA", "severity": "HIGH", "value": hr})
        elif hr < ALERT_THRESHOLDS["heart_rate"]["low"]:
            alerts.append({"type": "BRADYCARDIA", "severity": "HIGH", "value": hr})

    if spo2 is not None and spo2 < ALERT_THRESHOLDS["spo2"]["low"]:
        severity = "CRITICAL" if spo2 < 85 else "HIGH"
        alerts.append({"type": "LOW_SPO2", "severity": severity, "value": spo2})

    if sbp is not None:
        if sbp > ALERT_THRESHOLDS["systolic_bp"]["high"]:
            alerts.append({"type": "HYPERTENSION", "severity": "HIGH", "value": sbp})
        elif sbp < ALERT_THRESHOLDS["systolic_bp"]["low"]:
            alerts.append({"type": "HYPOTENSION", "severity": "HIGH", "value": sbp})

    if dbp is not None:
        if dbp > ALERT_THRESHOLDS["diastolic_bp"]["high"]:
            alerts.append({"type": "HIGH_DIASTOLIC_BP", "severity": "MEDIUM", "value": dbp})
        elif dbp < ALERT_THRESHOLDS["diastolic_bp"]["low"]:
            alerts.append({"type": "LOW_DIASTOLIC_BP", "severity": "MEDIUM", "value": dbp})

    return alerts


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/patients/{patient_id}/vitals")
def submit_vitals(patient_id: str, reading: VitalsReading):
    vitals = {
        "patient_id": patient_id,
        "heart_rate": reading.heart_rate if reading.heart_rate is not None else random.uniform(60, 100),
        "spo2": reading.spo2 if reading.spo2 is not None else random.uniform(95, 100),
        "systolic_bp": reading.systolic_bp if reading.systolic_bp is not None else random.uniform(110, 130),
        "diastolic_bp": reading.diastolic_bp if reading.diastolic_bp is not None else random.uniform(70, 90),
        "timestamp": time.time(),
    }
    vitals["alerts"] = evaluate_alerts(vitals)
    patients[patient_id] = vitals
    return vitals


@app.get("/patients/{patient_id}/vitals")
def get_vitals(patient_id: str):
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    return patients[patient_id]


@app.get("/patients/{patient_id}/alerts")
def get_alerts(patient_id: str):
    if patient_id not in patients:
        raise HTTPException(status_code=404, detail="Patient not found")
    return {"patient_id": patient_id, "alerts": patients[patient_id]["alerts"]}


@app.delete("/patients/{patient_id}")
def clear_patient(patient_id: str):
    patients.pop(patient_id, None)
    return {"status": "cleared"}
