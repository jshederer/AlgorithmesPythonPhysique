# -*- coding: utf-8 -*-
"""
Created on Thu Apr 10 13:12:41 2025

@author: hedererjs
"""
import math
from PIL import Image, ImageDraw
import Mirages


def genererImageTrajectoires(trajectoires, nomFichier, pasImage):

    centrePlaneteX = trajectoires[0][4]
    centrePlaneteY = trajectoires[0][5]
    rayonPlanete = trajectoires[0][6]
    epaisseurAtmospherePlanete = trajectoires[0][7]
    rayonEpaisseurAtmospherePlanete = rayonPlanete + epaisseurAtmospherePlanete
    xmin = xmax = 0
    ymin = ymax = rayonPlanete
    for trajectoire in trajectoires:
        for element in trajectoire:
            if isinstance(element, Mirages.Coordonnees):
                if element.x < xmin:
                    xmin = element.x
                if element.x > xmax:
                    xmax = element.x
                if element.y < ymin:
                    ymin = element.y
                if element.y > ymax:
                    ymax = element.y

    deltaX = 0.05 * (xmax-xmin)
    xdepart = xmin - deltaX
    xarrivee = xmax + deltaX
    deltaY = 0.05 * (ymax-ymin)
    ydepart = ymin - deltaY
    yarrivee = ymax + deltaY

    largeur = math.ceil((xarrivee-xdepart)/pasImage)
    hauteur = math.ceil((yarrivee-ydepart)/pasImage)

    img = Image.new('RGBA', (largeur, hauteur), (255, 0, 0, 0))

    draw = ImageDraw.Draw(img)

    #Fond des zones planétaires
    print("Début du calcul du fond des zones planétaires")
    for xim in range(largeur):
        x0 = xdepart + pasImage * xim
        x1 = xdepart + pasImage * (xim+1)
        
        for yim in range(hauteur):
            y0 = yarrivee - pasImage * (yim+1)
            y1 = yarrivee - pasImage * yim
            
            compteur_int = 0
            compteur_atm = 0
            compteur_esp = 0
            distances = []
            distances.append(((x0 - centrePlaneteX) ** 2 + (y0 - centrePlaneteY) ** 2) ** 0.5)
            distances.append(((x0 - centrePlaneteX) ** 2 + (y1 - centrePlaneteY) ** 2) ** 0.5)
            distances.append(((x1 - centrePlaneteX) ** 2 + (y0 - centrePlaneteY) ** 2) ** 0.5)
            distances.append(((x1 - centrePlaneteX) ** 2 + (y1 - centrePlaneteY) ** 2) ** 0.5)
            for i in range(4):
                if distances[i] <= rayonPlanete:
                    compteur_int += 1
                elif distances[i] > rayonPlanete and distances[i] <= rayonEpaisseurAtmospherePlanete:
                    compteur_atm += 1
                else:
                    compteur_esp += 1
                    
            if compteur_int == 4:
                draw.point((xim, yim), fill=(102, 51, 0)) # marron
            elif compteur_int >= 2:
                draw.point((xim, yim), fill=(153, 102, 0)) # marron clair
            elif compteur_atm == 4:
                draw.point((xim, yim), fill=(102, 204, 255)) # bleu ciel
            elif compteur_atm >= 2:
                draw.point((xim, yim), fill=(0, 51, 204)) # bleu foncé
    print("Fin du calcul du fond des zones planétaires")

    # Dessin des trajectoires
    print("Début du calcul des trajectoires")
    for trajectoire in trajectoires:
        precedent = False
        compteur = 0
        premier = False
        dernier = False
        for element in trajectoire:
            if isinstance(element, Mirages.Coordonnees):
                if not premier:
                    premier = element
                if precedent: # and compteur < 10
                    x0 = (precedent.x-xdepart)/pasImage
                    y0 = -(precedent.y-yarrivee)/pasImage
                    x1 = (element.x-xdepart)/pasImage
                    y1 = -(element.y-yarrivee)/pasImage

                    draw.line((x0, y0, x1, y1), fill=(255, 255, 255), width=1)
                    compteur += 1
                precedent = element
                dernier = element
        print("compteur:", compteur)
        # if premier and dernier:
        #     x0 = (premier.x-xdepart)/pasImage
        #     y0 = -(premier.y-yarrivee)/pasImage
        #     x1 = (dernier.x-xdepart)/pasImage
        #     y1 = -(dernier.y-yarrivee)/pasImage
        #     print("x0:", x0)
        #     print("y0:", y0)
        #     print("x1:", x1)
        #     print("y1:", y1)
        #     draw.line((x0, y0, x1, y1), fill=(0, 0, 255), width=1)
    print("Fin du calcul des trajectoires")

    img.save(nomFichier+'.png', 'PNG')


rayonTerre = 6372000.0  # m
epaisseurAtmosphereTerre = 100000.0  # m
centreTerre = Mirages.Coordonnees(0, 0, 0)

# genererImageTrajectoires(
#                         Mirages.genererTrajectoires(0, 0, 2.0, 10.0,
#                                 centreTerre, rayonTerre,
#                                 epaisseurAtmosphereTerre),
#                         "test6", 1600 , 1200)

nom = "test16"
Mirages.enregistrerTrajectoires(
    Mirages.genererTrajectoires(30, 90, 1, 10.0,
                                centreTerre, rayonTerre,
                                epaisseurAtmosphereTerre),
    nom+".csv")

trajectoires = Mirages.lireTrajectoires(nom+".csv")

genererImageTrajectoires(trajectoires, nom, 50)

# Dessin des trajectoires
# for trajectoire in trajectoires:
#     premier = False
#     dernier = False
#     for element in trajectoire:
#         if isinstance(element, Mirages.Coordonnees):
#             if not premier:
#                 premier = element
#             dernier = element
#     if premier and dernier:
#         if dernier.y < premier.y:
#             print("La trajectoire descend pour angle:", math.degrees(premier.angle))
#         else:
#             print("La trajectoire monte pour angle:", math.degrees(premier.angle))

