"""
MAE 3270 - Horizontally indicating torque wrench design script.

Hand-calculation (beam theory) model of the wrench handle as a cantilever
clamped at the drive and loaded laterally at distance L:

    P      = T / L                       load a person applies
    sigma  = 6 T / (b h^2)               max bending stress at the drive
    delta  = P L^3 / (3 E I) = 4 T L^2 / (E b h^3)
    K_I    = F sigma sqrt(pi a)          edge crack in bending (Dowling Fig. 8.13a)

Safety factors:
    X_o = S_strength / sigma       (yield for ductile, ultimate for brittle)
    X_K = K_IC / K_I
    X_S = S_fatigue(1e5, R=-1) / sigma_a     (fully reversed, sigma_a = sigma)


"""

from __future__ import annotations

import argparse
import csv
import math
from dataclasses import dataclass, asdict

# ---------------------------------------------------------------------------
# Requirements 
# ---------------------------------------------------------------------------
T_RATED = 600.0        # in-lbf, rated torque (fully reversed +/-600)
DELTA_MIN = 1.0        # in, required load-point deflection at rated torque
X_O_MIN = 2.0          # strength safety factor
X_K_MIN = 2.0          # fracture safety factor
X_S_MIN = 1.5          # fatigue stress safety factor
A_CRACK = 0.04         # in, assumed crack depth

# Practical limits used in the sweep
P_MAX = 45.0           # lbf, comfortable one-hand pull
ASPECT_MAX = 4.0       # max b/h so the handle is not a thin blade
DRIVE_VOL = 0.375 * 0.375 * 0.5   # in^3, 3/8 in square drive, 0.5 in tall


# ---------------------------------------------------------------------------
# Materials
# ---------------------------------------------------------------------------
@dataclass
class Material:
    name: str
    E: float              # psi
    nu: float
    s_yield: float        # psi
    s_ult: float          # psi
    ductile: bool         # True -> use yield for strength SF, False -> ultimate
    KIC: float            # psi*sqrt(in)
    s_fatigue: float      # psi, Granta fatigue strength at 1e5 cycles, R = -1
    rho: float            # lb/in^3
    cost: float           # USD/lb
    recyclable: str
    fresh_water: str      # Granta fresh-water corrosion rating
    machinability: str

    @property
    def s_strength(self) -> float:
        return self.s_yield if self.ductile else self.s_ult


MATERIALS = {
    # Baseline values as given in the assignment (brittle -> ultimate).
    "M42": Material("M42 Steel", 32.0e6, 0.29, 370e3, 370e3, False, 15e3, 150e3,
                    0.29, 6.0, "yes", "acceptable", "average"),
    "17-4PH": Material("17-4PH Stainless (H1025)", 28.6e6, 0.275, 145e3, 155e3, True,
                       106e3, 73.2e3, 0.282, 3.36, "yes", "excellent", "average"),
    "Ti64": Material("Ti-6Al-4V (annealed)", 16e6, 0.34, 114e3, 125e3, True,
                     76.4e3, 60.2e3, 0.160, 12.4, "yes", "excellent", "poor"),
    "7075": Material("Aluminum 7075-T6", 10e6, 0.33, 66.7e3, 76.9e3, True,
                     24.2e3, 30e3, 0.101, 2.87, "yes", "excellent", "good"),
    "4340": Material("AISI 4340 (Q&T)", 29e6, 0.33, 217e3, 260e3, True,
                     71.9e3, 104e3, 0.284, 0.9, "yes", "acceptable", "average"),
}


# ---------------------------------------------------------------------------
# Analysis
# ---------------------------------------------------------------------------
def geometry_factor(a: float, h: float, method: str = "edge") -> float:
    """Geometry factor F for an edge crack in a beam in bending.

    'edge'    : F = 1.122 (shallow-crack limit; reproduces the baseline 1.06)
    'dowling' : Dowling Fig. 8.13a polynomial in alpha = a/h (valid alpha <= 0.6)
    """
    if method == "edge":
        return 1.122
    alpha = a / h
    return (1.122 - 1.40 * alpha + 7.33 * alpha**2
            - 13.08 * alpha**3 + 14.0 * alpha**4)


@dataclass
class Result:
    material: str
    L: float
    h: float
    b: float
    P: float
    sigma: float
    delta: float
    X_o: float
    X_K: float
    X_S: float
    weight: float
    cost: float
    passes: bool
    governing: str


