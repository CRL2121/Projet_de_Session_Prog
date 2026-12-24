# pour lire le CSV
import pandas as pd
# pour faire un graphique
import matplotlib.pyplot as plt
# pour faire des calculs sur les données
import numpy as np

##------------------------------------------------------------------------------

# lire le fichier des observations d'avalanches
filename = 'data/raw/avalanche_observation_PNG.csv'
df = pd.read_csv(filename, delimiter=';', encoding='utf-8-sig')

# ObservationDate contient la date et l'heure. On conserve seulement la date
# afin de comptabiliser toutes les observations du même jour ensemble.
df['Date'] = pd.to_datetime(
    df['ObservationDate'].astype(str).str.slice(0, 10),
    format='%Y-%m-%d',
    errors='coerce',
)

# Filtrer les données pour la période choisie
start_date = '2022-10-15'
end_date = '2023-05-12'
df_filtered = df[
    (df['Date'] >= pd.Timestamp(start_date))
    & (df['Date'] <= pd.Timestamp(end_date))
]

# Une ligne représente une avalanche observee. value_counts() compte donc
# le nombre de lignes pour chaque date identique.
daily_counts = df_filtered.dropna(subset=['Date']).groupby('Date').size()

plt.figure(figsize=(12, 6))
plt.bar(daily_counts.index, daily_counts.values, width=1.0)

# Calculer une tendance lineaire a partir du nombre de jours ecoules depuis
# la premiere date presente dans les donnees.
x = (daily_counts.index - daily_counts.index.min()).days.to_numpy()
y = daily_counts.values
slope, intercept = np.polyfit(x, y, 1)
trend = slope * x + intercept
annual_trend = slope * 365.25

plt.plot(
    daily_counts.index,
    trend,
    color='red',
    linewidth=2,
    label=(
        f'Tendance linéaire (pente journalière : {slope:+.5f}, '
        f'annuelle : {annual_trend:+.2f})'
    ),
)

plt.title("Nombre d'avalanches observées par jour dans le Parc National des Glaciers pour la saison 2022-2023")
plt.xlabel('Date')
plt.ylabel("Nombre d'avalanches observées")
plt.xticks(rotation=45)
plt.subplots_adjust(bottom=0.2, left=0.08)
plt.grid(axis='y', linestyle='--', alpha=0.5)
plt.legend()
plt.ylim(bottom=0)

plt.savefig('Graphique_Avalanches_par_jour_2022-2023.png', bbox_inches='tight')

