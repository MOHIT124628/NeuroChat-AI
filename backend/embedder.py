import numpy as np

class Embedder:
    def embed(self,text):
        return np.array([ord(c) for c in text[:50]])