import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("population.csv", skiprows=4)

# Clean column names
data.columns = data.columns.str.strip()

# Select India
india = data[data.iloc[:,0] == 'India']

# Select year columns
years = india.iloc[:, 4:].T

# Rename column
years.columns = ['Population']

# Clean year labels
years.index = [str(i).split(' ')[0] for i in years.index]

# 🔥 IMPORTANT FIX (convert to numeric)
years['Population'] = pd.to_numeric(years['Population'], errors='coerce')

# Remove empty values
years = years.dropna()

# Plot
years.plot(kind='bar', figsize=(10,5))

plt.title("Population of India")
plt.xlabel("Year")
plt.ylabel("Population")
plt.show()