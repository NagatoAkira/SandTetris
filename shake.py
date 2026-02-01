import numpy as np

# It is addictive function for Pathfinding
# It helps expand territory of found path
# In game it helps to clear line with sand of one color
def hbind(arr:np.array, map_:np.array, digit:int):
  rshift = np.roll(map_, shift=1, axis=1)
  lshift = np.roll(map_, shift=-1, axis=1)

  rshift = (rshift == arr) & (rshift == digit)
  lshift = (lshift == arr) & (lshift == digit)

  out = rshift | lshift

  return out

def vbind(arr:np.array, map_:np.array,digit:int):
  ushift = np.roll(map_, shift=1, axis=0)
  dshift = np.roll(map_, shift=-1, axis=0)

  ushift = (ushift == arr) & (ushift == digit)
  dshift = (dshift == arr) & (dshift == digit)

  out = ushift | dshift

  return out
def bind(arr:np.array, map_:np.array, digit:int):
  out01 = hbind(arr,map_,digit)
  out02 = vbind(arr,map_,digit)

  out = out01 | out02

  return out