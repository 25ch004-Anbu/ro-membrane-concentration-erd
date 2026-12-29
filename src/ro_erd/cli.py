from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from ro_erd.ro import simulate_ro_1d


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    ps = np.linspace(40.0, 72.0, 17)
    runs = [simulate_ro_1d(p_feed_bar=float(pb)) for pb in ps]
    fig, axes = plt.subplots(1, 2, figsize=(11.2, 4.3), dpi=180)
    axes[0].plot(ps, [r["SEC_no_ERD_kWh_m3"] for r in runs], "o-", color="#dc2626", label="No ERD")
    axes[0].plot(ps, [r["SEC_with_ERD_kWh_m3"] for r in runs], "s-", color="#0f766e", label="With PX ERD (96%)")
    axes[0].set(xlabel="Feed Pressure (bar)", ylabel="SEC (kWh/m³ permeate)", title="RO Specific Energy vs Pressure")
    axes[0].legend(fontsize=8)
    axes[0].grid(alpha=0.25)
    axes[1].plot(ps, [100 * r["recovery"] for r in runs], lw=2, color="#2563eb")
    axes[1].set(xlabel="Feed Pressure (bar)", ylabel="Water Recovery (%)", title="Single-Pass Seawater RO Recovery")
    axes[1].grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close(fig)
    d58 = simulate_ro_1d(58.0)
    (out_dir / "summary.json").write_text(json.dumps({"project_id": "G-02", "data_origin": "deterministic_1d_membrane_model", "at_58bar": {k: v for k, v in d58.items() if not isinstance(v, list)}}, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# G-02 Verification Report\n\n- **@ 58 bar:** Recovery={100*d58['recovery']:.1f}%, SEC w/o ERD={d58['SEC_no_ERD_kWh_m3']:.2f} vs w/ ERD={d58['SEC_with_ERD_kWh_m3']:.2f} kWh/m³\n", encoding="utf-8")


if __name__ == "__main__":
    main()
