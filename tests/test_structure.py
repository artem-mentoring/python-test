import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent


def test_exactly_fifteen_levels() -> None:
    levels = sorted(path for path in (ROOT / "levels").iterdir() if path.is_dir())
    assert len(levels) == 15


def test_each_level_has_ten_tasks() -> None:
    for level in range(1, 16):
        manifest_path = ROOT / "levels" / f"level_{level:02d}" / "tasks_manifest.json"
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        assert len(data) == 10
        for task_number in range(1, 11):
            task_dir = ROOT / "levels" / f"level_{level:02d}" / "tasks" / f"task_{task_number:02d}"
            assert (task_dir / "README.md").exists()
            assert (task_dir / "README.ru.md").exists()
            assert (task_dir / "starter.py").exists()
            assert (task_dir / "example_output.txt").exists()
