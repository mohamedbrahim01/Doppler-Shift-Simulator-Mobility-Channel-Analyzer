# Builds report/Project4_Report.pdf  (run from project folder: python report/make_report.py)
import sys, os
sys.path.insert(0, os.getcwd())
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import cm
from calculations.doppler import *
from calculations.coherence import *
from calculations.speed_analysis import speed_table

st = getSampleStyleSheet()
H1, H2, N = st['Heading1'], st['Heading2'], st['Normal']
N.leading = 14
S = []
def P(t): S.append(Paragraph(t, N)); S.append(Spacer(1, 6))
def H(t): S.append(Paragraph(t, H1))
def H_(t): S.append(Paragraph(t, H2))
def IMG(p, w=14): 
    from PIL import Image as PI
    iw, ih = PI.open(p).size
    S.append(Image(p, width=w*cm, height=w*cm*ih/iw)); S.append(Spacer(1, 6))
def T(rows, widths=None):
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle([('GRID', (0,0), (-1,-1), 0.5, colors.grey),
        ('BACKGROUND', (0,0), (-1,0), colors.lightgrey), ('FONTSIZE', (0,0), (-1,-1), 9)]))
    S.append(t); S.append(Spacer(1, 8))

# ---------- Title ----------
S.append(Paragraph("Project 4: Doppler Shift Simulator &amp; Mobility Channel Analyzer", st['Title']))
P("<b>Course:</b> Mobile Communication &nbsp;&nbsp; <b>Tools:</b> Python 3, NumPy, Matplotlib, Tkinter")
P("<b>Team:</b> Nader, Mostafa Mohamed, Amr Khaled, Mostafa Abdo, Mostafa Yasser, Mohamed Ibrahim, Moaz")
H("1. Objective")
P("The objective of this project is to build a software tool that computes the Doppler shift, "
  "analyzes its effect on a wireless channel, and shows how the received frequency changes for a mobile user "
  "moving at different speeds and in different directions. The tool takes the carrier frequency (fc), the speed (v) "
  "and the angle of motion (theta), and automatically calculates the wavelength, Doppler shift, received frequency "
  "and coherence time. It then classifies the channel as Fast Fading or Slow Fading and draws "
  "Doppler shift versus speed and Doppler shift versus angle.")

# ---------- Theory ----------
H("2. Theory")
H_("2.1 Doppler Shift")
P("When a mobile moves relative to the transmitter (Tx), the frequency seen by the receiver (Rx) is slightly different "
  "from the transmitted one. This is the Doppler shift:")
P("<b>fD = (v / &lambda;) &times; cos(&theta;)</b> &nbsp;&nbsp; with &nbsp;&nbsp; <b>&lambda; = c / fc</b>")
T([["Symbol", "Meaning", "Unit"],
   ["v", "Speed of the mobile", "m/s (km/h / 3.6)"],
   ["&lambda;".replace("&lambda;","lambda"), "Wavelength = c / fc, c = 3x10^8 m/s", "m"],
   ["theta", "Angle between the movement direction and the direction of the wave (toward the Tx)", "degrees"],
   ["fD", "Doppler shift", "Hz"]], [2.5*cm, 11*cm, 3.5*cm])
P("A higher speed gives a bigger shift. A shorter wavelength (higher carrier frequency) also gives a bigger shift. "
  "The angle decides how much of the speed points toward the transmitter: only the component v&middot;cos(theta) matters.")
P("The received frequency is <b>fr = fc + fD</b>.")
H_("2.2 Doppler Effects on Wireless Links")
T([["Situation", "theta", "cos(theta)", "Result"],
   ["Approaching the Tx", "0 deg", "+1", "fD &gt; 0, frequency increases"],
   ["Moving partly toward Tx", "45 deg", "0.707", "fD = 0.707 x maximum"],
   ["Perpendicular movement", "90 deg", "0", "fD = 0, no Doppler"],
   ["Moving away from the Tx", "180 deg", "-1", "fD &lt; 0, frequency decreases"]], [5*cm, 2.5*cm, 3*cm, 6.5*cm])
P("<b>Tx and Rx with the same speed:</b> if both move in the same direction with the same speed, the distance between "
  "them does not change. The relative speed is zero, so there is no Doppler shift. In the program this is "
  "implemented by using the relative speed (v_rx - v_tx) in the formula (optional input 'Tx speed').")
H_("2.3 Real-Life Examples")
P("<b>Car moving toward a cell tower:</b> at 100 km/h the shift is a few hundred Hz at 2 GHz; it is positive while approaching "
  "and becomes negative after the car passes the tower. <b>User walking with a smartphone:</b> at 5 km/h the shift is only about "
  "10 Hz, so the channel is almost static. <b>High-speed train Internet:</b> at 300 km/h the shift is more than 500 Hz at 2.1 GHz, "
  "the channel changes very quickly and the receiver must track it continuously.")
