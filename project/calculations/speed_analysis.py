# Member: Amr Khaled - speed scenarios (walking, car, train), speed graph, interpretation
import numpy as np
import matplotlib.pyplot as plt
from calculations.doppler import doppler_shift, kmh_to_ms

# name: speed in km/h
SPEED_SCENARIOS = {"Walking": 5, "Car": 100, "High-speed train": 300}

def speed_table(fc, theta_deg=0):
    rows = []
    for name, kmh in SPEED_SCENARIOS.items():
        fd = doppler_shift(fc, kmh_to_ms(kmh), theta_deg)
        rows.append((name, kmh, fd))
    return rows

def plot_speed_graph(fc, theta_deg=0, max_kmh=350, save_path=None, show=False):
    """Doppler Shift vs Speed"""
    speed_kmh = np.linspace(0, max_kmh, 200)
    fd = doppler_shift(fc, kmh_to_ms(speed_kmh), theta_deg)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(speed_kmh, fd, color='blue', label=f'fc = {fc/1e9:g} GHz, theta = {theta_deg:g} deg')
    for i, (name, kmh, fdv) in enumerate(speed_table(fc, theta_deg)):
        ax.plot(kmh, fdv, marker='o', color='C' + str(i + 1), linestyle='', label=f'{name} ({kmh} km/h)')
    ax.axhline(y=0, color='black')
    ax.axvline(x=0, color='black')
    ax.set_xlabel('Speed (km/h)')
    ax.set_ylabel('Doppler Shift (Hz)')
    ax.set_title('Doppler Shift vs Speed')
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=120)
    if show:
        plt.show()
    return fig

def speed_interpretation(fc, theta_deg=0):
    text = ""
    for name, kmh, fd in speed_table(fc, theta_deg):
        text += f"{name} ({kmh} km/h): fD = {fd:.1f} Hz\n"
    text += "Doppler shift grows linearly with speed (fD = v/lambda * cos(theta))."
    return text
