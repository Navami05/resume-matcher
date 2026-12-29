from matcher.cli import main


def test_cli_prints_score(tmp_path, capsys):
    path = tmp_path / "sample.txt"
    path.write_text("Python and Docker", encoding="utf-8")

    main([str(path), str(path)])

    assert "Score:   100.0/100" in capsys.readouterr().out