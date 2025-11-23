"""shared package exports

This file makes `shared/` a real Python package so imports like:
    from shared import handle_errors, track_request_time, ...
work correctly.

It re-exports helpers from shared.utils.
"""

from .utils import (
    # gemini helpers
    init_gemini,
    generate_text,

    # flask helpers
    handle_errors,
    track_request_time,

    # validation / cost / logging (if present in utils)
)

# Optional exports (only if they exist)
try:
    from .utils import validate_text_input  # type: ignore
except Exception:
    validate_text_input = None  # type: ignore

try:
    from .utils import estimate_cost  # type: ignore
except Exception:
    estimate_cost = None  # type: ignore

try:
    from .utils import logger  # type: ignore
except Exception:
    import logging
    logger = logging.getLogger("shared")

__all__ = [
    "init_gemini",
    "generate_text",
    "handle_errors",
    "track_request_time",
    "validate_text_input",
    "estimate_cost",
    "logger",
]
