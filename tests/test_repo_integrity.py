import pathlib
import tomllib
import yaml

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent


def test_default_config_valid():
    config_path = REPO_ROOT / "config" / "default.toml"
    assert config_path.exists()
    with config_path.open("rb") as f:
        config = tomllib.load(f)
    assert "corpus" in config
    assert "output" in config
    assert (REPO_ROOT / config["corpus"]["corpus_plan"]).exists()
    assert (REPO_ROOT / config["corpus"]["staff_registry"]).exists()
    assert (REPO_ROOT / config["corpus"]["fact_ledger"]).exists()


def test_corpus_yaml_files_parse():
    for rel_path in [
        "corpus/corpus.yml",
        "corpus/staff.yml",
        "corpus/fact-ledger.yaml",
    ]:
        path = REPO_ROOT / rel_path
        assert path.exists(), f"Missing {rel_path}"
        with path.open("r", encoding="utf-8") as f:
            data = yaml.safe_load(f)
        assert data is not None


def test_scripts_compile():
    for script_name in ["generate_visuals.py", "render_pdfs.py"]:
        script_path = REPO_ROOT / "scripts" / script_name
        assert script_path.exists()
        source = script_path.read_text(encoding="utf-8")
        compile(source, str(script_path), "exec")
