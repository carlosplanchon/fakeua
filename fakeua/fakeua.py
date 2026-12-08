#!/usr/bin/env python3

from fake_useragent import UserAgent
from fake_useragent import FakeUserAgentError

from pathlib import Path

from json import dump, load

from typing import Any, Optional, Union

from secrets import choice


DEFAULT_JSON_FP: Path = Path().home() / ".fakeua_databrowsers.json"
DEFAULT_VERSION_FILTER = ""
DEFAULT_BROWSER = "firefox"


def fake_useragent_load_ua() -> Optional[UserAgent]:
    """Try to load UA fake-useragent object, catching it's exception."""
    try:
        ua = UserAgent()
    except FakeUserAgentError:
        ua = None
    return ua


def update_useragent_db(path: Path = DEFAULT_JSON_FP) -> bool:
    """Save fake-useragent's data_browsers in a json file."""
    ua = fake_useragent_load_ua()
    if ua:
        with open(path, "w") as json_file:
            dump(ua.data_browsers, json_file)
        return True
    else:
        return False


def load_useragent_db(
    path: Path = DEFAULT_JSON_FP
        ) -> Optional[Union[list[Any], dict[str, Any]]]:
    """Load json data_browsers file."""
    path = Path(path)
    if path.exists():
        with open(path, "r") as json_file:
            data = load(json_file)
        return data
    else:
        return None


def _group_by_browser(
    data_browsers: Union[list[Any], dict[str, Any]]
        ) -> dict[str, list[str]]:
    """Map each browser name (casefolded) to its unique useragents.

    Supports both DB layouts:
    - fake-useragent 2.x: a list of records with "browser" and "useragent".
    - Older fake-useragent releases (e.g. 0.1.x): {browser: [useragent]}.
    """
    if isinstance(data_browsers, dict):
        pairs = (
            (name, ua) for name, uas in data_browsers.items() for ua in uas
        )
    else:
        pairs = (
            (record.get("browser"), record.get("useragent"))
            for record in data_browsers
        )
    grouped: dict[str, list[str]] = {}
    for name, ua in pairs:
        if name and ua:
            grouped.setdefault(name.casefold(), []).append(ua)
    # The same useragent can appear in several records: keep it once.
    return {name: list(dict.fromkeys(uas)) for name, uas in grouped.items()}


def get_useragent_list(
    browser: str = DEFAULT_BROWSER,
    version_filter: str = DEFAULT_VERSION_FILTER,
    path: Path = DEFAULT_JSON_FP
        ) -> list[str]:
    """Get the useragents of a browser that contain version_filter.

    The browser name is case-insensitive ("firefox", "Chrome Mobile", ...).
    """
    data_browsers = load_useragent_db(path=path)
    if not data_browsers:
        raise FileNotFoundError(
            f"Useragent DB missing or empty: {path}. "
            "Run update_useragent_db() (or fakeua --update) first."
        )
    useragents_by_browser = _group_by_browser(data_browsers)
    useragents = useragents_by_browser.get(browser.casefold())
    if useragents is None:
        raise ValueError(
            f"Invalid browser specified: {browser!r}. Available: "
            f"{', '.join(sorted(useragents_by_browser))}."
        )
    return [ua for ua in useragents if version_filter in ua]


def get_random_ua(
    browser: str = DEFAULT_BROWSER,
    version_filter: str = DEFAULT_VERSION_FILTER,
    path: Path = DEFAULT_JSON_FP
        ) -> str:
    """Get a random useragent with the desired parameters."""
    useragents = get_useragent_list(
        browser=browser,
        version_filter=version_filter,
        path=path
        )
    if not useragents:
        raise IndexError(
            f"No {browser!r} useragent contains {version_filter!r}."
        )
    return choice(useragents)
