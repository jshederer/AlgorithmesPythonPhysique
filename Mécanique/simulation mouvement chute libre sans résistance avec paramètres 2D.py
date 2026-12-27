##
#Ce programme simule la position et la date de l'impact 
#d'une balle lancée horizontalement d'une hauteur de 2m avec une vitesse de 3.5 m/s
#soit une chute libre sans résistance de l'air.

import math
#Conditions initiales:
x = xaff = 0.
y = yaff = 2.
vx = vxaff = 3.5
vy = vyaff = 0.
ax = 0.
ay = -9.81
t = taff =0.

#pas de temps
dt = 0.001

#Simulation
while y > 0. :
    xaff = x
    yaff = y
    vxaff = vx
    vyaff = vy
    taff = t

    t = t + dt
    x = x + vx * dt
    y = y + vy * dt
    vx = vx + ax * dt
    vy = vy + ay * dt

vaff=math.sqrt(vxaff**2+vyaff**2)

print("La balle touche le sol à t =", taff, "s et à la position x =", xaff, "m à la vitesse de ",vaff,"m/s")

#permet d'afficher le résultat arrondi avec deux chiffres après la virgule.
print("La balle touche le sol à t = {:.2f}s et à la position x = {:.2f}m à la vitesse de {:.2f}m/s".format(taff,xaff,vaff)) 

#permet d'afficher le résultat arrondi avec trois chiffres significatifs en notation scientifique -écriture calculatrice-.
print("La balle touche le sol à t = {:.2E} s et à la position x = {:.2E} m à la vitesse de {:.2E}m/s".format(taff,xaff,vaff)) 
