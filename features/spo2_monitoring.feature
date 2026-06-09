Feature: Patient SpO2 (Blood Oxygen) Monitoring
  As a clinical monitoring system
  I want to evaluate patient blood oxygen saturation
  So that low oxygen levels are caught before becoming life-threatening

  Background:
    Given the patient vitals API is running

  Scenario: Normal SpO2 generates no alert
    Given a patient with ID "P010" is being monitored
    When the SpO2 reading is 98 percent
    Then no alert should be generated

  Scenario: HIGH alert when SpO2 drops below 90 percent
    Given a patient with ID "P011" is being monitored
    When the SpO2 reading is 88 percent
    Then a critical alert should be generated
    And the alert type should be "LOW_SPO2"
    And the alert severity should be "HIGH"

  Scenario: CRITICAL alert when SpO2 drops below 85 percent
    Given a patient with ID "P012" is being monitored
    When the SpO2 reading is 82 percent
    Then a critical alert should be generated
    And the alert type should be "LOW_SPO2"
    And the alert severity should be "CRITICAL"

  Scenario: SpO2 at boundary value of 90 generates no alert
    Given a patient with ID "P013" is being monitored
    When the SpO2 reading is 90 percent
    Then no alert should be generated
