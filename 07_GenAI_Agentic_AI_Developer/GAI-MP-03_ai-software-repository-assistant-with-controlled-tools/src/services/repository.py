import fnmatch
import hashlib
import os
import re
import subprocess
import sys
from pathlib import Path
from src.config import ROOT, EXCLUDED, MAX_FILE_BYTES, MAX_OUTPUT_CHARS, TOOL_TIMEOUT
from src.models import CodeMatch, FileExcerpt, TestSummary, PatchProposal, PatchValidation

SECRET_NAMES = {".env", ".env.local", ".env.production", "id_rsa", "id_ed25519", "credentials.json"}
SECRET_SUFFIXES = {".pem", ".key", ".p12", ".pfx", ".crt"}
SECRET_DIRECTORIES = {"secrets", "credentials", ".aws", ".ssh", "private"}
def is_secret_path(path: Path) -> bool:
    name = path.name.lower()
    return name in SECRET_NAMES or name.startswith(".env") or path.suffix.lower() in SECRET_SUFFIXES or any(word in name for word in ("secret", "credential")) or any(part.lower() in SECRET_DIRECTORIES for part in path.parts)
TEXT_SUFFIXES = {".py", ".md", ".txt", ".toml", ".yaml", ".yml", ".json", ".ini", ".cfg", ".js", ".ts", ".tsx", ".jsx", ".html", ".css", ".sql", ".sh"}

class RepositoryError(ValueError):
    pass

def repository_root(root: Path = ROOT) -> Path:
    resolved = root.expanduser().resolve()
    if not resolved.is_dir():
        raise RepositoryError("Repository root is not a directory")
    return resolved

def snapshot_sha(root: Path = ROOT) -> str:
    """Fingerprint the commit plus inspected working-tree content."""
    root = repository_root(root)
    commit = "uncommitted"
    try:
        result = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], capture_output=True, text=True, timeout=3, check=False)
        if result.returncode == 0 and result.stdout.strip():
            commit = result.stdout.strip()
    except (OSError, subprocess.TimeoutExpired):
        pass
    digest = hashlib.sha256(commit.encode("utf-8"))
    for path in sorted(iter_files(root)):
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(path.read_bytes())
    return f"{commit}:{digest.hexdigest()[:20]}"

def _safe_path(path: str, root: Path = ROOT) -> Path:
    root = repository_root(root)
    original = root / path
    if original.is_symlink():
        raise RepositoryError("Symlinks are not allowed")
    candidate = original.resolve()
    try:
        candidate.relative_to(root)
    except ValueError as exc:
        raise RepositoryError("Path is outside the approved repository") from exc
    if any(part in EXCLUDED for part in candidate.relative_to(root).parts):
        raise RepositoryError("Path is excluded from repository inspection")
    if is_secret_path(candidate.relative_to(root)):
        raise RepositoryError("Secret-like files are not available")
    return candidate

def iter_files(root: Path = ROOT):
    root = repository_root(root)
    for current, dirs, names in os.walk(root, followlinks=False):
        dirs[:] = [d for d in dirs if d not in EXCLUDED and not (Path(current) / d).is_symlink()]
        for name in names:
            path = Path(current) / name
            relative = path.relative_to(root)
            if path.is_symlink() or is_secret_path(relative):
                continue
            if any(part in EXCLUDED for part in relative.parts) or path.suffix.lower() not in TEXT_SUFFIXES:
                continue
            try:
                if path.stat().st_size <= MAX_FILE_BYTES:
                    yield path
            except OSError:
                continue


