@config @smoke
Feature: Config - Public feature flags

  Scenario: Get public feature flags without authentication
    When I send a GET request to "/config"
    Then the response status code should be 200
    And the response field "showExploreLinks" should be a boolean
