Feature: Volunteer Hours Tracker

  Scenario: Register a new volunteer
    Given the visitor opens the registration page
    When the visitor submits valid registration details
    Then the volunteer account should be created successfully

  Scenario: Login with valid credentials
    Given a registered volunteer account exists
    When the volunteer logs in with valid credentials
    Then the volunteer should be redirected to the dashboard

  Scenario: Reject an activity with invalid hours
    Given a volunteer is logged in
    When the volunteer submits an activity with zero hours
    Then the activity should be rejected with a validation message

  Scenario: Prevent volunteers from accessing the admin page
    Given a volunteer is logged in
    When the volunteer opens the admin page
    Then access should be redirected to the dashboard

  Scenario: Admin approves a pending activity
    Given an admin and a volunteer with a pending activity exist
    When the admin approves the pending activity
    Then the activity status should become Approved