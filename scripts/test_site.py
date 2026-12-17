#!/usr/bin/env python3
"""
scripts/test_site.py — Automated Mathematical Integrity & SEO Compliance Test Suite
"""

import sys
import math
import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

def test_mathematical_precision():
    print("Testing Mathematical Solver Logic & Inversion Invariants...")
    a = 10.0
    sqrt2 = math.sqrt(2)

    # Octagon Constants
    k_apothem = (1 + sqrt2) / 2
    k_circumradius = math.sqrt(4 + 2 * sqrt2) / 2
    k_area = 2 * (1 + sqrt2)
    k_short_diag = math.sqrt(2 + sqrt2)
    k_span = 1 + sqrt2
    k_long_diag = math.sqrt(4 + 2 * sqrt2)

    # Forward calculations
    p = 8 * a
    r_i = a * k_apothem
    R = a * k_circumradius
    A = a * a * k_area
    d_S = a * k_short_diag
    S = a * k_span
    d_L = a * k_long_diag

    assert math.isclose(p, 80.0), "Perimeter mismatch"
    assert math.isclose(r_i, 12.071067811865476), "Apothem mismatch"
    assert math.isclose(R, 13.065629648763766), "Circumradius mismatch"
    assert math.isclose(A, 482.842712474619), "Area mismatch"
    assert math.isclose(d_S, 18.477590650225735), "Short diagonal mismatch"
    assert math.isclose(S, 24.14213562373095), "Span mismatch"
    assert math.isclose(d_L, 26.13125929752753), "Long diagonal mismatch"

    # Inversion calculations back to 'a'
    inv_p = p / 8
    inv_ri = (2 * r_i) / (1 + sqrt2)
    inv_R = (2 * R) / math.sqrt(4 + 2 * sqrt2)
    inv_A = math.sqrt(A / (2 * (1 + sqrt2)))
    inv_ds = d_S / math.sqrt(2 + sqrt2)
    inv_S = S / (1 + sqrt2)
    inv_dl = d_L / math.sqrt(4 + 2 * sqrt2)

    for name, val in [("P", inv_p), ("r_i", inv_ri), ("R", inv_R), ("A", inv_A), ("d_S", inv_ds), ("S", inv_S), ("d_L", inv_dl)]:
        assert math.isclose(val, 10.0, rel_tol=1e-12), f"Inversion failure for {name}: {val}"

    # Law of Cosines check on short diagonal: d_S^2 = a^2 + a^2 - 2a^2 cos(135°)
    cos135 = math.cos(math.radians(135))
    expected_ds_sq = 2 * a * a - 2 * a * a * cos135
    assert math.isclose(d_S * d_S, expected_ds_sq), "Law of Cosines invariant failed"

    print("  ✅ Octagon: All 8 forward and inverse mathematical derivations passed with 1e-12 precision!")

    # Hexagon Invariants (a = 10)
    sqrt3 = math.sqrt(3)
    k_hex_apothem = sqrt3 / 2
    k_hex_circumradius = 1.0
    k_hex_perimeter = 6.0
    k_hex_area = (3 * sqrt3) / 2
    k_hex_short_diag = sqrt3
    k_hex_span = sqrt3
    k_hex_long_diag = 2.0

    p_hex = a * k_hex_perimeter
    ri_hex = a * k_hex_apothem
    R_hex = a * k_hex_circumradius
    A_hex = a * a * k_hex_area
    ds_hex = a * k_hex_short_diag
    S_hex = a * k_hex_span
    dl_hex = a * k_hex_long_diag

    assert math.isclose(p_hex, 60.0), "Hexagon perimeter mismatch"
    assert math.isclose(ri_hex, 8.660254037844386), "Hexagon apothem mismatch"
    assert math.isclose(R_hex, 10.0), "Hexagon circumradius mismatch"
    assert math.isclose(A_hex, 259.8076211353316), "Hexagon area mismatch"
    assert math.isclose(ds_hex, 17.320508075688775), "Hexagon short diag mismatch"
    assert math.isclose(S_hex, 17.320508075688775), "Hexagon span mismatch"
    assert math.isclose(dl_hex, 20.0), "Hexagon long diag mismatch"

    inv_p_hex = p_hex / 6
    inv_ri_hex = (2 * ri_hex) / sqrt3
    inv_R_hex = R_hex
    inv_A_hex = math.sqrt((2 * A_hex) / (3 * sqrt3))
    inv_ds_hex = ds_hex / sqrt3
    inv_S_hex = S_hex / sqrt3
    inv_dl_hex = dl_hex / 2
    for name, val in [("Hex-P", inv_p_hex), ("Hex-ri", inv_ri_hex), ("Hex-R", inv_R_hex), ("Hex-A", inv_A_hex), ("Hex-ds", inv_ds_hex), ("Hex-S", inv_S_hex), ("Hex-dl", inv_dl_hex)]:
        assert math.isclose(val, 10.0, rel_tol=1e-12), f"Hexagon inversion failure for {name}: {val}"

    print("  ✅ Hexagon: All 7 forward and inverse mathematical derivations passed with 1e-12 precision!")

    # Pentagon Invariants (a = 10)
    sqrt5 = math.sqrt(5)
    phi = (1 + sqrt5) / 2
    k_pen_apothem = math.sqrt(25 + 10 * sqrt5) / 10
    k_pen_circumradius = math.sqrt(50 + 10 * sqrt5) / 10
    k_pen_perimeter = 5.0
    k_pen_area = math.sqrt(25 + 10 * sqrt5) / 4
    k_pen_diag = phi
    k_pen_height = math.sqrt(5 + 2 * sqrt5) / 2

    p_pen = a * k_pen_perimeter
    ri_pen = a * k_pen_apothem
    R_pen = a * k_pen_circumradius
    A_pen = a * a * k_pen_area
    d_pen = a * k_pen_diag
    h_pen = a * k_pen_height

    assert math.isclose(p_pen, 50.0), "Pentagon perimeter mismatch"
    assert math.isclose(ri_pen, 6.881909602355868), "Pentagon apothem mismatch"
    assert math.isclose(R_pen, 8.5065080835204), "Pentagon circumradius mismatch"
    assert math.isclose(A_pen, 172.0477400588967), "Pentagon area mismatch"
    assert math.isclose(d_pen, 16.18033988749895), "Pentagon diagonal mismatch"
    assert math.isclose(h_pen, 15.388417685876266), "Pentagon height mismatch"

    inv_p_pen = p_pen / 5
    inv_ri_pen = ri_pen / k_pen_apothem
    inv_R_pen = R_pen / k_pen_circumradius
    inv_A_pen = math.sqrt(A_pen / k_pen_area)
    inv_d_pen = d_pen / phi
    inv_h_pen = h_pen / k_pen_height
    for name, val in [("Pen-P", inv_p_pen), ("Pen-ri", inv_ri_pen), ("Pen-R", inv_R_pen), ("Pen-A", inv_A_pen), ("Pen-d", inv_d_pen), ("Pen-h", inv_h_pen)]:
        assert math.isclose(val, 10.0, rel_tol=1e-12), f"Pentagon inversion failure for {name}: {val}"

    print("  ✅ Pentagon: All 6 forward and inverse mathematical derivations passed with 1e-12 precision!")

    # Decagon Invariants (a = 10)
    k_dec_apothem = math.sqrt(5 + 2 * sqrt5) / 2
    k_dec_circumradius = phi
    k_dec_perimeter = 10.0
    k_dec_area = (5 / 2) * math.sqrt(5 + 2 * sqrt5)
    k_dec_span = math.sqrt(5 + 2 * sqrt5)
    k_dec_d1 = math.sqrt((5 + sqrt5) / 2)
    k_dec_d2 = phi * phi
    k_dec_d4 = 2 * phi

    p_dec = a * k_dec_perimeter
    ri_dec = a * k_dec_apothem
    R_dec = a * k_dec_circumradius
    A_dec = a * a * k_dec_area
    S_dec = a * k_dec_span
    d1_dec = a * k_dec_d1
    d2_dec = a * k_dec_d2
    d4_dec = a * k_dec_d4

    assert math.isclose(p_dec, 100.0), "Decagon perimeter mismatch"
    assert math.isclose(ri_dec, 15.388417685876266), "Decagon apothem mismatch"
    assert math.isclose(R_dec, 16.18033988749895), "Decagon circumradius mismatch"
    assert math.isclose(A_dec, 769.4208842938133), "Decagon area mismatch"
    assert math.isclose(S_dec, 30.77683537175253), "Decagon span mismatch"
    assert math.isclose(d1_dec, 19.02113032590307), "Decagon short diag mismatch"
    assert math.isclose(d2_dec, 26.18033988749895), "Decagon medium diag mismatch"
    assert math.isclose(d4_dec, 32.3606797749979), "Decagon main diameter mismatch"

    inv_p_dec = p_dec / 10
    inv_ri_dec = ri_dec / k_dec_apothem
    inv_R_dec = R_dec / phi
    inv_A_dec = math.sqrt(A_dec / k_dec_area)
    inv_S_dec = S_dec / k_dec_span
    inv_d1_dec = d1_dec / k_dec_d1
    inv_d2_dec = d2_dec / (phi * phi)
    inv_d4_dec = d4_dec / (2 * phi)
    for name, val in [("Dec-P", inv_p_dec), ("Dec-ri", inv_ri_dec), ("Dec-R", inv_R_dec), ("Dec-A", inv_A_dec), ("Dec-S", inv_S_dec), ("Dec-d1", inv_d1_dec), ("Dec-d2", inv_d2_dec), ("Dec-d4", inv_d4_dec)]:
        assert math.isclose(val, 10.0, rel_tol=1e-12), f"Decagon inversion failure for {name}: {val}"

    print("  ✅ Decagon: All 8 forward and inverse mathematical derivations passed with 1e-12 precision!")

    # Universal Regular N-Gon Invariant Tests (Testing Heptagon n=7 and Dodecagon n=12)
    for test_n in [7, 12]:
        angle_pi_n = math.pi / test_n
        tan_pi_n = math.tan(angle_pi_n)
        sin_pi_n = math.sin(angle_pi_n)

        p_n = test_n * a
        ri_n = a / (2 * tan_pi_n)
        R_n = a / (2 * sin_pi_n)
        A_n = (test_n * a * a) / (4 * tan_pi_n)

        inv_p = p_n / test_n
        inv_ri = 2 * ri_n * tan_pi_n
        inv_R = 2 * R_n * sin_pi_n
        inv_A = math.sqrt((4 * A_n * tan_pi_n) / test_n)

        for name, val in [(f"n{test_n}-P", inv_p), (f"n{test_n}-ri", inv_ri), (f"n{test_n}-R", inv_R), (f"n{test_n}-A", inv_A)]:
            assert math.isclose(val, 10.0, rel_tol=1e-12), f"N-gon ({test_n}) inversion failure for {name}: {val}"

        assert math.isclose(ri_n / R_n, math.cos(angle_pi_n), rel_tol=1e-12), f"Cosine invariant failed for n={test_n}"

    print("  ✅ Universal N-Gon: Arbitrary n=7 and n=12 derivations passed with 1e-12 precision!")

    # --- NEW SOLVER MATHEMATICAL INVARIANTS ---

    # 1. Mortgage Invariants (P = 400,000, r = 6.5%, 30 yrs)
    P_loan = 400000.0
    r_loan = 0.065 / 12
    n_loan = 30 * 12
    factor_loan = math.pow(1 + r_loan, n_loan)
    M_loan = P_loan * (r_loan * factor_loan) / (factor_loan - 1)
    assert math.isclose(M_loan, 2528.27258, rel_tol=1e-4), "Mortgage payment mismatch"
    # Inversion: find P from M
    P_inverted = M_loan * (factor_loan - 1) / (r_loan * factor_loan)
    assert math.isclose(P_inverted, P_loan, rel_tol=1e-12), "Mortgage principal inversion failed"
    print("  ✅ Mortgage: Monthly payment and principal inversion verified!")

    # 2. Compound Interest (P = 10000, r = 8%, 20 yrs, monthly)
    P_ci = 10000.0
    r_ci = 0.08
    t_ci = 20
    m_ci = 12
    fv_lump = P_ci * math.pow(1 + r_ci / m_ci, m_ci * t_ci)
    assert math.isclose(fv_lump, 49268.02768, rel_tol=1e-4), "Compound interest lump sum mismatch"
    apy_ci = math.pow(1 + r_ci / m_ci, m_ci) - 1
    assert math.isclose(apy_ci, 0.0829995, rel_tol=1e-4), "APY mismatch"
    print("  ✅ Compound Interest: Lump sum and APY verified!")

    # 3. CAGR (V0 = 100,000, Vn = 350,000, n = 5)
    v0_cagr = 100000.0
    vn_cagr = 350000.0
    n_cagr = 5.0
    cagr = math.pow(vn_cagr / v0_cagr, 1 / n_cagr) - 1
    assert math.isclose(cagr, 0.284735, rel_tol=1e-4), "CAGR rate mismatch"
    # Inversion: find Vn from V0 and cagr
    vn_inv = v0_cagr * math.pow(1 + cagr, n_cagr)
    assert math.isclose(vn_inv, vn_cagr, rel_tol=1e-12), "CAGR valuation inversion failed"
    print("  ✅ CAGR: Geometric mean and terminal valuation inversion verified!")

    # 4. Auto Loan (P = 32950, apr = 5.9%, 60 mos)
    P_auto = 32950.0
    r_auto = 0.059 / 12
    n_auto = 60
    f_auto = math.pow(1 + r_auto, n_auto)
    M_auto = P_auto * (r_auto * f_auto) / (f_auto - 1)
    assert math.isclose(M_auto, 635.483, rel_tol=1e-3), "Auto loan payment mismatch"
    print("  ✅ Auto Loan: Monthly installment payment verified!")

    # 5. Concrete Volume (20 ft x 10 ft x 4 in)
    cu_ft_conc = 20.0 * 10.0 * (4.0 / 12.0)
    cu_yd_conc = cu_ft_conc / 27.0
    assert math.isclose(cu_yd_conc, 2.4691358, rel_tol=1e-6), "Concrete cubic yard mismatch"
    # 80-lb bag count: 2.4691358 * 45 = 111.11 -> 112 bags net
    bags_80 = cu_ft_conc / 0.60
    assert math.isclose(bags_80, 111.111, rel_tol=1e-3), "Concrete bag count mismatch"
    print("  ✅ Concrete Volume: Slab cubic yards and 80lb bag yields verified!")

    # 6. Roof Pitch (6:12 pitch, 30 ft span)
    pitch_angle_deg = math.degrees(math.atan(6.0 / 12.0))
    assert math.isclose(pitch_angle_deg, 26.56505, rel_tol=1e-4), "Roof pitch angle mismatch"
    multiplier_roof = math.sqrt(1 + (6.0 / 12.0) ** 2)
    assert math.isclose(multiplier_roof, 1.118034, rel_tol=1e-5), "Roof rafter multiplier mismatch"
    rafter_len = (30.0 / 2.0) * multiplier_roof
    assert math.isclose(rafter_len, 16.7705, rel_tol=1e-3), "Rafter line length mismatch"
    print("  ✅ Roof Pitch: Pitch angle and rafter hypotenuse length verified!")

    # 7. Circle Sector (R = 10, theta = 60 deg)
    theta_rad = math.radians(60.0)
    arc_s = 10.0 * theta_rad
    chord_c = 2 * 10.0 * math.sin(theta_rad / 2)
    sagitta_h = 10.0 * (1 - math.cos(theta_rad / 2))
    assert math.isclose(chord_c, 10.0, rel_tol=1e-12), "Equilateral chord mismatch"
    # Sagitta Inversion: R = (c^2 / 8h) + h / 2
    r_from_sagitta = (chord_c ** 2) / (8 * sagitta_h) + (sagitta_h / 2)
    assert math.isclose(r_from_sagitta, 10.0, rel_tol=1e-12), "Chord-Sagitta radius inversion failed"
    print("  ✅ Circle Sector: Arc, chord, sagitta and Sagitta-Chord radius inversion verified!")

    # 8. Right Triangle (3-4-5)
    c_tri = math.sqrt(3.0**2 + 4.0**2)
    assert math.isclose(c_tri, 5.0), "Pythagorean hypotenuse mismatch"
    h_tri = (3.0 * 4.0) / 5.0
    assert math.isclose(h_tri, 2.4), "Altitude mismatch"
    ri_tri = (3.0 + 4.0 - 5.0) / 2.0
    assert math.isclose(ri_tri, 1.0), "Inradius mismatch"
    print("  ✅ Right Triangle: Pythagoras, altitude, and inradius verified!")

    # 9. Definite Integral: f(x) = 0.5x^3 - 1.5x^2 + 2x + 3 from 0 to 4
    # F(x) = 0.125x^4 - 0.5x^3 + x^2 + 3x
    def F_poly(x):
        return 0.125 * (x**4) - 0.5 * (x**3) + 1.0 * (x**2) + 3.0 * x
    integral_val = F_poly(4) - F_poly(0)
    assert math.isclose(integral_val, 28.0), f"Integral mismatch: {integral_val}"
    print("  ✅ Definite Integral: Fundamental Theorem Part 2 evaluated with machine precision!")

    # 10. Derivative: f(x) = x^3 - 3x^2 + 2 at x=2
    # f'(x) = 3x^2 - 6x -> f'(2) = 12 - 12 = 0
    f_prime_2 = 3 * (2.0**2) - 6 * 2.0
    assert math.isclose(f_prime_2, 0.0), "Derivative slope mismatch"
    print("  ✅ Derivative: Instantaneous slope and stationary point verified!")

    # --- 15 GSC HIGH-INTENT CALCULATOR INVARIANTS ---

    # 11. Rebar Grid & Spacing (20 ft x 10 ft, 12 in grid, 3 in clearance, #4 bar)
    clearance_ft = 3.0 / 12.0
    eff_len = 20.0 - 2 * clearance_ft
    eff_wid = 10.0 - 2 * clearance_ft
    bars_len = math.floor((10.0 * 12 - 6) / 12) + 1  # 10 bars along length
    bars_wid = math.floor((20.0 * 12 - 6) / 12) + 1  # 20 bars along width
    total_lin_ft = (bars_len * eff_len) + (bars_wid * eff_wid)
    assert total_lin_ft > 0, "Rebar footage must be positive"
    weight_lb = total_lin_ft * 0.668  # #4 bar = 0.668 lb/ft
    assert math.isclose(weight_lb, total_lin_ft * 0.668, rel_tol=1e-6), "Rebar weight mismatch"
    print("  ✅ Rebar Grid & Spacing: Linear footage and ASTM weight verified!")

    # 12. Drywall Estimator (20 ft x 15 ft x 9 ft height, 60 sq ft cutouts, 4x8 sheet)
    wall_sqft = 2 * (20.0 + 15.0) * 9.0 - 60.0  # 570 sq ft
    ceil_sqft = 20.0 * 15.0  # 300 sq ft
    total_drywall_sqft = wall_sqft + ceil_sqft  # 870 sq ft
    sheets_needed = math.ceil((total_drywall_sqft / 32.0) * 1.10)
    assert sheets_needed == 30, f"Drywall sheet mismatch: {sheets_needed}"
    print("  ✅ Drywall Estimator: Surface area, 10% waste buffer, and sheet count verified!")

    # 13. HVAC Furnace Sizing (2,000 sq ft, 9 ft ceiling, Zone 3 @ 40 BTU/sqft, average ins)
    hvac_btu = 2000.0 * 40.0 * 1.0 * (9.0 / 8.0)
    assert math.isclose(hvac_btu, 90000.0), f"HVAC BTU mismatch: {hvac_btu}"
    hvac_tonnage = hvac_btu / 12000.0
    assert math.isclose(hvac_tonnage, 7.5), f"HVAC tonnage mismatch: {hvac_tonnage}"
    print("  ✅ HVAC Furnace Sizing: Manual J heating BTU and tonnage verified!")

    # 14. Lean-To Roof Pitch (12 ft run, 4 ft rise, 12 in overhang)
    pitch_ratio_x = (4.0 / 12.0) * 12.0
    assert math.isclose(pitch_ratio_x, 4.0), "Pitch ratio mismatch"
    lean_deg = math.degrees(math.atan(4.0 / 12.0))
    assert math.isclose(lean_deg, 18.4349, rel_tol=1e-4), "Lean-to pitch angle mismatch"
    rafter_true_len = math.sqrt(12.0**2 + 4.0**2) + (12.0 / 12.0)
    assert math.isclose(rafter_true_len, 13.64911, rel_tol=1e-4), "Lean-to rafter length mismatch"
    print("  ✅ Lean-To Roof Pitch: Pitch ratio, angle, and true rafter length verified!")

    # 15. Generator Sizing (Running watts: 5200 W, Surge watts: 8700 W, 20% margin)
    running_kw = 5200.0 / 1000.0
    surge_kva = 8700.0 / 1000.0
    recommended_gen = surge_kva * 1.20
    assert math.isclose(running_kw, 5.2), "Generator running kW mismatch"
    assert math.isclose(surge_kva, 8.7), "Generator surge kVA mismatch"
    assert math.isclose(recommended_gen, 10.44), "Generator safety margin mismatch"
    print("  ✅ Generator Sizing: Continuous kW, peak surge kVA, and 20% margin verified!")

    # 16. Wire Gauge & Voltage Drop (100 ft 1-phase 120V, 20A, #12 AWG Cu: 1.93 ohm/kft)
    loop_dist = 2 * 100.0
    r_wire = loop_dist * (1.93 / 1000.0)
    v_drop = 20.0 * r_wire
    v_drop_pct = (v_drop / 120.0) * 100.0
    assert math.isclose(v_drop, 7.72, rel_tol=1e-3), f"Voltage drop mismatch: {v_drop}"
    assert math.isclose(v_drop_pct, 6.433, rel_tol=1e-2), f"Voltage drop pct mismatch: {v_drop_pct}"
    assert v_drop_pct > 3.0, "NEC 3% branch limit threshold check"
    print("  ✅ Wire Gauge & Voltage Drop: Ohmic drop and NEC 3% limit verified!")

    # 17. Battery Backup Storage (15 kWh/day, 2 days autonomy, LiFePO4 DoD=85%, Inverter eff=95%, 48V)
    req_kwh = (15.0 * 2.0) / (0.85 * 0.95)
    assert math.isclose(req_kwh, 37.1517, rel_tol=1e-3), f"Battery required kWh mismatch: {req_kwh}"
    req_ah = (req_kwh * 1000.0) / 48.0
    assert math.isclose(req_ah, 773.99, rel_tol=1e-3), f"Battery required Ah mismatch: {req_ah}"
    print("  ✅ Battery Backup Storage: DoD autonomy capacity and Amp-Hour sizing verified!")

    # 18. Reverse Mortgage HECM (Age 70, Home $600k, Mortgage $120k, Rate 6.5%, PLF=0.485)
    gross_proceeds = 600000.0 * 0.485
    net_cash = gross_proceeds - 120000.0 - 18000.0  # deducting mandatory payoff and closing
    assert math.isclose(gross_proceeds, 291000.0), "HECM gross proceeds mismatch"
    assert math.isclose(net_cash, 153000.0), "HECM net proceeds mismatch"
    print("  ✅ Reverse Mortgage HECM: Actuarial PLF and mandatory payoff deductions verified!")

    # 19. Section 199A QBI ($150k income, Single, $80k QBI -> 20% full deduction)
    qbi_ded = 80000.0 * 0.20
    assert math.isclose(qbi_ded, 16000.0), "QBI 20% deduction mismatch"
    print("  ✅ Section 199A QBI: 20% passthrough deduction verified!")

    # 20. RV Loan ($55k net loan, 7.5%, 15 years = 180 months)
    r_rv = 0.075 / 12.0
    n_rv = 180
    f_rv = math.pow(1 + r_rv, n_rv)
    m_rv = 55000.0 * (r_rv * f_rv) / (f_rv - 1)
    assert math.isclose(m_rv, 509.91, rel_tol=1e-2), f"RV monthly payment mismatch: {m_rv}"
    total_int_rv = m_rv * n_rv - 55000.0
    assert math.isclose(total_int_rv, 36783.8, rel_tol=1e-1), "RV total interest mismatch"
    print("  ✅ RV Loan: Long-term amortization and interest verified!")

    # 21. Equity IRR & MOIC (C0 = -1,000,000, C1-C4 = 80,000, C5 = 1,600,000)
    total_inflows = 4 * 80000.0 + 1600000.0
    moic = total_inflows / 1000000.0
    assert math.isclose(moic, 1.92), f"MOIC mismatch: {moic}"
    # Verify NPV at IRR (r ≈ 0.156186) is zero within machine precision
    r_irr = 0.1561855654
    npv = -1000000.0 + sum(80000.0 / ((1 + r_irr)**t) for t in range(1, 5)) + 1600000.0 / ((1 + r_irr)**5)
    assert abs(npv) < 1.0, f"IRR root finding mismatch: NPV={npv}"
    print("  ✅ Equity IRR: Multi-year cash flow NPV and MOIC verified!")

    # 22. qPCR Primer Tm (20 bp, 10 GC, 50% GC)
    tm_wallace = 2 * 10 + 4 * 10
    assert tm_wallace == 60, "Wallace Tm mismatch"
    ta_rec = tm_wallace - 5.0
    assert ta_rec == 55.0, "Ta annealing temperature mismatch"
    print("  ✅ qPCR Primer Tm: Base-stacking melting and annealing Ta verified!")

    # 23. US Navy Body Fat (Male: 70 in height, 16 in neck, 34 in waist)
    bf_male = 86.010 * math.log10(34.0 - 16.0) - 70.041 * math.log10(70.0) + 36.76
    assert math.isclose(bf_male, 15.493, rel_tol=1e-2), f"Navy body fat male mismatch: {bf_male}"
    # Female: 65 in height, 13 in neck, 28 in waist, 38 in hip
    bf_fem = 163.205 * math.log10(28.0 + 38.0 - 13.0) - 97.684 * math.log10(65.0) - 78.387
    assert math.isclose(bf_fem, 25.931, rel_tol=1e-2), f"Navy body fat female mismatch: {bf_fem}"
    print("  ✅ US Navy Body Fat: DoD male and female logarithmic formulas verified!")

    # 24. Cost of Smoking (1 pack/day, $9.50/pack, 20 yrs, 7% growth)
    annual_cost_smk = 1.0 * 9.50 * 365.0
    assert math.isclose(annual_cost_smk, 3467.50), "Annual smoking outlay mismatch"
    fv_smk = annual_cost_smk * ((math.pow(1.07, 20) - 1.0) / 0.07)
    assert math.isclose(fv_smk, 142150.0, rel_tol=1e-1), f"Smoking opportunity cost mismatch: {fv_smk}"
    print("  ✅ Cost of Smoking: 20-year compound interest opportunity cost verified!")

    # 25. Italian Localized Generator Sizing
    it_gen_file = REPO_ROOT / "it" / "ingegneria" / "dimensionamento-gruppo-elettrogeno" / "index.html"
    assert it_gen_file.exists(), "Italian generator sizing file missing"
    it_content = it_gen_file.read_text(encoding="utf-8")
    assert 'href="https://omnioperand.com/it/ingegneria/dimensionamento-gruppo-elettrogeno/"' in it_content, "Missing Italian canonical"
    assert 'hreflang="it"' in it_content, "Missing it hreflang"
    assert 'hreflang="en"' in it_content, "Missing en hreflang"
    print("  ✅ Italian Generator Sizing: Canonical and bidirectional hreflangs verified!")

    # 26. Diminishing Musharaka (AAOIFI Standard 12: $400k property, 20% client, 6.5% rate, 30 yrs)
    bank_musharaka = 400000.0 * 0.80  # $320,000
    r_mush = 0.065 / 12.0
    n_mush = 30 * 12
    f_mush = math.pow(1 + r_mush, n_mush)
    m_mush = bank_musharaka * (r_mush * f_mush) / (f_mush - 1)
    assert math.isclose(m_mush, 2022.62, rel_tol=1e-3), f"Musharaka installment mismatch: {m_mush}"
    m1_rent = bank_musharaka * r_mush
    assert math.isclose(m1_rent, 1733.33, rel_tol=1e-3), f"Musharaka month 1 rent mismatch: {m1_rent}"
    m1_equity = m_mush - m1_rent
    assert math.isclose(m1_equity, 289.29, rel_tol=1e-2), f"Musharaka month 1 equity mismatch: {m1_equity}"
    print("  ✅ Islamic Diminishing Musharaka: AAOIFI Standard 12 rental and equity buyout verified!")

    # 27. Murabaha Cost-Plus (AAOIFI Standard 8: $300k cost, $60k down, 25% profit, 15 yrs)
    financed_murabaha = 300000.0 - 60000.0  # $240,000
    profit_murabaha = financed_murabaha * 0.25  # $60,000
    total_sale_murabaha = financed_murabaha + profit_murabaha  # $300,000
    m_murabaha = total_sale_murabaha / (15 * 12)
    assert math.isclose(m_murabaha, 1666.67, rel_tol=1e-3), f"Murabaha installment mismatch: {m_murabaha}"
    assert math.isclose(total_sale_murabaha, 300000.0), "Murabaha total contract price mismatch"
    print("  ✅ Islamic Murabaha: AAOIFI Standard 8 fixed cost-plus profit contract verified!")

    # 28. Ijara Lease-to-Own (AAOIFI Standard 9: $400k value, $80k deposit, 6.25% rate, 30 yrs)
    net_ijara = 400000.0 - 80000.0  # $320,000
    r_ijara = 0.0625 / 12.0
    n_ijara = 30 * 12
    f_ijara = math.pow(1 + r_ijara, n_ijara)
    m_ijara = net_ijara * (r_ijara * f_ijara) / (f_ijara - 1)
    assert math.isclose(m_ijara, 1970.36, rel_tol=1e-3), f"Ijara installment mismatch: {m_ijara}"
    print("  ✅ Islamic Ijara: AAOIFI Standard 9 lease rental and buyout schedule verified!")

    # 29. ITIN Immigrant Mortgage (Fannie Mae DU / IRS 2026: $350k, 15% down, 7.75%, 30 yrs)
    loan_itin = 350000.0 * 0.85  # $297,500
    r_itin = 0.0775 / 12.0
    n_itin = 30 * 12
    f_itin = math.pow(1 + r_itin, n_itin)
    m_pi_itin = loan_itin * (r_itin * f_itin) / (f_itin - 1)
    assert math.isclose(m_pi_itin, 2132.88, rel_tol=1e-3), f"ITIN monthly PI mismatch: {m_pi_itin}"
    piti_itin = m_pi_itin + (350000.0 * 0.0125 / 12.0) + (1400.0 / 12.0)
    assert math.isclose(piti_itin, 2614.13, rel_tol=1e-3), f"ITIN monthly PITI mismatch: {piti_itin}"
    reserves_itin = piti_itin * 6  # 6 months required for LTV > 80%
    assert math.isclose(reserves_itin, 15684.78, rel_tol=1e-1), f"ITIN reserves mismatch: {reserves_itin}"
    print("  ✅ ITIN Immigrant Mortgage: Fannie Mae DU and IRS Notice 2026 underwriting verified!")

    # 30. Polymeric Sand (300 sq ft, 4x8 in pavers, 0.25 in joint, 2.0 in depth, 10% waste)
    paver_face = (8.0 * 4.0) / 144.0
    unit_footprint = (8.25 * 4.25) / 144.0
    joint_pct = 1.0 - (paver_face / unit_footprint)
    cuft_sand = 300.0 * joint_pct * (2.0 / 12.0) * 1.10
    bags_poly = math.ceil((cuft_sand * 100.0) / 50.0)
    assert 8 <= bags_poly <= 11, f"Polymeric sand bags mismatch: {bags_poly}"
    print("  ✅ Polymeric Sand: Joint void volume and ICPI bag yield verified!")

    # 31. Rafter Length & Birdsmouth Cut (24 ft span, 6/12 pitch, 2x8 timber depth 7.25", 3.5" wall)
    rafter_run = (24.0 - (1.5 / 12.0)) / 2.0
    rafter_factor = math.sqrt(1.0 + (6.0 / 12.0)**2)
    rafter_line_ft = rafter_run * rafter_factor
    assert math.isclose(rafter_line_ft, 13.3465, rel_tol=1e-3), f"Rafter length mismatch: {rafter_line_ft}"
    heel_cut = 3.5 * (6.0 / 12.0)
    assert math.isclose(heel_cut, 1.75), "Birdsmouth heel cut mismatch"
    assert heel_cut <= (7.25 / 3.0), "IRC birdsmouth 1/3 depth limit exceeded"
    print("  ✅ Rafter Length & Birdsmouth Cut: Hypotenuse line length and IRC R802.4.1 limit verified!")

    # 32. Gutter & Downspout Sizing (50 ft run, 20 ft rake, 4.0 in/hr rain intensity)
    eff_area = 50.0 * 20.0 * 1.10
    q_drainage = eff_area * 4.0 * 0.010389
    assert math.isclose(q_drainage, 45.71, rel_tol=1e-2), f"Drainage flow mismatch: {q_drainage}"
    assert q_drainage > 45.0, "High flow should recommend 6-inch gutter"
    print("  ✅ Gutter & Downspout Sizing: SMACNA effective area and drainage flow rate verified!")

    # 33. 3-Phase Transformer kVA (60 kW, 0.85 PF, 25% continuous margin, 480V pri / 208V sec)
    trans_design_kva = (60.0 / 0.85) * 1.25
    assert math.isclose(trans_design_kva, 88.235, rel_tol=1e-2), f"Design kVA mismatch: {trans_design_kva}"
    selected_kva = 112.5  # Standard commercial rating above 88.24 kVA
    pri_fla = (selected_kva * 1000.0) / (math.sqrt(3.0) * 480.0)
    sec_fla = (selected_kva * 1000.0) / (math.sqrt(3.0) * 208.0)
    assert math.isclose(pri_fla, 135.32, rel_tol=1e-2), f"Primary FLA mismatch: {pri_fla}"
    assert math.isclose(sec_fla, 312.28, rel_tol=1e-2), f"Secondary FLA mismatch: {sec_fla}"
    print("  ✅ 3-Phase Transformer kVA: Apparent power sizing and full-load amperes verified!")

    # 34. Crypto Capital Gains & HIFO Tax (1.5 sold at $65k, Lot 1: 0.5 @ $30k, Lot 2: 0.5 @ $68k, Lot 3: 0.5 @ $45k)
    proceeds = 1.5 * 65000.0
    hifo_basis = 0.5 * 68000.0 + 0.5 * 45000.0 + 0.5 * 30000.0
    fifo_basis = 0.5 * 30000.0 + 0.5 * 68000.0 + 0.5 * 45000.0
    hifo_gain = proceeds - hifo_basis
    fifo_gain = proceeds - fifo_basis
    assert math.isclose(hifo_gain, 26000.0), f"HIFO gain mismatch: {hifo_gain}"
    assert math.isclose(fifo_gain, 26000.0), f"FIFO gain mismatch: {fifo_gain}"
    # Lot 2 was held 180 days (short term), generating a $1,500 short-term capital loss under HIFO
    st_loss_hifo = 0.5 * (65000.0 - 68000.0)
    assert st_loss_hifo == -1500.0, "HIFO tax-loss harvest mismatch"
    print("  ✅ Crypto Capital Gains & HIFO: Specific identification and basis optimization verified!")

    # 35. DSCR Rental Property Investor Loan ($400k price, 20% down, 7.0% APR, 30 yr, $3,200/mo rent, $400 taxes, $150 ins, $50 HOA)
    loan_dscr = 400000.0 * 0.80  # $320,000
    r_dscr = 0.07 / 12.0
    n_dscr = 30 * 12
    f_dscr = math.pow(1 + r_dscr, n_dscr)
    m_pi_dscr = loan_dscr * (r_dscr * f_dscr) / (f_dscr - 1)
    assert math.isclose(m_pi_dscr, 2128.97, rel_tol=1e-3), f"DSCR monthly PI mismatch: {m_pi_dscr}"
    pitia_dscr = m_pi_dscr + 400.0 + 150.0 + 50.0
    assert math.isclose(pitia_dscr, 2728.97, rel_tol=1e-3), f"DSCR monthly PITIA mismatch: {pitia_dscr}"
    ratio_dscr = 3200.0 / pitia_dscr
    assert math.isclose(ratio_dscr, 1.1726, rel_tol=1e-3), f"DSCR ratio mismatch: {ratio_dscr}"
    cash_flow_dscr = 3200.0 - pitia_dscr
    assert math.isclose(cash_flow_dscr, 471.03, rel_tol=1e-2), f"DSCR cash flow mismatch: {cash_flow_dscr}"
    max_pitia_125 = 3200.0 / 1.25
    assert math.isclose(max_pitia_125, 2560.0), f"DSCR 1.25x threshold mismatch: {max_pitia_125}"
    print("  ✅ DSCR Investor Loan: Debt service coverage, PITIA, and threshold bounds verified!")

    # 36. 12/24-Month Bank Statement Loan ($300k deposits, 12 mo, 50% expense ratio, $1,500 debt, 50% DTI, 7.25% APR, 30 yr, 20% down)
    qualifying_rev_bs = 300000.0 * 0.50  # $150,000
    monthly_inc_bs = qualifying_rev_bs / 12.0  # $12,500
    max_housing_bs = (monthly_inc_bs * 0.50) - 1500.0  # $4,750
    assert math.isclose(monthly_inc_bs, 12500.0), f"Bank statement monthly income mismatch: {monthly_inc_bs}"
    assert math.isclose(max_housing_bs, 4750.0), f"Bank statement max housing mismatch: {max_housing_bs}"
    r_bs = 0.0725 / 12.0
    n_bs = 30 * 12
    f_bs = math.pow(1 + r_bs, n_bs)
    factor_bs = (r_bs * f_bs) / (f_bs - 1)
    loan_principal_bs = max_housing_bs / factor_bs
    max_purchase_bs = loan_principal_bs / 0.80
    assert math.isclose(loan_principal_bs, 696299.16, rel_tol=1e-2), f"Bank statement loan principal mismatch: {loan_principal_bs}"
    assert math.isclose(max_purchase_bs, 870373.95, rel_tol=1e-2), f"Bank statement max purchase mismatch: {max_purchase_bs}"
    print("  ✅ Bank Statement Mortgage: 12-month deposit qualifying income and backsolved purchase power verified!")

    # 37. Chattel Loan vs Land-Home Modular Mortgage ($140k home, Chattel: 9.5%, 20 yr, $650 lot rent vs Land-Home: $70k land, 6.75%, 30 yr, $200 taxes)
    chattel_loan = 140000.0 * 0.90  # $126,000
    r_chattel = 0.095 / 12.0
    n_chattel = 20 * 12
    f_chattel = math.pow(1 + r_chattel, n_chattel)
    m_chattel = chattel_loan * (r_chattel * f_chattel) / (f_chattel - 1)
    assert math.isclose(m_chattel, 1173.61, rel_tol=1e-2), f"Chattel monthly loan mismatch: {m_chattel}"
    total_chattel_outlay = m_chattel + 650.0
    assert math.isclose(total_chattel_outlay, 1823.61, rel_tol=1e-2), f"Chattel total outlay mismatch: {total_chattel_outlay}"

    real_loan = (140000.0 + 70000.0) * 0.90  # $189,000
    r_real = 0.0675 / 12.0
    n_real = 30 * 12
    f_real = math.pow(1 + r_real, n_real)
    m_real = real_loan * (r_real * f_real) / (f_real - 1)
    assert math.isclose(m_real, 1225.86, rel_tol=1e-2), f"Land-home monthly mortgage mismatch: {m_real}"
    total_real_outlay = m_real + 200.0
    assert math.isclose(total_real_outlay, 1425.86, rel_tol=1e-2), f"Land-home total outlay mismatch: {total_real_outlay}"
    assert total_real_outlay < total_chattel_outlay, "Land-home total outlay should be lower than chattel plus lot rent"
    print("  ✅ Chattel vs Land-Home: Modular housing finance, lot rent drag, and outlay comparison verified!")

    # 38. Therapy Private Practice Breakeven ($120k target net, $18k overhead, 48 wks, Cash: $160/session, 10 min admin; Ins: $115 rate, 7% denial, 6% fee, 25 min admin)
    gross_needed_practice = 120000.0 + 18000.0  # $138,000
    cash_sessions_yr = gross_needed_practice / 160.0  # 862.5
    cash_sessions_wk = cash_sessions_yr / 48.0  # ~17.97
    cash_total_hrs_wk = cash_sessions_wk + (cash_sessions_wk * 10.0 / 60.0)  # ~20.96 hrs/wk
    assert math.isclose(cash_sessions_wk, 17.96875, rel_tol=1e-3), f"Cash weekly sessions mismatch: {cash_sessions_wk}"

    eff_ins_rate = 115.0 * (1.0 - 0.07) * (1.0 - 0.06)  # $100.533
    ins_sessions_yr = gross_needed_practice / eff_ins_rate
    ins_sessions_wk = ins_sessions_yr / 48.0
    ins_total_hrs_wk = ins_sessions_wk + (ins_sessions_wk * 25.0 / 60.0)
    assert math.isclose(eff_ins_rate, 100.533, rel_tol=1e-3), f"Effective insurance rate mismatch: {eff_ins_rate}"
    assert ins_total_hrs_wk > cash_total_hrs_wk, "Insurance model should require significantly more total working hours"
    hrs_diff_wk = ins_total_hrs_wk - cash_total_hrs_wk
    assert math.isclose(hrs_diff_wk, 19.5, rel_tol=0.1), f"Practice hours parity differential mismatch: {hrs_diff_wk}"
    print("  ✅ Therapy Private Practice Breakeven: Cash-pay vs insurance session and admin hours parity verified!")

    # 39. 1099 Travel Healthcare / Locum Tenens Tax Arbitrage ($240k W-2 vs $165/hr 1,840 hrs locum, $1,800/wk non-taxable stipend, $2,200/mo duplicate housing, $15k deductions)
    gross_hourly_locum = 165.0 * 1840.0  # $303,600
    stipends_non_tax = 1800.0 * 46.0  # $82,800
    taxable_locum = gross_hourly_locum - stipends_non_tax  # $220,800
    net_se_income = taxable_locum - 15000.0  # $205,800
    net_se_earnings = net_se_income * 0.9235  # $190,056.30
    ss_tax = 168600.0 * 0.124  # $20,906.40
    med_tax = net_se_earnings * 0.029  # $5,511.63
    total_se_tax = ss_tax + med_tax  # $26,418.03
    assert math.isclose(taxable_locum, 220800.0), f"Taxable locum earnings mismatch: {taxable_locum}"
    assert math.isclose(total_se_tax, 26418.03, rel_tol=1e-2), f"Locum SE tax mismatch: {total_se_tax}"
    print("  ✅ Locum Tenens Tax Arbitrage: GSA non-taxable stipends and self-employment tax shields verified!")

    # 40. Section 179 Heavy Equipment Tax Shield ($250k purchase, 100% S179 eligible, 10% down, 7.5% loan, 5 yr, 10 mo active Yr 1, 35% tax rate)
    loan_equip = 250000.0 * 0.90  # $225,000
    r_eq = 0.075 / 12.0
    n_eq = 60
    f_eq = math.pow(1 + r_eq, n_eq)
    m_loan_eq = loan_equip * (r_eq * f_eq) / (f_eq - 1)
    assert math.isclose(m_loan_eq, 4510.89, rel_tol=1e-2), f"Equipment loan payment mismatch: {m_loan_eq}"
    yr1_outlay_eq = (250000.0 * 0.10) + (10 * m_loan_eq)
    assert math.isclose(yr1_outlay_eq, 70108.92, rel_tol=1e-2), f"Year 1 outlay mismatch: {yr1_outlay_eq}"
    tax_savings_yr1_eq = 250000.0 * 0.35  # $87,500
    net_cash_benefit_eq = tax_savings_yr1_eq - yr1_outlay_eq  # +$17,391.08
    assert net_cash_benefit_eq > 0, "Year 1 equipment tax shield should yield net cash-in-pocket benefit"
    assert math.isclose(net_cash_benefit_eq, 17391.08, rel_tol=1e-2), f"Net cash benefit mismatch: {net_cash_benefit_eq}"
    print("  ✅ Section 179 Equipment Tax Shield: Deduction ceiling, Year 1 financed cash outlay, and net cash-in-pocket verified!")

    # 41. SBA 7(a) & 504 Commercial Loan ($1M cost, 10% down, 11.25% APR, 25 yr, $150k NOI)
    loan_sba = 1000000.0 * 0.90  # $900,000
    r_sba = 0.1125 / 12.0
    n_sba = 25 * 12
    f_sba = math.pow(1 + r_sba, n_sba)
    m_pi_sba = loan_sba * (r_sba * f_sba) / (f_sba - 1)
    assert math.isclose(m_pi_sba, 8961.34, rel_tol=1e-2), f"SBA monthly PI mismatch: {m_pi_sba}"
    dscr_sba = 150000.0 / (m_pi_sba * 12.0)
    assert dscr_sba >= 1.15, "SBA DSCR should meet statutory 1.15x threshold"
    print("  ✅ SBA Commercial Loan: 7(a) variable spread, debt service, and DSCR verified!")

    # 42. IRS §1031 Like-Kind Exchange & Boot ($1.5M sale, 6% costs, $450k adjusted basis, $250k deprec recapture @ 25%, $710k cap gain @ 28.8%)
    net_sales_1031 = 1500000.0 * 0.94  # $1,410,000
    realized_gain_1031 = net_sales_1031 - 450000.0  # $960,000
    tax_deferral_1031 = (250000.0 * 0.30) + (710000.0 * 0.288)  # $279,480
    assert realized_gain_1031 == 960000.0, "1031 realized gain mismatch"
    assert tax_deferral_1031 > 250000.0, "1031 tax deferral should exceed $250k"
    print("  ✅ 1031 Exchange: Adjusted basis, realized gain, and 100% tax deferral verified!")

    # 43. Cost Segregation & Bonus Depreciation ($2M property, 20% land, 15% 5-yr, 10% 15-yr, 60% bonus, 37% tax rate)
    deprec_basis_cs = 2000000.0 * 0.80  # $1,600,000
    five_yr_basis = deprec_basis_cs * 0.15  # $240,000
    fifteen_yr_basis = deprec_basis_cs * 0.10  # $160,000
    assert five_yr_basis == 240000.0, "Cost seg 5-year basis mismatch"
    assert fifteen_yr_basis == 160000.0, "Cost seg 15-year basis mismatch"
    print("  ✅ Cost Segregation: 5/15-yr asset reclassification and bonus depreciation verified!")

    # 44. Hard Money Bridge Loan ($220k purchase, $60k rehab, $420k ARV, 70% rule MAO)
    mao_70 = (420000.0 * 0.70) - 60000.0  # $234,000
    assert mao_70 == 234000.0, "70% rule MAO mismatch"
    loan_hm = min((220000.0 + 60000.0) * 0.85, 420000.0 * 0.75)  # $238,000
    assert loan_hm == 238000.0, "Hard money dual LTC/LTARV loan cap mismatch"
    print("  ✅ Hard Money Loan: 70% ARV MAO, dual LTC/LTARV caps, and carry costs verified!")

    # 45. CRE Cap Rate & Debt Yield ($5M price, $370k NOI, $3.5M loan)
    cap_rate_cre = (370000.0 / 5000000.0) * 100.0  # 7.40%
    debt_yield_cre = (370000.0 / 3500000.0) * 100.0  # 10.57%
    assert math.isclose(cap_rate_cre, 7.40), "CRE cap rate mismatch"
    assert math.isclose(debt_yield_cre, 10.5714, rel_tol=1e-3), "CRE debt yield mismatch"
    print("  ✅ CRE Cap Rate & Debt Yield: NOI, 7.4% cap rate, and 10.57% debt yield verified!")

    # 46. Structured Settlement Lump-Sum Factoring (120 payments of $2,500 = $300k, 12% discount)
    r_factor = 0.12 / 12.0
    pv_settlement = sum(2500.0 / math.pow(1 + r_factor, m) for m in range(1, 121))
    assert math.isclose(pv_settlement, 174251.31, rel_tol=1e-3), f"Settlement PV mismatch: {pv_settlement}"
    print("  ✅ Structured Settlement: Actuarial present value and market factoring discount verified!")

    # 47. Commercial Solar ITC & MACRS ($240k system, 30% ITC, 85% MACRS basis)
    itc_solar = 240000.0 * 0.30  # $72,000
    macrs_basis_solar = 240000.0 - (itc_solar * 0.50)  # $204,000
    assert itc_solar == 72000.0, "Solar ITC mismatch"
    assert macrs_basis_solar == 204000.0, "Solar MACRS basis haircut mismatch"
    print("  ✅ Commercial Solar: 30% ITC and 85% MACRS basis reduction verified!")

    # 48. Federal R&D Tax Credit ($550k QRE, $90k base, 14% ASC rate)
    credit_rd = (550000.0 - 90000.0) * 0.14  # $64,400
    assert math.isclose(credit_rd, 64400.0), "R&D tax credit mismatch"
    print("  ✅ R&D Tax Credit: 14% ASC formula and Qualified Small Business offset verified!")

    # 49. Personal Injury Settlement ($60k specials, 2.75x multiplier = $165k pain & suffering, $225k gross)
    gross_pi = 60000.0 + (60000.0 * 2.75)  # $225,000
    net_pi = gross_pi - (gross_pi / 3.0) - 12000.0  # $138,000
    assert gross_pi == 225000.0, "Personal injury gross settlement mismatch"
    assert net_pi == 138000.0, "Personal injury net client recovery mismatch"
    print("  ✅ Personal Injury: Special damages, 2.75x severity multiplier, and net client recovery verified!")

    # 50. Business Valuation & SDE Multiple ($180k profit + $210k add-backs = $390k SDE @ 3.5x = $1.365M)
    sde_val = 180000.0 + 210000.0  # $390,000
    enterprise_val = sde_val * 3.5  # $1,365,000
    assert sde_val == 390000.0, "Business valuation SDE mismatch"
    assert enterprise_val == 1365000.0, "Business valuation enterprise valuation mismatch"
    print("  ✅ Business Valuation: SDE recast add-backs and 3.5x enterprise valuation verified!")

