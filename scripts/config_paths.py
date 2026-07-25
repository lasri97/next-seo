#!/usr/bin/env python3
"""Resolve Next SEO config and cache paths, with legacy Claude SEO fallback.

Next SEO was renamed from Claude SEO. Credentials live outside the repository
in the user's home directory, so a rename would otherwise strand anyone who
already ran the Google or Moz setup flows. Reads prefer ``~/.config/next-seo``
and fall back to ``~/.config/claude-seo`` when only the legacy file exists.

Writes follow the same resolution: a resolved legacy path keeps being written
in place, so an existing install is never silently split across two locations.
Fresh installs create the new directory only.

This module is a helper, not a runnable tool. It is deliberately absent from
``runtime.ALLOWED_CORE_SCRIPTS`` because there is nothing to dispatch.
"""

from __future__ import annotations

import os

APP_NAME = "next-seo"
LEGACY_APP_NAME = "claude-seo"


def _home(*parts: str) -> str:
    return os.path.expanduser(os.path.join("~", *parts))


def config_dir() -> str:
    """Directory new config files are created in."""
    return _home(".config", APP_NAME)


def legacy_config_dir() -> str:
    """Pre-rename directory, still honoured for reads."""
    return _home(".config", LEGACY_APP_NAME)


def config_path(filename: str) -> str:
    """Path for a config file, preferring the current name over the legacy one.

    Returns the current-name path when neither exists, so callers that create
    the file land in the new location.
    """
    current = os.path.join(config_dir(), filename)
    if os.path.exists(current):
        return current
    legacy = os.path.join(legacy_config_dir(), filename)
    if os.path.exists(legacy):
        return legacy
    return current


def cache_dir(*parts: str) -> str:
    """Cache directory, with the same legacy fallback as config."""
    current = _home(".cache", APP_NAME, *parts)
    if os.path.isdir(current):
        return current
    legacy = _home(".cache", LEGACY_APP_NAME, *parts)
    if os.path.isdir(legacy):
        return legacy
    return current
