"""Linear statistical shape model: mean shape + principal modes of variation."""
import numpy as np


class PCAShapeModel:
    def fit(self, X: np.ndarray, chunk: int = 262_144):
        """X: (n_shapes, n_features). Eigendecomposes the small n x n Gram matrix instead of the huge covariance."""
        X = X.reshape(len(X), -1).astype(np.float32)
        self.mean_ = X.mean(axis=0)
        Xc = X - self.mean_
        G = np.zeros((len(X), len(X)))                        # float64; built block by block to save memory
        for s in range(0, Xc.shape[1], chunk):
            blk = Xc[:, s:s + chunk].astype(np.float64)       # float32 rounding would create fake modes was getting almost 10 more fake modes
            G += blk @ blk.T
        evals, U = np.linalg.eigh(G)                          # ascending order
        keep = evals > evals.max() * 1e-10                    # drops the dimension removed by centring
        evals, U = evals[keep][::-1], U[:, keep][:, ::-1]
        self.components_ = (U.T.astype(np.float32) @ Xc) / np.sqrt(evals).astype(np.float32)[:, None]
        self.var_ = evals / (len(X) - 1)                      # variance of the data along each mode
        return self

    @property
    def explained_variance_ratio_(self):
        return self.var_ / self.var_.sum()

    def encode(self, X, k=None):
        return (X.reshape(len(X), -1) - self.mean_) @ self.components_[:k].T

    def decode(self, b):
        b = np.atleast_2d(b)
        return self.mean_ + b @ self.components_[: b.shape[1]]

    def sample(self, n, k, rng, scale=1.0):
        b = rng.standard_normal((n, k)) * np.sqrt(self.var_[:k]) * scale
        return self.decode(b)
