"""List open tasks from the sample data."""

import argparse
import json
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def main() -> None:
    parser = argparse.ArgumentParser(description="List open tasks.")
    parser.parse_args()

    with TASKS_FILE.open(encoding="utf-8") as task_file:
        tasks = json.load(task_file)

    for task in tasks:
        if not task["completed"]:
            print(task["title"])


if __name__ == "__main__":
    main()
