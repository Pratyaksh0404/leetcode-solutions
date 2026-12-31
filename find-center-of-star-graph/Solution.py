import numpy as np

class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        e0 = np.asarray(edges[0], dtype=np.int32)
        e1 = np.asarray(edges[1], dtype=np.int32)
        m = (e0[0] == e1[0]) | (e0[0] == e1[1])
        return int(np.where(m, e0[0], e0[1]))    
