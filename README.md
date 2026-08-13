# security-games

Solvers for **Stackelberg security games** — the game-theoretic model behind
real-world scheduling systems for airport, port, and wildlife-patrol security
(e.g. ARMOR at LAX, IRIS for the Federal Air Marshal Service). A defender
must commit to a randomized allocation of limited resources across a set of
targets; a strategic attacker observes the defender's strategy and best-
responds. Solving the game means finding the defender's optimal randomized
allocation.

This repo implements **five solution algorithms** spanning three different
algorithmic approaches — MILP, LP-enumeration, and a specialized
polynomial-time combinatorial algorithm — and cross-validates them against
each other in a shared test suite.

| Solver | Approach | Reference |
|---|---|---|
| `Dobbs` | Single mixed-integer LP over the full Bayesian game | Paruchuri et al., *AAMAS 2008* |
| `MultipleLP` / `Multiple_SingleLP` | One LP per attacker pure strategy | Conitzer & Sandholm, *EC 2006* |
| `Origami` | Polynomial-time combinatorial algorithm exploiting security-game structure | Kiekintveld et al., *AAMAS 2009* |
| `OrigamiMILP` | MILP reformulation of ORIGAMI | Kiekintveld et al., *AAMAS 2009* |
| `Eraser` | MILP exploiting security-game structure | Kiekintveld et al., *AAMAS 2009* |
| `HBGS` | Hierarchical branch-and-bound over attacker types, for many-type Bayesian games | Jain et al., *AAMAS 2011* |

## Why this is interesting

The general-purpose solvers (DOBBS, Multiple-LP) work on *any* Bayesian
Stackelberg game, but their runtime blows up combinatorially. ORIGAMI is
specific to the security-game setting but solves the same problem in
polynomial time. Benchmarking them side by side makes the value of exploiting
problem structure directly visible:

![Runtime comparison](examples/benchmark_runtime.png)

*DOBBS goes from 0.05s to 55s between 4 and 14 targets. ORIGAMI stays under a
millisecond out to 50 targets.* Reproduce with `python examples/benchmark.py`.

## Install

```bash
git clone <this-repo>
cd security-games
pip install -e .
```

Requires Python 3.9+, `numpy`, and `pulp` (which bundles the CBC MILP solver
— no external solver installation needed).

## Quickstart

```python
from security_games import SecurityGame, NormalFormGame, Origami, Dobbs

game = SecurityGame(num_targets=8, max_coverage=3, num_attacker_types=1)

origami = Origami(game)
origami.solve()

dobbs = Dobbs(NormalFormGame(game=game, harsanyi=False))
dobbs.solve()

print(origami.opt_defender_payoff, dobbs.opt_defender_payoff)  # agree
print(origami.opt_coverage)  # optimal randomized coverage probabilities
```

Run it: `python examples/quickstart.py`

## Game representations

- **`SecurityGame`** — the compact representation: payoffs depend only on
  whether a target is covered, not on the specific resource allocation. This
  is what lets ORIGAMI and ERASER scale.
- **`PatrolGame`** — a Bayesian patrolling game generator following
  Paruchuri et al., where defender strategies are patrol routes.
- **`NormalFormGame`** — the general Bayesian normal-form representation,
  with an optional Harsanyi transformation into a single-type equivalent
  game (used by MILP solvers that don't natively handle multiple attacker
  types).

## Tests

The test suite doesn't just check outputs against fixed expected values —
it solves the *same* games with every solver and asserts they agree, across
security games, Bayesian games, and large-scale (100-target) games:

```bash
pip install -e ".[dev]"
pytest tests/ -q
```

## Project layout

```
security_games/       # the library
  games.py             # PatrolGame, SecurityGame, NormalFormGame
  dobbs.py             # DOBBS MILP solver
  multiple_lp.py        # MultipleLP / Multiple_SingleLP / SingleLP
  origami.py            # ORIGAMI polynomial-time solver
  origami_milp.py       # ORIGAMI-MILP
  eraser.py             # ERASER MILP solver
  hbgs.py               # Hierarchical branch-and-bound solver
tests/                 # cross-solver agreement tests
examples/               # quickstart + runtime benchmark
```

## Notes on this implementation

- All MILP solvers use CBC (bundled with `pulp`) rather than a locally
  installed GLPK binary, so the repo runs out of the box on any machine.
- `Origami`'s coverage assignment was patched for compatibility with
  current NumPy (older NumPy silently broadcast a `(n, 1)` array into a
  `(n,)` slot; current NumPy correctly rejects the shape mismatch).

## License

MIT
