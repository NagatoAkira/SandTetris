import numpy as np
from gameMainProcess import MainProcess
from gameSubprocess import SubProcess
import asyncio

class Game:
    def __init__(self,w:int,h:int,chunk_size:int=4):
        #Define chunk size
        #It makes for correct work of game
        self.chunk_size = chunk_size
        # Initialize Game Area
        self.area = np.zeros((h + self.chunk_size, w + self.chunk_size))
        self.area[:self.chunk_size], self.area[-self.chunk_size:] = -1, -1
        self.area[:, :self.chunk_size], self.area[:, -self.chunk_size:] = -1, -1
        # Main Process
        self.mainprocess = MainProcess(self.area,self.chunk_size)
        # Sub Process
        self.subprocess = SubProcess(self.area,10,0,self.chunk_size)
        # Clusters which must be cleared
        self.vanish = []
    async def move(self, shift:int=0, rot90:int=0):
        # Move Figure align X
        self.subprocess.moveh(shift)
    async def update(self):
        # Main game process
        await self.subprocess.update(0,1)

        # Add new figure to game
        await self.next_figure()

        # Transform figure to main layer
        self.contact_layers()

        await self.mainprocess.sand()
        #self.mainprocess.collect()

        #self.vanish.append(self.mainprocess.vanish())
    def contact_layers(self):
        if self.subprocess.isEmpty():
            return
        # If figure in subprocess has contact with main process
        # Figure transforms to main layer
        if self.subprocess.vpredict(1):
            self.mainprocess.area += self.subprocess.draw()
            self.subprocess.clear()
    async def next_figure(self):
        if not self.subprocess.isEmpty():
            return

        # Add new figure to game after fall one in front of it
        self.subprocess.figure.set_figure(np.random.randint(0,3),
                                          np.random.randint(1,5),
                                          np.random.randint(1,4))

        self.subprocess.updateFigureCoordinates(self.chunk_size,
                                                self.chunk_size)
        self.subprocess.updateFigureTemplate()
    def show(self):
        print(self.area)
    def draw(self):
        render = self.subprocess.draw() + self.area
        return render.T[self.chunk_size:-self.chunk_size,
                        self.chunk_size:-self.chunk_size]
# Remember To create game area with borders equal to chunk size of figure
# It needs to make figure movements more free
