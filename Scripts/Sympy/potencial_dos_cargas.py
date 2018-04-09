# -*- coding: utf-8 -*-
#Caja con lados a diferentes potenciales.

#Queremos graficar las curvas de nivel del potencial correspondiente a dos cargas
# puntuales tales que en el radio a el potencial es cero.

#Primero cargamos las librerías necesarias de Python



import numpy as np
import matplotlib.pyplot as mpl

#situamos los ejes coordenados de forma que las cargas estan sobre el eje x

a = 1.
#a=1.
dx = 1.
r = a + dx
rp = a*a/r

# para a=100.
#L = 12. 
#R = 0.0001

# para a = 1.
L = 2.
R = 1.

x_vals = np.linspace(-a*L, r*L, 200)
y_vals = np.linspace(-a*L, a*L, 200)
X,Y = np.meshgrid(x_vals,y_vals)


#definimos el potencial para z=0

Z=1./np.sqrt((X-r)**2+Y**2) -  rp/a/np.sqrt((X-rp)**2+Y**2)


# Ahora graficamos el potencial 

fig = mpl.figure(figsize=(9,11))

#levels = np.arange(-10., 10., 0.1)
levels = np.arange(-R, R, 0.1*R)

cp0= mpl.contourf(X,Y,Z,levels)
#mpl.clabel(cp, inline=True) #, fontsize=10)

cp1= mpl.contour(X,Y,Z,levels,linewidths=1,colors='k')

mpl.title('Two particles')
mpl.xlabel('x')
mpl.ylabel('y')

fig.colorbar(cp0,orientation="horizontal")
mpl.show()
