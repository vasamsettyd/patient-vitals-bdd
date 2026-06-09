Feature: Multi-Vital Patient Monitoring
  As a clinical monitoring system
  I want to detect simultaneous abnormal readings across multiple vital signs
  So that compound critical conditions are not missed

  Background:
    Given the patient vitals API is running

  Scenario: Multiple alerts generated for compound critical condition
    Given a patient with ID "P030" is being monitored
    When the patient submits vitals with heart rate 140 bpm, SpO2 83 percent, systolic BP 185, diastolic BP 95
    Then multiple alerts should be generated
    And an alert of type "TACHYCARDIA" should be present
    And an alert of type "LOW_SPO2" should be present
    And an alert of type "HYPERTENSION" should be present

  Scenario: API returns 404 for unknown patient
    Given the patient vitals API is running
    When vitals are requested for patient "UNKNOWN_999"
    Then the response status should be 404

  Scenario: Patient vitals can be retrieved after submission
    Given a patient with ID "P031" is being monitored
    When the heart rate reading is 80 bpm
    Then the stored vitals for "P031" should include a heart rate of 80 bpm
