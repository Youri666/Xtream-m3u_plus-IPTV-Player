"""GitHub release lookup and application version comparison."""

from dataclasses import dataclass
import re

import requests

_PRERELEASE_SUFFIX = re.compile(
    r"(?<=\d)[-_.]?(alpha|beta|rc)(?:[-_.]?(\d+))?$", re.IGNORECASE
)
_RELEASE_STAGE = {"alpha": 0, "beta": 1, "rc": 2}


@dataclass(frozen=True)
class ReleaseInfo:
    """Describe the latest published application release."""

    version: str
    download_page: str


def version_components(version):
    """Return the numeric components from a release tag."""
    return tuple(int(component) for component in re.findall(r"\d+", version or ""))


def is_prerelease_version(version):
    """Return whether a release tag contains a prerelease suffix."""
    return bool(_PRERELEASE_SUFFIX.search((version or "").strip()))


def is_newer_version(candidate, current):
    """Return whether a candidate tag represents a newer application version."""
    return _version_sort_key(candidate) > _version_sort_key(current)


def _version_sort_key(version):
    """Order by base version, release stage, then prerelease number."""
    version = (version or "").strip()
    suffix = _PRERELEASE_SUFFIX.search(version)
    components = version_components(version[:suffix.start()] if suffix else version)
    while components and components[-1] == 0:
        components = components[:-1]
    if suffix:
        stage, number = suffix.groups()
        return components, _RELEASE_STAGE[stage.lower()], int(number or 1)
    return components, len(_RELEASE_STAGE), 0


def fetch_latest_release(
    repository, connection_timeout, current_version="", request_get=None,
    include_prereleases=None,
):
    """Fetch the newest release available to the current release channel."""
    request_get = request_get or requests.get
    api_url = f"https://api.github.com/repos/{repository}/releases"
    response = request_get(api_url, timeout=(connection_timeout, 5))
    releases = response.json()
    if not isinstance(releases, list):
        raise ValueError("GitHub returned invalid release metadata")

    accepts_prereleases = (
        is_prerelease_version(current_version)
        if include_prereleases is None
        else bool(include_prereleases)
    )
    eligible = [
        release for release in releases
        if isinstance(release, dict)
        and not release.get("draft", False)
        and (
            accepts_prereleases
            or not (
                release.get("prerelease", False)
                or is_prerelease_version(release.get("tag_name", ""))
            )
        )
        and release.get("tag_name")
        and release.get("html_url")
    ]
    if not eligible:
        raise ValueError("No eligible GitHub release was found")
    data = max(eligible, key=lambda release: _version_sort_key(release["tag_name"]))
    return ReleaseInfo(
        version=data["tag_name"],
        download_page=data["html_url"],
    )
