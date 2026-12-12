# Member: Nader (accuracy tests) + Moaz (testing). Run: python -m tests.test_calculations
import numpy as np
from calculations.doppler import wavelength, doppler_shift, kmh_to_ms, doppler_shift_relative
from calculations.coherence import coherence_time, classify_fading
from calculations.frequency import received_frequency

def close(a, b, tol=1e-6):
    return abs(a - b) <= tol * max(1, abs(b))

tests = []
fc = 2.1e9
v = kmh_to_ms(100)
tests.append(("wavelength 2.1GHz", close(wavelength(fc), 0.142857, 1e-5)))
tests.append(("fD theta=0", close(doppler_shift(fc, v, 0), 194.4444, 1e-5)))
tests.append(("fD theta=45", close(doppler_shift(fc, v, 45), 137.4930, 1e-5)))
tests.append(("fD theta=90 is zero", doppler_shift(fc, v, 90) == 0))
tests.append(("fD theta=180 negative", close(doppler_shift(fc, v, 180), -194.4444, 1e-5)))
tests.append(("fr approaching > fc", received_frequency(fc, doppler_shift(fc, v, 0)) > fc))
tests.append(("fr away < fc", received_frequency(fc, doppler_shift(fc, v, 180)) < fc))
tests.append(("Tc zero doppler = inf", coherence_time(0) == float("inf")))
tests.append(("Tc car = 5.14 ms", close(coherence_time(194.4444), 0.005143, 1e-3)))
tests.append(("car fast fading", classify_fading(0.005143) == "Fast Fading"))
tests.append(("walk slow fading", classify_fading(coherence_time(doppler_shift(2.4e9, kmh_to_ms(5), 0))) == "Slow Fading"))
tests.append(("same speed Tx/Rx -> 0", doppler_shift_relative(fc, 10, 10, 0) == 0))
tests.append(("speed linear", close(doppler_shift(fc, 2 * v, 0), 2 * doppler_shift(fc, v, 0))))
tests.append(("speed 0 -> fD 0", doppler_shift(fc, 0, 0) == 0))
passed = 0
for name, ok in tests:
    print(("PASS  " if ok else "FAIL  ") + name)
    passed += ok
print(f"{passed}/{len(tests)} tests passed")
