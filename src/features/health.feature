@health @smoke
Feature: Health - API health check
  As a consumer of EventHub API
  I want to verify the service is up
  So that I know dependent tests can run

  Scenario: Health endpoint reports the API and database are up
    When I send a GET request to "/health"
    Then the response status code should be 200
    And the response field "status" should be "ok"
    And the response field "dbStatus" should be "connected"
    And the response should contain field "timestamp"
