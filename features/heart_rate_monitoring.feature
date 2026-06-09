Feature: Patient Heart Rate Monitoring
  As a clinical monitoring system
  I want to evaluate patient heart rate readings
  So that alerts are triggered when values exceed safe thresholds

  Background:
    Given the patient vitals API is running

  Scenario: Critical alert triggered when heart rate exceeds high threshold
    Given a patient with ID "P001" is being monitored
    When the heart rate reading is 130 bpm
    Then a critical alert should be generated
    And the alert type should be "TACHYCARDIA"
    And the alert severity should be "HIGH"

  Scenario: Normal heart rate generates no alert
    Given a patient with ID "P002" is being monitored
    When the heart rate reading is 72 bpm
    Then no alert should be generated

  Scenario: Alert triggered when heart rate falls below critical threshold
    Given a patient with ID "P003" is being monitored
    When the heart rate reading is 35 bpm
    Then a critical alert should be generated
    And the alert type should be "BRADYCARDIA"
    And the alert severity should be "HIGH"

  Scenario: Heart rate at upper boundary does not trigger alert
    Given a patient with ID "P004" is being monitored
    When the heart rate reading is 120 bpm
    Then no alert should be generated

  Scenario: Heart rate just above upper boundary triggers alert
    Given a patient with ID "P005" is being monitored
    When the heart rate reading is 121 bpm
    Then a critical alert should be generated
    And the alert severity should be "HIGH"
