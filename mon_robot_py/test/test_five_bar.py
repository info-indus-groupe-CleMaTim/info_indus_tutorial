import math

from mon_robot_py.five_bar import forward, inverse
import pytest


def test_reference_cao():
    # Configuration relevée dans le CAO : q1 = 90°, q2 = 65.92°
    u, v = forward(math.radians(90.0), math.radians(65.9204))
    assert u == pytest.approx(30.83, abs=0.05)
    assert v == pytest.approx(201.17, abs=0.05)


@pytest.mark.parametrize('pt', [(30.83, 201.17), (0.0, 150.0), (-20.0, 180.0), (40.0, 120.0)])
def test_mgd_mgi_aller_retour(pt):
    q1, q2 = inverse(*pt)
    u, v = forward(q1, q2)
    assert (u, v) == pytest.approx(pt, abs=1e-6)


def test_mgi_donne_les_angles_du_cao():
    q1, q2 = inverse(30.83, 201.17)
    assert math.degrees(q1) == pytest.approx(90.0, abs=0.1)
    assert math.degrees(q2) == pytest.approx(65.92, abs=0.1)


def test_point_inatteignable():
    with pytest.raises(ValueError):
        inverse(0.0, 500.0)
