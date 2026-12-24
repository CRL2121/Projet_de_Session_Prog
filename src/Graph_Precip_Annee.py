# pour lire le CSV
import pandas as pd
# pour faire un graphique
import matplotlib.pyplot as plt
# pour faire des calculs sur les données
import numpy as np

##Rogers Pass 
##------------------------------------------------------------------------------
## Aller chercher les fichiers et les données nécessaires au graphique

# lire le fichier de données météorologiques
filename = 'data/raw/donnee_climat_Roger_pass.csv'
df = pd.read_csv(filename, delimiter=';', encoding='utf-8-sig')

source_indicators = ['Pluie tot. (mm)', 'Neige tot. (cm)']
indicators = ['Pluie tot. (mm)', 'Neige tot. (mm)']

# en Python, il faut absolument utiliser le point
# Remplacer les virgules par des points pour pouvoir convertir en float
df[source_indicators] = df[source_indicators].replace(',', '.', regex=True).astype(float)
df['Neige tot. (mm)'] = df['Neige tot. (cm)'] * 10

# pour les dates, on peut utiliser la colonne Date/Heure (en texte)
# Date/Heure (ex: 1965-01-03) -> en datetime
# Créer une colonne datetime à partir de la colonne Date/Heure
df['Date'] = pd.to_datetime(df['Date/Heure'])
# maintenant que nous disposons d'une colonne avec des dates
# on peut filtrer les données par dates
# date de début et date de fin
# ou pour analyser 1 année complète
start_date = '2022-10-15'
end_date = '2023-05-12'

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
print(f'Nombre de lignes pour {indicators} entre {start_date} et {end_date}: {num_rows}')

# Combien de lignes ont des valeurs manquantes pour l'indicateur choisi ?
# nombre de lignes avec des valeurs manquantes pour l'indicateur choisi
num_missing = df_filtered[indicators].isna().sum()
print(f'Nombre de lignes avec des valeurs manquantes pour {indicators} entre {start_date} et {end_date}: {num_missing}')

#Masque pour retirer les lignes avec des valeurs manquantes pour l'indicateur choisi
df_filtered = df_filtered.dropna(subset=indicators)

# total des valeurs de l'indicateur choisi sur la période filtrée
total_value = df_filtered[indicators].mean()
print(f'Total de {indicators} entre {start_date} et {end_date}: {total_value}')

# Affichons les deux séries dans un graphique journalier
plt.figure(figsize=(10, 6))

line_colors = {'Pluie tot. (mm)': "#46c4d4", 'Neige tot. (mm)': "#1c056d"}
for indicator in indicators:
    plt.plot(
        df_filtered['Date'],
        df_filtered[indicator],
        linestyle='-',
        color=line_colors[indicator],
        label=indicator,
    )

plt.title(f'Précipitations à la station de Rogers Pass (1302 mètres) entre {start_date} et {end_date}')
plt.xlabel('Date')
plt.xticks(rotation=45)
plt.subplots_adjust(bottom=0.2, left=0.07)
plt.ylabel('Précipitation (mm)')
plt.legend()
plt.grid(linestyle='--', alpha=0.5)
plt.savefig('Graphique_Precip_Rogers_Pass.png')

#-----------------------------------------------------------------------------------------
# Affichons des résultats

# faire un graphique de l'indicateur choisi sur la période filtrée
plt.figure(figsize=(10, 6))

# en X on met la date
# en Y on met l'indicateur choisi

line_colors = {'Pluie tot. (mm)': "#46c4d4", 'Neige tot. (mm)': "#1c056d"}
for indicator in indicators:
    plt.plot(
        df_filtered['Date'],
        df_filtered[indicator],
        linestyle='-',
        color=line_colors[indicator],
        label=indicator,
    )

plt.title(f'Précipitations à la station de Rogers Pass (1302 mètres) entre {start_date} et {end_date}')
plt.xlabel('Date')
# rotation des dates pour mieux les voir
plt.xticks(rotation=45)
# ajouter un peu d'espace en bas et à gauche
plt.subplots_adjust(bottom=0.2, left=0.07)

plt.ylabel('Précipitation (mm)')
plt.legend()

# afficher le graphique
# ajouter une grille pour mieux visualiser les valeurs
# mais en pointillés pour ne pas gêner la lecture des valeurs
plt.grid(linestyle='--', alpha=0.5)

