from pathlib import Path
import csv
import re
import sys

import numpy as np


def audit_printed_points(path):
    """Measure positive package-pin excursions from completed fine listings."""
    content = path.read_text().splitlines()
    if not any(line.startswith("Analysis concluded") for line in content):
        raise ValueError(f"Unfinished listing: {path}")
    steps = [
        (int(marker[1]), index)
        for index, line in enumerate(content)
        if (marker := re.fullmatch(r"\*\* spot=(\d+)", line))
    ]
    rows = []
    for (step, first), (_, last) in zip(steps, steps[1:] + [(0, len(content))]):
        data = {}
        for head in range(first + 1, last):
            if content[head].split()[:1] != ["Time"]:
                continue
            points = []
            for line in content[head + 1:last]:
                try:
                    point = tuple(map(float, line.split()))
                except ValueError:
                    break
                if not point:
                    break
                points.append(point)
            signals = dict(zip(content[head].split(), np.array(points).T, strict=True))
            if "Time" in data:
                np.testing.assert_array_equal(data["Time"], signals["Time"])
            data.update(signals)
        time = data["Time"]
        assert np.isfinite(time).all() and np.all(np.diff(time) > 0)
        assert np.max(np.diff(time)) <= 0.1001e-9
        off = (time >= 3.55e-6) & (data["V(inl)"] < 0.1)
        pin = data["V(gl,sl)"]
        die = data["V(Xgan.XM2.X1.GG,Xgan.XM2.X1.SX1)"]
        assert np.isfinite(pin).all() and np.isfinite(die).all()
        peaks = np.flatnonzero(off & (pin >= 0.9))
        groups = np.split(peaks, np.flatnonzero(np.diff(peaks) != 1) + 1)
        max_span_ps = max(((time[g[-1]] - time[g[0]]) * 1e12 for g in groups if len(g)), default=0)
        recomputed_error = float(np.max(np.abs(pin - (data["V(gl)"] - data["V(sl)"])))) if "V(gl)" in data else None
        rows.append({"spot": step, "pin_samples_at_or_above_0p9V": len(peaks),
                     "longest_span_between_samples_ps": float(max_span_ps),
                     "die_off_Vgs_peak_V": float(max(die[off])),
                     "pin_minus_gl_minus_sl_error_V": recomputed_error})
    assert [row["spot"] for row in rows] == list(range(1, len(rows) + 1))
    return rows


if __name__ == "__main__":
    listing = Path(sys.argv[1])
    rows = audit_printed_points(listing)
    with listing.with_name(f"{listing.stem}-excursions.csv").open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
