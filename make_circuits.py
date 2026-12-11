"""Схемы SimulIDE для лабораторной работы №3 (вариант 1: LED PB1, кнопка PB2)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from simgen import Circuit  # noqa: E402

for task in ("Task1", "Task2"):
    c = Circuit()
    c.led_down("PB1", x=88, color="Red")
    c.button_pullup("PB2", x=168)
    c.save(ROOT / task / f"{task.lower()}.sim1")
print("circuits ok")
