import numpy as np
import SimpleITK as sitk
from scipy import ndimage
from src.data.preprocess import preprocess_image

SPACING_IN = (0.8, 0.8, 2.5)      # deliberately anisotropic, like many real CTs


def make_image(arr_zyx):
    img = sitk.GetImageFromArray(arr_zyx.astype(np.uint8))
    img.SetSpacing(SPACING_IN)
    return img


def sphere(radius_mm=40.0, size_mm=120.0):
    n = [int(size_mm / s) for s in SPACING_IN]                            # voxels along x, y, z
    axes = [(np.arange(k) + 0.5) * s - size_mm / 2 for k, s in zip(n[::-1], SPACING_IN[::-1])]
    z, y, x = np.meshgrid(*axes, indexing="ij")
    return x**2 + y**2 + z**2 <= radius_mm**2, (x, y, z)


def test_volume_preserved():
    arr, _ = sphere()
    vol_in = arr.sum() * np.prod(SPACING_IN)
    out = preprocess_image(make_image(arr), spacing=1.5)
    vol_out = out["mask"].sum() * 1.5**3
    assert abs(vol_out - vol_in) / vol_in < 0.02


def test_keeps_only_largest_component():
    arr, (x, y, z) = sphere()
    blob = (np.abs(x - 50) < 5) & (np.abs(y - 50) < 5) & (np.abs(z - 50) < 5)   # far from the sphere
    out = preprocess_image(make_image(arr | blob), spacing=1.5)
    assert ndimage.label(out["mask"])[1] == 1
