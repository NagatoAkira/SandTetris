import numpy as np

templates = [[[1,1,1],[1,0,0]],
             [[1,1,1],[0,1,0]],
             [[1,1],[1,1]]]
# Class to get three classical figures from tetris (non-four length)
class Figure:
    def __init__(self, index:int, chunk_size:int=2):
        self.chunk_size = chunk_size
        self.templates = templates

        self.index = index
        self.rot90 = 0
        self.figure = self.get_figure(self.index,self.rot90)

    def get_base(self, index:int):
        #Get Empty Base for Figure
        #And the next give it some modifications

        template = np.array(self.templates[index],dtype=int)

        size = template.shape[1]
        temp = np.zeros((size,size), dtype=int)
        temp[temp.shape[1]%2] = 1
        temp[-1] = template[1]

        return temp
    def set_chunk(self, chunk_size:int, figure:np.array):
        #Function to make figure bigger
        #Every figure can have own scaling to more complex
        #Imitation of Sand
        if chunk_size <= 1:
            return figure

        shape = figure.shape
        temp = np.zeros((shape[0]*chunk_size,
                               shape[1]*chunk_size), dtype=int)
        temp[::chunk_size, ::chunk_size][figure==1] = 1
        x,y = np.where(temp==1)

        for i,j in zip(x,y):
            temp[i:i+chunk_size,j:j+chunk_size] = 1

        return temp

    def get_figure(self, index:int, rot90:int=0, digit:int=1):
        #Final pipeline
        #Get base Figure
        figure = self.get_base(index)

        #Rotate Figure
        figure = np.rot90(figure, rot90)

        #Make figure bigger
        figure = self.set_chunk(self.chunk_size, figure)

        #Add color
        figure *= digit

        return figure
    def set_figure(self, index:int, rot90:int=0, digit:int=0):
        #Method to change already existed figure to another
        #Or just update it
        self.figure = self.get_figure(index,rot90,digit)

    def rotate(self, rot90:int=0):
        #Rotate Figure
        self.figure = np.rot90(self.figure,rot90)
    def __call__(self):
        return self.figure.copy()
    def put(self, gamearea:np.array, x:int,y:int):
        #Bake Figure with template
        #It makes for utility isOverlap()
        #To find collisions in game
        gamearea = gamearea.copy()
        fig = self()
        shape = fig.shape
        gamearea[x:x+shape[0],y:y+shape[1]] = self()
        return gamearea
