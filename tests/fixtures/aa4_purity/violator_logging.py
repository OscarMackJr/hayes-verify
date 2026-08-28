from __future__ import annotations

# Logging import: makes D-18.1's "module imports no logging module" assertion non-vacuous.
import logging


def get_module_logger():
    return logging.getLogger(__name__)
