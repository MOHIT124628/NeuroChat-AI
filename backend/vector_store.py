import numpy as np

class VectorStore:
    def __init__(self):
        self.texts=[]
        self.vectors=[]
    
    def add(self,text,vector):
        self.texts.append(text)
        self.vectors.append(vector)

    def search(self,query_vector):
        similarities=[]

        for vec in self.vectors:
            score=np.dot(query_vector,vec[:len(query_vector)])
            similarities.append(score)

        best_idx=similarities.index(max(similarities))
        return self.texts[best_idx][:200]