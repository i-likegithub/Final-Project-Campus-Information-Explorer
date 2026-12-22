from services import normalize_users, filter_users


def test_normalize_users():
    raw_records = [
        {
            "id": 1,
            "name": "Leanne Graham",
            "email": "leanne@example.com",
            "address": {"city": "Gwenborough"},
            "company": {"name": "Romaguera-Crona"}
        }
    ]

    result = normalize_users(raw_records)

    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"
    assert result[0]["city"] == "Gwenborough"
    assert result[0]["company"] == "Romaguera-Crona"


def test_normalize_missing_address():
    raw_records = [
        {
            "id": 2,
            "name": "John Doe",
            "email": "john@example.com"
        }
    ]

    result = normalize_users(raw_records)

    assert result[0]["city"] == ""
    assert result[0]["company"] == ""


def test_filter_users_by_name():
    users = [
        {"id": 1, "name": "Leanne Graham", "city": "Gwenborough"},
        {"id": 2, "name": "Ervin Howell", "city": "Wisokyburgh"}
    ]

    result = filter_users(users, search_text="leanne")

    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"


def test_filter_users_by_city():
    users = [
        {"id": 1, "name": "Leanne Graham", "city": "Gwenborough"},
        {"id": 2, "name": "Ervin Howell", "city": "Wisokyburgh"}
    ]

    result = filter_users(users, search_text="gwenborough")

    assert len(result) == 1
    assert result[0]["city"] == "Gwenborough"


def test_filter_users_no_match():
    users = [
        {"id": 1, "name": "Leanne Graham", "city": "Gwenborough"}
    ]

    result = filter_users(users, search_text="Manila")

    assert result == []


def test_filter_users_with_additional_city():
    users = [
        {"id": 1, "name": "Leanne Graham", "city": "Gwenborough"},
        {"id": 2, "name": "Ervin Howell", "city": "Wisokyburgh"}
    ]

    result = filter_users(
        users,
        search_text="",
        city="gwenborough"
    )

    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"

def test_normalize_users_skips_invalid_records():
    raw_records = [
        {
            "id": 1,
            "name": "Leanne Graham",
            "email": "leanne@example.com",
            "address": {"city": "Gwenborough"},
            "company": {"name": "Romaguera-Crona"}
        },
        None,
        "Invalid user record",
        {
            "id": 2,
            "name": "Ervin Howell",
            "email": "ervin@example.com",
            "address": {"city": "Wisokyburgh"},
            "company": {"name": "Deckow-Crist"}
        }
    ]

    result = normalize_users(raw_records)

    assert len(result) == 2
    assert result[0]["name"] == "Leanne Graham"
    assert result[1]["name"] == "Ervin Howell"


def test_filter_users_skips_invalid_records():
    users = [
        None,
        "Invalid user",
        {
            "id": 1,
            "name": "Leanne Graham",
            "city": "Gwenborough"
        }
    ]

    result = filter_users(users, search_text="leanne")

    assert len(result) == 1
    assert result[0]["name"] == "Leanne Graham"