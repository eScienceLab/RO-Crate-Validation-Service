"""GET endpoints for retreiving profile details."""

from apiflask import APIBlueprint, Schema
from apiflask.fields import String
from app.services import profile_service

profile_routes_bp = APIBlueprint("profile_routes", "Profiles")

class ValidateJSON(Schema):
    profiles_path = String(required=False)
    extra_profiles_path = String(required=False)

@profile_routes_bp.post("/profiles")
@profile_routes_bp.input(ValidateJSON(partial=False), location="json")
def get_profiles(json_data):
    """
    Retrieve a list of available RO-Crate validation profiles.

    Returns:
    - A tuple containing the list of profiles and an HTTP status code.
    """
    
    profiles_path = json_data.get("profiles_path", "")
    extra_profiles_path = json_data.get("extra_profiles_path", "")

    profiles, status_code = profile_service.get_profiles(
        profiles_path=profiles_path,
        extra_profiles_path=extra_profiles_path
    )
    return {"profiles": profiles}, status_code
