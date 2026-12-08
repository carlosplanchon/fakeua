from importlib.metadata import entry_points

import typer
from typer.testing import CliRunner

from fakeua.__main__ import app

runner = CliRunner()


def test_console_script_is_the_typer_app():
    # 0.2.0 pointed the script at the command function, so the installed
    # `fakeua` command never parsed its arguments and always crashed.
    (script,) = entry_points(group="console_scripts", name="fakeua")
    assert isinstance(script.load(), typer.Typer)


def test_short_help_option():
    result = runner.invoke(app, ["-h"])
    assert result.exit_code == 0
    assert "--random" in result.output


def test_update_then_random(tmp_path):
    path = str(tmp_path / "db.json")
    assert runner.invoke(app, ["--update", "-p", path]).exit_code == 0
    result = runner.invoke(app, ["--random", "-b", "chrome", "-p", path])
    assert result.exit_code == 0
    assert "Chrome/" in result.output


def test_errors_exit_with_status_1(tmp_path):
    missing = str(tmp_path / "missing.json")
    assert runner.invoke(app, ["--random", "-p", missing]).exit_code == 1
