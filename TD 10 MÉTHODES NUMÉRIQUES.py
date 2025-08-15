#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Feb  2 11:04:05 2023

@author: pecce.victor
"""

""" TD 10 """

#exercice 1 

def g(x):
    if x >=1 and x < 2:
        return(1)
    else :
        return(x)

from math import *
import math    
import matplotlib.pyplot as plt
import numpy as np
X = np.linspace(0 , 2, 200)
Y = [g(x) for x in X]
plt.plot(X,Y, ".")


def f(x):
    if x >= 2:
        return (math.sqrt(x)*f(x-2))
    else :
        return(g(x))
    
    
T =np.linspace(0, 6, 10)
T = list(T)
W = [f(x) for x in T]
plt.plot(T,W)



def dichotomie(x ,a , b, e):
    M = (a+b)/2
    while M>=e:
        if f(a)*f(M) < 0:
            f(a) = f(M)
        else :
            f(b) = f(M)
    return()
    


#exercice 2

def f_derivé(x,n):
    return(n*x**(n-1))

def f(x,a, n):
    return(x**(n) - a)

def racine(a, n, e):
    u = a
    v = a -f(a,a, n)/f_derivé(a,n)
    print(u,v)
    print(f(a,a, n)/f_derivé(a,n))
    while abs(u - v)>e: 
        print(u)
        u = v
        v = v -f(v,a, n)/f_derivé(v,n)
    return v
    
print(racine(2, 2, 10**(-3 )))


#exercice 3














    
#exercice 4

def f(z):
    return(z^3 - 1)

def f_dérivée(z):
    return(z^2)

from math import *
exp

#Q1) while un+1 -- Un < 10^(-3)

import numpy as np

def g(uO, n):
    L= []
    for i in range(n):
        un = uO -(((uO**3)-1)/ (3*uO**2))
        uO = un
    L.append(un)

  
    if (L[0] - 1)< 10**(-3) or (L[0] - np.exp(2*1*j*np.pi/3)< 10**(-3)) or (L[0] - np.exp(4*1*j*np.pi/3)< 10**(-3)):
        return 1
    else :
        return 0 
 
print(g(3, 20))     
    
import matplotlib.pyplot as plt
x = np.arange(0,100,0.1)
y = np.arange(0,100,0.1)
X, Y = np.meshgrid(x,y)
for i in range(i)
C = np.complex()

plt.imshow(X+Y)
plt.imshow(X**2+Y**2) 

#ercice 5 

def permutation(A, i , j):
   if i =! j:
       for k in range(len(A)):
           A[i,k], A[j, k] = A[j, k] ,A[i, k]
    
def dilatation(i , )
    
lt.ylabel("Position en fonction du temps en m")
plt.legend(L)

plt.ylim(0,120)
plt.xlim(0,15)
def whily(i):
    while i>4:
        return i 
    return("Fasle")


print(whily(2))
print(whily(5))
P = [1, 8, 9, 18]
for i in range(len(P), :-1):
    print(i)
P = [1, 8, 9, 18]
for i in range(len(P) : -1):
    print(i)
P = [1, 8, 9, 18]
for i in range(len(P), -1):
    print(i)
P = [1, 8, 9, 18]
for i in range(-1):
    print(i)
for i in range(2):
    print(i)
for i in range(2, -1):
    print(i)
P = [2 , 9, 19]
for i in range(len(P), ::-1):
    print(i)
P = [2 , 9, 19]
for i in range(P[::-1]):
    print(i)
P = [2 , 9, 19]
for i in range(-1, -1):
    print(i)
for i in range(1, 8, -1):
    print(i)
x = ["my", "unlimited", "sadness"]
for i in range(len(x)-1, -1, -1):
    print(i, x[i])
x = ["my", "unlimited", "sadness"]
for i in range( -1, -1):
    print(i, x[i])
for i in range(8, -1, -1):
    print(i)
x = ["my", "unlimited", "sadness"]
for i in range(x[:-1]):
    print(i, x[i])
x = ["my", "unlimited", "sadness"]
for i in x[:-1]:
    print(i, x[i])
x = ["my", "unlimited", "sadness"]
for i in x[:-1]:
    print(i)
x = ["my", "unlimited", "sadness"]
for i in x[-1]:
    print(i)
P = [2 , 9, 19]
for i in range(8, -1, -1):
    print(i)
for i in range(8, -2, -1):
    print(i)
for i in range(8, -1, -1):
    print(i)
for j in range(len(P), -1, -1):
    print(j)
P = [2 , 9, 10]
for i in range(8, -1, -1):
    print(i)



for j in range(len(P), -1, -1):
    print(j)


for w in P[:-1]:
    print(P[w])
    x = ["my", "unlimited", "sadness"]
for item in x[::-1]:
    print(item)
x = ["my", "unlimited", "sadness"]
for item in x[::-1]:
    print(item)
for i in range(12):
    i+=1
    print(i)
for i in range(3,12):
    i+=1
    print(i)
Q = [2]
print(max(Q))
P = [5, 7,8]
P.pop
print(P)
P = [5, 7,8]
P.pop()
print(P)
    


print(3 != 3)

print(2**2)
print(2^8)