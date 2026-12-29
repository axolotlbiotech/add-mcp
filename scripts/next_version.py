"""Select the next stable patch release using the versions present on PyPI."""
import json
import re
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import urlopen


def next_version(base: str, releases: list[str]) -> str:
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", base)
    if not match:
        raise ValueError("Project version must be major.minor.patch")
    major, minor, patch = map(int, match.groups())
    for release in releases:
        found = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)(?:\.post\d+)?", release)
        if found:
            a, b, c = map(int, found.groups())
            if (a, b) == (major, minor):
                patch = max(patch, c + 1)
            elif (a, b) > (major, minor):
                raise ValueError("Update the project version to match the published release line")
    return f"{major}.{minor}.{patch}"


def main() -> None:
    path = Path("pyproject.toml")
    content = path.read_text()
    match = re.search(r'^version = "([^"]+)"', content, re.MULTILINE)
    if not match:
        raise ValueError("Project version missing")
    try:
        with urlopen("https://pypi.org/pypi/add-mcp/json", timeout=30) as response:
            releases = list(json.load(response)["releases"])
    except HTTPError as exc:
        if exc.code != 404:
            raise
        releases = []
    version = next_version(match.group(1), releases)
    path.write_text(re.sub(r'^version = "[^"]+"', f'version = "{version}"',
                           content, count=1, flags=re.MULTILINE))
    print(f"Publishing add-mcp {version}")


if __name__ == "__main__":
    main()
