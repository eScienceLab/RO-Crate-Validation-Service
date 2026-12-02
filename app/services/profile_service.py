"""Service layer for RO-Crate profiles requests."""

from pathlib import Path

from app.profiles import runner



def get_profiles(
    profiles_path: str | None = None,
    extra_profiles_path: str | None = None
    ) -> tuple[list[dict], int]:
    """
    Retrieve a list of available RO-Crate validation profiles.

    Returns:
    - A JSON response with the list of profiles and an HTTP status code.
    """
    parsed_profiles_path = None
    if profiles_path is not None and len(profiles_path) > 0:
        parsed_profiles_path = Path(profiles_path)
    parsed_extra_profiles_path = None
    if extra_profiles_path is not None and len(extra_profiles_path) > 0:
        parsed_extra_profiles_path = Path(extra_profiles_path)
    
    try:
        profiles = runner.get_profiles(
            profiles_path=parsed_profiles_path,
            extra_profiles_path=parsed_extra_profiles_path
        )
    except Exception as e:
        # Handle the exception, e.g., log it or return an error response
        print(f"Error occurred while fetching profiles: {e}")
        return [], 422

    results = []
    for profile in profiles:
        results.append(
            {
                "Identifier": profile.identifier if profile.identifier is not None else "N/A",
                "Name": "\n".join(map(str, profile.name))
                if isinstance(profile.name, list)
                else str(profile.name or ""),
                "Description": profile.description if profile.description is not None else "N/A",
                "Version": profile.version if profile.version is not None else "N/A",
                "URI": profile.uri if profile.uri is not None else "N/A",
                "Based on": "\n".join([p.identifier for p in profile.inherited_profiles])
                if profile.inherited_profiles
                else "N/A",
            }
        )

    return results, 200
