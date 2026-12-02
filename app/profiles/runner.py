"""Runs rocrate_validator and adapts its output.

This is the boundary to the external profiles fetcher.
"""

import logging
from pathlib import Path

from rocrate_validator import services
from rocrate_validator.models import Profile

logger = logging.getLogger(__name__)


def get_profiles(
    profiles_path: Path | None = None,
    extra_profiles_path: Path | None = None
) -> list[Profile]:
    """
    Retrieve a list of available RO-Crate validation profiles using rocrate-validator.

    Returns:
    - A list of profiles available.
    """
    if profiles_path is None:
        return services.get_profiles(
            extra_profiles_path=extra_profiles_path
        )
    else:
        return services.get_profiles(
            profiles_path=profiles_path,
            extra_profiles_path=extra_profiles_path
        )
