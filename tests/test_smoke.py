def test_project_has_application_entrypoint():
    from pathlib import Path
    assert Path("run.py").exists()
    assert Path("app/models.py").exists()
