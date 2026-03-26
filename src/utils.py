import os
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

# Load environment variables from the project root if a .env file exists.
load_dotenv()


def get_project_root() -> Path:
    return Path(__file__).resolve().parent.parent


def ensure_project_directories() -> list[Path]:
    project_root = get_project_root()
    directories = [
        project_root / "data" / "raw",
        project_root / "data" / "interim",
        project_root / "data" / "processed",
        project_root / "models",
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)

    return directories


def db_connect(database_url: Optional[str] = None) -> Engine:
    connection_string = database_url or os.getenv("DATABASE_URL")
    if not connection_string:
        raise ValueError(
            "DATABASE_URL is not configured. Create a .env file based on .env.example."
        )

    engine = create_engine(connection_string)

    with engine.connect():
        pass

    return engine
