"""Load validation profiles through the rocrate_validator package."""

import logging
from pathlib import Path

from rocrate_validator import services
from rocrate_validator.models import Profile

logger = logging.getLogger(__name__)


def get_profiles(
    profiles_path: Path | None = None, extra_profiles_path: Path | None = None
) -> list[Profile]:
    """Return profiles discovered by by the rocrate_validator package.

    Args:
        profiles_path: Optional path to the profiles directory
        extra_profiles_path: Optional path to the directory containing additional profiles.

    Returns:
        List of available Profiles.
    """
    if profiles_path is None:
        return services.get_profiles(extra_profiles_path=extra_profiles_path)
    else:
        return services.get_profiles(
            profiles_path=profiles_path, extra_profiles_path=extra_profiles_path
        )
