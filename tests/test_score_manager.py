from game.score_manager import ScoreManager
from tempfile import TemporaryDirectory
from pathlib import Path

def test_persistence_reset_and_corruption():
    # Keep test files under the project because some Windows installs restrict
    # pytest's default per-user temporary directory.
    with TemporaryDirectory(dir=Path.cwd()) as folder:
        path=Path(folder)/"data.json"; s=ScoreManager(path); s.record("human","EASY",5); s.record("draw")
        loaded=ScoreManager(path); assert loaded.total_games==2 and loaded.data["human_wins"]==1
        loaded.reset(); assert loaded.total_games==0
        path.write_text("broken",encoding="utf-8"); assert ScoreManager(path).total_games==0
        path.write_text('{"human_wins": 2, "history": [{"result": "bad"}, null]}', encoding="utf-8")
        safe = ScoreManager(path)
        assert safe.data["human_wins"] == 2 and safe.data["history"] == []

def test_score_manager_handles_missing_file_and_rejects_bad_results():
    with TemporaryDirectory(dir=Path.cwd()) as folder:
        manager = ScoreManager(Path(folder) / "not-created.json")
        assert manager.total_games == 0
        try:
            manager.record("unknown")
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid results should be rejected")
