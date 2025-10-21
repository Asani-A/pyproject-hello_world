"""
Unit tests for hello_world module.
"""

import pytest

from src import hello_world


def test_create_greeting():
    """Test the greeting creation function."""
    assert hello_world.create_greeting("World") == "Hello, World!"
    assert hello_world.create_greeting("Alice") == "Hello, Alice!"
    assert hello_world.create_greeting("") == "Hello, !"
    assert hello_world.create_greeting("''") == "Hello, !"
    assert hello_world.create_greeting('""') == "Hello, !"


def test_parse_command_line():
    """Test command line parsing."""
    # Test default behavior
    test_args = ["hello_world.py"]
    with pytest.MonkeyPatch().context() as m:
        m.setattr("sys.argv", test_args)
        args = hello_world.parse_command_line()
        assert args.who == "World"
        assert args.verbose is False

    # Test with --who argument
    test_args = ["hello_world.py", "--who", "Alice"]
    with pytest.MonkeyPatch().context() as m:
        m.setattr("sys.argv", test_args)
        args = hello_world.parse_command_line()
        assert args.who == "Alice"
        assert args.verbose is False

    # Test with --verbose
    test_args = ["hello_world.py", "--verbose"]
    with pytest.MonkeyPatch().context() as m:
        m.setattr("sys.argv", test_args)
        args = hello_world.parse_command_line()
        assert args.who == "World"
        assert args.verbose is True

    # Test with -v short option
    test_args = ["hello_world.py", "-v"]
    with pytest.MonkeyPatch().context() as m:
        m.setattr("sys.argv", test_args)
        args = hello_world.parse_command_line()
        assert args.verbose is True


def test_main_success(monkeypatch, capsys):
    """Test main function with successful execution."""
    monkeypatch.setattr("sys.argv", ["hello_world.py", "--who", "Bob"])

    result = hello_world.main()

    captured = capsys.readouterr()
    assert result == 0
    assert "Hello, Bob!" in captured.out


def test_main_verbose(monkeypatch, capsys):
    """Test main function with verbose logging."""
    monkeypatch.setattr("sys.argv", ["hello_world.py", "--who", "Bob", "--verbose"])

    result = hello_world.main()

    captured = capsys.readouterr()
    assert result == 0
    assert "Hello, Bob!" in captured.out


def test_main_error(monkeypatch, capsys):
    """Test main function handles errors gracefully."""

    # We'll monkeypatch to force an error
    def mock_parse():
        raise ValueError("Test error")

    monkeypatch.setattr(hello_world, "parse_command_line", mock_parse)

    result = hello_world.main()

    captured = capsys.readouterr()
    assert result == 1
    assert "Error: Test error" in captured.err
