# Member: Moaz - graphs + screenshots. Run from project folder: python report/make_assets.py
import sys, os
sys.path.insert(0, os.getcwd())
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from calculations import speed_analysis, angle_analysis
from calculations.doppler import ghz_to_hz, kmh_to_ms
from main import run_all, result_text
from calculations.coherence import FADING_THRESHOLD_S

speed_analysis.plot_speed_graph(ghz_to_hz(2.1), 0, save_path="graphs/doppler_vs_speed.png")
angle_analysis.plot_angle_graph(ghz_to_hz(2.1), kmh_to_ms(100), save_path="graphs/doppler_vs_angle.png")

def fake_window(inputs, path):
    """Picture of the new Tkinter window (the real window is made by main.py)."""
    from matplotlib.patches import Rectangle
    r = run_all(*inputs)
    fig = plt.figure(figsize=(9.8, 6.4))
    fig.patch.set_facecolor('#f4f6fb')
    fig.patches.append(Rectangle((0, 0.93), 1, 0.07, transform=fig.transFigure, color='#1f4e9c'))
    fig.text(0.5, 0.96, "Doppler Shift Simulator & Mobility Channel Analyzer", color='white', ha='center', va='center', fontsize=13, weight='bold')
    fig.patches.append(Rectangle((0.01, 0.35), 0.22, 0.56, transform=fig.transFigure, fill=False, edgecolor='gray'))
    fig.text(0.02, 0.895, "Inputs", fontsize=9, weight='bold')
    names = ["Carrier frequency fc (GHz)", "Mobile speed v (km/h)", "Angle of motion (deg)", "Tx speed (km/h, optional)"]
    for i, (n, val) in enumerate(zip(names, inputs)):
        y = 0.86 - i * 0.1
        fig.text(0.02, y, n, fontsize=8)
        fig.text(0.02, y - 0.04, f" {val}", fontsize=9, bbox=dict(facecolor='white', edgecolor='gray', boxstyle='square,pad=0.3'))
    fig.text(0.115, 0.40, "Calculate", color='white', ha='center', fontsize=11, weight='bold',
             bbox=dict(facecolor='#1f4e9c', edgecolor='none', boxstyle='square,pad=0.5'))
    fig.text(0.02, 0.31, "View", fontsize=9, weight='bold')
    for k, t in enumerate(["Results", "Doppler vs Speed", "Doppler vs Angle"]):
        fig.text(0.115, 0.25 - k * 0.075, t, color='white', ha='center', fontsize=10, weight='bold',
                 bbox=dict(facecolor='#1f4e9c', edgecolor='none', boxstyle='square,pad=0.5'))
    tc = "infinite" if r["tc"] == float("inf") else f"{r['tc']:.6g} s"
    vals = [("Wavelength", f"{r['wavelength']:.6g} m"), ("Doppler shift", f"{r['fd']:.6g} Hz"),
            ("Received frequency", f"{r['fr']:.10g} Hz"), ("Coherence time", tc),
            ("Classification", r["class"]), ("Direction", r["direction"])]
    for i, (n, v) in enumerate(vals):
        x, y = 0.26 + (i % 3) * 0.245, 0.70 - (i // 3) * 0.22
        fig.patches.append(Rectangle((x, y), 0.225, 0.19, transform=fig.transFigure, facecolor='white', edgecolor='#d0d6e2'))
        fig.text(x + 0.01, y + 0.15, n, fontsize=8, color='#667')
        col = ('#c0392b' if r["class"] == "Fast Fading" else '#1e8449') if n == "Classification" else '#1f4e9c'
        import textwrap
        fig.text(x + 0.01, y + 0.12, textwrap.fill(v, 24), fontsize=10, weight='bold', color=col, va='top')
    fig.text(0.26, 0.45, textwrap.fill(r["why"] + f"  (threshold {FADING_THRESHOLD_S} s)", 95), fontsize=9, style='italic', va='top')
    fig.text(0.26, 0.36, "Channel analysis\n\n" + "\n\n".join(textwrap.fill("- " + a, 90) for a in r["advice"]), fontsize=9, va='top')
    fig.savefig(path, dpi=110)

fake_window([2.1, 100, 0, 0], "screenshots/ui_car_approaching.png")
fake_window([2.4, 5, 0, 0], "screenshots/ui_walking_slow_fading.png")
fake_window([2.1, 100, 90, 0], "screenshots/ui_zero_doppler.png")
fake_window([2.1, 100, 180, 0], "screenshots/ui_moving_away.png")
print("assets done")