plt.savefig('Graphique_Precip_Rogers_Pass_2022_2023.png')   


##Fidelity
##------------------------------------------------------------------------------
## Aller chercher les fichiers et les données nécessaires au graphique

# lire le fichier de données météorologiques
filename = 'data/raw/donnees_climat_Fidelity.csv'
df = pd.read_csv(filename, delimiter=';', encoding='utf-8-sig')

source_indicators = ['Pluie tot. (mm)', 'Neige tot. (cm)']
indicators = ['Pluie tot. (mm)', 'Neige tot. (mm)']

# en Python, il faut absolument utiliser le point
# Remplacer les virgules par des points pour pouvoir convertir en float
df[source_indicators] = df[source_indicators].replace(',', '.', regex=True).astype(float)
df['Neige tot. (mm)'] = df['Neige tot. (cm)'] * 10

# pour les dates, on peut utiliser la colonne Date/Heure (en texte)
# Date/Heure (ex: 1965-01-03) -> en datetime
# Créer une colonne datetime à partir de la colonne Date/Heure
df['Date'] = pd.to_datetime(df['Date/Heure'])
# maintenant que nous disposons d'une colonne avec des dates
# on peut filtrer les données par dates
# date de début et date de fin
# ou pour analyser 1 année complète
start_date = '2022-10-15'
end_date = '2023-05-12'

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
print(f'Nombre de lignes pour {indicators} entre {start_date} et {end_date}: {num_rows}')

# Combien de lignes ont des valeurs manquantes pour l'indicateur choisi ?
# nombre de lignes avec des valeurs manquantes pour l'indicateur choisi
num_missing = df_filtered[indicators].isna().sum()
print(f'Nombre de lignes avec des valeurs manquantes pour {indicators} entre {start_date} et {end_date}: {num_missing}')

#Masque pour retirer les lignes avec des valeurs manquantes pour l'indicateur choisi
df_filtered = df_filtered.dropna(subset=indicators)

# total des valeurs de l'indicateur choisi sur la période filtrée
total_value = df_filtered[indicators].mean()
print(f'Total de {indicators} entre {start_date} et {end_date}: {total_value}')

# Affichons les deux séries dans un graphique journalier
plt.figure(figsize=(10, 6))

line_colors = {'Pluie tot. (mm)': "#46c4d4", 'Neige tot. (mm)': "#1c056d"}
for indicator in indicators:
    plt.plot(
        df_filtered['Date'],
        df_filtered[indicator],
        linestyle='-',
        color=line_colors[indicator],
        label=indicator,
    )

plt.title(f'Précipitations à la station de Fidelity (1880 mètres) entre {start_date} et {end_date}')
plt.xlabel('Date')
plt.xticks(rotation=45)
plt.subplots_adjust(bottom=0.2, left=0.07)
plt.ylabel('Précipitation (mm)')
plt.legend()
plt.grid(linestyle='--', alpha=0.5)
plt.savefig('Graphique_Precip_Fidelity_2022_2023.png')

#-----------------------------------------------------------------------------------------
# Affichons des résultats

# faire un graphique de l'indicateur choisi sur la période filtrée
plt.figure(figsize=(10, 6))

# en X on met la date
# en Y on met l'indicateur choisi

line_colors = {'Pluie tot. (mm)': "#46c4d4", 'Neige tot. (mm)': "#1c056d"}
for indicator in indicators:
    plt.plot(
        df_filtered['Date'],
        df_filtered[indicator],
        linestyle='-',
        color=line_colors[indicator],
        label=indicator,
    )

plt.title(f'Précipitations à la station de Fidelity (1880 mètres) entre {start_date} et {end_date}')
plt.xlabel('Date')
# rotation des dates pour mieux les voir
plt.xticks(rotation=45)
# ajouter un peu d'espace en bas et à gauche
plt.subplots_adjust(bottom=0.2, left=0.07)

plt.ylabel('Précipitation (mm)')
plt.legend()

# afficher le graphique
# ajouter une grille pour mieux visualiser les valeurs
# mais en pointillés pour ne pas gêner la lecture des valeurs
plt.grid(linestyle='--', alpha=0.5)

plt.savefig('Graphique_Precip_Fidelity.png') 