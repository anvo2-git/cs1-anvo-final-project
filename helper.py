from datetime import datetime
import pytz
import argparse

def current_time():
    # Define the CST timezone
    cst_timezone = pytz.timezone('America/Chicago')

    # Get the current time in CST
    current_cst_time = datetime.now(cst_timezone)

    # Format and print the result
    formatted_cst_time = current_cst_time.strftime("%a %m %d %H:%M:%S %Z %Y")

    return current_cst_time

cst_timezone = pytz.timezone('America/Chicago')
right_now = datetime.now(cst_timezone)

widths = {
        "id": 4,
        "age": 4,
        "due_date": 11,
        "priority": 11,
        "task": 20,
        "created": 28,
        "completed": 25,
        }

header_line = (
        f"{'ID':<{widths['id']}}"
        f"{'Age':<{widths['age']}}"
        f"{'Due Date':<{widths['due_date']}}"
        f"{'Priority':<{widths['priority']}}"
        f"{'Task':<{widths['task']}}"
        )
header_line_report = header_line + (
        f"{'Created':<{widths['created']}}"
        f"{'Completed':<{widths['completed']}}"
        )
separator_line = (
        f"{'-' * (widths['id'] - 2):<{widths['id']}}"
        f"{'-' * (widths['age'] - 1):<{widths['age']}}"
        f"{'-' * (widths['due_date'] - 4):<{widths['due_date']}}"
        f"{'-' * (widths['priority'] - 4):<{widths['priority']}}"
        f"{'-' * (widths['task'] - 4):<{widths['task']}}"
        )

separator_line_report = separator_line + (
        f"{'-' * (widths['created'] - 4):<{widths['created']}}"
        f"{'-' * (widths['completed'] - 4):<{widths['completed']}}"
        )

