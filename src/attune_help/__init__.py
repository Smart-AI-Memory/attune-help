"""attune-help: Lightweight help runtime with progressive depth.

Provides template loading, progressive depth escalation,
audience adaptation, and feedback scoring — without the
full attune-ai authoring toolkit.
"""

from __future__ import annotations

from attune_help.demos import get_demo_path
from attune_help.engine import (
    AudienceProfile,
    HelpEngine,
    PopulatedTemplate,
    TemplateContext,
)
from attune_help.preamble import get_preamble  # noqa: F401
from attune_help.storage import (
    BackendSessionStorage,
    KVBackend,
    LocalFileStorage,
    SessionStorage,
)

__all__ = [
    # Engine
    "AudienceProfile",
    "BackendSessionStorage",
    "HelpEngine",
    "KVBackend",
    "LocalFileStorage",
    "PopulatedTemplate",
    "SessionStorage",
    "TemplateContext",
    "get_demo_path",
    "get_preamble",
]

# Manifest, staleness, and freshness moved to attune-author in 0.11.0;
# the deprecated ``attune_help.*`` re-export shims were removed in
# 0.12.0. Import from ``attune_author.*`` directly.

try:
    from importlib.metadata import version

    __version__ = version("attune-help")
except Exception:  # noqa: BLE001
    __version__ = "dev"
