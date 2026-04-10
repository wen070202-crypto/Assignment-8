# Assignment 8: Seaborn Data Visualization

## 📌 Purpose
The purpose of this assignment is to perform advanced data visualization using Python and the `seaborn` library. By manipulating real-world data (`Exercise_Data.csv`) and built-in datasets (`planets`), this project aims to answer analytical questions, practice Python object-oriented fundamentals, and create compelling, high-aesthetic data visualizations.

---

## 🏗️ Class Design and Implementation
The core logic of this project is encapsulated within a custom Python class called `DataVisualizer` to ensure modularity, high readability, and adherence to DRY (Don't Repeat Yourself) principles.

### Class Attributes
* `self.exercise_csv_path`: A string representing the file path to the local `Exercise_Data.csv` file.
* `self.exercise_data`: A Pandas DataFrame that stores the parsed gym exercise data.
* `self.planets_data`: A Pandas DataFrame that stores the built-in astronomical `planets` dataset loaded directly via seaborn.

### Methods
* `__init__(self, exercise_csv_path)`: The constructor initializes the datasets, sets global aesthetic themes using `sns.set_theme()`, and features robust exception handling (e.g., `try-except` blocks) to prevent crashes if files are missing or the network is disconnected.
* `plot_exercise_data(self)`: Isolates numeric columns to plot a **Heatmap** tracking pulse data over time. It then dynamically manipulates the data using `pandas.melt()` to restructure the DataFrame and generates a **Categorical Boxplot** mapping pulse values by diet and exercise type.
* `plot_planets_data(self)`: Generates a comprehensive suite of 6 high-quality graphs representing Relational (Scatter, Line), Distributional (Histogram, KDE), and Categorical (Count, Box) plots with proper axis bounding and legend formatting.

### Limitations Added
1. **Data Melting Limitation**: Seaborn's `catplot` required categorical data in long-form. The original wide-form CSV (`1 min`, `15 min`, `30 min` as separate columns) limited proper plotting, so `pd.melt()` was explicitly implemented to overcome this.
2. **KDE Outlier Trimming**: In the distributional KDE plot for planet distances, extreme space outliers flattened the density curve. A data limitation (`distance < 1000`) was added to restrict the x-axis, making the visual significantly more readable.

---

## 📊 Analytical Conclusions

### Conclusion 1: Elementary School Explanation (Exercise Data)
> *"Hey kids! If we look at these colorful charts, we can learn a fun secret about our bodies. The charts show that when we do harder activities like 'running', our heart works out and beats much faster than when we are just 'resting'. Also, kids who eat a healthy 'low fat' diet have a steadier, healthier heart rate. So, eating your veggies and going out to play is the best way to keep your heart strong!"*

### Conclusion 2: Most Notable Graph (Planets Data)
> **The Categorical Count Plot ("Count of Exoplanets by Discovery Method")** is the graph that best demonstrates something notable about the dataset. It clearly illustrates that human space exploration relies almost entirely on just two methods: *"Radial Velocity"* and *"Transit"*. By placing the methods on the y-axis, the chart creates overwhelmingly long bars for these two techniques, visually highlighting our technological dependence on them compared to all other methods.

---

## 🤖 Generative AI Chat Log (Compliance)
*As per the assignment requirements, below is the log of generative AI usage used to help design the structure of this project:*

* **Prompt 1:** "How do I implement robust error handling when loading a pandas CSV and a seaborn dataset?"
  * **AI Response:** Suggested using `try-except FileNotFoundError` for pandas and generic `Exception` handling for `sns.load_dataset()` in case of internet failure, coupled with `sys.exit(1)`.
* **Prompt 2:** "What is the best way to format seaborn graphs for high quality/extra credit?"
  * **AI Response:** Suggested using `sns.set_theme(style="whitegrid", palette="deep")`, utilizing `plt.tight_layout()` to prevent label clipping, and moving the legend outside the plot using `bbox_to_anchor`.