"""Overlap and surface-distance metrics for binary 3D masks."""
import numpy as np
from scipy import ndimage


def dice(a, b):
    s = a.sum() + b.sum()
    return 2.0 * np.logical_and(a, b).sum() / s if s else 1.0


def _surface(m):
    return m & ~ndimage.binary_erosion(m)

def surface_metrics(a, b, spacing):
    """Surface-distance metrics in mm: average symmetric surface distance (ASSD),
    95th-percentile Hausdorff (HD95) and full Hausdorff (HD, the largest gap)."""
    if not a.any() or not b.any():
        return dict(assd=np.nan, hd95=np.nan, hd=np.nan)
    sa, sb = _surface(a), _surface(b)
    da = ndimage.distance_transform_edt(~sb, sampling=spacing)[sa]   # a's surface -> b's surface
    db = ndimage.distance_transform_edt(~sa, sampling=spacing)[sb]   # b's surface -> a's surface
    return dict(assd=float((da.sum() + db.sum()) / (len(da) + len(db))),
                hd95=float(max(np.percentile(da, 95), np.percentile(db, 95))),
                hd=float(max(da.max(), db.max())))
