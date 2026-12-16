import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from main import add_task, list_tasks, main


def test_add_task():
    tasks = []
    add_task(tasks, "Купить продукты")
    assert tasks == ["Купить продукты"]


def test_list_tasks():
    tasks = ["Первая задача", "Вторая задача"]
    assert list_tasks(tasks) == tasks


def test_cli_add():
    with patch.object(sys, "argv", ["main.py", "add", "Новая задача"]):
        with patch("builtins.print") as mock_print:
            main()
            mock_print.assert_called_with("Задача добавлена: Новая задача")