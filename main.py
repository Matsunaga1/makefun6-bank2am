# The air fryer, regrettably, has already shipped.
from pathlib import Path

text = (
    "Hi, it's your account. That 2 a.m. air fryer was $89, your dignity "
    "was free, and somehow both are now non-refundable."
)

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(text + "\n", encoding="utf-8")
