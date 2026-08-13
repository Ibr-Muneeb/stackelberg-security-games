"""
Minimal example: generate a random security game and solve it two
different ways, then confirm the solvers agree.
"""
from security_games import SecurityGame, NormalFormGame, Origami, Dobbs

game = SecurityGame(num_targets=8, max_coverage=3, num_attacker_types=1)

origami = Origami(game)
origami.solve()

dobbs = Dobbs(NormalFormGame(game=game, harsanyi=False))
dobbs.solve()

print(f"ORIGAMI defender payoff: {origami.opt_defender_payoff:.4f}"
      f"  ({origami.solution_time:.5f}s)")
print(f"DOBBS   defender payoff: {dobbs.opt_defender_payoff:.4f}"
      f"  ({dobbs.solution_time:.5f}s)")
print(f"Optimal defender coverage: {[round(c, 3) for c in origami.opt_coverage]}")
