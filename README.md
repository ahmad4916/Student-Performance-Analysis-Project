# Student Performance Analysis Project

A comprehensive data analysis project utilizing Python to analyze student performance in exams.

## Project Overview
This project automates the process of:
1. **Acquiring** data from CSV.
2. **Cleaning** and standardizing student records.
3. **Analyzing** performance across Mathematics, Science, and English.
4. **Visualizing** results through various plots.

## Project Structure
- `analysis.py`: Main Python script for data processing and visualization.
- `student_scores.csv`: The dataset containing student exam scores.
- `requirements.txt`: List of Python dependencies.
- `results/`: Directory containing generated statistics and plots.
- `REPORT.md`: Comprehensive project report.

## How to Run
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the analysis:
   ```bash
   python analysis.py
   ```

## Results
The script generates several visualizations in the `results/plots/` directory:
- `subject_comparison.png`: Comparison of scores for each subject.
- `total_ranking.png`: Ranking of students by total score.
- `top_5_proportion.png`: Proportional performance of top students.
