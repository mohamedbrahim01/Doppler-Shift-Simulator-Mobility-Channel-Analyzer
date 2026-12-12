# Member: Mostafa Abdo - angle scenarios (0, 45, 90, 180), angle graph, explanation
import numpy as np
import matplotlib.pyplot as plt
from calculations.doppler import doppler_shift

ANGLES = [0, 45, 90, 180]
ANGLE_MEANING = {0: "moving straight toward Tx (maximum +fD)",
                 45: "moving partly toward Tx (fD = 0.707 x max)",
                 90: "moving perpendicular (fD = 0)",
                 180: "moving straight away from Tx (maximum -fD)"}

def angle_table(fc, v):
    return [(a, doppler_shift(fc, v, a), ANGLE_MEANING[a]) for a in ANGLES]

def plot_angle_graph(fc, v, save_path=None, show=False):
    """Doppler Shift vs Angle"""
    theta = np.linspace(0, 360, 361)
    fd = doppler_shift(fc, v, theta)
    fig, ax = plt.subplots(figsize=(8, 5))
    ax.plot(theta, fd, color='red', label=f'fc = {fc/1e9:g} GHz, v = {v*3.6:g} km/h')
    for a, fdv, _ in angle_table(fc, v):
        ax.plot(a, fdv, marker='o', color='blue', linestyle='')
        ax.annotate(f'{a} deg', (a, fdv), textcoords='offset points', xytext=(5, 5))
    ax.axhline(y=0, color='black')
    ax.set_xticks(np.arange(0, 361, 45))
    ax.set_xlabel('Angle of motion (degrees)')
    ax.set_ylabel('Doppler Shift (Hz)')
    ax.set_title('Doppler Shift vs Angle')
    ax.grid(True)
    ax.legend()
    fig.tight_layout()
    if save_path:
        fig.savefig(save_path, dpi=120)
    if show:
        plt.show()
    return fig
