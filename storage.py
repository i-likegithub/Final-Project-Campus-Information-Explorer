
import json
import os


def save_json(records, path):
    """
    Save user records into a JSON file.
    Creates the output directory if it does not exist.
    Returns True if successful, otherwise False.
    """

    try:
        
        directory = os.path.dirname(os.path.abspath(path))

       
        os.makedirs(directory, exist_ok=True)

       
        with open(path, "w", encoding="utf-8") as file:
            json.dump(records, file, indent=2, ensure_ascii=False)

        return True

    except (OSError, TypeError, ValueError) as error:
        print(f"Error saving JSON file: {error}")
        return False
