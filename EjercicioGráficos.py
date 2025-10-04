import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
plt.style.use('classic') 

vector = np.random.rand(720) 
matriz = vector.reshape(120, 6) 
matrizT = matriz.T
datos = matrizT

figura = plt.figure(figsize=(14, 10))
gs = GridSpec(3, 4, figure=figura)
eje1 = figura.add_subplot(gs[0, 0:2])
eje2 = figura.add_subplot(gs[0, 2:4])
eje3 = figura.add_subplot(gs[1, 0])
eje4 = figura.add_subplot(gs[1, 1:4])
eje5 = figura.add_subplot(gs[2, 0:3]) 
eje6 = figura.add_subplot(gs[2, 3])
ejes = [eje1, eje2, eje3, eje4, eje5, eje6] 
tipografico = ['plot', 'scatter', 'boxplot', 'hist', 'bar', 'pie'] 
titulofigura = "Ejercicio para subir a Github"