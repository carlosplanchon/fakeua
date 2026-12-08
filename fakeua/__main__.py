#!/usr/bin/env python3

from fakeua.fakeua import update_useragent_db
from fakeua.fakeua import get_useragent_list
from fakeua.fakeua import get_random_ua

from fakeua.fakeua import DEFAULT_BROWSER
from fakeua.fakeua import DEFAULT_VERSION_FILTER
from fakeua.fakeua import DEFAULT_JSON_FP

from pathlib import Path

import sys

try:
    import typer
except ImportError:
    sys.exit(
        "The fakeua command needs Typer: install the cli extra, "
        "e.g. uv add 'fakeua[cli]' or pip install 'fakeua[cli]'."
    )

app = typer.Typer(context_settings={"help_option_names": ["-h", "--help"]})


@app.command()
def main(
    update: bool = typer.Option(
        False,
        "--update",
        "-u",
        help="Update useragent DB."
    ),
    path: str = typer.Option(
        DEFAULT_JSON_FP.as_posix(),
        "--path",
        "-p",
        help="JSON file where the useragent DB is saved."
    ),
    browser: str = typer.Option(
        DEFAULT_BROWSER,
        "--browser",
        "-b",
        help="Specify a web browser (case-insensitive)."
    ),
    filter: str = typer.Option(
        DEFAULT_VERSION_FILTER,
        "--filter",
        "-f",
        help="Only keep useragents containing this text, e.g. 'Firefox/137'."
    ),
    list: bool = typer.Option(
        False,
        "--list",
        "-r",
        help="Get UA list."
    ),
    random: bool = typer.Option(
        False,
        "--random",
        "-c",
        help="Choose a random element from UA list."
    )
):
    try:
        if update:
            if not update_useragent_db(path=Path(path)):
                print("Could not load fake-useragent data.", file=sys.stderr)
                raise typer.Exit(1)
            print("Browsers database updated.")
            raise typer.Exit(0)

        if random:
            print(
                get_random_ua(
                    browser=browser,
                    version_filter=filter,
                    path=Path(path)
                )
            )
        elif list:
            for ua in get_useragent_list(
                browser=browser,
                version_filter=filter,
                path=Path(path)
            ):
                print(ua)
    except (OSError, ValueError, IndexError) as error:
        print(f"Error: {error}", file=sys.stderr)
        raise typer.Exit(1)


if __name__ == "__main__":
    app()
