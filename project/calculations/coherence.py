# Member: Mostafa Yasser - coherence time, fast/slow fading, numerical examples
import numpy as np

# Assumed threshold (configurable): Tc below 10 ms -> Fast Fading.
# Reason: it is about the length of one LTE/5G subframe/frame (1-10 ms); if the channel
# changes within that time, the receiver cannot track it. Change it here if needed.
FADING_THRESHOLD_S = 0.01

def coherence_time(fd):
    """Tc ~ 1 / |fD|. Zero Doppler -> infinite coherence time (no division error)."""
    if abs(fd) < 1e-9:
        return float("inf")
    return 1.0 / abs(fd)

def classify_fading(tc, threshold=FADING_THRESHOLD_S):
    if tc < threshold:
        return "Fast Fading"
    return "Slow Fading"

def explain_classification(tc, threshold=FADING_THRESHOLD_S):
    if tc == float("inf"):
        return "Tc is infinite (fD = 0): the channel does not change -> Slow Fading."
    if tc < threshold:
        return f"Tc = {tc:.4g} s < {threshold} s: the channel changes quickly -> Fast Fading."
    return f"Tc = {tc:.4g} s >= {threshold} s: the channel changes slowly -> Slow Fading."
