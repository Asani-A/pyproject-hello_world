"""
Step definitions for hello world acceptance tests.
"""

import shlex
import subprocess

from behave import then, when


@when("I run the hello world application")
def step_run_hello_world_default(context):
    context.result = subprocess.run(
        ["python", "src/hello_world.py"], capture_output=True, text=True
    )


@when('I run the hello world application with "{args}"')
def step_run_hello_world_with_args(context, args):
    # Handle empty string case specifically
    if args == "--who ''":
        command = ["python", "src/hello_world.py", "--who", ""]
    else:
        command = ["python", "src/hello_world.py"] + shlex.split(args)

    context.result = subprocess.run(command, capture_output=True, text=True)


@then('the output should be "{expected_output}"')
def step_check_output(context, expected_output):
    actual_output = context.result.stdout.strip()
    assert (
        actual_output == expected_output
    ), f"Expected: '{expected_output}', Got: '{actual_output}'"

    # Also check that the command succeeded
    assert (
        context.result.returncode == 0
    ), f"Command failed with return code: {context.result.returncode}"


@then('the output should contain "{text}"')
def step_output_contains(context, text):
    actual_output = context.result.stdout
    assert (
        text in actual_output
    ), f"Expected to find '{text}' in output: '{actual_output}'"
    assert (
        context.result.returncode == 0
    ), f"Command failed with return code: {context.result.returncode}"


@then("the command should fail with error")
def step_command_fails(context):
    assert (
        context.result.returncode != 0
    ), f"Expected command to fail, but it succeeded with: {context.result.stdout}"


@then('the error should contain "{text}"')
def step_error_contains(context, text):
    error_output = context.result.stderr
    assert text in error_output, f"Expected to find '{text}' in error: '{error_output}'"
    assert context.result.returncode != 0, "Expected command to fail for error check"
