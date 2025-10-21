"""
Environment setup for behave tests.
"""


def before_scenario(context, scenario):
    """Run before each scenario."""
    context.result = None


def after_scenario(context, scenario):
    """Run after each scenario."""
    # Clean up any resources if needed
    pass
