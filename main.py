"""
Vampire Spawn Duel - one engine, two views.

    python main.py              the plain text view required by the PDF (default)
    python main.py --view tui   the full-screen Pokemon-style terminal UI
"""

import argparse


def main():
    parser = argparse.ArgumentParser(
        description="Vampire Spawn Duel: one engine, two views."
    )
    parser.add_argument(
        "--view",
        choices=("plain", "tui"),
        default="plain",
        help="plain = PDF-required text view (default); tui = full-screen UI",
    )
    args = parser.parse_args()

    if args.view == "tui":
        try:
            import tui_view
            tui_view.main()
        except ImportError:
            print("The TUI view needs curses. On Windows run: pip install windows-curses")
    else:
        import plain_view
        plain_view.main()


if __name__ == "__main__":
    main()