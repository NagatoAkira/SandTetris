import numpy as np
from gameMainProcess import MainProcess
from gameSubprocess import SubProcess
from utils import isOverlap

class Game:
    def __init__(self,w:int,h:int,chunk_size:int=4, color_amount:int=4):
        #Define chunk size
        #It makes for correct work of game
        self.chunk_size = chunk_size
        # Amount elements in variable color
        self.color_amount = color_amount
        # Initialize Game Area
        self.area = np.zeros((h + self.chunk_size, w + self.chunk_size))
        self.area[:self.chunk_size], self.area[-self.chunk_size:] = -1, -1
        self.area[:, :self.chunk_size], self.area[:, -self.chunk_size:] = -1, -1
        # Main Process
        self.mainprocess = MainProcess(self.area,self.chunk_size)
        # Sub Process
        self.subprocess = SubProcess(self.area,0,0,self.chunk_size)
        # It is array of clusters that must disappear
        self.vanisharray = None
        self.vanishtimer = 50
        # Register movement
        # If that variable is zero No movement
        # But if there is any direction
        # Movement will continue until key up
        self.velocityX = 0
        # Vertical bound where program must return
        # Game Over
        self.max_fig_size = 3 # Max possible height of figure matrix
        self.deadline = self.max_fig_size*self.chunk_size+1
    async def move(self, shift:int=0):
        # Move Figure align X
        self.velocityX = shift
    async def stop(self):
        # Stop Movement if key is up
        self.velocityX = 0
    async def rotate(self, rot90:int=0):
        # Rotate the Figure
        self.subprocess.rotate(rot90)


    def isContactAvailable(self):
        # Make contact available
        # In the past I made base horizontal checking
        # But figure can make contact by diagonal and I needed to fix that
        clear_area = self.area.copy()
        clear_area[clear_area < 0] = 0

        filter01 = np.roll(self.subprocess.active, 1,axis=0)
        filter01 = np.roll(filter01, 1, axis=1)
        filter01 = isOverlap(filter01, clear_area)

        filter02 = np.roll(self.subprocess.active, 1,axis=0)
        filter02 = np.roll(filter02, -1, axis=1)
        filter02 = isOverlap(filter02, clear_area)

        return filter01 or filter02 or self.subprocess.vpredict(1)

    async def contact_layers(self):
        if self.subprocess.isEmpty():
            return
        # If figure in subprocess has contact with main process
        # Figure transforms to main layer
        if self.isContactAvailable():
            self.mainprocess.area += self.subprocess.draw()
            self.subprocess.clear()
    async def set_newfigure_position(self):
        # Its method correct figure position before
        # Creating new figure to escape collisions
        figsize = self.subprocess.figure.figure.shape
        figx = self.subprocess.figcoor[0]
        bounds = self.chunk_size, self.area.shape[1]-self.chunk_size-figsize[0]
        output = figx
        if figx+figsize[0]>bounds[1]:
            output = bounds[1]
        if figx-figsize[0]<bounds[0]:
            output = bounds[0]
        # Finally set the Figure Position
        self.subprocess.updateFigureCoordinates(output,
                                                self.chunk_size)
    async def next_figure(self):
        if not self.subprocess.isEmpty():
            return

        # Add new figure to game after fall one in front of it
        self.subprocess.figure.set_figure(np.random.randint(0,3),
                                          np.random.randint(1,5),
                                          np.random.randint(1,self.color_amount+1))

        await self.set_newfigure_position()

        self.subprocess.updateFigureTemplate()

    async def vanish(self):
        # Create matched clusters to clear space
        await self.mainprocess.collect()
        self.vanisharray = self.mainprocess.vanish(self.vanishtimer)
        if self.vanisharray is not None:
            self.area[self.vanisharray > 0] = 0
            self.vanisharray = None

    async def isGameOver(self):
        return np.sum(self.area[self.chunk_size:self.deadline]) > 0

    def draw(self):
        render = self.subprocess.draw() + self.area
        return render.T[self.chunk_size:-self.chunk_size,
                        self.chunk_size+self.deadline:-self.chunk_size]
    async def update(self):
        # Main game process
        await self.subprocess.update(0,1)

        # Transform figure to main layer
        await self.contact_layers()

        # Sand Imitation
        await self.mainprocess.sand()

        # Consistent move until key is pressed
        await self.subprocess.moveh(self.velocityX)

        # Clear matched clusters to clear space
        await self.vanish()

        # Add new figure to game
        await self.next_figure()

# Remember To create game area with borders equal to chunk size of figure
# It needs to make figure movements more free
