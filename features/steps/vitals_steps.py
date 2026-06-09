import requests
from behave import given, when, then

BASE_URL = "http://localhost:8000"


@given("the patient vitals API is running")
def step_api_running(context):
    response = requests.get(f"{BASE_URL}/health")
    assert response.status_code == 200, "API is not running"


@given('a patient with ID "{patient_id}" is being monitored')
def step_patient_monitored(context, patient_id):
    context.patient_id = patient_id
    # Clear any prior state for this patient
    requests.delete(f"{BASE_URL}/patients/{patient_id}")


@when("the heart rate reading is {bpm:g} bpm")
def step_submit_heart_rate(context, bpm):
    payload = {"heart_rate": bpm}
    response = requests.post(
        f"{BASE_URL}/patients/{context.patient_id}/vitals", json=payload
    )
    assert response.status_code == 200
    context.response = response
    context.vitals = response.json()


@when("the SpO2 reading is {pct:g} percent")
def step_submit_spo2(context, pct):
    payload = {"spo2": pct}
    response = requests.post(
        f"{BASE_URL}/patients/{context.patient_id}/vitals", json=payload
    )
    assert response.status_code == 200
    context.response = response
    context.vitals = response.json()


@when("the blood pressure reading is {systolic:g} over {diastolic:g} mmHg")
def step_submit_bp(context, systolic, diastolic):
    payload = {"systolic_bp": systolic, "diastolic_bp": diastolic}
    response = requests.post(
        f"{BASE_URL}/patients/{context.patient_id}/vitals", json=payload
    )
    assert response.status_code == 200
    context.response = response
    context.vitals = response.json()


@when(
    "the patient submits vitals with heart rate {hr:g} bpm, SpO2 {spo2:g} percent, "
    "systolic BP {sbp:g}, diastolic BP {dbp:g}"
)
def step_submit_full_vitals(context, hr, spo2, sbp, dbp):
    payload = {
        "heart_rate": hr,
        "spo2": spo2,
        "systolic_bp": sbp,
        "diastolic_bp": dbp,
    }
    response = requests.post(
        f"{BASE_URL}/patients/{context.patient_id}/vitals", json=payload
    )
    assert response.status_code == 200
    context.response = response
    context.vitals = response.json()


@when('vitals are requested for patient "{patient_id}"')
def step_request_unknown_patient(context, patient_id):
    context.response = requests.get(f"{BASE_URL}/patients/{patient_id}/vitals")


@then("a critical alert should be generated")
def step_alert_generated(context):
    alerts = context.vitals.get("alerts", [])
    assert len(alerts) > 0, f"Expected alerts but got none. Vitals: {context.vitals}"


@then("no alert should be generated")
def step_no_alert(context):
    alerts = context.vitals.get("alerts", [])
    assert len(alerts) == 0, f"Expected no alerts but got: {alerts}"


@then('the alert type should be "{alert_type}"')
def step_alert_type(context, alert_type):
    alerts = context.vitals.get("alerts", [])
    types = [a["type"] for a in alerts]
    assert alert_type in types, f"Expected alert type '{alert_type}' in {types}"


@then('the alert severity should be "{severity}"')
def step_alert_severity(context, severity):
    alerts = context.vitals.get("alerts", [])
    severities = [a["severity"] for a in alerts]
    assert severity in severities, f"Expected severity '{severity}' in {severities}"


@then("multiple alerts should be generated")
def step_multiple_alerts(context):
    alerts = context.vitals.get("alerts", [])
    assert len(alerts) > 1, f"Expected multiple alerts but got: {alerts}"


@then('an alert of type "{alert_type}" should be present')
def step_specific_alert_type(context, alert_type):
    alerts = context.vitals.get("alerts", [])
    types = [a["type"] for a in alerts]
    assert alert_type in types, f"Expected '{alert_type}' in alert types {types}"


@then("the response status should be {status_code:d}")
def step_response_status(context, status_code):
    assert context.response.status_code == status_code, (
        f"Expected {status_code}, got {context.response.status_code}"
    )


@then('the stored vitals for "{patient_id}" should include a heart rate of {bpm:g} bpm')
def step_verify_stored_vitals(context, patient_id, bpm):
    response = requests.get(f"{BASE_URL}/patients/{patient_id}/vitals")
    assert response.status_code == 200
    stored = response.json()
    assert stored["heart_rate"] == bpm, (
        f"Expected heart rate {bpm}, got {stored['heart_rate']}"
    )
