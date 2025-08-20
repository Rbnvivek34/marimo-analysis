# Interactive Data Analysis with Marimo
# Author: Vivek R B
# Email: 22f2001699@ds.study.iitm.ac.in

import marimo as mo

# -------------------------------
# Cell 1: Data setup
# -------------------------------
# This cell defines the base dataset
# Other cells will depend on these variables
x_values = list(range(1, 101))
y_values = [i ** 2 for i in x_values]  # quadratic relationship

# -------------------------------
# Cell 2: Interactive slider
# -------------------------------
# This cell creates a slider to control the number of points shown
slider = mo.ui.slider(10, 100, label="Select number of points")

# -------------------------------
# Cell 3: Data filtering
# -------------------------------
# Dependent on slider value
# Shows first 'n' points dynamically
n = slider.value
filtered_x = x_values[:n]
filtered_y = y_values[:n]

# -------------------------------
# Cell 4: Dynamic Markdown output
# -------------------------------
# Documentation + dynamic feedback
mo.md(f"""
### 📊 Interactive Data Analysis

Currently showing **{n} points** out of 100.  
The relationship visualized here is **quadratic (y = x²)**.  

Green dots = data points shown: {"🟢" * (n // 5)}
""")

# -------------------------------
# Cell 5: Plotting (optional, depends on filtered_x, filtered_y)
# -------------------------------
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot(filtered_x, filtered_y, marker="o")
ax.set_title(f"Quadratic Growth: Showing {n} points")
ax.set_xlabel("X values")
ax.set_ylabel("Y = X²")

fig
