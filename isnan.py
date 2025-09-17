#np.isnan(array)

import numpy as np
arr = np.array([1,2,np.nan,4,np.nan])
print(np.isnan(arr))

#output is [False False  True False  True] : True means value is missing


"""print(np.nan == np.nan)""" # no we cannaot compare directly
