Feature: Tricentis Login Functionality

  As a registered user
  I want to login into the Tricentis application
  So that I can access my account


  Scenario: Successful login with valid credentials

    Given I open the Tricentis login page
    When I click on the signin button
    And I enter valid email
    And I enter valid password
    And I click on the login button
    Then I should be successfully logged into the application