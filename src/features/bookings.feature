@bookings
Feature: Bookings - Create a booking (buy tickets)
  POST /bookings books tickets, calculates price and decrements available seats

  Background:
    Given I am an authenticated user
    And an event exists with price 500 and 50 total seats

  @smokeonly
  Scenario: Book tickets for an existing event
    When I book 3 tickets for the event
    Then the response status code should be 201
    And the response field "success" should be true
    And the booking status should be "confirmed"
    # Live format is <first letter of event title>-XXXXXX (docs say EVT-XXXXXX)
    And the booking reference should start with the event title initial
    And the booking total price should be 1500
    And the event available seats should be 47

  @negative
  Scenario Outline: Booking with an invalid quantity fails validation
    When I book <quantity> tickets for the event
    Then the response status code should be 400
    And the response field "success" should be false

    Examples:
      | quantity |
      | 0        |
      | 11       |
