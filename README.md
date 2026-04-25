# 📊 Automatisation des Ventes

## 🧾 Description

Ce projet Python permet d’automatiser le traitement des données de ventes :

* Saisie manuelle ou importation depuis un fichier (Excel / CSV)
* Calcul du chiffre d’affaires brut et net
* Calcul de la TVA
* Identification du produit le plus rentable
* Génération de fichiers CSV de résultats
* Visualisation graphique du chiffre d’affaires par produit

---

## ⚙️ Fonctionnalités

* 📥 Lecture de données :

  * Saisie manuelle
  * Import depuis fichier `.xlsx` ou `.csv`

* 🧮 Calculs automatiques :

  * Chiffre d’affaires brut (CA)
  * Chiffre d’affaires net (après remise)
  * TVA (20%)
  * CA total

* 📁 Export :

  * `ventes.csv`
  * `resultat_final.csv`

* 📊 Visualisation :

  * Graphique du CA net par produit avec Matplotlib

---

## 🛠️ Technologies utilisées

* Python 3
* pandas
* matplotlib
* os

---

## 📦 Installation

1. Cloner le projet :

```bash
git clone <lien_git> -------------------------------------------------------------
cd <Automatisation des ventes>   
```

2. Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## ▶️ Utilisation

Lancer le programme :

```bash
python Automatisation_des_Ventes.py
```

Puis choisir :

* `T` → saisir les données manuellement
* `F` → charger un fichier Excel ou CSV

---

## 📂 Format des données attendues

Chaque ligne doit contenir :

```
ID  Prix  Quantité  Remise(%)
```

Exemple :

```
101  15.0  3  10
102  25.0  2  5
```

---

## 📈 Résultats générés

* Fichier des données initiales : `ventes.csv`
* Fichier des résultats complets : `resultat_final.csv`
* Affichage du produit avec le meilleur CA
* Graphique du chiffre d’affaires

---

## ⚠️ Remarques

* Assurez-vous que les chemins fournis sont valides
* Les fichiers Excel doivent être bien formatés
* Installer les bibliothèques avant exécution

---

## 👨‍💻 Auteur

 * Hmem Fatma
 * Hassin Thamer
 * Jridi Moahmed Zakaria

---
