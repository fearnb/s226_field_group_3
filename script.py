import pandas as pd
import plotly.express as px
import scipy.stats as stats
import numpy as np 

# Histograms showing the distribution of pH, % Cover, and Plant Count values
def show_histograms(df):
    fig1 = px.histogram(df, x="pH", title="Distribution of pH Values")
    fig2 = px.histogram(df, x="% Cover", title="Distribution of % Cover Values")
    fig1.show()
    fig2.show()

# Scatter plots showing the relationship between pH and Plant Count, and pH and % Cover
def show_scatter_plots(df):
    fig = px.scatter(df, x="pH", y="% Cover", title="% Cover vs pH", trendline="ols")
    fig.show()

# Spearman Rank Correlation between pH and % Cover
def calc_correlation_stats(df):
    res = stats.spearmanr(df["pH"], df["% Cover"])
    print("Spearman Correlation between pH and % Cover:", res.correlation)
    print("p-value:", res.pvalue)

def calc_desc_stats(df):
    print("pH Mean:", df["pH"].mean())
    print("pH Standard Deviation:", df["pH"].std())
    print("% Cover Mean:", df["% Cover"].mean())
    print("% Cover Standard Deviation:", df["% Cover"].std())
    print("Plant Count Mean:", df["Plant Count"].mean())
    print("Plant Count Standard Deviation:", df["Plant Count"].std())

if __name__ == "__main__":
    df = pd.read_csv("data/group_3.csv")
    show_histograms(df)
    show_scatter_plots(df)
    calc_desc_stats(df)
    calc_correlation_stats(df)

    # fig=px.line(df, x="Quadrat", y="pH", title="pH by Quadrat")

    # fig = px.box(df, x="Land Type", y="pH", title="pH by Land Type")
    # fig.show()


# Graveyard code below - not currently being used, but may be useful for future reference
    # grassland_df = pd.read_csv("data/NVC_6-10Apr_1.csv")
    # heathland_df = pd.read_csv("data/NVC_6-10Apr_2.csv")

    # astype below is needed so Domin scale is interpreted as categorical
    # grassland_df["Quadrat"] = grassland_df["Quadrat"].astype(str)
    # heathland_df["Quadrat"] = heathland_df["Quadrat"].astype(str)

    
    # fig = px.bar(df_1, x="Species", y="Cover", color="Quadrat", title="Grassland")
    
    # fig.show()

    # fig = px.bar(df_2, x="Species", y="Cover", color="Quadrat", title="Heathland")
    # fig.show()

     # fig = px.box(df, x="Land Type", y="% Cover", title="% Cover by Land Type")