from langchain_core.tools import tool
from src.services.repository import build_repository_index as _index, semantic_search_code as _semantic, list_files as _list, search_code as _search, read_file as _read, inspect_dependencies as _deps, discover_tests as _tests, run_allowlisted_tests as _run

@tool
def index_repository() -> dict:
    """Index approved repository paths, languages, symbols, documentation and dependency manifests."""
    return _index()

@tool
def list_files(path_glob: str = "**/*") -> list[str]:
    """List text files in the approved repository, optionally filtered by a glob."""
    return _list(path_glob)

@tool
def semantic_search_code(query: str, limit: int = 5) -> list[dict]:
    """Find relevant repository chunks using the local SQLite vector store."""
    return _semantic(query, limit)

@tool
def search_code(query: str, path_glob: str | None = None) -> list[dict]:
    """Find literal text in approved repository files and return file and line evidence."""
    return [item.model_dump() for item in _search(query, path_glob)]

@tool
def read_file(path: str, start_line: int = 1, end_line: int = 120) -> dict:
    """Read a bounded line range from a non-secret text file inside the repository."""
    return _read(path, start_line, end_line).model_dump()

@tool
def inspect_dependencies() -> dict:
    """Inspect known dependency manifest files only."""
    return _deps()

@tool
def discover_tests() -> list[str]:
    """List discovered pytest test files; does not execute them."""
    return _tests()

@tool
def run_allowlisted_tests(test_target: str) -> dict:
    """Run pytest only for a discovered test file or the full tests directory."""
    return _run(test_target).model_dump()

TOOLS = [index_repository, list_files, semantic_search_code, search_code, read_file, inspect_dependencies, discover_tests, run_allowlisted_tests]
