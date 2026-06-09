# Patient Vitals BDD Test Framework

A simulated real-time patient monitoring API with a full BDD test suite built using **Python + FastAPI + Behave (Gherkin)**, integrated with an **Azure DevOps CI/CD pipeline**.

## Project Structure

```
patient-vitals-bdd/
├── app/
│   └── main.py                        # FastAPI vitals API
├── features/
│   ├── heart_rate_monitoring.feature  # 5 heart rate scenarios
│   ├── spo2_monitoring.feature        # 4 blood oxygen scenarios
│   ├── blood_pressure_monitoring.feature  # 4 blood pressure scenarios
│   ├── multi_vitals_monitoring.feature    # 3 compound/integration scenarios
│   ├── environment.py                 # Server lifecycle hooks (before_all/after_all)
│   └── steps/
│       └── vitals_steps.py            # All Gherkin step definitions
├── reports/                           # Generated test output (JUnit XML)
├── azure-pipelines.yml                # Azure DevOps CI pipeline
├── behave.ini                         # Behave config
└── requirements.txt
```

## Tech Stack

| Component | Tool |
|---|---|
| Simulated API | Python + FastAPI |
| BDD Framework | Behave (Gherkin/Cucumber-style) |
| CI/CD | Azure DevOps |
| Version Control | GitHub |
| Cloud Deploy | Azure App Service (free tier) |

## Clinical Alert Thresholds

| Vital | Threshold | Alert Type | Severity |
|---|---|---|---|
| Heart Rate | > 120 bpm | TACHYCARDIA | HIGH |
| Heart Rate | < 40 bpm | BRADYCARDIA | HIGH |
| SpO2 | < 90% | LOW_SPO2 | HIGH |
| SpO2 | < 85% | LOW_SPO2 | CRITICAL |
| Systolic BP | > 180 mmHg | HYPERTENSION | HIGH |
| Systolic BP | < 80 mmHg | HYPOTENSION | HIGH |
| Diastolic BP | > 120 mmHg | HIGH_DIASTOLIC_BP | MEDIUM |
| Diastolic BP | < 50 mmHg | LOW_DIASTOLIC_BP | MEDIUM |

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run BDD test suite (starts and stops the API automatically)
behave

# Run with JUnit XML output (for CI)
behave --junit --junit-directory reports/junit
```

## Sample Gherkin Scenario

```gherkin
Feature: Patient Heart Rate Monitoring

  Scenario: Critical alert triggered when heart rate exceeds high threshold
    Given a patient with ID "P001" is being monitored
    When the heart rate reading is 130 bpm
    Then a critical alert should be generated
    And the alert type should be "TACHYCARDIA"
    And the alert severity should be "HIGH"
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/patients/{id}/vitals` | Submit vitals reading |
| GET | `/patients/{id}/vitals` | Retrieve latest vitals |
| GET | `/patients/{id}/alerts` | Get active alerts |
| DELETE | `/patients/{id}` | Clear patient data |

## Azure DevOps Pipeline

The `azure-pipelines.yml` pipeline:
1. Triggers on every push to `main`
2. Installs dependencies
3. Runs the full Behave BDD suite
4. Publishes JUnit test results to the pipeline dashboard
5. **Fails the build** if any scenario fails (CI gate)

## Test Results

```
4 features passed, 0 failed, 0 skipped
16 scenarios passed, 0 failed, 0 skipped
82 steps passed, 0 failed, 0 skipped
```
