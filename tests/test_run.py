"""The run entry point's guards (no parser is run)."""

import pytest

from tools import run


def test_existing_run_folder_is_never_overwritten(tmp_path, monkeypatch):
    (tmp_path / "2026-01-01").mkdir()
    monkeypatch.setattr(run, "RUNS", tmp_path)
    with pytest.raises(SystemExit, match="never overwritten"):
        run.prepare("2026-01-01", allow_dirty=True)


def test_dirty_tree_is_refused(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "RUNS", tmp_path)
    monkeypatch.setattr(run, "clean_tree", lambda: False)
    with pytest.raises(SystemExit, match="not clean"):
        run.prepare("2026-01-02", allow_dirty=False)
    assert run.prepare("2026-01-02", allow_dirty=True) == tmp_path / "2026-01-02"


def test_run_uses_only_the_run_parsers(tmp_path, monkeypatch):
    """The Rust appendix adapters are in the registry but not in a pinned run (the 2026-11-30 run failed on them)."""
    calls = []
    monkeypatch.setattr(run, "RUNS", tmp_path)
    monkeypatch.setattr(run, "clean_tree", lambda: True)
    monkeypatch.setattr(run, "PREDICTIONS", tmp_path / "predictions")
    monkeypatch.setattr(run, "sh", lambda *a: (calls.append(a), (tmp_path / "predictions").mkdir(exist_ok=True)))
    monkeypatch.setattr(run, "write_run_json", lambda *a: None)
    run.full_run("2026-01-03", skip_speed=False, allow_dirty=False)
    assert run.RUN_PARSERS == ["doorplate", "usaddress", "libpostal"]
    for call in calls:
        if call[0] in ("tools.sets.predict", "tools.bench.speed"):
            assert list(call[call.index("--parsers") + 1 :]) == run.RUN_PARSERS
    assert sum(c[0] == "tools.sets.predict" for c in calls) == len(run.SETS)
    assert any(c[0] == "tools.bench.speed" for c in calls)


def test_releases_highest_per_minor_and_all():
    from tools.releases import highest_per_minor, vkey

    rels = sorted(["0.1.0", "0.3.0", "0.3.1", "0.10.0", "0.7.2", "0.7.10"], key=vkey)
    assert highest_per_minor(rels) == ["0.1.0", "0.3.1", "0.7.10", "0.10.0"]
    assert rels == ["0.1.0", "0.3.0", "0.3.1", "0.7.2", "0.7.10", "0.10.0"]
