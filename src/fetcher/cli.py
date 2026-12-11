import argparse

from . import __version__


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="fetcher", description="Concurrent web fetcher")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument("urls", nargs="*", help="URLs to fetch")
    args = parser.parse_args(argv)
    print(f"Got {len(args.urls)} URL(s). Fetching comes next.")
    return 0