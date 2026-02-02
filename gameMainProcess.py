import numpy as np
from pathfinding import Pathfinding
from sand import BaseFall, DiagonalFall
from shake import bind

class MainProcess:
    def __init__(self,gamearea:np.array, chunk_size:int=4):
        #Define chunk size
        #It makes for correct work of game
        self.chunk_size = chunk_size
        # Initialize Game Area
        self.area = gamearea
        #Initizlize pathfinding to clear cluster of same color pixels
        self.pathfinding = Pathfinding(self.area)
        #List of elements which must be vanished
        self.vanishlist = []
    async def sand(self):
        # Sand Imitation
        self.area = self.area[::-1]
        arr01,arr02 = (self.area[self.chunk_size+1:-self.chunk_size],
                       self.area[self.chunk_size:-self.chunk_size])
        for i,l in enumerate(zip(arr01,arr02)):
            l1,l2 = l

            l1,l2 = BaseFall(l1,l2)
            l1,l2 = DiagonalFall(l1,l2,1)
            l1,l2 = DiagonalFall(l1,l2,-1)

            self.area[(self.chunk_size+i+1)] = l1
            self.area[(self.chunk_size+i)] = l2
        self.area = self.area[::-1]

    def shake(self, map_:np.array, digit: int):
        # Agent search alternative ways
        # And using that program finally can clean clusters
        # It is using 'map' variable from Pathfinding
        shake = bind(self.area,map_, digit)
        while np.prod(map_[shake]) == 0:
            map_[shake] = self.area[shake]
            shake = bind(self.area,map_, digit)
        return shake.astype(int)
    async def collect(self):
        # Vanish sand clusters with same color
        pf = self.pathfinding

        column = self.area[:,self.chunk_size]
        pf.setmap()
        for i,elem in enumerate(column):
            if(elem > 0):
                # Finding necessary cluster ...
                pf.setdigit(elem)
                pf.setanchor(np.array([i, self.chunk_size]),
                             self.area.shape[1] - self.chunk_size - 1)
                pf.run()
                if(pf.isbind()):
                    #If two sides are connected and cluster was found
                    #Start collect operation
                    pf.setmap()
                    pf.setanchor(np.array([i, self.chunk_size]),
                                 self.area.shape[1] - self.chunk_size - 1)
                    pf.run()

                    shake = self.shake(pf.getmap(),elem)
                    self.vanishlist.append(shake)
    def vanish(self, threshold:int=0):
        # Collect all vanish layers and overlap each other
        # And return ready template of cluster to vanish it
        if len(self.vanishlist) < threshold or len(self.vanishlist) == 0:
            return

        image = self.vanishlist[0].copy()
        for img in self.vanishlist:
            image[image!=img] = img[image!=img]
        self.vanishlist.clear()
        return image
    def show(self):
        print(self.area)