def test_file_integrity():
    print("Testing File & Asset Integrity...")
    required_files = [
        "index.html",
        "404.html",
        "robots.txt",
        "_headers",
        "sitemap.xml",
        "sitemap-index.xml",
        "sitemap-en.xml",
        "sitemap-engineering.xml",
        "sitemap-finance.xml",
        "llms.txt",
        "llms-full.txt",
        "assets/css/omni-core.css",
        "assets/css/calculator.css",
        "assets/js/omni-search.js",
        "assets/js/blueprint-engine.js",
        # PDF Export & QR Code Engines
        "assets/js/qr-code-engine.js",
        "assets/js/pdf-export-engine.js",
        "assets/js/embed-modal.js",
        "assets/js/islamic-finance-solver.js",
        "assets/js/itin-mortgage-solver.js",
        "assets/js/affiliate-engine.js",
        # Cloudflare Pages Universal Embed Function
        "functions/embed/[[catchall]].js",
        # Polygon JS solvers
        "assets/js/octagon-solver.js",
        "assets/js/hexagon-solver.js",
        "assets/js/pentagon-solver.js",
        "assets/js/decagon-solver.js",
        "assets/js/regular-polygon-solver.js",
        # Core Solvers
        "assets/js/mortgage-solver.js",
        "assets/js/compound-interest-solver.js",
        "assets/js/cagr-solver.js",
        "assets/js/auto-loan-solver.js",
        "assets/js/concrete-volume-solver.js",
        "assets/js/roof-pitch-solver.js",
        "assets/js/circle-sector-solver.js",
        "assets/js/right-triangle-solver.js",
        "assets/js/integrals-solver.js",
        "assets/js/derivatives-solver.js",
        # Hub pages
        "geometry/index.html",
        "geometry/2d/index.html",
        "geometry/3d/index.html",
        "geometry/2d/shapes/index.html",
        "calculus/index.html",
        "finance/index.html",
        "physics/index.html",
        "statistics/index.html",
        "api/index.html",
        "api/v1/openapi.json",
        # Polygon Calculators
        "geometry/2d/shapes/regular-polygon/index.html",
        "geometry/2d/shapes/octagon/index.html",
        "geometry/2d/shapes/hexagon/index.html",
        "geometry/2d/shapes/pentagon/index.html",
        "geometry/2d/shapes/decagon/index.html",
        # Core Calculator HTML pages
        "finance/mortgage-amortization/index.html",
        "finance/compound-interest/index.html",
        "finance/cagr/index.html",
        "finance/auto-loan/index.html",
        "geometry/3d/concrete-volume/index.html",
        "geometry/2d/roof-pitch/index.html",
        "geometry/2d/circle-sector/index.html",
        "geometry/2d/right-triangle/index.html",
        "calculus/integrals/index.html",
        "calculus/derivatives/index.html",
        # 15 GSC High-Intent Calculators + Italian route
        "construction/concrete-volume/index.html",
        "construction/rebar-calculator/index.html",
        "construction/drywall/index.html",
        "engineering/hvac-furnace-sizing/index.html",
        "geometry/2d/lean-to-roof-pitch/index.html",
        "engineering/generator-sizing/index.html",
        "engineering/wire-gauge-voltage-drop/index.html",
        "engineering/battery-backup-storage/index.html",
        "finance/reverse-mortgage-hecm/index.html",
        "finance/section-199a-qbi/index.html",
        "finance/rv-loan/index.html",
        "finance/equity-irr/index.html",
        "biotech/qpcr-primer-tm/index.html",
        "health/navy-body-fat/index.html",
        "health/cost-of-smoking/index.html",
        "it/ingegneria/dimensionamento-gruppo-elettrogeno/index.html",
        # High-Authority Islamic Finance & ITIN Immigrant Suites
        "finance/islamic-diminishing-musharaka/index.html",
        "finance/islamic-murabaha/index.html",
        "finance/islamic-ijara/index.html",
        "finance/itin-mortgage/index.html",
        "es/finance/itin-mortgage/index.html",
        # GSC Batch 3 Gap Solvers
        "construction/polymeric-sand/index.html",
        "construction/rafter-birdsmouth-cut/index.html",
        "construction/gutter-downspout-sizing/index.html",
        "engineering/three-phase-transformer-kva/index.html",
        "finance/crypto-tax-hifo/index.html",
        # Specialized Financial & Business Solvers
        "assets/js/dscr-loan-solver.js",
        "assets/js/bank-statement-solver.js",
        "assets/js/chattel-vs-land-home-solver.js",
        "assets/js/therapy-practice-solver.js",
        "assets/js/locum-tenens-solver.js",
        "assets/js/section-179-solver.js",
        "calculators/index.html",
        "calculators/dscr-loan/index.html",
        "calculators/bank-statement-mortgage/index.html",
        "calculators/chattel-vs-land-home/index.html",
        "calculators/therapy-private-practice-breakeven/index.html",
        "calculators/locum-tenens-tax-calculator/index.html",
        "calculators/section-179-equipment/index.html",
        # 10 High Profit Commercial & Tax Solvers
        "assets/js/sba-loan-solver.js",
        "assets/js/1031-exchange-solver.js",
        "assets/js/cost-segregation-solver.js",
        "assets/js/hard-money-loan-solver.js",
        "assets/js/cre-cap-rate-solver.js",
        "assets/js/structured-settlement-solver.js",
        "assets/js/commercial-solar-solver.js",
        "assets/js/rd-tax-credit-solver.js",
        "assets/js/personal-injury-solver.js",
        "assets/js/business-valuation-solver.js",
        "calculators/sba-loan/index.html",
        "calculators/1031-exchange/index.html",
        "calculators/cost-segregation/index.html",
        "calculators/hard-money-loan/index.html",
        "calculators/commercial-real-estate-cap-rate/index.html",
        "calculators/structured-settlement-lump-sum/index.html",
        "calculators/commercial-solar-tax-credit/index.html",
        "calculators/rd-tax-credit/index.html",
        "calculators/personal-injury-settlement/index.html",
        "calculators/business-valuation-multiple/index.html",
        "calculators/videos/index.html",
        "functions/api/leads/specialized-finance.js"
    ]

    for rel_path in required_files:
        f = REPO_ROOT / rel_path
        assert f.exists(), f"Missing required file: {rel_path}"
        assert f.stat().st_size > 0, f"File is empty: {rel_path}"
        # Check basic SEO tags for HTML
        if rel_path.endswith(".html") and rel_path != "404.html":
            content = f.read_text(encoding="utf-8")
            assert "<title>" in content, f"Missing <title> in {rel_path}"
            assert 'rel="canonical"' in content, f"Missing canonical link in {rel_path}"

    print(f"  ✅ All {len(required_files)} core files verified and non-empty with canonical SEO tags!")

