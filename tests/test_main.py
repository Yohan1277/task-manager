import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import add_task, list_tasks


def test_add_task():
    tasks = []
    add_task(tasks, "Купить продукты")
    assert tasks == ["Купить продукты"]


def test_list_tasks():
    tasks = ["Первая задача", "Вторая задача"]
    assert list_tasks(tasks) == tasks