#!/usr/bin/env python3
"""Standalone route prompt generator."""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate context-aware prompt for missing route.")
    parser.add_argument("--endpoint", required=True, help="Missing/target route (e.g. /foo/bar)")
    parser.add_argument("--goal", default="", help="Desired route behavior")
    parser.add_argument("--wireframe", default="", help="Wireframe notes")
    parser.add_argument("--screenshot", default="", help="Screenshot filename/path")
    parser.add_argument("--output-dir", default="output", help="Output directory")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    root = Path.cwd()
    output_dir = (root / args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)

    goal = args.goal.strip() or "Create a route with a top abstract and progressively deeper evidence layers."
    wireframe = args.wireframe.strip() or "Header -> summary -> cards -> explorer"
    screenshot = args.screenshot.strip() or "(none)"
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    prompt = "\n".join(
        [
            "Continue building this site.",
            "",
            f"Target route: {args.endpoint}",
            "Current status: route may not exist yet (404-to-feature request).",
            f"Desired behavior: {goal}",
            f"Wireframe notes: {wireframe}",
            f"Screenshot reference: {screenshot}",
            "",
            "Requirements:",
            "1) Add plain-language abstract at top.",
            "2) Add summary -> evidence -> deep details flow.",
            "3) Keep style consistent with existing app design language.",
            "4) Return implementation with code changes.",
        ]
    )

    prompt_path = output_dir / f"route_prompt_{stamp}.md"
    prompt_path.write_text(prompt + "\n", encoding="utf-8")
    print(prompt_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