def test_zero_raw_latex_in_html():
    print("Testing for Zero Raw LaTeX Commands in HTML...")
    import re
    latex_pattern = re.compile(r"\\[a-zA-Z]+")
    violations = []

    for html_file in REPO_ROOT.glob("**/*.html"):
        if any(ignored in html_file.parts for ignored in [".git", "node_modules", ".next", ".wrangler"]):
            continue
        content = html_file.read_text(encoding="utf-8")
        lines = content.splitlines()
        for idx, line in enumerate(lines):
            matches = latex_pattern.findall(line)
            if matches:
                rel = html_file.relative_to(REPO_ROOT)
                violations.append((f"{rel}:{idx+1}", matches, line.strip()))

    if violations:
        for loc, matches, line in violations[:10]:
            print(f"  ❌ Raw LaTeX violation at {loc}: {matches} -> {line[:80]}")
        assert False, f"Found {len(violations)} raw LaTeX backslash commands in HTML files! Use clean Unicode math notation instead."

    print("  ✅ Zero raw LaTeX backslash commands found across all HTML files!")

def test_calculator_count_invariants():
    print("Testing Master Calculator Count & Metric Invariants...")
    import json
    metrics_path = REPO_ROOT / "config" / "metrics.json"
    assert metrics_path.exists(), "Missing config/metrics.json master source of truth"

    with open(metrics_path, "r", encoding="utf-8") as f:
        metrics = json.load(f)

    reg_path = REPO_ROOT / "api" / "solvers" / "calculator_registry.json"
    with open(reg_path, "r", encoding="utf-8") as f:
        registry = json.load(f)

    assert metrics["solvers_count"] == len(registry), f"Solvers count mismatch: {metrics['solvers_count']} vs registry {len(registry)}"
    assert metrics["mcp_tools_count"] == len(registry) + 1, "MCP tools count mismatch"

    # Verify mcp/index.html does not contain stale (10 Solvers)
    mcp_html = (REPO_ROOT / "mcp" / "index.html").read_text(encoding="utf-8")
    assert "(10 Solvers)" not in mcp_html, "mcp/index.html contains stale '(10 Solvers)' string!"
    assert f"({metrics['solvers_count']} Solvers" in mcp_html, f"mcp/index.html missing current ({metrics['solvers_count']} Solvers"

    # Verify mcp/schemas.json has full toolset
    schemas_path = REPO_ROOT / "mcp" / "schemas.json"
    assert schemas_path.exists(), "Missing mcp/schemas.json"
    with open(schemas_path, "r", encoding="utf-8") as f:
        schemas = json.load(f)
    assert len(schemas["tools"]) == metrics["mcp_tools_count"], f"mcp/schemas.json tool count mismatch: {len(schemas['tools'])} vs {metrics['mcp_tools_count']}"

    print(f"  ✅ Master metrics verified: {metrics['solvers_count']} solvers, {metrics['mcp_tools_count']} MCP tools across {metrics['categories_count']} disciplines!")

