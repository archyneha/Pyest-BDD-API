@events
Feature: Events - Create a new event
  POST /events creates an event; availableSeats equals totalSeats

  @smoke
  Scenario: Authenticated user creates an event
    Given I am an authenticated user
    When I create an event with category "Conference" and 250 total seats
    Then the response status code should be 201
    And the response field "success" should be true
    And the response field "message" should be "Event created successfully"
    And the created event should match the request payload
    And the created event available seats should equal total seats

  @negative
  Scenario: Creating an event without required fields fails validation
    Given I am an authenticated user
    When I create an event with missing field "title"
    Then the response status code should be 400
    And the response field "success" should be false

  @negative
  Scenario: Creating an event without a token is rejected
    When I create an event without authentication
    Then the response status code should be 401
