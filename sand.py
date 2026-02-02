import numpy as np

#Functions for Sand Imitation in Main Game Process
def fall(row01:np.array, row02:np.array, filter_:np.array = True):
  row01 = row01.copy()
  row02 = row02.copy()

  row02[filter_] = row01[filter_]
  row01[filter_] = 0

  return row01, row02

def BaseFall(row01:np.array, row02:np.array):
  row01 = row01.copy()
  row02 = row02.copy()

  filter_ = np.sign(row01)-np.sign(row02) > 0
  row01, row02 = fall(row01, row02, filter_)

  return row01, row02

def DiagonalFall(row01:np.array, row02:np.array, shift:int = 1):
  row01 = row01.copy()
  row02 = row02.copy()

  shift_ = np.vstack([row01, np.roll(row02,shift=shift)])
  shift__ = np.sign(shift_)

  filter01 = np.diff(shift__, axis=0) < 0
  filter02 = np.sum(shift__, axis=0) > 0
  filter_ = filter01[0] * filter02

  row01, row02 = fall(shift_[0], shift_[1], filter_)
  row02 = np.roll(row02, shift=-shift)

  return row01,row02