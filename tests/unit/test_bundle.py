"""Bundle readers: absent files give None or empty values; present files are read as written."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "app"))

import bundle  # noqa: E402


def test_empty_folder_has_no_bundle(tmp_path):
    assert not bundle.has_bundle(tmp_path)
    assert bundle.audit(tmp_path) is None
    assert bundle.rankings_status(tmp_path) is None
    assert bundle.parameter_status(tmp_path) == {}
    assert bundle.files_present(tmp_path) == {}
    assert bundle.map_file(tmp_path) is None


def test_written_files_are_read_back(tmp_path):
    (tmp_path / "bundle_manifest.json").write_text(json.dumps({"schema_version": 1}), encoding="utf-8")
    (tmp_path / "parameter_status.json").write_text(json.dumps({"served_threshold_m": "pending"}), encoding="utf-8")
    (tmp_path / "map").mkdir()
    (tmp_path / "map" / "index.html").write_text("<html></html>", encoding="utf-8")
    assert bundle.has_bundle(tmp_path)
    assert bundle.parameter_status(tmp_path) == {"served_threshold_m": "pending"}
    assert bundle.map_file(tmp_path) == tmp_path / "map" / "index.html"


def test_environment_variable_overrides_default_folder(tmp_path, monkeypatch):
    monkeypatch.setenv(bundle.ENV_VAR, str(tmp_path))
    assert bundle.bundle_dir() == tmp_path
    monkeypatch.delenv(bundle.ENV_VAR)
    assert bundle.bundle_dir(tmp_path) == tmp_path / "bundle"


def test_source_repository_is_declared():
    assert bundle.SOURCE_REPO.startswith("https://github.com/")
    assert bundle.SOURCE_REPO.endswith("transit-desert-mapper")
