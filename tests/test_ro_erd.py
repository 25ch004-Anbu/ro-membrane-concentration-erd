from ro_erd.ro import simulate_ro_1d


def test_erd_reduces_sec_sharply():
    r = simulate_ro_1d(58.0)
    assert r["SEC_with_ERD_kWh_m3"] < r["SEC_no_ERD_kWh_m3"]
    assert 0.1 < r["recovery"] < 0.75
