@auth
Feature: Authentication - Log in with existing credentials
  POST /auth/login authenticates a user and returns a JWT token

  Background:
    Given a registered user exists

  @smoke
  Scenario: Login succeeds with valid credentials
    When the user logs in with valid credentials
    Then the response status code should be 200
    And the response field "success" should be true
    And the response should contain a JWT token
    And the response user email should match the registered user

  @negative
  Scenario: Login fails with a wrong password
    When the user logs in with password "wrongPass99"
    Then the response status code should be 400
    And the response field "success" should be false
    And the response field "error" should be "Invalid email or password"

  @negative
  Scenario: Login fails for an unregistered email
    When I log in with an unregistered email
    # Live API returns 400 (not 404 as documented) to avoid leaking which emails exist
    Then the response status code should be 400
    And the response field "success" should be false
    And the response field "error" should be "Invalid email or password"
