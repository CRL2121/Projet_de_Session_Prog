# pour lire le CSV
import pandas as pd
# pour faire un graphique
import matplotlib.pyplot as plt
# pour faire des calculs sur les données
import matplotlib.dates as mdates
import matplotlib.colors as mcolors
import numpy as np
from matplotlib.patches import Patch

##------------------------------------------------------------------------------
# lire le fichier des indices de danger
filename = 'data/raw/Indice_Danger_Fictif_rempli.csv'
df = pd.read_csv(filename, delimiter=';', encoding='utf-8-sig')

df['Date'] = pd.to_datetime(df['Date/Heure'], format='%Y-%m-%d', errors='coerce')
df = df.dropna(subset=['Date']).sort_values('Date')

# Filtrer les données pour la période choisie.
start_date = '2022-10-15'
end_date = '2023-05-12'
df_filtered = df[
    (df['Date'] >= pd.Timestamp(start_date))
    & (df['Date'] <= pd.Timestamp(end_date))
].copy()

bands = ['Indice_Danger_BTL', 'Indice_Danger_TL', 'Indice_Danger_ALP']
y_positions = {
    'Indice_Danger_BTL': 0,
    'Indice_Danger_TL': 0.18,
    'Indice_Danger_ALP': 0.36,
}
colors = {
    1: '#2ca02c',
    2: '#ffeb3b',
    3: '#ff9800',
    4: '#d62728',
    5: '#000000',
}

fig, ax = plt.subplots(figsize=(14, 5))

cmap = mcolors.ListedColormap([colors[value] for value in range(1, 6)])
boundaries = np.arange(0.5, 6.5, 1)
norm = mcolors.BoundaryNorm(boundaries, cmap.N)

for band in bands:
    band_values = pd.to_numeric(df_filtered[band], errors='coerce')
    valid = band_values.between(1, 5)
    ax.scatter(
        mdates.date2num(df_filtered.loc[valid, 'Date']),
        np.full(valid.sum(), y_positions[band]),
        c=band_values.loc[valid],
        cmap=cmap,
        norm=norm,
        marker='s',
        s=12,
        linewidths=0,
    )

ax.set_yticks(list(y_positions.values()))
ax.set_yticklabels(bands)
ax.set_xlabel('Date')
ax.set_ylabel('Altitude')
ax.set_title('Indice de danger quotidien selon altitude pour la saison 2022-2023 (données fictives)')
ax.xaxis.set_major_locator(mdates.AutoDateLocator())
ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
ax.set_xlim(pd.Timestamp(start_date), pd.Timestamp(end_date))
ax.set_ylim(-0.12, 0.48)
plt.xticks(rotation=45)
plt.grid(axis='x', linestyle='--', alpha=0.3)

legend_handles = [
    Patch(facecolor=colors[value], label=str(value))
    for value in range(1, 6)
]
ax.legend(
    handles=legend_handles,
    title='Indice',
    ncol=5,
    loc='upper center',
    bbox_to_anchor=(0.5, -0.25),
)
plt.subplots_adjust(bottom=0.25)
plt.savefig('Graphique_Indice_Danger_2022_2023_Fictif.png', bbox_inches='tight')

#---------------------------------------------
# Quelques statistiques sur les indices de danger
# Compter les jours dans chaque catégorie d'indice (1 à 5) pour chaque altitude.
stats = {}
for band in bands:
    band_values = pd.to_numeric(df_filtered[band], errors='coerce')
    valid_data = df_filtered.loc[
        band_values.between(1, 5), ['Date', band]
    ].copy()
    valid_data[band] = pd.to_numeric(valid_data[band], errors='coerce')

    # Une même date ne doit pas être comptée plusieurs fois dans une catégorie.
    valid_data = valid_data.drop_duplicates(subset=['Date', band])
    counts = (
        valid_data[band]
        .value_counts()
        .reindex([1, 2, 3, 4, 5], fill_value=0)
        .astype(int)
    )
    stats[band] = counts

print("Nombre de jours dans chaque catégorie d'indice de danger pour chaque altitude :")
for band, counts in stats.items():
    category_counts = ", ".join(
        f"{category} : {counts.loc[category]} jours"
        for category in range(1, 6)
    )
    print(f"{band}: {category_counts}")
    