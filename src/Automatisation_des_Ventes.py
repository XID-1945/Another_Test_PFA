import pandas as pd
import os  # Gestion des chemins

methode = input("Veuillez choisir (T) pour taper les données\n"
                "(F) pour charger un fichier : ") # T : taper les données ,F : file

while methode != 'T' and methode != 'F':
    methode = input("Choisissez seulement (T) ou (F) : ")

if methode == 'T':

    n = input("Veuillez saisir la taille de la table : ")
    while not n.isdigit() or int(n) <= 0:
        n = input("Veuillez saisir un entier positif : ")

    n = int(n)
    data = []
    empalement = input("Veuillez saisir là où vous voulez mettre les résultats : ")

    for i in range(n):
        ligne = input(f"Entrez 4 valeurs pour la ligne {i+1} séparées par espace : ").split()

        while len(ligne) != 4:
            ligne = input("Erreur ! Entrez exactement 4 valeurs : ").split()

        ligne = [float(x) for x in ligne]
        data.append(ligne)

else:

    fichier = input("Veuillez saisir l'emplacement : ")
    empalement = input("Veuillez saisir là où vous voulez mettre les résultats : ")

    try:
        """df = pd.read_excel(fichier)"""
        
        if fichier.endswith(".csv"):
            df = pd.read_csv(fichier)
        else:
            df = pd.read_excel(fichier)
        data = df.values.tolist()
        print(data)
    except Exception as e:
        print("Erreur :", e)


#1
chemin1 = os.path.join(empalement, "ventes.csv")  

with open(chemin1, "w") as f:  #
    f.write("ID, Prix, Qte, Remise\n")  
    for ligne in data:
        for i in ligne:
            if i != ligne[-1]:
                f.write(f"{i},")
            else:
                f.write(f"{i}")
        f.write("\n")

#2
CA = [ligne[1] * ligne[2] for ligne in data]

#3
CA_net = [(ligne[1] * ligne[2]) * (1 - (ligne[3] / 100)) for ligne in data]

#4 
TVA = [x * 0.20 for x in CA_net]

#5
CA_total = sum(CA_net)

#6
max_index = CA_net.index(max(CA_net))
id_max = data[max_index][0]
print("L'ID du produit ayant le meilleur chiffre d'affaire est :", id_max)  

#7
chemin2 = os.path.join(empalement, "resultat_final.csv")  

with open(chemin2, "w") as f:  
    f.write("ID, Prix, Qte, Remise, CA_Net, TVA\n")  
    
    for ligne in data:
        prix = ligne[1]
        qte = ligne[2]
        remise = ligne[3]
        
        ca_net = prix * qte * (1 - remise/100)
        tva = ca_net * 0.2
        f.write(f"{ligne[0]},{prix},{qte},{remise},{ca_net},{tva}\n")  



import matplotlib.pyplot as plt  

# Graphique CA_net par produit
ids = [ligne[0] for ligne in data]

plt.figure()
plt.bar(ids, CA_net)
plt.xlabel("ID Produit")
plt.ylabel("Chiffre d'affaire net")
plt.title("CA par produit")
plt.show()







    
    





