# pour lire le CSV
import pandas as pd
# pour faire un graphique
import matplotlib.pyplot as plt
# pour faire des calculs sur les données
import numpy as np

##------------------------------------------------------------------------------
## Aller chercher les fichiers et les données nécessaires au graphique

# lire le fichier de données météorologiques
filename = 'data/raw/donnee_climat_Roger_pass.csv'
df = pd.read_csv(filename, delimiter=';')

indicator = 'Temp moy.(°C)'

# en Python, il faut absolument utiliser le point
# Remplacer les virgules par des points pour pouvoir convertir en float
df[indicator] = df[indicator].str.replace(',', '.').astype(float)

# Choisir une colonne du CSV qui sera utilisée en Y pour faire le graphique
indicator = 'Précip. tot. (mm)'

# pour les dates, on peut utiliser la colonne Date/Heure (en texte)
# Date/Heure (ex: 1965-01-03) -> en datetime
# Créer une colonne datetime à partir de la colonne Date/Heure
df['Date'] = pd.to_datetime(df['Date/Heure'])
# maintenant que nous disposons d'une colonne avec des dates
# on peut filtrer les données par dates
# date de début et date de fin
# ou pour analyser 1 année complète
start_date = '2025-10-01'
end_date = '2026-05-31'

# On conserve les lignes du tableau qui sont dans l'intervalle de dates
mask = (df['Date'] >= start_date) & (df['Date'] <= end_date)
# on peut maintenant filtrer le tableau avec le masque
df_filtered = df.loc[mask]
# df_filtered contient maintenant uniquement les lignes du tableau original qui sont dans l'intervalle de dates choisi

##-----------------------------------------------------------------------------------------
# Faisons des analyses

# estimer le nombre de lignes du tableau filtré pour l'indicateur choisi

# Combien de lignes je dispose dans le tableau filtré ?
# nombre de lignes du tableau filtré
num_rows = df_filtered.shape[0]
print(f'Nombre de lignes pour {indicator} entre {start_date} et {end_date}: {num_rows}')

# Combien de lignes ont des valeurs manquantes pour l'indicateur choisi ?
# nombre de lignes avec des valeurs manquantes pour l'indicateur choisi
num_missing = df_filtered[indicator].isna().sum()
print(f'Nombre de lignes avec des valeurs manquantes pour {indicator} entre {start_date} et {end_date}: {num_missing}')

# Combien représente la somme des valeurs de l'indicateur choisi sur la période filtrée ? (par mois ou par année, total de Y sur la periode etudié)
# Ex: si précipitation journalière -> somme des précipitations journalières sur la période filtrée


#Masque pour retirer les lignes avec des valeurs manquantes pour l'indicateur choisi
mask_no_missing = df_filtered[indicator].notna()
df_filtered = df_filtered.loc[mask_no_missing]

# total des valeurs de l'indicateur choisi sur la période filtrée
total_value = df_filtered[indicator].mean()
print(f'Total de {indicator} entre {start_date} et {end_date}: {total_value}')                                              


# Affichons des résultats

# faire un graphique de l'indicateur choisi sur la période filtrée
plt.figure(figsize=(10, 6))

# en X on met la date
# en Y on met l'indicateur choisi

# couleur bleu plus clair 
line_color = '#1f77b4'  

plt.plot(df_filtered['Date'], df_filtered[indicator], marker='o', linestyle='-', color=line_color)

plt.title(f'{indicator} entre {start_date} et {end_date}')
plt.xlabel('Date')
# rotation des dates pour mieux les voir
plt.xticks(rotation=45)
# ajouter un peu d'espace en bas et à gauche
plt.subplots_adjust(bottom=0.2, left=0.07)

plt.ylabel(indicator)

# afficher le graphique
# ajouter une grille pour mieux visualiser les valeurs
# mais en pointillés pour ne pas gêner la lecture des valeurs
plt.grid(linestyle='--', alpha=0.5)

plt.savefig('graphique_journalier.png')   


# Si j'ai des données pour plusieurs mois
# je peux regarder le cumul de l'indicateur chaque mois sur la période filtrée

# faire un graphique du cumul de l'indicateur chaque mois sur la période filtrée
# pour cela, on peut utiliser la fonction resample de pandas
# on va resampler par mois (MS) et sommer les valeurs de l'indicateur
# on attribut le cumul mensuel à la première date du mois (ex: 1985-01-01 pour le mois de janvier 1985)
df_monthly = df_filtered.resample('MS', on='Date')[indicator].sum()

# calcul la tendance de cette série
# cela pourra nous dire si l'indicateur augmente ou diminue au fil du temps
# on peut calculer la pente de la droite de tendance avec numpy.polyfit
# pour cela, on va utiliser les index de la série comme X et les valeurs comme Y
x = np.arange(len(df_monthly))
y = df_monthly.values

# on calcule la pente et l'ordonnée à l'origine de la droite de tendance
slope, intercept = np.polyfit(x, y, 1)
# on calcule les valeurs de la droite de tendance
trend = slope * x + intercept

# faisons un graphique du cumul de l'indicateur chaque mois sur la période filtrée
plt.figure(figsize=(10, 6))
plt.plot(df_monthly.index, df_monthly.values, marker='o', linestyle='-', color='#1f77b4')
plt.plot(df_monthly.index, trend, linestyle='--', color='orange', label='Tendance')
plt.legend()
plt.title(f'Cumul mensuel de {indicator} entre {start_date} et {end_date}')
plt.xlabel('Date')
plt.xticks(rotation=45)
plt.ylabel(f'Cumul mensuel de {indicator}')
plt.grid(linestyle='--', alpha=0.5)
plt.savefig('graphique_mensuel.png')

