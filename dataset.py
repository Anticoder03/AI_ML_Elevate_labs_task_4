import pandas as pd
import numpy as np
import os

np.random.seed(42)

rows = 500

data = {
    "Age": np.random.choice(
        [np.nan] + list(range(18, 70)),
        size=rows,
        p=[0.08] + [0.92 / 52] * 52
    ),

    "Workclass": np.random.choice(
        ["Private", "Self-emp", "Govt", "Unemployed", np.nan],
        size=rows,
        p=[0.55, 0.18, 0.15, 0.05, 0.07]
    ),

    "Education": np.random.choice(
        ["HS-grad", "Bachelors", "Masters", "PhD"],
        size=rows,
        p=[0.4, 0.35, 0.2, 0.05]
    ),

    "Education_Num": np.random.choice(
        [9, 13, 14, 16],
        size=rows,
        p=[0.4, 0.35, 0.2, 0.05]
    ),

    "Marital_Status": np.random.choice(
        ["Married", "Never-married", "Divorced", "Separated"],
        size=rows,
        p=[0.45, 0.35, 0.15, 0.05]
    ),

    "Occupation": np.random.choice(
        ["Tech", "Sales", "Manager", "Clerk", "Scientist"],
        size=rows
    ),

    "Hours_per_week": np.random.randint(20, 65, size=rows),

    "Income": np.random.choice(
        ["<=50K", ">50K"],
        size=rows,
        p=[0.65, 0.35]
    )
}

df = pd.DataFrame(data)

# Add realistic missing values
df.loc[df.sample(frac=0.06).index, "Hours_per_week"] = np.nan
df.loc[df.sample(frac=0.05).index, "Marital_Status"] = np.nan

# 🔹 AUTO SAVE
file_name = "adult_income_500.csv"
df.to_csv(file_name, index=False)

print(f"✅ Adult Income dataset saved at: {os.path.abspath(file_name)}")
