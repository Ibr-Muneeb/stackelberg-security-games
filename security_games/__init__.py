"""
security_games
===============

Solvers for Stackelberg security games (SSGs): compact and normal-form
game representations, plus five solution algorithms spanning MILP,
LP-enumeration, and combinatorial approaches.

Game representations
---------------------
- PatrolGame     : Bayesian patrolling game generator (Paruchuri et al.)
- SecurityGame   : Compact security-resource-allocation game generator
- NormalFormGame : Normal-form / Harsanyi-transformed game representation

Solvers
-------
- Dobbs          : MILP formulation (Paruchuri et al., 2008)
- MultipleLP     : One LP per attacker pure strategy (Conitzer & Sandholm, 2006)
- Multiple_SingleLP : Multiple-LP solver over compact or normal-form games
- Origami        : Polynomial-time algorithm for security games (Kiekintveld et al., 2009)
- OrigamiMILP    : MILP variant of ORIGAMI
- Eraser         : MILP formulation exploiting security-game structure
- HBGS           : Hierarchical branch-and-bound solver for Bayesian games
"""

from .games import PatrolGame, SecurityGame, NormalFormGame
from .dobbs import Dobbs
from .multiple_lp import MultipleLP, Multiple_SingleLP, SingleLP
from .origami import Origami
from .origami_milp import OrigamiMILP
from .eraser import Eraser
from .hbgs import HBGS

__all__ = [
    "PatrolGame",
    "SecurityGame",
    "NormalFormGame",
    "Dobbs",
    "MultipleLP",
    "Multiple_SingleLP",
    "SingleLP",
    "Origami",
    "OrigamiMILP",
    "Eraser",
    "HBGS",
]