def build_repository_index(root: Path = ROOT) -> dict:
    """Index safe file metadata and bounded text chunks in the local SQLite vector store."""
    from src.services.vector_store import index_chunks
    root = repository_root(root)
    language_by_suffix = {".py": "Python", ".js": "JavaScript", ".jsx": "JavaScript", ".ts": "TypeScript", ".tsx": "TypeScript", ".md": "Markdown", ".json": "JSON", ".toml": "TOML", ".yaml": "YAML", ".yml": "YAML", ".sql": "SQL"}
    symbol_pattern = re.compile(r"^\s*(?:async\s+)?(?:def|class|function)\s+([A-Za-z_][A-Za-z0-9_]*)|^\s*(?:export\s+)?class\s+([A-Za-z_][A-Za-z0-9_]*)", re.MULTILINE)
    entries = []
    chunks = []
    for path in iter_files(root):
        relative = path.relative_to(root).as_posix()
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        content = "\n".join(lines)
        symbols = [next(group for group in match.groups() if group) for match in symbol_pattern.finditer(content)][:100]
        entries.append({"path": relative, "language": language_by_suffix.get(path.suffix.lower(), "Text"), "symbols": symbols, "is_documentation": path.name.lower().startswith(("readme", "contributing")) or "docs" in path.parts, "is_dependency_manifest": path.name in {"pyproject.toml", "requirements.txt", "package.json", "Pipfile"}})
        for offset in range(0, len(lines), 20):
            excerpt = "\n".join(lines[offset:offset + 20])[:3000]
            if excerpt.strip():
                chunks.append({"path": relative, "start_line": offset + 1, "content": excerpt})
    sha = snapshot_sha(root)
    vector_count = index_chunks(chunks, sha, str(root))
    return {"repository_sha": sha, "file_count": len(entries), "vector_count": vector_count, "vector_store": "local-sqlite-feature-hash", "files": entries[:1000]}

def semantic_search_code(query: str, limit: int = 5, root: Path = ROOT) -> list[dict]:
    from src.services.vector_store import search_vectors
    root = repository_root(root)
    return search_vectors(query, snapshot_sha(root), str(root), limit)

def _matches_glob(relative: str, path_glob: str) -> bool:
    return fnmatch.fnmatch(relative, path_glob) or (path_glob.startswith("**/") and fnmatch.fnmatch(relative, path_glob[3:]))

def list_files(path_glob: str = "**/*", root: Path = ROOT) -> list[str]:
    root = repository_root(root)
    return [p.relative_to(root).as_posix() for p in iter_files(root) if _matches_glob(p.relative_to(root).as_posix(), path_glob)][:500]

def search_code(query: str, path_glob: str | None = None, root: Path = ROOT) -> list[CodeMatch]:
    if not query.strip():
        raise RepositoryError("Search query cannot be empty")
    root = repository_root(root)
    matches = []
    total_chars = 0
    for path in iter_files(root):
        relative = path.relative_to(root).as_posix()
        if path_glob and not _matches_glob(relative, path_glob):
            continue
        try:
            for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if query.casefold() in line.casefold():
                    excerpt = line[:500]
                    matches.append(CodeMatch(path=relative, line=number, text=excerpt))
                    total_chars += len(excerpt)
                    if len(matches) >= 100 or total_chars >= MAX_OUTPUT_CHARS:
                        return matches
        except OSError:
            continue
    return matches

def read_file(path: str, start_line: int = 1, end_line: int = 120, root: Path = ROOT) -> FileExcerpt:
    if start_line < 1 or end_line < start_line or end_line - start_line + 1 > 200:
        raise RepositoryError("Line range must be valid and no wider than 200 lines")
    target = _safe_path(path, root)
    if not target.is_file() or target.suffix.lower() not in TEXT_SUFFIXES or target.stat().st_size > MAX_FILE_BYTES:
        raise RepositoryError("File is unavailable or exceeds the inspection limit")
    lines = target.read_text(encoding="utf-8", errors="replace").splitlines()
    content = "\n".join(lines[start_line - 1:end_line])[:MAX_OUTPUT_CHARS]
    return FileExcerpt(path=target.relative_to(repository_root(root)).as_posix(), start_line=start_line, end_line=min(end_line, len(lines)), content=content, repository_sha=snapshot_sha(root))

def inspect_dependencies(root: Path = ROOT) -> dict:
    result = {}
    for name in ("pyproject.toml", "requirements.txt", "package.json", "Pipfile"):
        path = root / name
        if path.is_file() and not path.is_symlink() and path.stat().st_size <= MAX_FILE_BYTES:
            result[name] = path.read_text(encoding="utf-8", errors="replace")[:MAX_OUTPUT_CHARS]
    return result

def discover_tests(root: Path = ROOT) -> list[str]:
    root = repository_root(root)
    return [p.relative_to(root).as_posix() for p in iter_files(root) if p.name.startswith("test_") or p.name.endswith("_test.py")][:100]

