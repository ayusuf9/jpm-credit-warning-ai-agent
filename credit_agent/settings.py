"""Settings: where the keys are read from, which model is used, where files are kept.

Keys go in a file called `.env` in the project folder (copy `.env.example`).
A variable already set in your shell takes priority over the file.
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_env(path=ROOT / ".env"):
    """Read KEY=VALUE lines from `.env` into the environment."""
    if not Path(path).exists():
        return
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if value:
            os.environ.setdefault(key.strip(), value)


load_env()

# The model and reasoning effort used in the paper's test. Change them in `.env` if you want to.
MODEL = os.environ.get("CREDIT_AGENT_MODEL", "claude-sonnet-5-5")
EFFORT = os.environ.get("CREDIT_AGENT_EFFORT", "medium")

# Downloaded SEC filings and the credit-spread series are kept here so they are fetched only once.
CACHE = Path(os.environ.get("CREDIT_AGENT_CACHE", ROOT / "cache"))
# One folder per assessment is written here.
RUNS = ROOT / "runs"
