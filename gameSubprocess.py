import numpy as np

from figure import Figure
from utils import isOverlap

# Sub Process fully relate to Figure Movement
# Because that part has kinda hard process
class SubProcess:
    def __init__(self, area:np.array,x:int,y:int,chunk_size:int):
        # Link to Main Game Process (IMPORTANT)
        self.area = area
        # Empty Cope of Game Area To create templates
        self.template = np.zeros_like(self.area)
        self.figure = Figure(0, chunk_size)
        # Figure position
        self.chunk_size = self.figure.chunk_size
        self.figcoor = np.array([x+self.chunk_size,
                                        y], # I am not sure where added chunk size
                                        dtype=int)
        # Active Template of Figure (IMPORTANT)
        self.updateFigureTemplate()
    def updateFigureCoordinates(self,x,y):
        # It absolutely changes position
        # It necessary for update figure after fall
        self.figcoor[0] = x
        self.figcoor[1] = y
    def updateFigureTemplate(self):
        # Put figure into template to move itself
        # And get Figure Template
        x = self.figcoor[0]
        y = self.figcoor[1]

        self.active = self.figure.put(self.template,y,x)
    def hpredict(self, shift:int=0):
        # Give observe around figure to give permission to move
        # It is horizontal permission
        return isOverlap(self.area, np.roll(self.active,shift,axis=1))
    def vpredict(self, shift:int=0):
        # It is vertical permission
        return isOverlap(self.area, np.roll(self.active,shift,axis=0))
    def moveh(self,x:int):
        #Move figure horizontally
        if not self.hpredict(x):
            self.figcoor[0] += x
    async def movev(self, y:int=1):
        #Move figure vertically
        if not self.vpredict(y):
            self.figcoor[1] += y
    def rpredict(self, rot90:int=0):
        # Get permission for rotation
        self.figure.rotate(rot90)
        x = self.figcoor[0]
        y = self.figcoor[1]

        active = self.figure.put(self.template,y,x)
        isoverlap = isOverlap(self.area, active)
        self.figure.rotate(-rot90)

        return isoverlap
    def rotate(self, rot90:int=0):
        #Rotate Figure
        if(not self.rpredict(rot90)):
            self.figure.rotate(rot90)
    async def update(self,x:int=0,y:int=0,rot90:int=0):
        # If variable with figure is empty
        if self.figure.figure is None:
            return
        #Summarize all second process
        self.moveh(x)
        await self.movev(y)
        self.rotate(rot90)
        # We need update that variable very often to create anchor for figure
        # And able to rotate one
        self.updateFigureTemplate()
    def draw(self):
        # Return empty area with only figure
        # To draw itself
        return self.active
    def clear(self):
        self.figure.figure = None
        self.active = self.template.copy()
    def isEmpty(self):
        return self.figure.figure is None
    def show(self):
        #Show current process
        print(self.active+self.area)
# For the future you MUST create game area with borders equal to chunk size of Figure