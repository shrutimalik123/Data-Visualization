import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

folder = r"C:\Users\Owner\Documents\Data-Visualization"
data_path = os.path.join(folder, "FuelDataEPA2012.xlsx")

# Load data
df = pd.read_excel(data_path)

# Set up academic styling
sns.set_theme(style="whitegrid", palette="muted")
plt.rcParams.update({'font.family': 'serif', 'font.size': 11})

# --- Figure 1: Grouped Bar Chart (replaces Stacked Bar) ---
# We melt the data to plot City and Hwy MPG together
df_melted = df.melt(id_vars=['Fuel', 'Drive'], value_vars=['City MPG', 'Hwy MPG'], 
                    var_name='MPG Type', value_name='MPG')

plt.figure(figsize=(8, 6))
sns.barplot(data=df_melted, x='Fuel', y='MPG', hue='MPG Type', errorbar=None)
plt.title("Average City vs Highway MPG by Fuel Type", fontsize=14, fontweight='bold')
plt.ylabel("Average MPG")
plt.xlabel("Fuel Type")
plt.legend(title="Efficiency Metric")
plt.tight_layout()
plt.savefig(os.path.join(folder, "chart1_bar.png"), dpi=300)
plt.close()

# --- Figure 2: Scatter Plot ---
plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='Hwy MPG', y='City MPG', hue='Fuel', style='Drive', s=80, alpha=0.8)
plt.title("Correlation between Highway and City MPG", fontsize=14, fontweight='bold')
plt.xlabel("Highway MPG")
plt.ylabel("City MPG")
plt.tight_layout()
plt.savefig(os.path.join(folder, "chart2_scatter.png"), dpi=300)
plt.close()

# --- Figure 3: Bubble Chart equivalent ---
# Group by Drive, Fuel, Veh Class
bubble_df = df.groupby(['Veh Class', 'Fuel']).agg(
    Avg_City_MPG=('City MPG', 'mean'),
    Sum_City_MPG=('City MPG', 'sum')
).reset_index()

plt.figure(figsize=(10, 6))
# Using a scatter plot as a bubble chart grid
bubble = sns.scatterplot(
    data=bubble_df, x='Fuel', y='Veh Class', 
    size='Sum_City_MPG', hue='Avg_City_MPG', 
    sizes=(100, 2000), alpha=0.8, palette="viridis"
)
plt.title("Fuel Efficiency by Vehicle Class and Fuel Type", fontsize=14, fontweight='bold')
plt.xlabel("Fuel Type")
plt.ylabel("Vehicle Class")
# Adjust legend
h, l = bubble.get_legend_handles_labels()
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', borderaxespad=0)
plt.tight_layout()
plt.savefig(os.path.join(folder, "chart3_bubble.png"), dpi=300)
plt.close()

# --- Figure 4: Histogram City MPG ---
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x='City MPG', bins=15, color='steelblue', kde=False)
plt.title("Distribution of City MPG", fontsize=14, fontweight='bold')
plt.xlabel("City MPG")
plt.ylabel("Count of Vehicles")
plt.tight_layout()
plt.savefig(os.path.join(folder, "chart4_hist_city.png"), dpi=300)
plt.close()

# --- Figure 5: Histogram Hwy MPG ---
plt.figure(figsize=(8, 5))
sns.histplot(data=df, x='Hwy MPG', bins=15, color='steelblue', kde=False)
plt.title("Distribution of Highway MPG", fontsize=14, fontweight='bold')
plt.xlabel("Highway MPG")
plt.ylabel("Count of Vehicles")
plt.tight_layout()
plt.savefig(os.path.join(folder, "chart5_hist_hwy.png"), dpi=300)
plt.close()

print("All 5 academic Python charts generated successfully.")
