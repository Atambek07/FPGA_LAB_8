"""Скриншоты моделирования лабораторной работы №3 в SimulIDE (Xvfb).

Запуск: uv run --with python-xlib --with pillow python make_screens.py
"""
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "tools"))
from shoot import Sim, burst, calib, glow  # noqa: E402

BUTTON = (156, 136)   # толкатель кнопки на схеме (кнопка в x=168, y=136, см. make_circuits.py)

# Задание 1: светодиод мигает только пока кнопка удерживается
d = ROOT / "Task1"
out = d / "screenshots"
out.mkdir(exist_ok=True)
with Sim(d / "task1.sim1") as s, tempfile.TemporaryDirectory() as tmp:
    s.shot(out / "01_circuit.png")
    bx, by = calib(out / "01_circuit.png")(*BUTTON)
    s.start()
    s.wait(1.5)
    s.shot(out / "02_released.png")            # кнопка отпущена – светодиод не горит
    s.down(bx, by)
    s.wait(0.3)
    fr = burst(s, tmp, 12, 0.12)
    shutil.copy(max(fr, key=glow), out / "03_pressed_on.png")
    shutil.copy(min(fr, key=glow), out / "04_pressed_off.png")
    s.up()

# Задание 2: каждое нажатие переключает светодиод
d = ROOT / "Task2"
out = d / "screenshots"
out.mkdir(exist_ok=True)
with Sim(d / "task2.sim1") as s:
    s.shot(out / "01_circuit.png")
    bx, by = calib(out / "01_circuit.png")(*BUTTON)
    s.start()
    s.wait(1)
    s.shot(out / "02_start_off.png")
    s.click(bx, by)
    s.wait(1)
    s.shot(out / "03_after_1st_press.png")
    s.click(bx, by)
    s.wait(1)
    s.shot(out / "04_after_2nd_press.png")
for p in sorted(ROOT.glob("Task*/screenshots/*.png")):
    print(p.relative_to(ROOT), glow(p))