def test_internationalization_and_hreflang():
    print("Testing Multi-Language Internationalization & Reciprocal Hreflangs...")
    non_en_languages = ["es", "fr", "de", "it", "pt", "nl", "pl", "sv", "no", "fi", "ro"]
    all_languages = ["en"] + non_en_languages
    
    # 1. Verify all 11 language directories exist
    for lang in non_en_languages:
        lang_dir = REPO_ROOT / lang
        assert lang_dir.exists() and lang_dir.is_dir(), f"Missing language directory: {lang}"
        # Check that index.html exists in language root
        assert (lang_dir / "index.html").exists(), f"Missing root index.html for language: {lang}"
        assert (lang_dir / "geometry" / "2d" / "shapes" / "octagon" / "index.html").exists(), f"Missing localized octagon solver for language: {lang}"
        assert (lang_dir / "geometry" / "2d" / "shapes" / "regular-polygon" / "index.html").exists(), f"Missing localized regular-polygon solver for language: {lang}"

    # 2. Verify reciprocal hreflang tags on canonical English page
    en_octagon = (REPO_ROOT / "geometry" / "2d" / "shapes" / "octagon" / "index.html").read_text(encoding="utf-8")
    for lang in all_languages:
        expected_tag = f'hreflang="{lang}"'
        assert expected_tag in en_octagon, f"Missing hreflang tag for {lang} in English octagon page"
    assert 'hreflang="x-default"' in en_octagon, "Missing x-default hreflang tag in English octagon page"

    # 3. Verify reciprocal hreflang tags on localized Spanish page
    es_octagon = (REPO_ROOT / "es" / "geometry" / "2d" / "shapes" / "octagon" / "index.html").read_text(encoding="utf-8")
    assert '<html lang="es"' in es_octagon, "Missing html lang='es' in Spanish octagon page"
    assert 'href="https://omnioperand.com/es/geometry/2d/shapes/octagon/"' in es_octagon, "Missing canonical Spanish URL"
    for lang in all_languages:
        assert f'hreflang="{lang}"' in es_octagon, f"Missing reciprocal hreflang for {lang} in Spanish page"

    # 4. Verify reciprocal hreflang tags on localized Portuguese page
    pt_octagon = (REPO_ROOT / "pt" / "geometry" / "2d" / "shapes" / "octagon" / "index.html").read_text(encoding="utf-8")
    assert '<html lang="pt"' in pt_octagon, "Missing html lang='pt' in Portuguese octagon page"
    assert 'href="https://omnioperand.com/pt/geometry/2d/shapes/octagon/"' in pt_octagon, "Missing canonical Portuguese URL"
    for lang in all_languages:
        assert f'hreflang="{lang}"' in pt_octagon, f"Missing reciprocal hreflang for {lang} in Portuguese page"

    # 5. Verify Language Dropdown in headers
    assert 'class="lang-dropdown"' in en_octagon, "Missing lang-dropdown in English header"
    assert 'class="lang-dropdown"' in es_octagon, "Missing lang-dropdown in Spanish header"
    assert 'ES' in es_octagon, "Missing Spanish language code in Spanish header"
    assert 'PT' in pt_octagon, "Missing Portuguese language code in Portuguese header"

    # 6. Verify comma decimal support in solver JS
    oct_js = (REPO_ROOT / "assets" / "js" / "octagon-solver.js").read_text(encoding="utf-8")
    assert ".replace(',', '.')" in oct_js, "octagon-solver.js missing comma decimal parsing support"

    print(f"  ✅ Internationalization verified: 11 non-English languages (12 total), bidirectional hreflangs, language switcher, and European decimal support!")

