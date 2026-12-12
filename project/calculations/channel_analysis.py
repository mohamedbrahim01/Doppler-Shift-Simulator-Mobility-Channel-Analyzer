# Member: Mohamed Ibrahim - channel analysis, channel estimation, adaptive modulation, 4G/5G OFDM
SUBCARRIER_SPACING_HZ = 15e3  # LTE / 5G NR (numerology 0)

def channel_analysis(fd, tc):
    """Returns simple text advice for a given Doppler shift and coherence time."""
    lines = []
    # 1) channel estimation
    if tc < 0.01:
        lines.append("Channel estimation: pilots must be sent often; old estimates become wrong quickly.")
    else:
        lines.append("Channel estimation: easy; one estimate stays valid for a long time.")
    # 2) adaptive modulation
    if tc < 0.01:
        lines.append("Adaptive modulation: use robust modulation (QPSK/16-QAM) because feedback is outdated.")
    else:
        lines.append("Adaptive modulation: can use high-order modulation (64/256-QAM) and adapt to the channel.")
    # 3) OFDM: ICI grows with fD / subcarrier spacing
    ratio = abs(fd) / SUBCARRIER_SPACING_HZ
    if ratio < 0.01:
        lines.append(f"OFDM: fD / 15 kHz = {ratio:.4f} -> negligible ICI, subcarriers stay orthogonal.")
    elif ratio < 0.1:
        lines.append(f"OFDM: fD / 15 kHz = {ratio:.4f} -> small ICI, still acceptable.")
    else:
        lines.append(f"OFDM: fD / 15 kHz = {ratio:.4f} -> strong ICI, use larger subcarrier spacing (5G numerology).")
    return lines
