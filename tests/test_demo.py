from src.demo import run_demo


def test_demo_reports_simulation_without_password(capsys):
    run_demo()

    output = capsys.readouterr().out
    assert "Demo Mode" in output
    assert "Cracking backend: not started" in output
    assert "no password generated or saved" in output
    assert "No network access" in output
