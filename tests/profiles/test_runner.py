"""Tests for the profiles runner that wraps rocrate_validator."""

from rocrate_validator.errors import InvalidProfilePath
import pytest
from app.profiles import runner
from pathlib import Path


def test_get_profiles_no_inputs():
    """Test that get_profiles returns a list of profiles."""
    profiles = runner.get_profiles()
    assert isinstance(profiles, list)

def test_get_profiles_with_inputs(tmp_path):
    """Test that get_profiles returns a list of profiles with specified paths."""
    # Create dummy directories for profiles_path and extra_profiles_path
    profiles_path : Path = tmp_path / "profiles"
    extra_profiles_path : Path = tmp_path / "extra_profiles"
    if not profiles_path.exists():
        profiles_path.mkdir()
    if not extra_profiles_path.exists():
        extra_profiles_path.mkdir()

    profiles = runner.get_profiles(
        profiles_path=profiles_path,
        extra_profiles_path=extra_profiles_path
    )
    assert isinstance(profiles, list)
    
    if profiles_path.exists():
        profiles_path.rmdir()
    if extra_profiles_path.exists():
        extra_profiles_path.rmdir()

def test_get_profiles_with_invalid_paths(tmp_path):
    """Test that get_profiles returns a list of profiles with specified paths."""
    # Create dummy directories for profiles_path and extra_profiles_path
    profiles_path : Path = Path("apples")
    extra_profiles_path : Path = Path("bananas")
    with pytest.raises(InvalidProfilePath):
        profiles = runner.get_profiles(
            profiles_path=profiles_path,
            extra_profiles_path=extra_profiles_path
        )