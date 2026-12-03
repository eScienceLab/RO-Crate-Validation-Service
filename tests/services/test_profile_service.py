from pathlib import Path
from unittest.mock import patch

import pytest
from flask import Flask

from app.services.profile_service import get_profiles


@pytest.fixture
def flask_app():
    """Bare app context for functions that only need jsonify."""
    app = Flask(__name__)
    with app.app_context():
        yield app
    

@patch("app.services.profile_service.runner.get_profiles")
def test_get_profiles_calls_runner(mock_list, flask_app):
    mock_list.return_value = []
    assert get_profiles() == ([], 200)
    mock_list.assert_called_once_with(profiles_path=None, extra_profiles_path=None)


def test_get_profiles_no_inputs(flask_app):
    response, status_code = get_profiles()
    assert isinstance(response, list), f"Expected list, got {type(response)}"
    assert len(response) > 0
    for profile in response:
        assert isinstance(profile.get("Identifier", None), str), (
            f"Profile missing Identifier: {profile}"
        )
        assert isinstance(profile.get("Name", None), str), f"Profile missing Name: {profile}"
        assert isinstance(profile.get("Description", None), str), (
            f"Profile missing Description: {profile}"
        )
        assert isinstance(profile.get("Version", None), str), f"Profile missing Version: {profile}"
        assert isinstance(profile.get("URI", None), str), f"Profile missing URI: {profile}"
        assert isinstance(profile.get("Based on", None), str), (
            f"Profile missing Based on: {profile}"
        )

def test_get_profiles_with_paths(flask_app, tmp_path):
    profiles_path : str = str(tmp_path)
    extra_profiles_path : str = str(tmp_path)
    response, status_code = get_profiles(
        profiles_path=profiles_path,
        extra_profiles_path=extra_profiles_path
    )
    assert status_code == 200
    assert isinstance(response, list), f"Expected list, got {type(response)}"

def test_get_profiles_with_invalid_paths(flask_app):
    profiles_path : str = "apples"
    extra_profiles_path : str = "oranges"
    
    response = get_profiles(
        profiles_path=profiles_path,
        extra_profiles_path=extra_profiles_path
    )
    assert isinstance(response, tuple), f"Expected tuple, got {type(response)}"
    assert isinstance(response[0], list), f"Expected list, got {type(response[0])}"
    assert len(response[0]) == 0
    assert response[1] == 422