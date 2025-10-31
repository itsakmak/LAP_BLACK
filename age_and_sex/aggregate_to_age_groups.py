import pandas as pd
import rioxarray as rxr
import zipfile
from pathlib import Path

'''
Group Desctiption
---------------------
Group              | Age Range
Infants & children | 0–14
Young adults       | 15–29
Middle-aged adults | 30–49
Mature adults      | 50–64
Seniors            | 65+
--------------------
'''

sex_groups = ['m', 'f', 't']

# Example structure
data = {
    'Age': [0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70, 75, 80, 85, 90],
    'Population_2000': [...],
    'Population_2025': [...]
}
df = pd.DataFrame(data)

# Define bins and labels
bins = [0, 14, 24, 64, 120]
labels = ['Children (0–14)', 'Youth (15–24)', 'Adults (25–64)', 'Seniors (65+)']

# Assign groups
df['Age_Group'] = pd.cut(df['Age'], bins=bins, labels=labels, right=True)

# Aggregate
agg_df = df.groupby('Age_Group')[['Population_2000', 'Population_2025']].sum().reset_index()

zip_path = "path/to/your_rasters.zip"
extract_dir = Path("temp_rasters")


