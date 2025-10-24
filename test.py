from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import pandas as pd

df = pd.read_csv("synthetic_combined2_1750.csv")

pca_features = ["Sleep_efficiency", "REM_sleep_percentage", "Deep_sleep_percentage",
            "Light_sleep_percentage", "Awakenings", "Exercise_frequency",
                "Bed_sin", "Bed_cos", "Wake_sin", "Wake_cos"]
scaler = StandardScaler()
X = scaler.fit_transform(df[pca_features].dropna())

pca = PCA()
pca.fit(X)

# 3. 설명 분산 비율 확인
print(pca.explained_variance_ratio_)

import numpy as np
import matplotlib.pyplot as plt

plt.plot(np.cumsum(pca.explained_variance_ratio_))
plt.xlabel('Number of Components')
plt.ylabel('Cumulative Explained Variance')
plt.grid(True)
plt.show()