H_("2.4 Coherence Time")
P("The coherence time is the time during which the channel can be considered almost constant: <b>Tc &asymp; 1 / |fD|</b>. "
  "If Tc is small (large Doppler), the channel changes quickly: <b>Fast Fading</b>. If Tc is large (small Doppler), the channel changes slowly: "
  "<b>Slow Fading</b>. If fD = 0 the program sets Tc = infinity (no division by zero).")
P("<b>Assumed threshold (configurable):</b> the project text does not give a numeric limit, so we assumed "
  "<b>10 ms</b>: Tc &lt; 10 ms is Fast Fading, otherwise Slow Fading. 10 ms is about one LTE frame; if the channel changes "
  "faster than that, the receiver cannot follow it. The value is the variable <i>FADING_THRESHOLD_S</i> in calculations/coherence.py.")
H_("2.5 Impact on Mobile Communication")
P("<b>Channel estimation accuracy:</b> the receiver estimates the channel from pilot symbols. If Tc is short, the estimate becomes old "
  "before it is used, so pilots must be sent more often and the error increases. "
  "<b>Adaptive modulation:</b> the system chooses the modulation (QPSK, 16-QAM, 64-QAM) from the measured channel quality. "
  "In slow fading the feedback is still correct, so high-order modulation can be used. In fast fading the feedback is outdated, so a robust, "
  "low-order modulation is safer. "
  "<b>4G/5G OFDM:</b> OFDM uses many orthogonal subcarriers (15 kHz spacing in LTE). Doppler shift moves the subcarriers and destroys "
  "the orthogonality, which creates inter-carrier interference (ICI). The ICI is small when fD is much smaller than the subcarrier spacing "
  "(example: 194 Hz / 15 kHz = 0.013). 5G NR uses larger subcarrier spacing (30, 60, 120 kHz) for high speed and high frequency (mmWave) "
  "where the Doppler shift is larger.")

# ---------- Implementation ----------
H("3. Implementation")
P("The program follows the style of the lab examples (NumPy, Matplotlib, simple functions, np.linspace, plt.subplots, enumerate, "
  "grid, legend, tight_layout). The UI uses Tkinter (only extra library, part of Python).")
T([["File", "Task", "Member"],
   ["calculations/doppler.py", "c, wavelength, fD, unit conversions", "Nader"],
   ["calculations/frequency.py", "fr = fc + fD, approaching / away", "Mostafa Mohamed"],
   ["calculations/speed_analysis.py", "walking / car / train, speed graph", "Amr Khaled"],
   ["calculations/angle_analysis.py", "0, 45, 90, 180 deg, angle graph", "Mostafa Abdo"],
   ["calculations/coherence.py", "Tc, Fast / Slow fading", "Mostafa Yasser"],
   ["calculations/channel_analysis.py", "estimation, adaptive modulation, OFDM", "Mohamed Ibrahim"],
   ["main.py, tests/, README.md", "UI, integration, tests, screenshots", "Moaz"],
   ["tests/test_calculations.py", "accuracy tests (14 tests)", "Nader + Moaz"]], [6*cm, 7.5*cm, 3.5*cm])
P("Program flow: the user enters fc (GHz), v (km/h) and theta (deg). The program converts units, calculates the wavelength, "
  "fD, fr and Tc, classifies the fading, and prints the channel analysis. Two buttons open the two required graphs.")
IMG("screenshots/ui_car_approaching.png", 12)
P("<i>Figure 1: Main screen (input and output), car at 100 km/h, 2.1 GHz, theta = 0. "
  "This is also the coherence time calculation screen.</i>")

# ---------- Numerical examples ----------
H("4. Numerical Examples")
fc = 2.1e9
v = kmh_to_ms(100)
lam = wavelength(fc)
fd = doppler_shift(fc, v, 0)
P("<b>Example 1 - Car toward a tower</b> (fc = 2.1 GHz, v = 100 km/h, theta = 0):")
P(f"v = 100 / 3.6 = {v:.3f} m/s; lambda = 3x10^8 / 2.1x10^9 = {lam:.4f} m; "
  f"fD = {v:.3f} / {lam:.4f} x cos(0) = <b>{fd:.2f} Hz</b>; fr = 2.1x10^9 + {fd:.2f} = <b>{fc+fd:.2f} Hz</b>; "
  f"Tc = 1 / {fd:.2f} = <b>{1/fd*1000:.2f} ms</b> &lt; 10 ms, so <b>Fast Fading</b>.")
fd2 = doppler_shift(fc, v, 180)
P(f"<b>Example 2 - Same car moving away</b> (theta = 180): fD = <b>{fd2:.2f} Hz</b>, fr = {fc+fd2:.2f} Hz (lower than fc). "
  f"|fD| is the same, so Tc is the same ({1/abs(fd2)*1000:.2f} ms).")
