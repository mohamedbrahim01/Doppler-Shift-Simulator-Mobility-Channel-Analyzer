# Member: Nader - Doppler theory, main calculations, unit conversions
import numpy as np

C = 3e8  # speed of light (m/s)

def kmh_to_ms(v_kmh):
    return v_kmh / 3.6

def ghz_to_hz(f_ghz):
    return f_ghz * 1e9

def mhz_to_hz(f_mhz):
    return f_mhz * 1e6

def wavelength(fc):
    """lambda = c / fc  (fc in Hz, result in m)"""
    return C / fc

def doppler_shift(fc, v, theta_deg):
    """fD = (v / lambda) * cos(theta)   (v in m/s, theta in degrees)"""
    lam = wavelength(fc)
    fd = (v / lam) * np.cos(np.radians(theta_deg))
    # cos(90 deg) is ~6e-17 in floating point -> treat as exact zero
    fd = np.where(np.abs(fd) < 1e-9, 0.0, fd)
    return fd if np.ndim(fd) else float(fd)

def doppler_shift_relative(fc, v_rx, v_tx, theta_deg):
    """Both Tx and Rx move in the same direction: only the speed difference counts.
    Same speed -> relative speed 0 -> fD = 0."""
    return doppler_shift(fc, v_rx - v_tx, theta_deg)
