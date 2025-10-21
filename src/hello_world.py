#!/usr/bin/env python3
"""
Hello World application with command-line interface.
"""

import argparse
import logging
import sys


def parse_command_line():
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(description="Generate a cheerful greeting")
    parser.add_argument(
        "--who", type=str, default="World", help="Who to greet (default: World)"
    )
    parser.add_argument(
        "--verbose", "-v", action="store_true", help="Enable verbose logging"
    )
    return parser.parse_args()


def create_greeting(name):
    """Create a cheerful greeting."""
    # Handle empty strings and strings with only quotes
    if name in ("", "''", '""'):
        name = ""
    return f"Hello, {name}!"


def setup_logging(verbose=False):
    """Configure logging based on verbosity."""
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(level=level, format="%(asctime)s - %(levelname)s - %(message)s")


def main():
    """Main function to run the application."""
    logger = logging.getLogger(__name__)

    try:
        args = parse_command_line()
        setup_logging(args.verbose)

        logger.debug(f"Starting hello_world with who='{args.who}'")

        greeting = create_greeting(args.who)
        logger.debug(f"Created greeting: {greeting}")

        print(greeting)
        logger.debug("Application completed successfully")
        return 0

    except Exception as e:
        logger.error(f"Application failed: {e}")
        print(f"Error: {e}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
