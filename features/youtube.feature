Feature: Open Youtube Website

  Scenario: Verify Youtube title
    Given I open the Youtube website
    When I check the page title
    Then the title should contain YouTube