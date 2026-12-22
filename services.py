def normalize_users(raw_records):
    """
    Convert raw API user records into simpler dictionaries.
    Skip invalid records that are not dictionaries.
    """

    normalized_users = []

    for user in raw_records:
        # Improvement: Skip records that are not dictionaries.
        if not isinstance(user, dict):
            continue

        # Safely get address and company information
        address = user.get("address") or {}
        company = user.get("company") or {}

        # Get city and company name safely
        city = address.get("city", "") if isinstance(address, dict) else ""
        company_name = company.get("name", "") if isinstance(company, dict) else ""

        # Create a simplified user record
        normalized_user = {
            "id": user.get("id"),
            "name": user.get("name", ""),
            "email": user.get("email", ""),
            "city": city,
            "company": company_name
        }

        normalized_users.append(normalized_user)

    return normalized_users


def filter_users(users, search_text="", city=""):
    """
    Filter users by name or city and an optional city filter.
    Searches are case-insensitive.
    Skips invalid records that are not dictionaries.
    """

    filtered_users = []

    search_text = search_text.strip().lower()
    city = city.strip().lower()

    for user in users:
        # Improvement: Skip invalid records instead of crashing.
        if not isinstance(user, dict):
            continue

        name = str(user.get("name") or "").lower()
        user_city = str(user.get("city") or "").lower()

        # Search by name OR city
        matches_search = (
            search_text == ""
            or search_text in name
            or search_text in user_city
        )

        # Apply the additional city filter
        matches_city = (
            city == ""
            or city in user_city
        )

        if matches_search and matches_city:
            filtered_users.append(user)

    return filtered_users