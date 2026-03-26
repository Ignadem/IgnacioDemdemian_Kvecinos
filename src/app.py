from pathlib import Path

from sqlalchemy.exc import SQLAlchemyError

from utils import db_connect, ensure_project_directories, get_project_root


def list_files(directory: Path) -> list[str]:
    return sorted(path.name for path in directory.iterdir() if path.is_file())


def print_section(title: str) -> None:
    print(f"\n{title}")
    print("-" * len(title))


def show_project_status() -> None:
    project_root = get_project_root()
    ensure_project_directories()

    print("Project bootstrap ready.")
    print(f"Root: {project_root}")

    print_section("Data folders")
    for folder_name in ["raw", "interim", "processed"]:
        folder = project_root / "data" / folder_name
        files = list_files(folder)
        file_summary = ", ".join(files) if files else "empty"
        print(f"{folder_name:>9}: {file_summary}")


def check_database_connection() -> None:
    print_section("Database")
    try:
        engine = db_connect()
        print(f"Connection OK: {engine.url.render_as_string(hide_password=True)}")
    except ValueError as error:
        print(f"Skipped: {error}")
    except SQLAlchemyError as error:
        print(f"Connection failed: {error}")


def print_next_steps() -> None:
    print_section("Next steps")
    print("1. Create a .env file if you want to use a database connection.")
    print("2. Add your source dataset into data/raw/.")
    print("3. Explore the data in src/explore.ipynb and move final logic into src/app.py.")


def main() -> None:
    show_project_status()
    check_database_connection()
    print_next_steps()


if __name__ == "__main__":
    main()
