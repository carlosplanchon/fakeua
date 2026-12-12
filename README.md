# fakeua

![fakeua banner](https://raw.githubusercontent.com/carlosplanchon/fakeua/master/assets/banner.jpg)

*Python module made as a wrapper of fake-useragent.*

[![CI](https://github.com/carlosplanchon/fakeua/actions/workflows/ci.yml/badge.svg)](https://github.com/carlosplanchon/fakeua/actions/workflows/ci.yml)
[![PyPI version](https://img.shields.io/pypi/v/fakeua.svg)](https://pypi.org/project/fakeua/)
[![Python versions](https://img.shields.io/pypi/pyversions/fakeua.svg)](https://pypi.org/project/fakeua/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![DeepWiki](https://img.shields.io/badge/Ask-DeepWiki-0394de.svg?labelColor=1e1b1b)](https://deepwiki.com/carlosplanchon/fakeua)

> **Note:** fake-useragent is archived. Its last release, 2.2.0 (April 2025),
> bundles a User-Agent dataset that will not be updated again: its newest
> entries are Chrome 136 and Firefox 138. fakeua works on top of that dataset,
> so the User-Agents it returns fall further behind with every browser release.
> If you need current User-Agents, use
> [browserforge](https://github.com/daijro/browserforge) instead (see
> *Recommended alternative* below).

## Rationale:
fake-useragent package (https://github.com/fake-useragent/fake-useragent)
has an API which is brittle and too verbose for cases when you just want
predictability and the work done without unnecessary headaches.

## Installation
### Install with uv
```bash
uv add fakeua                  # library
uv add "fakeua[cli]"           # library + the fakeua command
uv tool install "fakeua[cli]"  # only the fakeua command
```

## Usage
FakeUA can be used from the shell too.

```bash
fakeua --update                            # save the DB in ~/.fakeua_databrowsers.json
fakeua --random                            # a random Firefox User-Agent
fakeua --random -b chrome -f "Windows NT"  # a random Chrome User-Agent for Windows
fakeua --list -b edge                      # every Edge User-Agent
fakeua -h
```

Or importing its functions.

```python
In [1]: import fakeua

# Update useragent DB in a json file (~/.fakeua_databrowsers.json)
In [2]: fakeua.update_useragent_db()
Out[2]: True

In [3]: fakeua.get_useragent_list(version_filter="Firefox/137")
Out[3]:
['Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:137.0) Gecko/20100101 Firefox/137.0',
 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:137.0) Gecko/20100101 Firefox/137.0',
 'Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:137.0) Gecko/20100101 Firefox/137.0',
 'Mozilla/5.0 (X11; Linux x86_64; rv:137.0) Gecko/20100101 Firefox/137.0']

In [4]: fakeua.load_useragent_db()
Out[4]: ...
# A list of records (User-Agent, browser, OS, version...) from fake-useragent.

In [5]: fakeua.get_random_ua(browser="chrome", version_filter="Windows NT")
Out[5]: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/132.0.0.0 Safari/537.36'
```

- `browser` is case-insensitive and must be one of fake-useragent's browser
  names: `chrome`, `firefox`, `edge`, `safari`, `opera`, `chrome mobile`,
  `mobile safari`... An unknown name raises a `ValueError` that lists them all.
- `version_filter` keeps only the User-Agents that contain that text, e.g.
  `"Firefox/137"` or `"Windows NT"`. It is empty by default, so nothing is
  filtered out.

## Recommended alternative: browserforge
[browserforge](https://github.com/daijro/browserforge) picks User-Agents from
real-world traffic data (Apify's fingerprint-suite), so you get current
browser versions in realistic proportions and combinations. It filters by
browser, version, OS and device, and it also generates the matching Client
Hints headers (`sec-ch-ua`...). Its data ships in a separate package,
`apify-fingerprint-datapoints`, which keeps being updated: upgrade it to get
newer browser versions.

```bash
uv add browserforge
```

```python
from browserforge.headers import HeaderGenerator

headers = HeaderGenerator(browser="chrome", os="windows", device="desktop").generate()

print(headers["User-Agent"])  # the User-Agent string
print(headers)                # every header, Client Hints included
```

## Development
```bash
uv run pytest
```
