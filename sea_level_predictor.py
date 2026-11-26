import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Lire les données
    df = pd.read_csv('epa-sea-level.csv')

    # Nuage de points
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.scatter(df['Year'], df['CSIRO Adjusted Sea Level'])

    # Première droite de régression (toutes les données), jusqu'en 2050
    res = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    years_all = pd.Series(range(df['Year'].min(), 2051))
    ax.plot(years_all, res.intercept + res.slope * years_all, 'r')

    # Deuxième droite de régression (à partir de 2000), jusqu'en 2050
    df_recent = df[df['Year'] >= 2000]
    res_recent = linregress(
        df_recent['Year'], df_recent['CSIRO Adjusted Sea Level']
    )
    years_recent = pd.Series(range(2000, 2051))
    ax.plot(
        years_recent,
        res_recent.intercept + res_recent.slope * years_recent,
        'green'
    )

    # Étiquettes et titre
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.set_title('Rise in Sea Level')

    # Ne pas modifier
    plt.savefig('sea_level_plot.png')
    return plt.gca()