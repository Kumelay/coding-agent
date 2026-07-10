from pathlib import Path

BASE_DIR = Path.cwd()


def _path_sandbox(path: str) -> Path:
    target = (BASE_DIR / path).resolve()

    if not str(target).startswith(str(BASE_DIR.resolve())):
        raise ValueError("Access outside project folder is not allowed.")

    return target


def read_file(path: str) -> str:
    """Read a text file from the project folder."""
    return _path_sandbox(path).read_text(encoding="utf-8")


def write_file(path: str, content: str) -> str:
    """Write text content to a file inside the project folder."""
    _path_sandbox(path).write_text(content, encoding="utf-8")
    return f"Wrote file: {path}"