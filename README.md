# Campus Information Explorer

A beginner-friendly Python command-line application that retrieves fictional user records from the JSONPlaceholder API, normalizes nested data, supports case-insensitive searching by name or city, and exports matching records to a JSON file.

## Project Overview

This project is built as a modular two-person Python data application:
- **API Retrieval (`api_client.py`):** Fetches raw user data from JSONPlaceholder and handles network/API errors using a custom `APIError` exception.
- **Data Normalization & Filtering (`services.py`):** Safely extracts `id`, `name`, `email`, `city`, and `company` from raw API records and filters users by name or city.
- **Data Export (`storage.py`):** Saves matching user records into a formatted UTF-8 JSON file (`output/results.json` by default) while safely handling invalid file paths.
- **Command-Line Interface (`main.py`):** Connects all modules into an interactive terminal workflow.

## Requirements

- Python 3.11 or higher
- `requests`
- `pytest`

## Project Structure

```text
Campus-Information-Explorer/
├── output/
│   └── results.json          # Default exported JSON output
├── tests/
│   ├── fixtures/
│   │   └── users.json        # Offline test fixture data
│   └── test_services.py      # Automated unit tests for filtering & normalization
├── .gitignore
├── api_client.py             # API client & custom APIError (Partner A)
├── main.py                   # CLI entry point (Partner B)
├── README.md                 # Project documentation (Partner B)
├── requirements.txt          # Project dependencies
├── services.py               # Data normalization & filtering logic (Partner B)
└── storage.py                # JSON export & path error handling (Partner B)
```

## Installation & Virtual Environment Setup

1. **Open the project folder** (`Campus-Information-Explorer`) in VS Code.
2. **Create a virtual environment** (if not yet created):
   ```bash
   python -m venv .venv
   ```
3. **Activate the virtual environment:**
   - **Windows (PowerShell):**
     ```powershell
     .venv\Scripts\activate
     ```
   - **Windows (Command Prompt):**
     ```cmd
     .venv\Scripts\activate.bat
     ```
   - **macOS / Linux:**
     ```bash
     source .venv/bin/activate
     ```
4. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

## How to Run the Application

With the virtual environment activated (`(.venv)` visible in your terminal), run:

```bash
python main.py
```

### Example Search Input and Expected Output

```text
Fetching user records...
Successfully loaded 10 users.

Enter a name or city to search (leave blank to show all): Gwen
Optional city filter (leave blank to skip): 

Found 1 matching record(s):
----------------------------------------
ID      : 1
Name    : Leanne Graham
Email   : Sincere@april.biz
City    : Gwenborough
Company : Romaguera-Crona
----------------------------------------

Do you want to export the results to JSON? (y/n): y
Enter output file path [default: output/results.json]: 
Results successfully saved to output/results.json
```

## How to Run `pytest`

To run all automated unit tests, execute:

```bash
python -m pytest -v
```

Expected test summary:
```text
====== 6 passed in 0.64s ======
```