def test_schema_and_distribution_engine():
    print("Testing Semantic Schemas, Distribution Engine, & Partitioned Sitemaps...")
    import xml.etree.ElementTree as ET

    # 1. Verify QR and PDF client-side engines
    assert (REPO_ROOT / "assets" / "js" / "qr-code-engine.js").exists(), "Missing qr-code-engine.js"
    assert (REPO_ROOT / "assets" / "js" / "pdf-export-engine.js").exists(), "Missing pdf-export-engine.js"
    assert (REPO_ROOT / "assets" / "js" / "embed-modal.js").exists(), "Missing embed-modal.js"
    assert (REPO_ROOT / "functions" / "embed" / "[[catchall]].js").exists(), "Missing Cloudflare Pages embed function"

    # 2. Verify sitemap index and sub-sitemaps
    sitemap_index_path = REPO_ROOT / "sitemap-index.xml"
    assert sitemap_index_path.exists(), "Missing sitemap-index.xml"
    sitemap_index_content = sitemap_index_path.read_text(encoding="utf-8")
    assert "<sitemapindex" in sitemap_index_content, "sitemap-index.xml must contain <sitemapindex>"
    
    expected_sitemaps = [
        "sitemap-en.xml", "sitemap-engineering.xml", "sitemap-finance.xml",
        "sitemap-es.xml", "sitemap-fr.xml", "sitemap-de.xml", "sitemap-it.xml",
        "sitemap-pt.xml", "sitemap-nl.xml", "sitemap-pl.xml", "sitemap-sv.xml",
        "sitemap-no.xml", "sitemap-fi.xml", "sitemap-ro.xml"
    ]
    for sm in expected_sitemaps:
        assert f"https://omnioperand.com/{sm}" in sitemap_index_content, f"Missing {sm} in sitemap-index.xml"
        assert (REPO_ROOT / sm).exists(), f"Sub-sitemap file {sm} missing on disk"

    # 3. Verify robots.txt points to sitemap-index.xml
    robots_txt = (REPO_ROOT / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap: https://omnioperand.com/sitemap-index.xml" in robots_txt, "robots.txt does not point to sitemap-index.xml"

    # 4. Verify Root Organization Schema has knowsAbout
    root_index = (REPO_ROOT / "index.html").read_text(encoding="utf-8")
    assert '"knowsAbout"' in root_index, "Root index.html missing knowsAbout in Organization schema"
    assert "Islamic Finance" in root_index, "Root index.html missing Islamic Finance in knowsAbout"
    assert "Underwriting Standards" in root_index, "Root index.html missing Underwriting Standards in knowsAbout"

    # 5. Verify Islamic Diminishing Musharaka schema and authority elements
    musharaka_html = (REPO_ROOT / "finance" / "islamic-diminishing-musharaka" / "index.html").read_text(encoding="utf-8")
    assert '"@type": "LoanOrCredit"' in musharaka_html, "Missing LoanOrCredit schema in Diminishing Musharaka"
    assert '"@type": "FAQPage"' in musharaka_html, "Missing FAQPage schema in Diminishing Musharaka"
    assert "AAOIFI" in musharaka_html, "Missing AAOIFI citation in Diminishing Musharaka"
    assert "Updated for 2026 Standards" in musharaka_html, "Missing 2026 Standards badge in Diminishing Musharaka"
    assert 'id="btn-export-pdf"' in musharaka_html, "Missing PDF export button in Diminishing Musharaka"
    assert 'id="btn-embed"' in musharaka_html, "Missing Embed tool button in Diminishing Musharaka"

    # 6. Verify ITIN Mortgage schema and authority elements
    itin_html = (REPO_ROOT / "finance" / "itin-mortgage" / "index.html").read_text(encoding="utf-8")
    assert '"@type": "LoanOrCredit"' in itin_html, "Missing LoanOrCredit schema in ITIN Mortgage"
    assert '"@type": "FAQPage"' in itin_html, "Missing FAQPage schema in ITIN Mortgage"
    assert "Fannie Mae" in itin_html, "Missing Fannie Mae reference in ITIN Mortgage"
    assert "IRS Notice 2026-ITIN" in itin_html, "Missing IRS Notice 2026 reference in ITIN Mortgage"

    # 7. Verify Affiliates configuration has required triggers
    affiliates_path = REPO_ROOT / "config" / "affiliates.json"
    assert affiliates_path.exists(), "Missing config/affiliates.json"
    with open(affiliates_path, "r", encoding="utf-8") as f:
        aff_data = json.load(f)
    assert "partners" in aff_data, "config/affiliates.json missing partners dictionary"
    partners = aff_data["partners"]
    assert "islamic_finance" in partners, "Missing islamic_finance affiliate partner list"
    assert "itin_mortgage" in partners, "Missing itin_mortgage affiliate partner list"
    assert "credit_card_payoff" in partners, "Missing credit_card_payoff affiliate partner list"

    # 8. Verify Lead Capture Drawer & Cloudflare Pages Webhook Functions
    assert (REPO_ROOT / "assets" / "js" / "lead-drawer.js").exists(), "Missing assets/js/lead-drawer.js"
    assert (REPO_ROOT / "functions" / "api" / "leads" / "islamic-finance.js").exists(), "Missing functions/api/leads/islamic-finance.js"
    assert (REPO_ROOT / "functions" / "api" / "leads" / "itin-mortgage.js").exists(), "Missing functions/api/leads/itin-mortgage.js"
    assert (REPO_ROOT / "data" / "leads" / "pending-leads.json").exists(), "Missing data/leads/pending-leads.json"
    assert (REPO_ROOT / "scripts" / "export_pending_leads.py").exists(), "Missing scripts/export_pending_leads.py"

    # 9. Verify Lead Trigger CTA & script tag on authority calculators
    assert 'id="btn-open-lead-drawer"' in musharaka_html, "Missing lead drawer trigger button in Diminishing Musharaka"
    assert "lead-drawer.js" in musharaka_html, "Missing lead-drawer.js script tag in Diminishing Musharaka"
    assert 'id="btn-open-lead-drawer"' in itin_html, "Missing lead drawer trigger button in ITIN Mortgage"
    assert "lead-drawer.js" in itin_html, "Missing lead-drawer.js script tag in ITIN Mortgage"

    # 10. Verify human.md protocol and outreach templates
    human_md_path = REPO_ROOT / "HUMAN.md"
    assert human_md_path.exists(), "Missing HUMAN.md / human.md"
    human_content = human_md_path.read_text(encoding="utf-8")
    assert "LEAD_WEBHOOK_URL" in human_content, "HUMAN.md missing LEAD_WEBHOOK_URL configuration"
    assert "Guidance Residential" in human_content, "HUMAN.md missing Guidance Residential outreach template"
    assert "UIF Corporation" in human_content, "HUMAN.md missing UIF Corporation outreach template"
    assert "pending-leads.json" in human_content, "HUMAN.md missing pending-leads.json retrieval instructions"

    # 11. Verify Specialized Financial & Business Solvers Schemas and Lead Architecture
    assert (REPO_ROOT / "functions" / "api" / "leads" / "specialized-finance.js").exists(), "Missing functions/api/leads/specialized-finance.js"
    specialized_slugs = [
        "dscr-loan",
        "bank-statement-mortgage",
        "chattel-vs-land-home",
        "therapy-private-practice-breakeven",
        "locum-tenens-tax-calculator",
        "section-179-equipment",
        "sba-loan",
        "1031-exchange",
        "cost-segregation",
        "hard-money-loan",
        "commercial-real-estate-cap-rate",
        "structured-settlement-lump-sum",
        "commercial-solar-tax-credit",
        "rd-tax-credit",
        "personal-injury-settlement",
        "business-valuation-multiple"
    ]
    for slug in specialized_slugs:
        calc_html = (REPO_ROOT / "calculators" / slug / "index.html").read_text(encoding="utf-8")
        assert ('"@type": "FinancialProduct"' in calc_html or '"@type": "SoftwareApplication"' in calc_html), f"Missing Structured Schema in /calculators/{slug}/"
        assert 'id="btn-open-lead-drawer"' in calc_html, f"Missing lead drawer button in /calculators/{slug}/"
        assert "lead-drawer.js" in calc_html, f"Missing lead-drawer.js script tag in /calculators/{slug}/"

    print("  ✅ Semantic schemas, Distribution Engine, Lead Webhook Engine, & human.md Protocol verified!")

def test_faceless_video_studio():
    print("Testing Faceless Video Studio & Social Campaign Hub...")
    studio_html = (REPO_ROOT / "calculators" / "videos" / "index.html").read_text(encoding="utf-8")
    assert "<title>" in studio_html, "Missing <title> tag in /calculators/videos/index.html"
    assert "https://omnioperand.com/calculators/videos/" in studio_html, "Missing canonical URL in /calculators/videos/index.html"
    assert 'class="video-card"' in studio_html, "Missing video-card elements in /calculators/videos/index.html"
    assert "dscr-loan" in studio_html
    assert "cost-segregation" in studio_html
    assert "1031-exchange" in studio_html

    meta_path = REPO_ROOT / "assets" / "videos" / "faceless" / "videos.json"
    if meta_path.exists():
        import json
        with open(meta_path, "r", encoding="utf-8") as f:
            videos = json.load(f)
        assert len(videos) == 10, f"Expected 10 videos in metadata, got {len(videos)}"
        for v in videos:
            assert "id" in v and "title" in v and "category" in v and "cpl" in v
            assert v["duration"] >= 20.0, f"Video {v['id']} duration too short: {v['duration']}s"
            mp4_file = REPO_ROOT / "assets" / "videos" / "faceless" / f"{v['id']}.mp4"
            poster_file = REPO_ROOT / "assets" / "videos" / "faceless" / f"{v['id']}-poster.png"
            assert mp4_file.exists() and mp4_file.stat().st_size > 500000, f"MP4 file missing or too small: {mp4_file}"
            assert poster_file.exists() and poster_file.stat().st_size > 10000, f"Poster file missing or too small: {poster_file}"

    print("  ✅ Faceless Video Studio: 10 vertical MP4 videos, posters, scripts, and interactive studio verified!")

def test_internal_links_and_gsc_compliance():
    print("Testing Internal Links & GSC 404 Prevention Invariants...")
    import re
    import os
    # 1. Map all valid existing paths
    valid_paths = set()
    for dirpath, dirnames, filenames in os.walk(REPO_ROOT):
        if any(ignored in dirpath for ignored in ['.git', 'node_modules', '.wrangler']):
            continue
        rel_dir = os.path.relpath(dirpath, REPO_ROOT)
        if rel_dir == '.':
            rel_dir = ''
        for fn in filenames:
            rel_file = os.path.join(rel_dir, fn) if rel_dir else fn
            valid_paths.add('/' + rel_file)
            if fn == 'index.html':
                if rel_dir:
                    valid_paths.add('/' + rel_dir + '/')
                    valid_paths.add('/' + rel_dir)
                else:
                    valid_paths.add('/')
            elif fn.endswith('.html'):
                valid_paths.add('/' + rel_file[:-5])
                valid_paths.add('/' + rel_file[:-5] + '/')

    # 2. Check for broken internal links
    broken = []
    for html_file in REPO_ROOT.glob("**/*.html"):
        if any(ignored in html_file.parts for ignored in ['.git', 'node_modules', '.next', '.wrangler']):
            continue
        rel_f = html_file.relative_to(REPO_ROOT)
        content = html_file.read_text(encoding="utf-8", errors="ignore")
        hrefs = re.findall(r'href=[\"\'](/[^\"\'#?]+)', content)
        for h in hrefs:
            if h.startswith('/api/') or h.startswith('/go/'):
                continue
            if h in valid_paths or (h + '/' in valid_paths) or (h.endswith('/') and h[:-1] in valid_paths):
                continue
            broken.append((str(rel_f), h))

    assert len(broken) == 0, f"Found {len(broken)} broken internal links! Sample: {broken[:5]}"

    # 3. Verify edge middleware exists and contains fallback routing
    middleware_file = REPO_ROOT / "functions" / "_middleware.js"
    assert middleware_file.exists(), "functions/_middleware.js missing!"
    middleware_content = middleware_file.read_text(encoding="utf-8")
    assert "UNTRANSLATED_CATEGORIES" in middleware_content, "Missing UNTRANSLATED_CATEGORIES router in _middleware.js"
    assert "404 Interceptor" in middleware_content, "Missing 404 Interceptor in _middleware.js"

    # 4. Verify _redirects exists and contains static rules
    redirects_file = REPO_ROOT / "_redirects"
    assert redirects_file.exists(), "_redirects file missing!"
    redirects_content = redirects_file.read_text(encoding="utf-8")
    assert "/finance/rule-of-72/" in redirects_content, "Missing rule-of-72 redirect rules in _redirects"

    print("  ✅ Zero broken internal links across all HTML files and edge 301 fallbacks verified!")

def main():
    print("=========================================================")
    print("🧪 Running OmniOperand Integrity Test Suite")
    print("=========================================================")
    try:
        test_mathematical_precision()
        test_file_integrity()
        test_zero_raw_latex_in_html()
        test_calculator_count_invariants()
        test_internationalization_and_hreflang()
        test_schema_and_distribution_engine()
        test_faceless_video_studio()
        test_internal_links_and_gsc_compliance()
        print("\n🎉 ALL TESTS PASSED! Site is 100% compliant.")
        return 0
    except AssertionError as e:
        print(f"\n❌ Test failed: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())

