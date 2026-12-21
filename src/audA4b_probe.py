"""Auditor A4b, Stage 1 probe.  NUMERICAL (floats).

True minimum of the functional  a -> E P(cos(lambda Y)) = sum_j c_j prod_i cos(j lambda a_i)
(my own polynomial) over two-valued real vectors (a^k, b^m), k a^2 + m b^2 = 1, a, b <= 1/4,
compared with the box bound 0.75645769 used in the proof (how much the box relaxation loses).

    python3 -m src.audA4b_probe
"""
import numpy as np

C = np.array([392908, 665891, 130561, -186026, -121755, 103354, 74726, -40893, -65878, 47100]) / 1e6
LAM = np.pi / (2 * np.sqrt(2.0))


def main():
    best = (9.0, None)
    js = np.arange(10)
    for k in range(0, 41):
        for m in list(range(0, 60)) + [80, 120, 200, 400, 1000]:
            if k + m < 16:
                continue
            if m == 0:
                agrid = np.array([1 / np.sqrt(k)])
            elif k == 0:
                agrid = np.array([0.0])
            else:
                agrid = np.linspace(0.0, min(0.25, 1 / np.sqrt(k)), 400)
            for a in agrid:
                rest = 1 - k * a * a
                if rest < -1e-12:
                    continue
                b = np.sqrt(max(rest, 0.0) / m) if m else 0.0
                if a > 0.25 + 1e-12 or b > 0.25 + 1e-12:
                    continue
                if m == 0 and abs(rest) > 1e-9:
                    continue
                val = float(np.sum(C * np.cos(js * LAM * a) ** k * np.cos(js * LAM * b) ** m))
                if val < best[0]:
                    best = (val, (k, round(float(a), 6), m, round(float(b), 6)))
    print("NUMERICAL: min of E P(cos lambda Y) over two-valued real vectors (a^k, b^m), max <= 1/4:")
    print(f"   {best[0]:.8f} at (k, a, m, b) = {best[1]};  box bound used in the proof: 0.75645769")
    print(f"   Gaussian limit value sum_j c_j exp(-(j lambda)^2/2) = "
          f"{float(np.sum(C * np.exp(-(js * LAM) ** 2 / 2))):.8f}")
    assert best[0] >= 0.75645769


if __name__ == "__main__":
    main()
