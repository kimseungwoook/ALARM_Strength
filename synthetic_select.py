import numpy as np
import pandas as pd

df = pd.read_csv("synthetic_combined2_1750.csv")

selected_cols = ["ID", "Bed_sin", "Bed_cos", "Wake_sin", "Wake_cos",
                 "Sleep_duration", "Awakenings", "alarm_strength",
                 "alarm_success", "snooze_count"
                 ]

new_df = df[selected_cols].copy()

new_df.to_csv("selected_features1750.csv", index=False)