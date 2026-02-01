import numpy as np

# In the game we need to find moment
# When one-color sand made bind between two sides of game area
# And clear one
class Pathfinding:
    def __init__(self,arr:np.array):
        # Main process map link
        self.arr = arr
        # Template to generate empty map
        self.template = self.arr.copy()
    def setdigit(self, digit:int):
        # Current Digit
        # Variable to find path using concrete digit
        self.currdigit = digit
    def setanchor(self, start:np.array, end:int):
        # Start and End dot for pathfinding
        self.start, self.end = start, end
        # Memory of agent to give ability to go backward
        self.memory = np.array([self.start.copy()])
        # Mark dot where agent will start way
        self.map[self.start[0], self.start[1]] = self.currdigit
    def setmap(self, map_:np.array=None):
        # Map to mark coordinates where agent already was
        self.map = self.template.copy() if map_ is None else map_
    def pass_(self,x_,y_):
        # If agent cannot identify digit as path
        # It will skip the work of algorithm
        if self.currdigit < 0:
            return False
        # Defining all necessary variables
        st = self.start
        map_ = self.map
        arr = self.arr
        try:
            return ((arr[st[0] + x_, st[1] + y_] == self.currdigit) &
                    (map_[st[0] + x_, st[1] + y_] == 0))
        except IndexError:
            return False
    def move(self,y_:int,x_:int):
        st = self.start

        st[0] += y_
        st[1] += x_

        self.memory = np.vstack([self.memory,st])
        self.map[st[0],st[1]] = self.currdigit
    def run(self):
        st = self.start
        en = self.end
        while st[1]!=en:
            if self.pass_(0, 1):
                self.move(0,1)
                continue
            if self.pass_(-1,0):
                self.move(-1,0)
                continue
            if self.pass_(1,0):
                self.move(1,0)
                continue
            if self.memory.shape[0]> 1:
                self.memory = np.delete(self.memory, -1, axis=0)
                self.start = self.memory[-1]
                continue
            break
    def isbind(self):
        # Check if both sides connected for sand vanish
        st = self.start
        en = self.end
        return st[1]==en
    def getmap(self):
        return self.map