fc3 = 2.4e9; v3 = kmh_to_ms(5)
fd3 = doppler_shift(fc3, v3, 0)
P(f"<b>Example 3 - Walking user</b> (fc = 2.4 GHz, v = 5 km/h, theta = 0): lambda = {wavelength(fc3):.3f} m; fD = <b>{fd3:.2f} Hz</b>; "
  f"Tc = <b>{1/fd3*1000:.1f} ms</b> &ge; 10 ms, so <b>Slow Fading</b>.")
P("<b>Example 4 - Perpendicular movement</b> (theta = 90): cos(90) = 0, so fD = 0 Hz, fr = fc, Tc = infinity, Slow Fading. "
  "The code treats the tiny floating-point value 6x10^-17 as exact zero.")
rows = [["Scenario (fc = 2.1 GHz, theta = 0)", "Speed (km/h)", "fD (Hz)", "Tc (ms)", "Class"]]
for name, kmh, f in speed_table(fc, 0):
    tc = coherence_time(f); rows.append([name, kmh, f"{f:.1f}", f"{tc*1000:.2f}", classify_fading(tc)])
T(rows, [6*cm, 2.8*cm, 2.5*cm, 2.5*cm, 3*cm])
rows = [["Angle", "fD (Hz) at 100 km/h, 2.1 GHz", "fr - fc", "Meaning"]]
for a in [0, 45, 90, 180]:
    f = doppler_shift(fc, v, a); rows.append([f"{a} deg", f"{f:.2f}", f"{f:+.2f} Hz", "up" if f > 0 else ("down" if f < 0 else "none")])
T(rows, [2.5*cm, 6*cm, 3.5*cm, 3*cm])

# ---------- Results ----------
H("5. Results and Interpretation")
IMG("graphs/doppler_vs_speed.png", 12)
P("<i>Figure 2: Doppler shift vs speed (fc = 2.1 GHz, theta = 0). Dots: walking, car, high-speed train.</i>")
P("<b>Speed graph:</b> the relation is a straight line through the origin, because fD = (v/lambda) cos(theta) is linear in v. "
  "Walking gives about 10 Hz, the car about 194 Hz and the train about 583 Hz. Tripling the speed triples the Doppler shift and "
  "divides the coherence time by three. Only the train and the car fall below the 10 ms threshold.")
IMG("graphs/doppler_vs_angle.png", 12)
P("<i>Figure 3: Doppler shift vs angle (fc = 2.1 GHz, v = 100 km/h).</i>")
P("<b>Angle graph:</b> the curve is a cosine. The maximum positive shift is at 0 deg (approaching), the shift is zero at 90 deg and 270 deg "
  "(perpendicular), and the maximum negative shift is at 180 deg (moving away). A car driving past a tower therefore sees the "
  "frequency fall from +fD through zero to -fD. At 45 deg the shift is 70.7% of the maximum.")
IMG("screenshots/ui_walking_slow_fading.png", 10)
P("<i>Figure 4: Walking user, Slow Fading.</i>")
IMG("screenshots/ui_zero_doppler.png", 10)
P("<i>Figure 5: Theta = 90 deg, zero Doppler handled safely (Tc = infinite).</i>")
P("<b>Channel interpretation:</b> a fast channel (car, train) needs frequent pilots for good channel estimation, robust adaptive modulation, and "
  "attention to ICI in OFDM. A slow channel (pedestrian) allows high-order modulation and rare pilots. "
  "Higher carrier frequencies (for example 28 GHz in 5G) give a much larger Doppler shift for the same speed.")
P("<b>Testing:</b> 14 automatic tests were run (wavelength, fD at 0/45/90/180 deg, approaching and away, zero Doppler, Tc, classification, "
  "same-speed Tx/Rx, linearity). All 14 passed.")

# ---------- Conclusion ----------
H("6. Conclusion")
P("We built a simple Python tool that satisfies the Project 4 requirements: it accepts fc, v and theta, calculates the wavelength, Doppler shift, "
  "received frequency and coherence time, classifies fast or slow fading, and plots Doppler shift versus speed and versus angle. "
  "The results confirm the theory: fD grows linearly with speed and follows cos(theta); the frequency rises when approaching and falls when moving away; "
  "perpendicular movement gives zero Doppler; and a high Doppler shift means a short coherence time and fast fading. This affects channel estimation, "
  "adaptive modulation and OFDM design in 4G/5G. "
  "Note: Tc = 1/|fD| is an approximation and the 10 ms threshold is our own assumption, which can be changed in the code.")
H("7. References")
P("Lecture 6 (Doppler shift, coherence time); Projects.pdf (Project 4); Lab 2 and Lab 3 (Python / Matplotlib style).")
doc = SimpleDocTemplate("report/Project4_Report.pdf", pagesize=A4, leftMargin=2*cm, rightMargin=2*cm, topMargin=2*cm, bottomMargin=2*cm)
doc.build(S)
