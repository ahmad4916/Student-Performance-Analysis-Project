import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create directories for results if they don't exist
os.makedirs('results/plots', exist_ok=True)

def run_analysis():
    # 1. Data Acquisition
    df = pd.read_csv('student_scores.csv')
    print("--- Original Data ---")
    print(df)

    # 2. Data Cleaning
    # Standardizing names (capitalizing first letter)
    df['Name'] = df['Name'].str.capitalize()
    
    # Checking for missing values (none expected here but good practice)
    if df.isnull().values.any():
        df = df.fillna(df.mean(numeric_only=True))

    print("\n--- Cleaned Data ---")
    print(df)

    # 3. Data Analysis
    # Adding Total and Average columns
    df['Total'] = df['Math'] + df['Science'] + df['English']
    df['Average'] = df['Total'] / 3

    # Descriptive Statistics
    stats = df.describe()
    print("\n--- Descriptive Statistics ---")
    print(stats)
    stats.to_csv('results/descriptive_statistics.csv')

    # 4. Data Visualization
    sns.set_theme(style="whitegrid")

    # Plot 1: Subject-wise scores for each student
    df_melted = df.melt(id_vars='Name', value_vars=['Math', 'Science', 'English'], 
                        var_name='Subject', value_name='Score')
    
    plt.figure(figsize=(12, 6))
    sns.barplot(data=df_melted, x='Name', y='Score', hue='Subject')
    plt.title('Subject-wise Performance Comparison')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('results/plots/subject_comparison.png')
    plt.close()

    # Plot 2: Total Scores Distribution
    plt.figure(figsize=(10, 6))
    sns.barplot(data=df.sort_values('Total', ascending=False), x='Name', y='Total', palette='viridis')
    plt.title('Student Ranking by Total Score')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig('results/plots/total_ranking.png')
    plt.close()

    # Plot 3: Average Score Distribution (Pie Chart for Top 5)
    top_5 = df.nlargest(5, 'Average')
    plt.figure(figsize=(8, 8))
    plt.pie(top_5['Average'], labels=top_5['Name'], autopct='%1.1f%%', startangle=140, colors=sns.color_palette('pastel'))
    plt.title('Score Proportion of Top 5 Students')
    plt.savefig('results/plots/top_5_proportion.png')
    plt.close()

    print("\nAnalysis complete. Results and plots saved in 'results/' directory.")

if __name__ == "__main__":
    run_analysis()
