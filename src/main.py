
import argparse
import json
from pathlib import Path

TASKS_FILE = Path(__file__).resolve().parent.parent / "tasks.json"


def load_tasks():
    if TASKS_FILE.exists():
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


def save_tasks(tasks):
    with open(TASKS_FILE, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


def add_task(tasks, task):
    tasks.append(task)
    save_tasks(tasks)
    return tasks


def list_tasks(tasks):
    return tasks


def main():
    parser = argparse.ArgumentParser(
        description="Task Manager — менеджер задач"
    )

    parser.add_argument(
        "action",
        choices=["add", "list"],
        help="Действие: добавить или показать задачи"
    )

    parser.add_argument("task", nargs="?", help="Название задачи")

    args = parser.parse_args()
    tasks = load_tasks()

    if args.action == "add":
        if not args.task:
            parser.error("Укажите название задачи")
        add_task(tasks, args.task)
        print(f"Задача добавлена: {args.task}")

    elif args.action == "list":
        print("Список задач:")
        if tasks:
            for task in list_tasks(tasks):
                print(f"- {task}")
        else:
            print("Задач пока нет.")


if __name__ == "__main__":
    main()
