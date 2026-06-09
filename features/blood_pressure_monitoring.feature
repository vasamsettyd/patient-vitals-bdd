Feature: Patient Blood Pressure Monitoring
  As a clinical monitoring system
  I want to evaluate patient blood pressure readings
  So that dangerous hypertensive or hypotensive states are detected immediately

  Background:
    Given the patient vitals API is running

  Scenario: Normal blood pressure generates no alert
    Given a patient with ID "P020" is being monitored
    When the blood pressure reading is 120 over 80 mmHg
    Then no alert should be generated

  Scenario: Hypertensive crisis triggers HIGH alert
    Given a patient with ID "P021" is being monitored
    When the blood pressure reading is 190 over 100 mmHg
    Then a critical alert should be generated
    And the alert type should be "HYPERTENSION"
    And the alert severity should be "HIGH"

  Scenario: Hypotension triggers HIGH alert
    Given a patient with ID "P022" is being monitored
    When the blood pressure reading is 75 over 48 mmHg
    Then a critical alert should be generated
    And the alert type should be "HYPOTENSION"
    And the alert severity should be "HIGH"

  Scenario: Elevated diastolic blood pressure triggers MEDIUM alert
    Given a patient with ID "P023" is being monitored
    When the blood pressure reading is 130 over 125 mmHg
    Then a critical alert should be generated
    And the alert type should be "HIGH_DIASTOLIC_BP"
    And the alert severity should be "MEDIUM"
