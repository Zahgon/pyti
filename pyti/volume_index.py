from __future__ import absolute_import
import numpy as np
from pyti import catch_errors
from six.moves import range


def volume_index_helper(vi, idx, close_data):
    pass


def positive_volume_index(close_data, volume):
    """
    Positive Volume Index (PVI).

    Formula:
    PVI0 = 1
    IF Vt > Vt-1
        PVIt = PVIt-1 + (CLOSEt - CLOSEt-1 / CLOSEt-1 * PVIt-1)
    ELSE:
        PVIt = PVIt-1
    """
    pass


def negative_volume_index(close_data, volume):
    """
    Negative Volume Index (NVI).

    Formula:
    NVI0 = 1
    IF Vt < Vt-1
        NVIt = NVIt-1 + (CLOSEt - CLOSEt-1 / CLOSEt-1 * NVIt-1)
    ELSE:
        NVIt = NVIt-1
    """
    pass
