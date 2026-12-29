from add_mcp.cli import main


def test_cli_dry_run(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert main(["example", "-a", "cursor", "--scope", "project", "--dry-run"]) == 0
    assert not (tmp_path / ".cursor").exists()


def test_cli_invalid_env():
    assert main(["example", "-a", "cursor", "--env", "bad"]) == 1
