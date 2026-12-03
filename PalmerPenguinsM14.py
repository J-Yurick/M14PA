# J. Andrew Yurick
# PalmerPenguinsM14.py
# December 3, 2026
# NumPy/Pandas/Matplotlib demonstration

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Sample Palmer Penguins data
species = ["Adelie", "Chinstrap", "Gentoo"]
counts = [151, 68, 123]

# -----------------------------------------
# Part 1: NumPy
# -----------------------------------------

# Create a NumPy array
penguin_counts = np.array(counts)

# Calculate the total
total = np.sum(penguin_counts)
print("Total penguins:", total)

# Calculate the average
average = np.mean(penguin_counts)
print("Average penguins:", average)

# -----------------------------------------
# Part 2: Pandas
# -----------------------------------------

# Create a Pandas DataFrame
penguin_data = pd.DataFrame({
    "Species": species,
    "Count": counts
})

# Display the DataFrame
print("\nPenguin Data")
print(penguin_data)

# Display the first two rows
print("\nFirst two rows:")
print(penguin_data.head(2))

# -----------------------------------------
# Part 3: Matplotlib
# -----------------------------------------

# Create a bar chart
plt.bar(species, counts)

# Add the chart title
plt.title("Palmer Penguins by Species")

# Label the horizontal axis
plt.xlabel("Species")

# Label the vertical axis
plt.ylabel("Penguin Count")

# Display the chart
plt.show()