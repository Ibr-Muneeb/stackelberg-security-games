"""
Benchmark the algorithmic solvers against each other and produce the
runtime-comparison plot used in the README.

ORIGAMI is a polynomial-time algorithm specific to security games;
DOBBS and Multiple-LP are general-purpose MILP/LP formulations that also
work on arbitrary Bayesian Stackelberg games, but scale far worse. This
script makes that gap visible.

Run:
    python examples/benchmark.py
"""
import time
import numpy as np
import matplotlib.pyplot as plt

from security_games import SecurityGame, Origami, OrigamiMILP, Dobbs, NormalFormGame

TARGET_COUNTS = [4, 6, 8, 10, 14, 18, 24, 30, 40, 50]
REPEATS = 3


def time_solver(build_and_solve, repeats=REPEATS):
    times = []
    for _ in range(repeats):
        start = time.time()
        build_and_solve()
        times.append(time.time() - start)
    return float(np.mean(times))


def main():
    origami_times, origami_milp_times, dobbs_times = [], [], []
    dobbs_cutoff_targets = None

    for n in TARGET_COUNTS:
        max_cov = max(1, n // 3)
        game = SecurityGame(num_targets=n, max_coverage=max_cov,
                             num_attacker_types=1)

        def run_origami(g=game):
            o = Origami(g)
            o.solve()
        origami_times.append(time_solver(run_origami))

        def run_origami_milp(g=game):
            om = OrigamiMILP(g)
            om.solve()
        origami_milp_times.append(time_solver(run_origami_milp))

        # DOBBS builds one MILP variable per (defender-strategy x target)
        # pair, so it stops being practical quickly. Cap it once it clearly
        # falls off a cliff, and keep going for the poly-time solvers.
        if dobbs_cutoff_targets is None:
            def run_dobbs(g=game):
                norm = NormalFormGame(game=g, harsanyi=False)
                d = Dobbs(norm)
                d.solve()
            t = time_solver(run_dobbs, repeats=1)
            dobbs_times.append(t)
            if t > 5.0:
                dobbs_cutoff_targets = n
        print(f"targets={n:3d}  origami={origami_times[-1]:.5f}s  "
              f"origami-milp={origami_milp_times[-1]:.5f}s  "
              f"dobbs={dobbs_times[-1] if len(dobbs_times) == len(origami_times) else 'skipped'}")

    plt.figure(figsize=(8, 5))
    plt.semilogy(TARGET_COUNTS, origami_times, 'o-', label='ORIGAMI (poly-time)')
    plt.semilogy(TARGET_COUNTS, origami_milp_times, 's-', label='ORIGAMI-MILP')
    plt.semilogy(TARGET_COUNTS[:len(dobbs_times)], dobbs_times, '^-', label='DOBBS (MILP)')
    plt.xlabel("Number of targets")
    plt.ylabel("Solve time (seconds, log scale)")
    plt.title("Security-game solver runtime vs. problem size")
    plt.legend()
    plt.grid(alpha=0.3, which='both')
    plt.tight_layout()
    plt.savefig("examples/benchmark_runtime.png", dpi=150)
    print("\nSaved plot to examples/benchmark_runtime.png")


if __name__ == "__main__":
    main()
