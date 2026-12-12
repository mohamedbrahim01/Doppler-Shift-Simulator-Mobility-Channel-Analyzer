# Member: Moaz - UI, integration, input/output display, graphs, testing
# Run:  python main.py          (window)     |   python main.py --cli   (text only)
import sys
from calculations.doppler import kmh_to_ms, ghz_to_hz, doppler_shift_relative
from calculations.frequency import frequency_analysis, received_frequency, direction_text
from calculations.coherence import coherence_time, classify_fading, explain_classification, FADING_THRESHOLD_S
from calculations.channel_analysis import channel_analysis
from calculations import speed_analysis, angle_analysis

def run_all(fc_ghz, v_kmh, theta, vtx_kmh=0.0):
    """Takes user inputs (GHz, km/h, degrees) and returns a dictionary of results."""
    fc = ghz_to_hz(fc_ghz)
    v = kmh_to_ms(v_kmh)
    res = frequency_analysis(fc, v, theta)
    if vtx_kmh:  # optional: transmitter also moving
        res["fd"] = doppler_shift_relative(fc, v, kmh_to_ms(vtx_kmh), theta)
        res["fr"] = received_frequency(fc, res["fd"])
        res["direction"] = direction_text(res["fd"])
    res["tc"] = coherence_time(res["fd"])
    res["class"] = classify_fading(res["tc"])
    res["why"] = explain_classification(res["tc"])
    res["advice"] = channel_analysis(res["fd"], res["tc"])
    res["fc"], res["v"] = fc, v
    return res

def result_text(r):
    tc = "infinite" if r["tc"] == float("inf") else f"{r['tc']:.6g} s"
    t = f"Wavelength        : {r['wavelength']:.6g} m\n"
    t += f"Doppler shift     : {r['fd']:.6g} Hz\n"
    t += f"Received frequency: {r['fr']:.10g} Hz\n"
    t += f"Coherence time    : {tc}\n"
    t += f"Classification    : {r['class']}  (threshold {FADING_THRESHOLD_S} s)\n"
    t += f"Direction         : {r['direction']}\n"
    t += f"Why               : {r['why']}\n\nChannel analysis:\n"
    for line in r["advice"]:
        t += " - " + line + "\n"
    return t

