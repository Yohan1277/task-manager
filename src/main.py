import argparse


def add_task(tasks, task):
    """Добавляет задачу в список."""
    tasks.append(task)
    return tasks


def list_tasks(tasks):
    """Возвращает список задач."""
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

    parser.add_argument(
        "task",
        nargs="?",
        help="Название задачи"
    )

    args = parser.parse_args()

    tasks = []

    if args.action == "add":
        if not args.task:
            parser.error("Для добавления задачи укажите её название")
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