def analyze(mat: Material, L: float, h: float, b: float, T: float = T_RATED,
            crack_method: str = "edge", include_drive: bool = False,
            extra_length: float = 0.0) -> Result:
    """Evaluate one design.

    h = bending depth (in the plane of the applied load)
    b = thickness (out of plane, parallel to the drive axis)
    extra_length = handle length beyond L for the grip (adds weight only)
    include_drive = add the drive volume to the weight
    """
    P = T / L
    I = b * h**3 / 12.0
    sigma = 6.0 * T / (b * h**2)
    delta = P * L**3 / (3.0 * mat.E * I)

    F = geometry_factor(A_CRACK, h, crack_method)
    K_I = F * sigma * math.sqrt(math.pi * A_CRACK)

    X_o = mat.s_strength / sigma
    X_K = mat.KIC / K_I
    X_S = mat.s_fatigue / sigma          # fully reversed: sigma_a = sigma_max

    vol = (L + extra_length) * b * h + (DRIVE_VOL if include_drive else 0.0)
    weight = mat.rho * vol
    cost = weight * mat.cost

    ratios = {"strength": X_o / X_O_MIN, "fracture": X_K / X_K_MIN,
              "fatigue": X_S / X_S_MIN}
    governing = min(ratios, key=ratios.get)
    passes = (delta >= DELTA_MIN and X_o >= X_O_MIN
              and X_K >= X_K_MIN and X_S >= X_S_MIN)

    return Result(mat.name, L, h, b, P, sigma, delta, X_o, X_K, X_S,
                  weight, cost, passes, governing)


def allowable_stress(mat: Material, crack_method: str = "edge", h: float = 0.4):
    """Largest handle stress allowed by each safety factor, and which governs."""
    F = geometry_factor(A_CRACK, h, crack_method)
    limits = {
        "strength": mat.s_strength / X_O_MIN,
        "fracture": mat.KIC / (X_K_MIN * F * math.sqrt(math.pi * A_CRACK)),
        "fatigue": mat.s_fatigue / X_S_MIN,
    }
    gov = min(limits, key=limits.get)
    return limits[gov], gov, limits


# ---------------------------------------------------------------------------
# Reporting
# ---------------------------------------------------------------------------
def print_result(r: Result, mat: Material) -> None:
    ok = lambda c: "OK" if c else "FAILS"
    print(f"  Material            : {r.material}")
    print(f"  L, h, b             : {r.L:.3f}, {r.h:.4f}, {r.b:.4f} in")
    print(f"  Applied load P      : {r.P:.2f} lbf")
    print("  -- Stress and deflection --")
    print(f"  load point deflection = {r.delta:.3f} in   ({ok(r.delta >= DELTA_MIN)})")
    print(f"  max normal stress     = {r.sigma/1e3:.2f} ksi")
    print("  -- Safety factors --")
    print(f"  strength    = {r.X_o:.2f}   ({ok(r.X_o >= X_O_MIN)})")
    print(f"  crack growth= {r.X_K:.2f}   ({ok(r.X_K >= X_K_MIN)})")
    print(f"  fatigue     = {r.X_S:.2f}   ({ok(r.X_S >= X_S_MIN)})")
    print(f"  governing constraint: {r.governing}")
    print("  -- Environmental and economic --")
    print(f"  weight = {r.weight:.2f} lb,  material cost = ${r.cost:.2f}")
    print(f"  recyclable: {mat.recyclable},  fresh water: {mat.fresh_water},"
          f"  machinability: {mat.machinability}")
    print(f"  ALL REQUIREMENTS MET: {r.passes}")


def baseline_check() -> None:
    """Reproduce the sample calculation in the assignment."""
    print("=" * 70)
    print("BASELINE CHECK (expected: delta 0.421 in, sigma 35.56 ksi,")
    print("               X_o 10.4, X_K 1.06, X_S 4.22, 1.04 lb, $6.26)")
    print("=" * 70)
    mat = MATERIALS["M42"]
    r = analyze(mat, L=16, h=0.45, b=0.5)
    print_result(r, mat)
    rd = analyze(mat, L=16, h=0.45, b=0.5, crack_method="dowling")
    print(f"  (with Dowling polynomial F instead: X_K = {rd.X_K:.2f})")


def frange(start: float, stop: float, step: float):
    n = int(round((stop - start) / step))
    return [round(start + i * step, 6) for i in range(n + 1)]


def sweep(materials=None, L_values=None, h_values=None, b_values=None,
          crack_method="edge"):
    """Brute-force sweep over stock-size dimensions. Returns passing designs."""
    materials = materials or list(MATERIALS)
    L_values = L_values or frange(12, 20, 1)
    h_values = h_values or frange(0.125, 0.75, 1 / 32)     # 1/32 in steps
    b_values = b_values or frange(0.25, 2.0, 1 / 16)       # 1/16 in steps

    passing = []
    for key in materials:
        mat = MATERIALS[key]
        for L in L_values:
            if T_RATED / L > P_MAX:
                continue
            for h in h_values:
                for b in b_values:
                    if b / h > ASPECT_MAX:
                        continue
                    r = analyze(mat, L, h, b, crack_method=crack_method)
                    if r.passes:
                        passing.append((key, r))
    return passing