def start_gui():
    import tkinter as tk
    from tkinter import ttk
    import matplotlib.pyplot as plt
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    BG, CARD, BLUE = "#f4f6fb", "#ffffff", "#1f4e9c"
    win = tk.Tk()
    win.title("Doppler Shift Simulator & Mobility Channel Analyzer")
    win.configure(bg=BG)
    win.geometry("980x640")

    # ---------- title bar ----------
    tk.Label(win, text="Doppler Shift Simulator & Mobility Channel Analyzer", bg=BLUE, fg="white",
             font=("Segoe UI", 15, "bold"), pady=10).pack(fill="x")

    body = tk.Frame(win, bg=BG)
    body.pack(fill="both", expand=True, padx=10, pady=10)

    # ---------- left: inputs ----------
    left = tk.LabelFrame(body, text=" Inputs ", bg=BG, font=("Segoe UI", 10, "bold"), padx=16, pady=14)
    left.pack(side="left", fill="y", padx=(0, 14))
    fields = [("Carrier frequency fc (GHz)", "2.1"), ("Mobile speed v (km/h)", "100"),
              ("Angle of motion (deg)", "0"), ("Tx speed (km/h, optional)", "0")]
    entries = []
    for txt, default in fields:
        tk.Label(left, text=txt, bg=BG, font=("Segoe UI", 9)).pack(anchor="w", pady=(12, 3))
        e = ttk.Entry(left, width=22)
        e.insert(0, default)
        e.pack(anchor="w")
        entries.append(e)

    tk.Label(left, text="Quick scenario", bg=BG, font=("Segoe UI", 9)).pack(anchor="w", pady=(14, 0))
    scenario = ttk.Combobox(left, width=20, state="readonly",
                            values=["Walking (5 km/h)", "Car (100 km/h)", "High-speed train (300 km/h)"])
    scenario.pack(anchor="w")

    def set_scenario(event=None):
        speeds = ["5", "100", "300"]
        entries[1].delete(0, tk.END)
        entries[1].insert(0, speeds[scenario.current()])
        calculate()
    scenario.bind("<<ComboboxSelected>>", set_scenario)

    tk.Button(left, text="Calculate", command=lambda: calculate(), bg=BLUE, fg="white",
              font=("Segoe UI", 11, "bold"), relief="flat", pady=8).pack(fill="x", pady=(24, 6))
    msg = tk.Label(left, text="", bg=BG, fg="red", wraplength=190, justify="left")
    msg.pack(anchor="w")

    # page buttons (blue) under Calculate
    tk.Label(left, text="View", bg=BG, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(20, 4))
    for text, page in [("Results", "tab_res"), ("Doppler vs Speed", "tab_speed"), ("Doppler vs Angle", "tab_angle")]:
        tk.Button(left, text=text, command=lambda p=page: show_page(globals_dict[p]), bg=BLUE, fg="white",
                  activebackground="#163a75", activeforeground="white", font=("Segoe UI", 10, "bold"),
                  relief="flat", pady=7).pack(fill="x", pady=4)

    globals_dict = {}
    # ---------- right: pages ----------
    content = tk.Frame(body, bg=BG)
    content.pack(side="left", fill="both", expand=True)
    tab_res = tk.Frame(content, bg=BG)
    tab_speed = tk.Frame(content, bg=BG)
    tab_angle = tk.Frame(content, bg=BG)
    pages = [tab_res, tab_speed, tab_angle]
    globals_dict.update(tab_res=tab_res, tab_speed=tab_speed, tab_angle=tab_angle)

    def show_page(page):
        for p in pages:
            p.pack_forget()
        page.pack(fill="both", expand=True)

    # result cards (2 rows x 3)
    cards = {}
    grid = tk.Frame(tab_res, bg=BG)
    grid.pack(fill="x", padx=10, pady=10)
    names = ["Wavelength", "Doppler shift", "Received frequency", "Coherence time", "Classification", "Direction"]
    for i, name in enumerate(names):
        f = tk.Frame(grid, bg=CARD, highlightbackground="#d0d6e2", highlightthickness=1, padx=12, pady=12)
        f.grid(row=i // 3, column=i % 3, sticky="nsew", padx=8, pady=8)
        grid.columnconfigure(i % 3, weight=1)
        tk.Label(f, text=name, bg=CARD, fg="#667", font=("Segoe UI", 9)).pack(anchor="w")
        v = tk.Label(f, text="-", bg=CARD, fg=BLUE, font=("Segoe UI", 12, "bold"), wraplength=170, justify="left")
        v.pack(anchor="w", pady=(4, 0))
        cards[name] = v
    why = tk.Label(tab_res, text="", bg=BG, font=("Segoe UI", 10, "italic"), wraplength=640, justify="left")
    why.pack(anchor="w", padx=18, pady=(10, 6))
    adv = tk.Text(tab_res, height=8, wrap="word", font=("Segoe UI", 10), relief="flat", padx=12, pady=10, spacing1=4, spacing3=4)
    adv.pack(fill="both", expand=True, padx=18, pady=10)

    canvases = {"speed": None, "angle": None}

    def draw(key, parent, fig):
        if canvases[key] is not None:
            canvases[key].get_tk_widget().destroy()
        canvases[key] = FigureCanvasTkAgg(fig, master=parent)
        canvases[key].draw()
        canvases[key].get_tk_widget().pack(fill="both", expand=True)

    def calculate():
        msg.config(text="")
        try:
            fc, v, th, vtx = [float(e.get()) for e in entries]
            if fc <= 0 or v < 0:
                raise ValueError
        except ValueError:
            msg.config(text="Error: enter numbers (fc > 0, speed >= 0).")
            return
        r = run_all(fc, v, th, vtx)
        tc = "infinite" if r["tc"] == float("inf") else f"{r['tc']:.6g} s"
        cards["Wavelength"].config(text=f"{r['wavelength']:.6g} m")
        cards["Doppler shift"].config(text=f"{r['fd']:.6g} Hz")
        cards["Received frequency"].config(text=f"{r['fr']:.10g} Hz")
        cards["Coherence time"].config(text=tc)
        cards["Classification"].config(text=r["class"], fg="#c0392b" if r["class"] == "Fast Fading" else "#1e8449")
        cards["Direction"].config(text=r["direction"])
        why.config(text=r["why"] + f"  (threshold {FADING_THRESHOLD_S} s)")
        adv.delete("1.0", tk.END)
        adv.insert(tk.END, "Channel analysis\n\n" + "\n".join("- " + a for a in r["advice"]))
        for old in plt.get_fignums():
            plt.close(old)
        draw("speed", tab_speed, speed_analysis.plot_speed_graph(ghz_to_hz(fc), th))
        draw("angle", tab_angle, angle_analysis.plot_angle_graph(ghz_to_hz(fc), kmh_to_ms(v)))

    show_page(tab_res)
    win.bind("<Return>", lambda e: calculate())
    calculate()
    win.mainloop()

if __name__ == "__main__":
    if "--cli" in sys.argv:
        print(result_text(run_all(2.1, 100, 0)))
    else:
        start_gui()
