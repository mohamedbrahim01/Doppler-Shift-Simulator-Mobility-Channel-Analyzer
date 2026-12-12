# Member: Mostafa Mohamed - wavelength, received frequency, approaching/away, frequency analysis
from calculations.doppler import wavelength, doppler_shift

def received_frequency(fc, fd):
    """fr = fc + fD"""
    return fc + fd

def direction_text(fd):
    if fd > 0:
        return "Approaching the transmitter (frequency increases)"
    if fd < 0:
        return "Moving away from the transmitter (frequency decreases)"
    return "Zero Doppler (perpendicular motion or no relative speed)"

def frequency_analysis(fc, v, theta_deg):
    """Returns a dictionary with wavelength, fD, fr and direction text."""
    lam = wavelength(fc)
    fd = doppler_shift(fc, v, theta_deg)
    fr = received_frequency(fc, fd)
    return {"wavelength": lam, "fd": fd, "fr": fr, "direction": direction_text(fd)}
