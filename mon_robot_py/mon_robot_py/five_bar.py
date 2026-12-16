"""
Modèle géométrique du pantographe (5 barres plan). Bibliothèque pure, sans ROS.

Repère plan (mm) : origine au milieu des deux axes moteurs,
u vers la droite, v vers l'avant (côté outil). Angles en radians,
mesurés depuis l'axe +u, sens trigonométrique (anti-horaire).
L'outil est l'axe de la liaison commune des deux bras passifs.
"""
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class FiveBarParams:
    m1: tuple = (-69.0, 0.0)   # axe moteur gauche
    m2: tuple = (69.0, 0.0)    # axe moteur droit
    l1_left: float = 80.0      # bras moteur gauche
    l2_left: float = 157.0     # bras passif gauche
    l1_right: float = 79.0     # bras moteur droit
    l2_right: float = 147.0    # bras passif droit

    @staticmethod
    def from_yaml(path):
        import yaml
        with open(path) as f:
            d = yaml.safe_load(f)['five_bar']
        return FiveBarParams(tuple(d['m1']), tuple(d['m2']), d['l1_left'],
                             d['l2_left'], d['l1_right'], d['l2_right'])


def _circle_intersections(c1, r1, c2, r2):
    """Les deux points d'intersection de deux cercles (ValueError si aucun)."""
    dx, dy = c2[0] - c1[0], c2[1] - c1[1]
    d = math.hypot(dx, dy)
    if d < 1e-9:
        raise ValueError('cercles concentriques')
    a = (r1 ** 2 - r2 ** 2 + d ** 2) / (2 * d)
    h2 = r1 ** 2 - a ** 2
    if h2 < 0:
        raise ValueError('point inatteignable')
    h = math.sqrt(h2)
    bx, by = c1[0] + a * dx / d, c1[1] + a * dy / d
    return ((bx - h * dy / d, by + h * dx / d),
            (bx + h * dy / d, by - h * dx / d))


def forward(q1, q2, p=FiveBarParams()):
    """
    MGD : angles moteurs (q1, q2) -> position de l'outil (u, v).

    Parmi les deux solutions, on garde celle la plus en avant (v max).
    """
    a = (p.m1[0] + p.l1_left * math.cos(q1), p.m1[1] + p.l1_left * math.sin(q1))
    b = (p.m2[0] + p.l1_right * math.cos(q2), p.m2[1] + p.l1_right * math.sin(q2))
    s1, s2 = _circle_intersections(a, p.l2_left, b, p.l2_right)
    return max(s1, s2, key=lambda s: s[1])


def _elbow(m, tool, l1, l2, sign):
    """
    Coude : intersection cercle(m, l1) / cercle(tool, l2).

    sign = signe de (coude-m) x (tool-coude) : -1 pour le côté gauche,
    +1 pour le côté droit (coudes vers l'extérieur, comme dans le CAO).
    """
    for e in _circle_intersections(m, l1, tool, l2):
        cross = (e[0] - m[0]) * (tool[1] - e[1]) - (e[1] - m[1]) * (tool[0] - e[0])
        if cross * sign > 0:
            return e
    raise ValueError('configuration introuvable')


def inverse(u, v, p=FiveBarParams()):
    """
    MGI : position de l'outil (u, v) -> angles moteurs (q1, q2).

    Configuration retenue : coudes vers l'extérieur. ValueError si inatteignable.
    """
    tool = (u, v)
    a = _elbow(p.m1, tool, p.l1_left, p.l2_left, -1)
    b = _elbow(p.m2, tool, p.l1_right, p.l2_right, +1)
    return (math.atan2(a[1] - p.m1[1], a[0] - p.m1[0]),
            math.atan2(b[1] - p.m2[1], b[0] - p.m2[0]))
