import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Charger le dataset
df = pd.read_csv('../data/raw/retail_customers_COMPLETE_CATEGORICAL.csv')

# Infos de base
print("Shape :", df.shape)
print("\n")
print(df.info())