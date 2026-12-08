import numpy as np
from src.models.pca import PCAShapeModel


def test_exact_reconstruction_and_orthonormal_modes():
    rng = np.random.default_rng(0)
    X = (rng.standard_normal((20, 5)) @ rng.standard_normal((5, 300))).astype(np.float32)   # rank-5 data
    m = PCAShapeModel().fit(X)
    assert m.components_.shape[0] == 5
    assert np.allclose(m.components_ @ m.components_.T, np.eye(5), atol=1e-4)
    assert np.allclose(m.decode(m.encode(X)), X, atol=1e-3)
