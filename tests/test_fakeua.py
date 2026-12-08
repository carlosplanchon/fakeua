import json

import pytest

import fakeua


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    path = tmp_path_factory.mktemp("fakeua") / "db.json"
    assert fakeua.update_useragent_db(path=path)
    return path


def test_random_ua_with_defaults(db):
    assert "Firefox/" in fakeua.get_random_ua(path=db)


def test_browser_is_case_insensitive(db):
    chrome = fakeua.get_useragent_list("chrome", path=db)
    assert chrome
    assert fakeua.get_useragent_list("Chrome", path=db) == chrome


def test_version_filter_without_duplicates(db):
    useragents = fakeua.get_useragent_list("chrome", "Windows NT", path=db)
    assert useragents
    assert all("Windows NT" in ua for ua in useragents)
    assert len(useragents) == len(set(useragents))


def test_legacy_layout_from_custom_path(tmp_path):
    # Layout written with fake-useragent 0.1.x, saved outside the default
    # path: if `path` were ignored, this file would never be read.
    path = tmp_path / "legacy.json"
    path.write_text(json.dumps({"firefox": ["UA rv:64.0", "UA rv:65.0"]}))
    useragents = fakeua.get_useragent_list(version_filter="rv:64", path=path)
    assert useragents == ["UA rv:64.0"]


def test_errors(db, tmp_path):
    with pytest.raises(FileNotFoundError):
        fakeua.get_useragent_list(path=tmp_path / "missing.json")
    with pytest.raises(ValueError, match="Available"):
        fakeua.get_useragent_list("netscape", path=db)
    with pytest.raises(IndexError):
        fakeua.get_random_ua(version_filter="no such text", path=db)
