"""
run_tests.py - Convenience script to run tests across browsers.

Usage:
    python run_tests.py                    # Chrome only
    python run_tests.py --all-browsers     # Chrome + Firefox
    python run_tests.py --browser firefox  # Firefox only
"""
import subprocess
import sys
import argparse
import os

REPORTS_DIR = "reports"


def run_pytest(browser: str) -> int:
    """Run pytest for a single browser and return the exit code."""
    os.makedirs(REPORTS_DIR, exist_ok=True)
    report_file = os.path.join(REPORTS_DIR, f"report_{browser}.html")
    cmd = [
        sys.executable, "-m", "pytest",
        f"--browser={browser}",
        f"--html={report_file}",
        "--self-contained-html",
        "-v",
    ]
    print(f"\n{'='*60}")
    print(f"  Running tests on: {browser.upper()}")
    print(f"{'='*60}\n")
    result = subprocess.run(cmd)
    return result.returncode


def main():
    parser = argparse.ArgumentParser(description="AdNabu Test Runner")
    parser.add_argument("--browser", choices=["chrome", "firefox"], default="chrome")
    parser.add_argument("--all-browsers", action="store_true",
                        help="Run tests on Chrome and Firefox sequentially")
    args = parser.parse_args()

    browsers = ["chrome", "firefox"] if args.all_browsers else [args.browser]
    exit_codes = [run_pytest(b) for b in browsers]

    # Exit with non-zero if any browser run failed
    sys.exit(max(exit_codes))


if __name__ == "__main__":
    main()
