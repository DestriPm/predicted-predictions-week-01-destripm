"""Sandbox entrypoint for predicted-predictions-week-01 (program/v1, Python 3.13, stdlib only).

Copies PREDICTED.json from the repository root (/bot) to /output/PREDICTED.json.
Live trading runs on your own infrastructure using starter/python/main.py or starter/node/bot.mjs;
this sandbox runs with no network and env_secrets: false.
"""

from __future__ import annotations

import os
import sys
import logging
from pathlib import Path
import shutil

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def main() -> int:
    logger.info("Starting sandbox entrypoint")
    bot_dir = Path(os.environ.get("MAKEFUN_BOT_DIR", "/bot"))
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    src = bot_dir / "PREDICTED.json"
    dst = output_dir / "PREDICTED.json"
    if not src.exists():
        logger.error(f"PREDICTED.json not found at {src}")
        return 1
    try:
        shutil.copyfile(src, dst)
        logger.info(f"Copied PREDICTED.json from {src} to {dst}")
    except OSError as exc:
        logger.error(f"Error: PREDICTED.json could not be copied from {bot_dir}: {exc}")
        return 1
    logger.info("Sandbox entrypoint completed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
