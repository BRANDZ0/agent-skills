"""Small reference calculations in SI units. Forces only, no engine integration."""
import math


def scalar(value, low=0, high=math.inf):
    if type(value) not in (int, float) or not math.isfinite(value) or not low <= value <= high:
        raise ValueError("Out of range or nonfinite value")
    return value


def vec(v):
    if not isinstance(v, (list, tuple)) or len(v) != 3:
        raise ValueError("Expected XYZ")
    return tuple(scalar(x, -math.inf) for x in v)


def unit(v):
    v = vec(v)
    length = math.hypot(*v)
    if not length:
        raise ValueError("Direction must be nonzero")
    return tuple(x/length for x in v)


def buoyancy(volume_m3, immersed, density=1000, gravity=9.81):
    """Upward force for a probe representing a non-overlapping hull volume."""
    return scalar(density)*scalar(gravity)*scalar(volume_m3)*scalar(immersed, 0, 1)


def blade_force(velocity, flow, normal, area_m2, immersed, cd=1.1, density=1000):
    """Normal drag at the blade center. Feathering rotates the normal."""
    n = unit(normal)
    speed = sum((u-w)*a for u, w, a in zip(vec(velocity), vec(flow), n))
    scale = -.5*scalar(density)*scalar(cd)*scalar(area_m2)*scalar(immersed, 0, 1)
    return tuple(scale*speed*abs(speed)*a for a in n)


def jet_force(thrust_n, throttle, supply, hull_push):
    """Simplified game response. Supply is effective intake availability."""
    scale = scalar(thrust_n)*scalar(throttle, 0, 1)*scalar(supply, 0, 1)
    return tuple(scale*x for x in unit(hull_push))


def moment(offset, force):
    """Torque about center of mass from a world-space lever arm."""
    x, y, z = vec(offset)
    a, b, c = vec(force)
    return (y*c-z*b, z*a-x*c, x*b-y*a)
