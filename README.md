# AlgorithmesPythonPhysique
Algorithmes en Python pour la physique

## Visible spectrum
Repris et corrigé de https://github.com/CodeDrome/visible-spectrum-python (pas de licence indiquée)

Génère 2 images: frequency_wavelength.png et wavelength_frequency.png

Utilise la police FreeSans par défaut ou la police Arial si FreeSans ne charge pas ou une police par défaut en cas d'échec de chargement de la FreeeSans et de l'Arial

## Mirages
Tentative de modélisation de mirages dans un gradient de température.

Le principe est de modéliser le gradient de température dans l'air et d'en déduire l'indice de réfraction de l'air en fonction de la températurepuis de faire le ray tracing des rayons lumineux dans ce gradient de température pour modéliser les mirages.

Le code fonctionne en 2 parties: 
	- la première partie génère 1 fichier CSV	
	- la seconde partie lit ce fichier CSV et génère une image PNG

NB: différentes modélisations du gradient de température ont été testées, mais aucune n'a permis d'obtenir des résultats satisfaisants. 

La modélisation du gradient est contenue dans la fonction indiceRefraction 

Le code est laissé à titre d'exemple de modélisation de gradient de température, mais il ne permet pas de modéliser correctement les mirages puisqu'il n'y a pas de gradient de température suffisamment fort pour faire retourner au sol les rayons lumineux de manière significative ou alors il y a une erreur de code
Différent modèles de gradient de température ont été testés: sol chaud et air froid, sol froid et air chaud, 
objet au sol ou en hauteur, gradient linéaire ou non de température en fonction de la distance au sol, etc... 
