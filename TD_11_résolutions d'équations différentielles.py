#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Mar  8 08:51:24 2023

@author: pecce.victor
"""

'TD 11 Résolution approchée d_équations différentielles`

#exercice no1

from math import *
from math import cos

def dy(t, y, k):
    return(-y +cos(k*t))
    
def euler_explicite(a,b , y0, dt, df):
    xlist = []
    ylist = []
    xlist.append(a)
    y = y0
    ylist.append(y)
    for i in range(round((b-a)/dt)):
        dy = df(i*dt + a, y,1)
        y = y + dt*dy
        ylist.append(y)
        xlist.append(i*dt + a)
    return(xlist, ylist)

import matplotlib.pyplot as plt 
X, Y = euler_explicite(0, 20, 0, 0.1, dy)
plt.plot(X, Y)
plt.show()



#autre euler explicite 

from math import *
from math import cos


def dy(t, y, k):
    return(-y +cos(k*t))
    
#attention ne pas appeler cette fonction dy mais plutot f


def euler_expliciteV2(a, b, y0, dt, dy):
    y = y0
    t = a
    xlist = [t]
    ylist = [y]
    for i in range(round((b-a)/dt)):
        y = y + dy(t, y, 1)*dt
        t = t +dt
        xlist.append(i*dt + a)
        ylist.append(y)
    return(xlist, ylist)
    
T, Y = euler_expliciteV2(0, 20, 0, 0.1, dy)
plt.plot(T, Y)
plt.show()

'dans euler implicite dans le cas facile ==> pas besoin d exprimer la fonction par un def '


from math import *
import matplotlib.pyplot as plt 

def euler_implicite(a, b, y0, dt, dy):
    y = y0
    t = a 
    xlist = [t]
    ylist = [y]
    for i in range(round((b-a)/dt)):
        y= (y + cos(t)*dt)/(1+dt)
        t = t+dt
        xlist.append(t)
        ylist.append(y)
    return(xlist, ylist)

T, Y = euler_implicite(0, 20, 0, 0.1, dy)
plt.plot(T, Y)
plt.show()    


# si la fonction f(y, t) est linéaire selon y alors on peut isoler yi+1 et résoudre l'équation 
# si la fonction f(y, t) n'est pas linéaire selon y alors on doit réaliser un méthode pour réaliser f(x) = 0 par dichotomie on doit réaliser un méthode pour réaliser f(x) = 0 par dichotomie 
#ou autre méthode 





from scipy.integrate import odeint 
import numpy as np 
from math import *
import matplotlib.pyplot as plt


t = np.linspace(0,20,200)
phi = lambda h,y: -y + cos(t)
h = odeint(phi, 0, y)
plt.plot(t, y)
plt.show()
