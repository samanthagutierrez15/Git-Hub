import numpy as np
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
plt.style.use('classic') 

vector = np.random.rand(720) 
matriz = vector.reshape(120, 6) 
matrizT = matriz.T
datos = matrizT

matrizF = np.array(matrizT, order='F', copy=True)
matrizC = np.array(matrizT, order='C', copy=True)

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

for i, eje in enumerate(ejes):
    tipo = tipografico[i]
    y_data = datos[i, :]
    x_data = np.arange(len(y_data))
    etiquetas = f'Datos de la fila {i+1}'
    if tipo == 'plot':
        eje.plot(x_data, y_data, label=etiquetas, color='#e07122', alpha=0.8)
        eje.set_title(f'Figura {i+1}: Gráfico de línea') 
        eje.legend(loc='lower center')
    elif tipo == 'scatter':
        eje.scatter(x_data, y_data, s=10, color='#590e3e', label=etiquetas)
        eje.set_title(f'Figura {i+1}: Gráfico de dispersión')
        eje.legend(loc='upper left')
    elif tipo == 'boxplot':
        eje.boxplot(y_data, vert=False)
        eje.set_title(f'Figura {i+1}: Cajas y bigotes') 
        eje.set_yticks([]) 
    elif tipo == 'hist':
        eje.hist(y_data, bins=20, label=etiquetas, color='#5ae0a8', edgecolor='black', alpha=0.9)
        eje.set_xlabel('Valores en x')
        eje.set_title(f'Figura {i+1}: Histograma')
    elif tipo == 'bar':
        eje.bar(x_data[:10], y_data[:10], label=etiquetas, color='#4162b5', alpha=0.8)
        eje.set_title(f'Figura {i+1}: Gráfico de barras')
        eje.legend()
    elif tipo == 'pie':
        segmentos = y_data[:5] / np.sum(y_data[:5]) * 100 if np.sum(y_data[:5]) != 0 else np.full(5, 20.0)
        etiquetas_pie = [f'Seg {j+1}' for j in range(5)]
        colores = ['#a8a87b', '#a6de8c', '#64dec5', '#8c78e3', '#fa7ddb']
        eje.pie(segmentos, labels=etiquetas_pie, autopct='%1.1f%%', startangle=90,colors=colores)
        eje.set_title(f'Figura {i+1}: Diagrama de pastel')
    if tipo not in ['boxplot', 'pie', 'hist', 'bar']: 
        eje.set_xlabel('Puntos')
        eje.set_ylabel('Números aleatorios')

    eje.grid(True, linestyle='-', alpha=0.8, color='gray') 

figura.suptitle(titulofigura, fontsize=16, fontweight='bold')
plt.tight_layout(rect=[0, 0.03, 1, 0.95], h_pad=1.5, w_pad=1.0)
plt.show()