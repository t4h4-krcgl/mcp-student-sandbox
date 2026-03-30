from collections.abc import Iterable


TAX_RATE = 1.15
DEFAULT_LOG_PATH = "log.txt"


def calculate_total(amount: float, tax_rate: float = TAX_RATE) -> float:
    """Return the taxed total for a single amount."""
    return amount * tax_rate


def format_total_message(total: float) -> str:
    """Build the console message for a single total value."""
    return f"Total: {total:.2f}"


def append_results_to_log(results: list[float], log_path: str = DEFAULT_LOG_PATH) -> None:
    """Append processed results as a single line to the log file."""
    with open(log_path, "a", encoding="utf-8") as file:
        file.write(f"{results}\n")


def process_data(data: Iterable[float]) -> list[float]:
    """Process input amounts, print each total, and persist results to log."""
    results: list[float] = []

    for amount in data:
        total = calculate_total(amount)
        print(format_total_message(total))
        results.append(total)

    append_results_to_log(results)
    return results
