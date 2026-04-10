"""
Assignment 8: Seaborn Data Visualization
This script demonstrates the effects of diet and exercise on heart rate 
using a local CSV, and explores seaborn's built-in planets dataset.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import sys

class DataVisualizer:
    """
    A class designed to load, manipulate, and visualize datasets robustly using Seaborn.
    """
    
    def __init__(self, exercise_csv_path):
        """
        Initializes the DataVisualizer, sets aesthetic themes, and loads data.
        
        Attributes:
            exercise_csv_path (str): The file path to the exercise dataset.
            exercise_data (DataFrame): Pandas dataframe containing the gym data.
            planets_data (DataFrame): Pandas dataframe containing the planets data.
        """
        self.exercise_csv_path = exercise_csv_path
        
        # Set a clean, high-quality aesthetic theme for all plots (Extra Credit)
        sns.set_theme(style="whitegrid", palette="deep", font_scale=1.1)

        # Robustness: Error handling for local CSV loading
        try:
            self.exercise_data = pd.read_csv(self.exercise_csv_path)
            print("Successfully loaded Exercise Data.")
        except FileNotFoundError:
            print(f"CRITICAL ERROR: The file '{self.exercise_csv_path}' was not found. Please check the directory.")
            sys.exit(1)
        except Exception as e:
            print(f"An unexpected error occurred while loading CSV: {e}")
            sys.exit(1)

        # Robustness: Error handling for fetching seaborn built-in dataset
        try:
            self.planets_data = sns.load_dataset('planets')
            print("Successfully loaded Planets Data.")
        except Exception as e:
            print(f"CRITICAL ERROR: Failed to load built-in planets dataset. Check internet connection. Details: {e}")
            sys.exit(1)

    def plot_exercise_data(self):
        """
        Generates visualizations for the gym's exercise data.
        Includes a Heatmap of pulse values and a Categorical plot by diet and exercise.
        """
        print("Generating Exercise Data Visualizations...")
        
        # 1. Heatmap of the pulse data
        # Extracting only the numeric pulse columns for the heatmap
        pulse_cols = self.exercise_data[['1 min', '15 min', '30 min']]
        
        plt.figure(figsize=(8, 6))
        sns.heatmap(pulse_cols, annot=True, cmap="YlGnBu", fmt="d", 
                    cbar_kws={'label': 'Heart Rate (bpm)'}, linewidths=.5)
        plt.title("Heatmap of Pulse Data over Time Intervals", pad=15, fontweight='bold')
        plt.xlabel("Time Interval")
        plt.ylabel("Participant ID")
        plt.tight_layout()
        plt.show()

        # 2. Categorical plot of pulse values by diet and type of exercise
        # Data Manipulation: Melting the dataframe to make it suitable for catplot
        melted_df = self.exercise_data.melt(
            id_vars=['id', 'diet', 'kind'], 
            value_vars=['1 min', '15 min', '30 min'], 
            var_name='Time', 
            value_name='Pulse'
        )
        
        # Using a pointplot within catplot to show distributions cleanly
        g = sns.catplot(data=melted_df, x="kind", y="Pulse", hue="diet", 
                        kind="box", palette="Set2", height=6, aspect=1.2,
                        boxprops={'alpha': 0.8})
        g.fig.suptitle("Pulse Distribution by Exercise Type and Diet", y=1.03, fontweight='bold')
        g.set_axis_labels("Type of Exercise", "Pulse (Beats per Minute)")
        g.legend.set_title("Diet Type")
        plt.show()

    def plot_planets_data(self):
        """
        Generates 2 graphs for each of the three plot types:
        Relational, Distributional, and Categorical using the planets dataset.
        """
        print("Generating Planets Data Visualizations...")

        # --- RELATIONAL PLOTS ---
        # Plot 1: Scatterplot
        plt.figure(figsize=(9, 6))
        sns.scatterplot(data=self.planets_data, x="distance", y="mass", hue="method", 
                        alpha=0.75, s=60, edgecolor=None)
        plt.title("Relational 1: Exoplanet Mass vs Distance", fontweight='bold')
        plt.xlabel("Distance (Light Years)")
        plt.ylabel("Mass (Jupiter Masses)")
        plt.legend(title="Discovery Method", bbox_to_anchor=(1.05, 1), loc='upper left')
        plt.tight_layout()
        plt.show()

        # Plot 2: Lineplot
        plt.figure(figsize=(9, 6))
        sns.lineplot(data=self.planets_data, x="year", y="distance", errorbar=None, 
                     color="crimson", linewidth=2.5)
        plt.title("Relational 2: Average Distance of Discovered Planets Over Time", fontweight='bold')
        plt.xlabel("Discovery Year")
        plt.ylabel("Average Distance (Light Years)")
        plt.tight_layout()
        plt.show()

        # --- DISTRIBUTIONAL PLOTS ---
        # Plot 3: Histogram
        plt.figure(figsize=(9, 6))
        sns.histplot(data=self.planets_data, x="year", bins=25, kde=True, color="purple")
        plt.title("Distributional 1: Timeline of Exoplanet Discoveries", fontweight='bold')
        plt.xlabel("Year of Discovery")
        plt.ylabel("Number of Planets Discovered")
        plt.tight_layout()
        plt.show()

        # Plot 4: KDE Plot
        plt.figure(figsize=(9, 6))
        # Handling outliers by limiting the data shown to get a clean visual
        clean_distance = self.planets_data[self.planets_data['distance'] < 1000]
        sns.kdeplot(data=clean_distance, x="distance", fill=True, color="darkorange", alpha=0.5)
        plt.title("Distributional 2: Density Estimate of Planet Distances (<1000 LY)", fontweight='bold')
        plt.xlabel("Distance (Light Years)")
        plt.ylabel("Density")
        plt.tight_layout()
        plt.show()

        # --- CATEGORICAL PLOTS ---
        # Plot 5: Countplot
        plt.figure(figsize=(10, 6))
        order = self.planets_data['method'].value_counts().index
        sns.countplot(data=self.planets_data, y="method", palette="viridis", order=order)
        plt.title("Categorical 1: Count of Exoplanets by Discovery Method", fontweight='bold')
        plt.xlabel("Total Count")
        plt.ylabel("Discovery Method")
        plt.tight_layout()
        plt.show()

        # Plot 6: Boxplot
        plt.figure(figsize=(10, 6))
        sns.boxplot(data=self.planets_data, x="year", y="method", palette="pastel", whis=[5, 95])
        plt.title("Categorical 2: Discovery Years Segmented by Method", fontweight='bold')
        plt.xlabel("Year")
        plt.ylabel("Discovery Method")
        plt.tight_layout()
        plt.show()

if __name__ == "__main__":
    # Initialize the robust visualizer class
    viz = DataVisualizer("Exercise_Data.csv")
    
    # Execute the requested plots
    viz.plot_exercise_data()
    viz.plot_planets_data()
    
    print("All visualizations completed successfully.")