# Task List Sandbox

A small Python command-line app for listing open tasks. The repository uses fictional tasks and has no third-party dependencies.

## Run locally

Open this folder in VS Code and use Python 3.10 or newer from its integrated terminal.

```sh
python task_list.py
```

To narrow the list to dated tasks due on or before a cutoff, use:

```sh
python task_list.py --due-by 2026-01-12
```

This prints `Update help text` and `Review onboarding copy`. The cutoff is inclusive.
Completed tasks are always excluded, and undated tasks are omitted only when a cutoff is set.

## Test

```sh
python -m unittest discover -s tests -v
```
