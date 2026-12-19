import pytest
from src.services.repository import build_repository_index
from src.services.repository import RepositoryError, list_files, read_file, search_code, discover_tests, validate_diff_scope, snapshot_sha, run_allowlisted_tests

def make_repo(tmp_path):
    (tmp_path/"app.py").write_text("def hello():\n    return 'world'\n",encoding="utf-8")
    (tmp_path/"README.md").write_text("# Demo\n",encoding="utf-8")
    (tmp_path/".env").write_text("API_KEY=private",encoding="utf-8")
    (tmp_path/"private.pem").write_text("PRIVATE KEY",encoding="utf-8")
    (tmp_path/"test_app.py").write_text("def test_ok():\n    assert True\n",encoding="utf-8")
    (tmp_path/"tests").mkdir()
    (tmp_path/"tests"/"test_sample.py").write_text("def test_sample():\n    assert 2 + 2 == 4\n",encoding="utf-8")
    return tmp_path

def test_list_and_search_exclude_secret_files(tmp_path):
    root=make_repo(tmp_path)
    assert ".env" not in list_files(root=root)
    assert search_code("hello",root=root)[0].path=="app.py"

def test_read_file_returns_repository_snapshot(tmp_path):
    root=make_repo(tmp_path)
    excerpt=read_file("app.py",1,2,root=root)
    assert "return" in excerpt.content
    assert excerpt.repository_sha==snapshot_sha(root)

def test_path_traversal_and_secret_are_rejected(tmp_path):
    root=make_repo(tmp_path)
    with pytest.raises(RepositoryError): read_file("../outside.txt",root=root)
    with pytest.raises(RepositoryError): read_file(".env",root=root)
    with pytest.raises(RepositoryError): read_file("private.pem",root=root)
    assert "private.pem" not in list_files(root=root)

def test_test_discovery_and_allowlist(tmp_path):
    root=make_repo(tmp_path)
    assert "tests/test_sample.py" in discover_tests(root)
    with pytest.raises(RepositoryError): run_allowlisted_tests("echo hi",root=root)

def test_test_runner_uses_tests_directory(tmp_path):
    root=make_repo(tmp_path)
    result=run_allowlisted_tests("all",root=root)
    assert result.passed

def test_stale_sha_invalidates_patch(tmp_path):
    root=make_repo(tmp_path)
    result=validate_diff_scope("diff --git a/app.py b/app.py\n","stale",root)
    assert not result.valid
    assert any("snapshot changed" in issue for issue in result.issues)

def test_secret_target_is_invalid(tmp_path):
    root=make_repo(tmp_path)
    result=validate_diff_scope("diff --git a/.env b/.env\n",snapshot_sha(root),root)
    assert not result.valid

def test_repository_index_tracks_language_symbols_and_docs(tmp_path):
    root=make_repo(tmp_path)
    index=build_repository_index(root)
    app=next(item for item in index["files"] if item["path"]=="app.py")
    assert app["language"]=="Python"
    assert "hello" in app["symbols"]
    assert any(item["is_documentation"] for item in index["files"])
    assert all(item["path"]!=".env" for item in index["files"])

def test_working_tree_change_invalidates_snapshot(tmp_path):
    root=make_repo(tmp_path)
    before=snapshot_sha(root)
    (root/"app.py").write_text("def changed():\n    return True\n",encoding="utf-8")
    assert snapshot_sha(root)!=before

def test_repository_parent_named_private_does_not_hide_files(tmp_path):
    root=tmp_path/"private"
    root.mkdir()
    make_repo(root)
    assert "app.py" in list_files(root=root)

def test_patch_hunk_must_match_current_file(tmp_path):
    root=make_repo(tmp_path)
    base=snapshot_sha(root)
    valid="diff --git a/app.py b/app.py\n--- a/app.py\n+++ b/app.py\n@@ -1,1 +1,1 @@\n-def hello():\n+def hello(name=None):\n"
    assert validate_diff_scope(valid,base,root).valid
    invalid=valid.replace("def hello():","def missing():")
    result=validate_diff_scope(invalid,base,root)
    assert not result.valid
    assert any("context does not match" in issue for issue in result.issues)
