import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set a stylish seaborn theme
sns.set_theme(style="whitegrid")

# Load the dataset from the CSV file
try:
    df = pd.read_csv("heart.csv")
    print("Dataset loaded successfully.")
except FileNotFoundError:
    print("The file 'heart.csv' was not found. Please make sure it is in the same directory.")
    exit()

# Create a more visually appealing plot
plt.figure(figsize=(10, 6))

# Use a seaborn countplot to visualize the relationship between ChestPainType and HeartDisease
ax = sns.countplot(
    data=df,
    x='ChestPainType',
    hue='HeartDisease',
    palette='viridis' # Choose a modern color palette
)

# Add informative labels and title
plt.title('Distribution of Chest Pain Types by Heart Disease', fontsize=16)
plt.xlabel('Chest Pain Type', fontsize=12)
plt.ylabel('Count', fontsize=12)

# Customize the legend for clarity
plt.legend(title='Heart Disease', labels=['No Heart Disease', 'Heart Disease'])

# Add counts on top of the bars for detailed information
for p in ax.patches:
    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='center', fontsize=10, color='black', xytext=(0, 5),
                textcoords='offset points')

# Save the plot to a file
plt.tight_layout()
plt.savefig('chest_pain_analysis.png', dpi=300)

print("\nSaved plot 'chest_pain_analysis.png' to your folder.")

# A second, more insightful plot
plt.figure(figsize=(10, 6))
sns.boxplot(
    data=df,
    x='HeartDisease',
    y='Cholesterol',
    palette='Set2'
)
plt.title('Cholesterol Levels by Heart Disease Status', fontsize=16)
plt.xlabel('Heart Disease (0=No, 1=Yes)', fontsize=12)
plt.ylabel('Cholesterol', fontsize=12)
plt.xticks(ticks=[0, 1], labels=['No Disease', 'Disease'])
plt.tight_layout()
plt.savefig('cholesterol_boxplot.png', dpi=300)

print("\nSaved plot 'cholesterol_boxplot.png' to your folder.")