import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
plt.style.use('classic') 

vector = np.random.rand(720) 
matriz = vector.reshape(120, 6) 
matrizT = matriz.T
datos = matrizT