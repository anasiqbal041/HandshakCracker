"""Harmless simulated run for demonstrating the CLI without real captures."""

from src.console import console


def run_demo() -> None:
    console.print(
        "\n[bold cyan]Wi-Fi Handshake Cracker — Demo Mode[/bold cyan]\n"
    )
    console.print("  Capture input: simulated (no file read)")
    console.print("  Validation: simulated")
    console.print("  Cracking backend: not started")
    console.print("  Result: no password generated or saved")
    console.print(
        "\n[green]Demo complete.[/green] No network access, capture files, "
        "wordlists, Hashcat, or aircrack-ng were used."
    )
