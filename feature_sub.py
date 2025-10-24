import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv("synthetic_combined_1750.csv")

print(df["snooze_count"].value_counts(normalize=True).round(3) * 100)
selected = ["ID", "Sleep_duration", "Sleep_efficiency", "Bed_hour", "Wake_hour", "Bed_sin",
            "Bed_cos", "Wake_sin", "Wake_cos", "Awakenings", "snooze_count", "alarm_success",
            "alarm_strength", "Irregular_count"]

