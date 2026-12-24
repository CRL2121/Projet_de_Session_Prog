import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


START_DATE = pd.Timestamp('1965-11-15')
END_DATE = pd.Timestamp('2023-05-12')


# Indice de danger fictif
indice_df = pd.read_csv(
    'data/raw/Indice_Danger_Fictif_rempli.csv',
    delimiter=';',
    encoding='utf-8-sig',
)
indice_df['Date'] = pd.to_datetime(
    indice_df['Date/Heure'],
    format='%Y-%m-%d',
    errors='coerce',
)
indice_df = indice_df[
    indice_df['Date'].between(START_DATE, END_DATE)
].sort_values('Date')

# Precipitations Fidelity
precip_df = pd.read_csv(
    'data/raw/donnees_climat_Fidelity.csv',
    delimiter=';',
    encoding='utf-8-sig',
)
precip_df['Date'] = pd.to_datetime(
    precip_df['Date/Heure'],
    errors='coerce',
)
precip_columns = ['Pluie tot. (mm)', 'Neige tot. (cm)']
precip_df[precip_columns] = precip_df[precip_columns].replace(
    ',', '.', regex=True
).astype(float)
precip_df['Neige tot. (mm)'] = precip_df['Neige tot. (cm)'] * 10
precip_df = precip_df[
    precip_df['Date'].between(START_DATE, END_DATE)
].sort_values('Date')

# Temperatures Fidelity
temp_df = pd.read_csv(
    'data/raw/donnees_climat_Fidelity.csv',
    delimiter=';',
    encoding='utf-8-sig',
)
temp_df['Date'] = pd.to_datetime(
    temp_df['Date/Heure'],
    errors='coerce',
)
temp_columns = ['Temp max.(°C)', 'Temp min.(°C)']
temp_df[temp_columns] = temp_df[temp_columns].replace(
    ',', '.', regex=True
).astype(float)
temp_df = temp_df[
    temp_df['Date'].between(START_DATE, END_DATE)
].sort_values('Date')

# Avalanches
avalanche_df = pd.read_csv(
    'data/raw/avalanche_observation_PNG.csv',
    delimiter=';',
    encoding='utf-8-sig',
)
avalanche_df['Date'] = pd.to_datetime(
    avalanche_df['ObservationDate'].astype(str).str.slice(0, 10),
    format='%Y-%m-%d',
    errors='coerce',
)
avalanche_df = avalanche_df[
    avalanche_df['Date'].between(START_DATE, END_DATE)
]
daily_counts = avalanche_df.groupby('Date').size()

fig, axes = plt.subplots(
    4,
    1,
    figsize=(16, 14),
    sharex=True,
    constrained_layout=True,
)

# 1. Indice de danger
bands = ['Indice_Danger_BTL', 'Indice_Danger_TL', 'Indice_Danger_ALP']
band_positions = {'Indice_Danger_BTL': 0, 'Indice_Danger_TL': 1,
                  'Indice_Danger_ALP': 2}
danger_colors = {
    1: '#2ca02c',
    2: '#ffeb3b',
    3: '#ff9800',
    4: '#d62728',
    5: '#000000',
}
for band in bands:
    values = pd.to_numeric(indice_df[band], errors='coerce')
    valid = values.between(1, 5)
    axes[0].scatter(
        indice_df.loc[valid, 'Date'],
        np.full(valid.sum(), band_positions[band]),
        c=[danger_colors[int(value)] for value in values.loc[valid]],
        marker='s',
        s=8,
        linewidths=0,
    )
axes[0].set_yticks([0, 1, 2])
axes[0].set_yticklabels(['BTL', 'TL', 'ALP'])
axes[0].set_title('Graphique_Indice_Danger_fictif')
axes[0].grid(axis='x', linestyle='--', alpha=0.3)

# 2. Precipitations Fidelity
axes[1].plot(
    precip_df['Date'],
    precip_df['Pluie tot. (mm)'],
    color='#46c4d4',
    linestyle='-',
    label='Pluie tot. (mm)',
)
axes[1].plot(
    precip_df['Date'],
    precip_df['Neige tot. (mm)'],
    color='#1c056d',
    linestyle='-',
    label='Neige tot. (mm)',
)
axes[1].set_title('Graphique_Precip_Fidelity')
axes[1].set_ylabel('Précipitation (mm)')
axes[1].legend(loc='upper right')
axes[1].grid(linestyle='--', alpha=0.5)

# 3. Temperatures Fidelity
axes[2].plot(
    temp_df['Date'],
    temp_df['Temp max.(°C)'],
    color='#d62728',
    linestyle='-',
    label='Temp max. (°C)',
)
axes[2].plot(
    temp_df['Date'],
    temp_df['Temp min.(°C)'],
    color='#1f77b4',
    linestyle='-',
    label='Temp min. (°C)',
)
axes[2].set_title('Graphique_Temps_Fidelity')
axes[2].set_ylabel('Température (°C)')
axes[2].legend(loc='upper right')
axes[2].grid(linestyle='--', alpha=0.5)

# 4. Avalanches
axes[3].bar(daily_counts.index, daily_counts.values, width=1.0)
x = (daily_counts.index - daily_counts.index.min()).days.to_numpy()
y = daily_counts.values
slope, intercept = np.polyfit(x, y, 1)
trend = slope * x + intercept
annual_trend = slope * 365.25
axes[3].plot(
    daily_counts.index,
    trend,
    color='red',
    linewidth=2,
    label=(
        f'Tendance linéaire (j : {slope:+.5f}, '
        f'an : {annual_trend:+.2f})'
    ),
)
axes[3].set_title('Graphique_Avalanches_par_jour')
axes[3].set_ylabel("Nombre d'avalanches")
axes[3].legend(loc='upper right')
axes[3].grid(axis='y', linestyle='--', alpha=0.5)
axes[3].set_ylim(bottom=0)

axes[3].set_xlabel('Date')
axes[3].xaxis.set_major_locator(mdates.AutoDateLocator())
axes[3].xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m-%d'))
plt.setp(axes[3].get_xticklabels(), rotation=45, ha='right')

for axis in axes:
    axis.set_xlim(START_DATE, END_DATE)

plt.savefig('Graphique_Figure_Complete.png', dpi=150)