#!/usr/bin/env python3
"""Run all deterministic Python verification suites bundled with this paper."""
import os
import subprocess
import sys
import time

SCRIPTS = ['verify_hilbert_hotel_all_orders_basebeta_5d.py', 'verify_hilbert_hotel_crossovers_patterson_roy_solenoid_5d.py', 'verify_mahler_all_orders_nonliouville_2d_eisenstein_hotel_5d.py', 'verify_higher_dim_eisenstein_quasicrystal_mahler_hotels_5d.py', 'verify_tribonacci_pisot_phason_hotels_roy_golden_corridor_5d.py', 'verify_ade_e6_e7_e8_kac_mark_penrose_quasicrystal_hotels_5d.py']

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    env = os.environ.copy()
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env.setdefault(var, "4")
    total_t0 = time.time()
    for name in SCRIPTS:
        path = os.path.join(here, name)
        print(f"\n=== Running {name} ===")
        t0 = time.time()
        res = subprocess.run([sys.executable, "-u", path], env=env)
        dt = time.time() - t0
        if res.returncode != 0:
            print(f"FAILED: {name} (exit={res.returncode}, {dt:.2f}s)")
            sys.exit(res.returncode)
        print(f"PASSED: {name} ({dt:.2f}s)")
    print(f"\nALL {len(SCRIPTS)} VERIFICATION SUITES PASSED in {time.time() - total_t0:.2f}s.")

if __name__ == "__main__":
    main()
