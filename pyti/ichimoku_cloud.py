from __future__ import absolute_import
import numpy as np
from pyti import catch_errors
from pyti.function_helper import fill_for_noncomputable_vals
from six.moves import range


def conversion_base_line_helper(data, period):
    """
    The only real difference between TenkanSen and KijunSen is the period value
    """
    pass


def tenkansen(data, period=9):
    """
    TenkanSen (Conversion Line)

    Formula:
    (H + L) / 2  :: default period=9
    """
    pass


def kijunsen(data, period=26):
    """
    KijunSen (Base Line)

    Formula:
    (H + L) / 2  :: default period=26
    """
    pass


def chiku_span(data):
    """
    Chiku Span (Lagging Span)

    Formula:
    Close shifted back 26 bars
    """
    pass


def senkou_a(data):
    """
    Senkou A (Leading Span A)

    Formula:
    (TenkanSen + KijunSen) / 2 :: Shift Forward 26 bars
    """
    pass


def senkou_b(data, period=52):
    """
    Senkou B (Leading Span B)

    Formula:
    (H + L) / 2  :: default period=52 :: shifted forward 26 bars
    """
    pass
