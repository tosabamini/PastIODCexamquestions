"""Evaluate the 15 paraxial shifts and the 575 nm axial spot from surfaces.csv."""
import argparse
import csv
from collections import Counter
from decimal import Decimal as D, localcontext
from pathlib import Path

# Sellmeier B1, B2, B3 and C1, C2, C3 (square micrometres).
GLASS = {
    "N-SF66": "2.0245976 .470187196 2.59970433 .0147053225 .0692998276 161.817601",
    "N-FK51A": ".971247817 .216901417 .904651666 .00472301995 .0153575612 168.68133",
    "N-BK7": "1.03961212 .231792344 1.01046945 .00600069867 .0200179144 103.560653",
}


def read_lens():
    path = Path(__file__).with_name("surfaces.csv")
    with path.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if [int(r["surface"]) for r in rows] != list(range(1, 1133)):
        raise ValueError("Expected surfaces 1 to 1132 in order.")
    return [(r["medium"], D(r["curvature_per_mm"]), D(r["distance_mm"])) for r in rows]


def interfaces(lens, wavelength_nm):
    w2 = (D(wavelength_nm) / 1000) ** 2
    index = {"AIR": D(1)}
    for name, data in GLASS.items():
        coeff = list(map(D, data.split()))
        index[name] = (1 + sum(b / (1 - c / w2)
                               for b, c in zip(coeff[:3], coeff[3:]))).sqrt()
    last = D(1)
    for glass, curvature, distance in lens:
        yield curvature, distance, last / index[glass]
        last = index[glass]


def focal_lengths(surfaces):
    height, slope = D(1), D(0)
    for c, gap, ratio in surfaces:
        slope = ratio * (slope + height * c) - height * c
        last_height = height
        height += gap * slope
    return -1 / slope, -last_height / slope


def image_height(surfaces, height):
    # The incident height is defined at each vertex plane. Intersect the sphere
    # and rotate the ray by the signed difference of refracted and incident angles.
    sine, cosine = D(0), D(1)
    for c, gap, ratio in surfaces:
        if c:
            si = sine + c * height * cosine
            ci = (1 - si * si).sqrt()
            normal = ci * cosine + si * sine
            hit = height * cosine * (1 + normal) / (cosine + ci)
            sag = c * hit * hit / (1 + normal)
            sr = ratio * si
            cr = (1 - sr * sr).sqrt()
            sd, cd = sr * ci - cr * si, cr * ci + sr * si
            sine, cosine = sine * cd + cosine * sd, cosine * cd - sine * sd
        else:
            hit, sag = height, D(0)
            sine *= ratio
            cosine = (1 - sine * sine).sqrt()
        if cosine <= 0:
            raise ArithmeticError("Ray direction reversed.")
        height = hit + (gap - sag) * sine / cosine
    return height


def evaluate(grid):
    lens = read_lens()
    focus = {w: focal_lengths(interfaces(lens, w)) for w in range(400, 751, 25)}
    errors = [D(0), D(0)]
    print("  nm          EFL (mm)          BFL (mm)      EFL error      BFL error")
    for wave, pair in focus.items():
        target = D(57500) / wave - 100
        residual = [f - ref - target for f, ref in zip(pair, focus[575])]
        for i, delta in enumerate(residual):
            errors[i] += delta * delta
        print(f"{wave:4} {pair[0]:17.10f} {pair[1]:17.10f} {residual[0]:14.5E} {residual[1]:14.5E}")

    # A midpoint grid in the circular pupil. Equal radii share one meridional
    # ray by rotational symmetry. Each quadrant has identical weights.
    odd = range(1, grid, 2)
    radii = Counter(i*i + j*j for i in odd for j in odd if i*i + j*j <= grid*grid)
    count = sum(radii.values())
    surfaces = list(interfaces(lens, 575))
    print(f"Pupil samples: {4 * count}, distinct radii: {len(radii)}", flush=True)
    mean_sq = sum(n * image_height(surfaces, D(r2).sqrt() * D("6.25") / grid)**2
                  for r2, n in radii.items()) / count
    print(f"A = {mean_sq.sqrt():.9E} mm")
    for name, err in zip(("EFL", "BFL"), errors):
        variance = err / len(focus)
        merit = (10000 * mean_sq + variance).sqrt()
        print(f"{name}  B = {variance.sqrt():.9E} mm  MF = {merit:.9E} mm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--grid", type=int, default=224, help="even pupil diameter in samples")
    args = parser.parse_args()
    if args.grid < 2 or args.grid % 2:
        parser.error("--grid must be even and at least 2")
    with localcontext() as ctx:
        ctx.prec = 55
        evaluate(args.grid)