def summarize(passing, top_n=3) -> None:
    print("\n" + "=" * 70)
    print("ALLOWABLE STRESS BY MATERIAL  (lowest limit governs)")
    print("=" * 70)
    print(f"{'material':<28}{'strength':>10}{'fracture':>10}{'fatigue':>10}"
          f"{'allow':>9}  governs   sig/E x1e3")
    for key, mat in MATERIALS.items():
        s, gov, lim = allowable_stress(mat)
        print(f"{mat.name:<28}{lim['strength']/1e3:>10.1f}{lim['fracture']/1e3:>10.1f}"
              f"{lim['fatigue']/1e3:>10.1f}{s/1e3:>9.1f}  {gov:<9} {s/mat.E*1e3:>8.2f}")
    print("(ksi; larger sigma_allow/E -> more deflection for the same h and L)")

    print("\n" + "=" * 70)
    print(f"BEST PASSING DESIGNS  (P <= {P_MAX:.0f} lbf, b/h <= {ASPECT_MAX:.0f})")
    print("=" * 70)
    hdr = (f"{'L':>5}{'h':>8}{'b':>8}{'P':>7}{'delta':>8}{'sigma':>8}"
           f"{'X_o':>6}{'X_K':>6}{'X_S':>6}{'lb':>6}{'$':>7}  governs")
    for key in MATERIALS:
        designs = [r for k, r in passing if k == key]
        print(f"\n{MATERIALS[key].name}: {len(designs)} passing designs")
        if not designs:
            continue
        print(" lightest:")
        print(hdr)
        for r in sorted(designs, key=lambda r: r.weight)[:top_n]:
            print(fmt_row(r))
        print(" most deflection (sensitivity):")
        print(hdr)
        for r in sorted(designs, key=lambda r: -r.delta)[:top_n]:
            print(fmt_row(r))


def fmt_row(r: Result) -> str:
    return (f"{r.L:>5.1f}{r.h:>8.4f}{r.b:>8.4f}{r.P:>7.1f}{r.delta:>8.3f}"
            f"{r.sigma/1e3:>8.1f}{r.X_o:>6.2f}{r.X_K:>6.2f}{r.X_S:>6.2f}"
            f"{r.weight:>6.2f}{r.cost:>7.2f}  {r.governing}")


def save_csv(passing, path="passing_designs.csv") -> None:
    if not passing:
        return
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["key"] + list(asdict(passing[0][1])))
        w.writeheader()
        for key, r in passing:
            w.writerow({"key": key, **asdict(r)})
    print(f"\nSaved {len(passing)} passing designs to {path}")


def plot(passing, path="design_space.png") -> None:
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(8, 5))
    for key in MATERIALS:
        pts = [(r.weight, r.delta) for k, r in passing if k == key]
        if pts:
            x, y = zip(*pts)
            ax.scatter(x, y, s=8, alpha=0.5, label=MATERIALS[key].name)
    ax.axhline(DELTA_MIN, color="k", ls="--", lw=1)
    ax.set_xlabel("Handle weight (lb)")
    ax.set_ylabel("Load-point deflection at 600 in-lbf (in)")
    ax.set_title("Passing designs: sensitivity vs weight")
    ax.legend()
    fig.tight_layout()
    fig.savefig(path, dpi=200)
    print(f"Saved plot to {path}")


# ---------------------------------------------------------------------------
def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", nargs=4, metavar=("MAT", "L", "h", "b"),
                    help="evaluate a single design, e.g. --check 17-4PH 16 0.3125 0.625")
    ap.add_argument("--crack", choices=["edge", "dowling"], default="edge",
                    help="geometry factor model for K_I (default edge, F=1.122)")
    ap.add_argument("--drive", action="store_true",
                    help="include drive volume in weight")
    ap.add_argument("--extra", type=float, default=0.0,
                    help="handle length beyond L for the grip (in), weight only")
    ap.add_argument("--plot", action="store_true", help="save design_space.png")
    args = ap.parse_args()

    if args.check:
        key, L, h, b = args.check
        mat = MATERIALS[key]
        r = analyze(mat, float(L), float(h), float(b), crack_method=args.crack,
                    include_drive=args.drive, extra_length=args.extra)
        print_result(r, mat)
        return

    baseline_check()
    passing = sweep(crack_method=args.crack)
    summarize(passing)
    save_csv(passing)
    if args.plot:
        plot(passing)


if __name__ == "__main__":
    main()
