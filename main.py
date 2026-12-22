
from api_client import fetch_users, APIError
from services import normalize_users, filter_users
from storage import save_json

def display_users(users):
    """Display user records in a readable format."""

    if not users:
        print("\nNo matching users found.")
        return

    print("\n========== SEARCH RESULTS ==========")

    for user in users:
        print(f"\nID: {user['id']}")
        print(f"Name: {user['name']}")
        print(f"Email: {user['email']}")
        print(f"City: {user['city']}")
        print(f"Company: {user['company']}")

    print("\n====================================")
    print(f"Total matches: {len(users)}")

def main():
    """Run the Campus Information Explorer application."""

    print("====================================")
    print("     CAMPUS INFORMATION EXPLORER")
    print("====================================")

    # Retrieve user records from the API
    try:
        print("\nFetching user records...")

        raw_users = fetch_users()

        # Convert raw API data into simple records
        users = normalize_users(raw_users)

        print(f"Successfully loaded {len(users)} users.")

    except APIError as error:
        print(f"\nAPI Error: {error}")
        print("Unable to retrieve user records.")
        return

    # Ask the user for a search term
    search_text = input(
        "\nEnter a name or city to search "
        "(press Enter to show all users): "
    )

    # Ask for an optional additional city filter
    city_filter = input(
        "Enter an additional city filter "
        "(press Enter to skip): "
    )

    # Filter the user records
    matching_users = filter_users(
        users,
        search_text=search_text,
        city=city_filter
    )

    # Display matching records
    display_users(matching_users)

    # Ask whether the user wants to export results
    if matching_users:
        export_choice = input(
            "\nDo you want to export the results? (y/n): "
        ).strip().lower()

        if export_choice == "y":
            export_path = input(
                "Enter export path "
                "(press Enter for output/results.json): "
            ).strip()

            # Use the default path if no path is provided
            if not export_path:
                export_path = "output/results.json"

            # Save matching records as JSON
            if save_json(matching_users, export_path):
                print(
                    f"\nResults successfully exported to "
                    f"{export_path}"
                )
            else:
                print("\nExport failed. Please check the file path.")

        else:
            print("\nExport skipped.")

    else:
        print("\nNo results available to export.")

    print("\nThank you for using Campus Information Explorer!")

if __name__ == "__main__":
    main()