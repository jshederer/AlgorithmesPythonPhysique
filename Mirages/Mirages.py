# -*- coding: utf-8 -*-
import math
import csv


class Coordonnees:
    def __init__(self, x, y, angle):
        self.x = x
        self.y = y
        self.angle = angle

    def __repr__(self):
        angle = math.degrees(self.angle)
        return f"Coordonnées: x={self.x}, y={self.y}, angle={angle}°"

    def distance(self, autre):
        return ((self.x - autre.x) ** 2 + (self.y - autre.y) ** 2) ** 0.5

    def ecrire(self):
        return [self.x, self.y, self.angle]

# 06
# 
def indiceRefraction(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.0035
    coefficient = -10**-4
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        coef = 1.0+n0+coefficient*altitude
        if coef < 1.0:
            coef = 1.0
        return coef


# 05 = p(x)
# 10°C+4°C/m avec coefficient de dégressivité
def indiceRefraction5(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.000238049
    coefficient = 2*2.17364*10**-6
    altitude0=300
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        coef = 1.0+(n0+coefficient*altitude)*math.exp(-altitude/altitude0)
        if coef < 1.0:
            coef = 1.0
        return coef


# 04: g(x)
# 50°C-2°C/m avec coefficient de dégressivité
def indiceRefraction4(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.000281522
    coefficient = -2.17364*10**-6
    altitude0=300
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        coef = 1.0+(n0+coefficient*altitude)*math.exp(-altitude/altitude0)
        if coef < 1.0:
            coef = 1.0
        return coef

# 03 = p(x)
# 10°C+2°C/m avec coefficient de dégressivité
def indiceRefraction3(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.000238049
    coefficient = 2.17364*10**-6
    altitude0=300
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        coef = 1.0+(n0+coefficient*altitude)*math.exp(-altitude/altitude0)
        if coef < 1.0:
            coef = 1.0
        return coef

# 02 = f(x)
def indiceRefraction2(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.00035
    altitude0 = 50
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        return 1.0+n0*math.exp(-altitude/altitude0)

# 01 = h(x)
def indiceRefraction1(altitude, epaisseurAtmospherePlanete):
    """
    Calcule l'indice de la valeur d'altitude.
    :param altitude: Valeur d'altitude
    :return: Indice de la valeur d'altitude
    """
    n0 = 0.00035
    alpha1 = 3
    altitude0 = 1000
    if altitude < 0:
        print("Altitude négative!!")
        return 10.0
    elif altitude > epaisseurAtmospherePlanete:
        return 1.0
    else:
        temp = altitude/altitude0
        return 1.0 + n0*math.exp(-temp)*(1-math.exp(-alpha1*temp))


compteurReflexions = 0


def deplacer(coordonnees, dl,
             centrePlanete, rayonPlanete, epaisseurAtmospherePlanete):
    x = coordonnees.x
    y = coordonnees.y
    angle1 = coordonnees.angle

    R1 = coordonnees.distance(centrePlanete)
    altitude1 = R1 - rayonPlanete
    indice1 = indiceRefraction(altitude1, epaisseurAtmospherePlanete)

    y += dl * math.cos(angle1)
    x += dl * math.sin(angle1)

    coordonnees_new = Coordonnees(x, y, angle1)

    R2 = coordonnees_new.distance(centrePlanete)
    altitude2 = R2 - rayonPlanete
    indice2 = indiceRefraction(altitude2, epaisseurAtmospherePlanete)

    # Correction d'angle par rapport à la rotondité de la Planete
    da0 = (R1 ** 2 + R2 ** 2 - dl ** 2) / (2 * R1 * R2)
    # Dépassement capacité mathématiques (arrondi codage binaire)
    if da0 > 1.0:
        da0= 1.0
    dangle = math.acos(da0)

    # Calcul du rapport d'indices pour détermination de la réfraction
    # ou de la réflexion totale
    rapportIndices = indice1/indice2*math.sin(angle1-dangle)

    if rapportIndices > 1.0:
        # Réflexion totale
        angle2 = math.pi - angle1
        global compteurReflexions
        compteurReflexions += 1
    elif rapportIndices < -1:
        print("Dépassement de -1 pour le rapport des indices angulaires:",
              rapportIndices)
        angle2 = math.pi - angle1
    else:
        angle2 = math.asin(rapportIndices)
    return Coordonnees(x, y, angle2)


def genererTrajectoires(angleMin, angleMax, deltaAngle,
                        deltaL, centrePlanete,
                        rayonPlanete, epaisseurAtmospherePlanete):
    # Initialisations
    trajectoires = []
    debutMirages = False
    trajectoires.append([angleMin, angleMax, deltaAngle,
                         deltaL, centrePlanete.x, centrePlanete.y,
                         rayonPlanete, epaisseurAtmospherePlanete])
    epaisseurSortie = rayonPlanete + epaisseurAtmospherePlanete

    indiceMin = 0
    indiceMax = math.ceil((angleMax-angleMin)/deltaAngle)

    for indice in range(indiceMin, indiceMax+1):
        print("indice:", indice)
        trajectoires.append([])
        angle = math.radians(angleMin+indice*deltaAngle)
        coordonnees = Coordonnees(0, rayonPlanete, angle)
        trajectoires[-1].append(coordonnees)
        sortie = False
        compteurReflexions = 0
        compteurDeplacements = 0

        while not sortie:
            coordonnees = deplacer(coordonnees, deltaL,
                                   centrePlanete, rayonPlanete,
                                   epaisseurAtmospherePlanete)
            trajectoires[-1].append(coordonnees)
            compteurDeplacements += 1

            if coordonnees.distance(centrePlanete) <= rayonPlanete:
                trajectoires[-1].append("Mirage")
                if not debutMirages:
                    debutMirages = True
                    print(indice, "=>", "Début mirages:",
                          math.degrees(trajectoires[-1][0].angle))
                else:
                    print(indice, "=>", "Mirage:",
                          math.degrees(trajectoires[-1][0].angle))

                sortie = True

            if coordonnees.distance(centrePlanete) > epaisseurSortie:
                trajectoires[-1].append("Sortie de l'atmosphère")
                if debutMirages:
                    debutMirages = False
                    print(indice, "=>", "Fin mirages:",
                          math.degrees(trajectoires[-1][0].angle))
                else:
                    print(indice, "=>", "Sortie atmosphère:",
                          math.degrees(trajectoires[-1][0].angle))

                sortie = True

        trajectoires[-1].append(compteurReflexions)
        trajectoires[-1].append(compteurDeplacements)

        print(indice, "=>", "compteur de réflexions:", compteurReflexions)
        print(indice, "=>", "Compteur de délacements:", compteurDeplacements)

    return trajectoires


def enregistrerTrajectoires(trajectoires, nomFichier):
    with open(nomFichier, 'w') as fichier:
        debut = True
        for trajectoire in trajectoires:
            if debut:
                for element in trajectoire:
                    fichier.write(str(element)+";")
                debut = False
            else:
                for element in trajectoire:
                    if isinstance(element, Coordonnees):
                        fichier.write(str(element.ecrire())+";")
                    else:
                        fichier.write(str(element)+";")
            fichier.write('\n')

    return True


def lireTrajectoires(nomFichier):
    trajectoires = []
    with open(nomFichier, 'r') as fichier:
        csvLecteur = csv.reader(fichier, delimiter=';',
                                quotechar='|', quoting=csv.QUOTE_MINIMAL)
        debut = True
        for ligne in csvLecteur:
            trajectoires.append([])
            if debut:
                for element in ligne:
                    if isinstance(element, str) and len(element) > 0:
                        trajectoires[-1].append(float(element))
                debut = False
            else:
                compteur_fin = 0
                for element in ligne:
                    if isinstance(element, str) and len(element) > 0:
                        if element[0] == '[':
                            temp = element[1:-1].replace(' ', '').split(',')
                            trajectoires[-1].append(
                                    Coordonnees(float(temp[0]),
                                                float(temp[1]),
                                                float(temp[2]))
                                    )
                        else:
                            if compteur_fin == 0:
                                trajectoires[-1].append(element)
                            else:
                                trajectoires[-1].append(int(element))
                            compteur_fin += 1
    return trajectoires
