from math import *

def modele1(temps):
    '''Modélisation de déplacement unidimensionnel. La fonction retourne la position en fonction du temps'''
    return 0.1*temps**2+3*temps+4*exp(-temps/2)


from matplotlib.pyplot import *
t = 0
positions = {}
while t<5:
    positions[t] = modele1(t)
    t=t+0.5

for temps in positions:
    plot(positions[temps],'cv')
savefig("modelisation.png")
show()
