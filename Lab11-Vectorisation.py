import numpy as np

print("Création des tableaux A et B")
A = np.array([5, 10, 15, 20])
B = np.array([1, 2, 3, 4])
print("A :", A)
print("B :", B)

print("\nAddition élément par élément entre A et B")
addition = A + B
print("A + B =", addition)

print("\nMultiplication élément par élément entre A et B")
multiplication = A * B
print("A * B =", multiplication)

print("\nCalcul du carré de chaque élément de A")
puissances = A ** 2
print("A ** 2 =", puissances)

print("\nCréation d'un tableau d'angles entre 0 et pi")
angles = np.linspace(0, np.pi, 5)
print("Angles :", angles)

print("\nCalcul du sinus de chaque angle")
sinus = np.sin(angles)
print("sin(angles) :", sinus)

print("\nCalcul du logarithme des angles (en excluant 0)")
logarithmes = np.log(angles[1:])
print("log(angles[1:]) :", logarithmes)

print("\nCalcul de l'exponentielle de chaque élément de A")
print("exp(A) :", np.exp(A))

print("\nCalcul de la racine carrée de chaque élément de B")
print("sqrt(B) :", np.sqrt(B))

print("\nCréation d'un masque pour les valeurs de A strictement supérieures à 10")
masque = A > 10
print("Masque A > 10 :", masque)

print("\nFiltrage des valeurs de A supérieures à 10")
valeurs_filtrées = A[masque]
print("Valeurs de A > 10 :", valeurs_filtrées)

print("\nAddition d'un scalaire (5) à chaque élément de A")
addition_scalaire = A + 5
print("A + 5 =", addition_scalaire)

print("\nCréation d'une matrice M")
M = np.array([[1, 2, 3],
              [4, 5, 6],
              [7, 8, 9]])
print("M :\n", M)

print("\nCréation d'un vecteur ligne et application du broadcasting")
vecteur_ligne = np.array([10, 20, 30])
resultat = M + vecteur_ligne
print("M + vecteur_ligne :\n", resultat)

print("\nCréation d'un vecteur colonne et application du broadcasting")
vecteur_colonne = np.array([[10], [20], [30]])
resultat_colonne = M + vecteur_colonne
print("M + vecteur_colonne :\n", resultat_colonne)

print("\nOpération composite : (A * 2) + sin(A) - moyenne(A)")
C = (A * 2) + np.sin(A) - np.mean(A)
print("Résultat :", C)

print("\nCalcul du logarithme de A")
log_A = np.log(A)
print("log(A) :", log_A)

print("\nFiltrage des valeurs dont log(A) > 2")
masque_log = log_A > 2
print("log(A) > 2 :", log_A[masque_log])
