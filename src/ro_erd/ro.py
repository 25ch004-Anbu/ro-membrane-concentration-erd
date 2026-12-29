"""1D axial marching RO membrane model with concentration polarization and ERD."""
from __future__ import annotations

import numpy as np


def simulate_ro_1d(
    p_feed_bar: float = 58.0, c_feed_g_l: float = 35.0, n_cells: int = 40,
    a_w: float = 1.1e-6, k_m: float = 3.5e-5, area_m2: float = 37.0, q_feed_m3_h: float = 3.2,
    eta_pump: float = 0.82, eta_erd: float = 0.96,
) -> dict[str, object]:
    da = area_m2 / n_cells
    q = q_feed_m3_h / 3600.0
    c = c_feed_g_l
    p = p_feed_bar * 1e5
    qp_tot = 0.0
    cp_arr, q_arr, jw_arr = [], [], []
    for _ in range(n_cells):
        # van 't Hoff approximation: ~0.79 bar per g/L NaCl at 25C
        pi_b = 0.79e5 * c
        jw = max(a_w * (p - pi_b), 0.0)
        for _ in range(4):
            cm = c * np.exp(min(jw / k_m, 3.0))
            pi_m = 0.79e5 * cm
            jw = max(a_w * (p - pi_m), 0.0)
        dq = min(jw * da, 0.25 * q)
        c = c * q / max(q - dq, 1e-9)
        q -= dq
        qp_tot += dq
        p -= 3500.0  # axial spacer pressure drop
        cp_arr.append(float(cm / max(c, 1e-9)))
        q_arr.append(float(q * 3600.0))
        jw_arr.append(float(jw * 3600.0 * 1000.0))  # LMH
    recovery = qp_tot / (q_feed_m3_h / 3600.0)
    sec_no_erd = (p_feed_bar * 1e5) / (eta_pump * max(recovery, 1e-6) * 3.6e6)
    sec_erd = sec_no_erd - eta_erd * (1.0 - recovery) * p / (eta_pump * max(recovery, 1e-6) * 3.6e6)
    return {"recovery": float(recovery), "SEC_no_ERD_kWh_m3": float(sec_no_erd), "SEC_with_ERD_kWh_m3": float(sec_erd), "brine_conc_g_L": float(c), "CP_factor_profile": cp_arr, "flux_LMH": jw_arr}
