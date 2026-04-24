from __future__ import absolute_import
import numpy as np
from pyti import catch_errors
from pyti.simple_moving_average import (
    simple_moving_average as sma
    )
from pyti.typical_price import typical_price


def band_width(high_data, low_data, period):
    """
    Bandwidth.

    Formula:
    BW = SMA(H - L)
    """
    pass


def center_band(close_data, high_data, low_data, period):
    """
    Center Band.

    Formula:
    CB = SMA(TP)
    """
    pass


def upper_band(close_data, high_data, low_data, period):
    """
    Upper Band.

    Formula:
    UB = CB + BW
    """
    pass


def lower_band(close_data, high_data, low_data, period):
    """
    Lower Band.

    Formula:
    LB = CB - BW
    """
    pass
