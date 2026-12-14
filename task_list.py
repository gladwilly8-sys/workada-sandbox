"""List open tasks from the sample data."""

import argparse
from datetime import date
import json
from pathlib import Path


TASKS_FILE = Path(__file__).with_name("tasks.json")


def parse_cutoff(value: str) -> date:
    message = "expected a valid date in YYYY-MM-DD format"
    try:
        cutoff = date.fromisoformat(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError(message) from error
    if cutoff.isoformat() != value:
        raise argparse.ArgumentTypeError(message)
    return cutoff


def main() -> None:
    parser = argparse.ArgumentParser(description="List open tasks.")
    parser.add_argument(
        "--due-by",
        metavar="YYYY-MM-DD",
        type=parse_cutoff,
        help="include only open tasks due on or before this date",
    )
    args = parser.parse_args()

    with TASKS_FILE.open(encoding="utf-8") as task_file:
        tasks = json.load(task_file)

    for task in tasks:
        if task["completed"]:
            continue
        if args.due_by is not None:
            due_date = task["due_date"]
            if due_date is None or date.fromisoformat(due_date) > args.due_by:
                continue
        print(task["title"])


if __name__ == "__main__":
    main()
