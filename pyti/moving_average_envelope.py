from __future__ import absolute_import
from pyti.simple_moving_average import simple_moving_average as sma


def center_band(data, period):
    """
    Center Band.

    Formula:
    SMA(data)
    """
    pass


def upper_band(data, period, env_percentage):
    """
    Upper Band.

    Formula:
    ub = cb(t) * (1 + env_percentage)
    """
    pass


def lower_band(data, period, env_percentage):
    """
    Lower Band.

    Formula:
    lb = cb * (1 - env_percentage)
    """
    pass
