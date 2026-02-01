class Color:
    def __init__(self):
        self.colors = {}
    def add(self,name:str,color:tuple):
        self.colors[name] = color
    def get(self,name:str):
        return self.colors[name]

colors = Color()
colors.add("background", (0,0,0))
colors.add("red", (255,0,0))
colors.add("green", (0,255,0))
colors.add("blue", (0,0,255))
colors.add("white", (255,255,255))

import numpy as np

def isOverlap(arr01, arr02):
    # Check Overlap of Two Are Templates To Detect Collisions
    arr01 = arr01.copy()
    arr02 = arr02.copy()

    # In game will be the area where nothing and i mark it with
    # Negative digits and to make check more clear
    # I add variable to skip negative
    neg = (arr01 < 0) | (arr02 < 0)
    neg = neg.astype(int)

    arr01[arr01 > 0] = 1
    arr02[arr02 > 0] = 1
    arr01[arr01 < 0] = 0
    arr02[arr02 < 0] = 0

    out = arr01+arr02+neg

    return (np.max(out) > 1)