def run_allowlisted_tests(test_target: str, root: Path = ROOT) -> TestSummary:
    root = repository_root(root)
    allowed = discover_tests(root)
    if test_target not in allowed and test_target not in {"all", "tests"}:
        raise RepositoryError("Test target is not in the discovered pytest allowlist")
    tests_dir = root / "tests"
    if test_target in {"all", "tests"}:
        if not tests_dir.is_dir() or tests_dir.is_symlink():
            raise RepositoryError("No tests directory is available")
        target = str(tests_dir)
    else:
        target = str(_safe_path(test_target, root))
    try:
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", target], cwd=root, capture_output=True, text=True, timeout=TOOL_TIMEOUT, shell=False)
        output = (result.stdout + result.stderr)[-MAX_OUTPUT_CHARS:]
        return TestSummary(target=test_target, passed=result.returncode == 0, exit_code=result.returncode, output=output)
    except subprocess.TimeoutExpired as exc:
        output = ((exc.stdout or "") + (exc.stderr or ""))[-MAX_OUTPUT_CHARS:] if isinstance(exc.stdout, str) else "Test execution timed out"
        return TestSummary(target=test_target, passed=False, exit_code=-1, output=output, timed_out=True)

def _check_diff_hunks(diff: str, root: Path) -> list[str]:
    issues = []
    current_path = None
    hunk_start = None
    expected_lines = []
    file_hunks = 0

    def check_hunk():
        if hunk_start is None or current_path is None:
            return
        try:
            target = _safe_path(current_path, root)
            actual = target.read_text(encoding="utf-8", errors="replace").splitlines()
            start = max(hunk_start - 1, 0)
            if actual[start:start + len(expected_lines)] != expected_lines:
                issues.append(f"Diff context does not match the current file: {current_path}")
        except (RepositoryError, OSError) as exc:
            issues.append(str(exc))

    def finish_file():
        nonlocal file_hunks
        check_hunk()
        if current_path is not None and file_hunks == 0:
            issues.append(f"Diff has no valid hunk for: {current_path}")

    for line in diff.splitlines():
        if line.startswith("diff --git "):
            finish_file()
            match = re.match(r"^diff --git a/(.*?) b/(.*?)$", line)
            current_path = match.group(1) if match else None
            hunk_start = None
            expected_lines = []
            file_hunks = 0
        elif line.startswith("@@"):
            check_hunk()
            match = re.match(r"^@@ -(\d+)(?:,\d+)? \+\d+(?:,\d+)? @@", line)
            if not match:
                issues.append("Malformed unified diff hunk header")
                hunk_start = None
                expected_lines = []
                continue
            hunk_start = int(match.group(1))
            expected_lines = []
            file_hunks += 1
        elif hunk_start is not None:
            if line.startswith((" ", "-")):
                expected_lines.append(line[1:])
            elif line.startswith(("+", "\\")):
                continue
            else:
                check_hunk()
                hunk_start = None
                expected_lines = []
    finish_file()
    if not file_hunks and not issues:
        issues.append("Diff contains no hunks")
    return issues

def validate_diff_scope(diff: str, base_sha: str, root: Path = ROOT) -> PatchValidation:
    issues = []
    current = snapshot_sha(root)
    if base_sha != current:
        issues.append("Repository snapshot changed; regenerate the proposal and request review again")
    if not diff.startswith("diff --git "):
        issues.append("Proposal must be a unified git diff")
    paths = re.findall(r"^diff --git a/(.*?) b/(.*?)$", diff, flags=re.MULTILINE)
    changed = []
    for old, new in paths:
        changed.extend([old, new])
        for item in (old, new):
            try:
                target = _safe_path(item, root)
                if target.suffix.lower() not in TEXT_SUFFIXES:
                    issues.append(f"Unsupported file type: {item}")
            except RepositoryError as exc:
                issues.append(str(exc))
    if not paths:
        issues.append("Diff contains no file changes")
    if len(set(changed)) > 5:
        issues.append("A proposal may touch at most five files")
    if any(line.startswith(("+++ /dev/null", "--- /dev/null")) for line in diff.splitlines()):
        issues.append("File deletion proposals are not accepted")
    issues.extend(_check_diff_hunks(diff, root))
    return PatchValidation(valid=not issues, base_sha=base_sha, issues=issues)

def apply_approved_patch(proposal: PatchProposal, approval_token: str, expected_token: str, root: Path = ROOT) -> None:
    if not approval_token or approval_token != expected_token:
        raise RepositoryError("Explicit local approval is required")
    validation = validate_diff_scope(proposal.diff, proposal.base_sha, root)
    if not validation.valid:
        raise RepositoryError("; ".join(validation.issues))
    raise RepositoryError("Patch application is intentionally disabled in this portfolio demo; review and apply the diff manually")
