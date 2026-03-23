import sys
from src.app import main


def test_main_default_mode_prints_ready(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["app.py"])

    exit_code = main()
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "KIP Platform Application v1.0.0" in captured.out
    assert "Application is ready." in captured.out


def test_main_version_flag_prints_version(capsys, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["app.py", "--version"])

    exit_code = main()
    captured = capsys.readouterr()

    assert exit_code == 0
    assert "v1.0.0" in captured.out
