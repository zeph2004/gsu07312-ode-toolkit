"""Main CLI entry point for the GSU 07312 Differential Equations ODE Toolkit."""

from __future__ import annotations

import argparse
from typing import Callable, Sequence

from ai import io_helpers
from ai.io_helpers import (
    BackRequested,
    CancelRequested,
    print_banner,
    print_header,
    read_choice,
    set_ascii_mode,
    style_error,
    style_muted,
)
import part_a
import part_b
import part_c
import part_d
import tests


def _parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    """Parse minimal command-line flags."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="GSU 07312 ODE Solver Toolkit (Arusha Technical College).",
    )
    parser.add_argument(
        "--ascii",
        action="store_true",
        help="Use plain ASCII borders and symbols for non-UTF-8 terminals.",
    )
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> None:
    """Run the top-level interactive CLI menu loop."""
    args = _parse_args(argv)
    if args.ascii:
        set_ascii_mode(True)

    dash = "-" if io_helpers.ASCII_MODE else "—"
    menu: dict[str, str] = {
        "1": f"Part A {dash} First-Order ODEs",
        "2": f"Part B {dash} Second-Order Constant-Coefficient ODEs",
        "3": f"Part C {dash} Newton's Law of Cooling (Euler & RK4)",
        "4": f"Part D {dash} Laplace Transform IVP",
        "5": f"Part E {dash} Run Automated Verification Suite",
        "6": "Quit",
    }
    # Map menu choices to their corresponding module handlers.
    dispatch: dict[str, Callable[[], object]] = {
        "1": part_a.run_cli,
        "2": part_b.run_cli,
        "3": part_c.run_cli,
        "4": part_d.run_cli,
        "5": tests.run_cli,
    }

    print_banner("GSU 07312 ODE Toolkit", "Arusha Technical College | Group 6")

    while True:
        print_header("Main Menu")
        try:
            choice = read_choice("Select an option (q=quit)", menu, allow_back=True, allow_quit=True)
        except BackRequested:
            print(style_muted("Already at the main menu. Choose 6 or 'q' to quit."))
            continue
        except (CancelRequested, KeyboardInterrupt):
            print("\nExiting GSU 07312 ODE Toolkit. Goodbye.")
            return

        if choice == "6":
            print("Exiting GSU 07312 ODE Toolkit. Goodbye.")
            return

        action = dispatch[choice]
        try:
            action()
        except BackRequested:
            print(style_muted("Returned to main menu."))
        except CancelRequested:
            print(style_muted("Action cancelled. Returned to main menu."))
        except KeyboardInterrupt:
            print(style_muted("\nInterrupted. Returned to main menu."))
        except Exception as exc:
            print(style_error(f"Unexpected error: {exc}"))


if __name__ == "__main__":
    main()
