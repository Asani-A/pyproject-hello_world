Feature: Hello World Command Line Interface
  As a new developer
  I want to run a hello world application
  So that I can verify my development environment is working

  Scenario: Greet the default world
    When I run the hello world application
    Then the output should be "Hello, World!"

  Scenario: Greet a specific person
    When I run the hello world application with "--who Alice"
    Then the output should be "Hello, Alice!"

  Scenario: Handle empty name
    When I run the hello world application with "--who ''"
    Then the output should be "Hello, !"

  Scenario: Display help information
    When I run the hello world application with "--help"
    Then the output should contain "usage:"
    And the output should contain "--who"
    And the output should contain "cheerful greeting"

  Scenario: Error when --who has no value
    When I run the hello world application with "--who"
    Then the command should fail with error
    And the error should contain "expected one argument"

  Scenario: Run with verbose logging
    When I run the hello world application with "--who Bob --verbose"
    Then the output should be "Hello, Bob!"
