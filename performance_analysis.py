import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def analyze():

    try:

        # Read CSV file
        df = pd.read_csv("student_performance.csv")

        print("\n--- Raw Data ---")
        print(df)

        # Statistical summary
        print("\n--- Statistical Summary ---")
        print(df.describe())

        # Convert to NumPy array
        scores = df[["Math", "Science", "English"]].to_numpy()

        # NumPy calculations
        mean_scores = np.mean(scores, axis=0)
        median_scores = np.median(scores, axis=0)
        std_scores = np.std(scores, axis=0)

        print("\n--- NumPy Analysis ---")
        print("Mean Scores:", mean_scores)
        print("Median Scores:", median_scores)
        print("Standard Deviation:", std_scores)

        # Top performers
        top_math = df.loc[df["Math"].idxmax(), "Name"]
        top_science = df.loc[df["Science"].idxmax(), "Name"]
        top_english = df.loc[df["English"].idxmax(), "Name"]

        print("\n--- Top Performers ---")
        print("Math:", top_math)
        print("Science:", top_science)
        print("English:", top_english)

        # GRAPH 1
        subjects = ["Math", "Science", "English"]

        plt.figure(figsize=(6,5))

        plt.bar(subjects, mean_scores)

        plt.title("Average Scores per Subject")
        plt.xlabel("Subjects")
        plt.ylabel("Average Scores")

        plt.show()

        # GRAPH 2
        df.plot(
            x="Name",
            y=["Math", "Science", "English"],
            kind="bar"
        )

        plt.title("Student Performance Comparison")
        plt.ylabel("Scores")

        plt.show()

    except FileNotFoundError:

        print("CSV file not found")

    except Exception as e:

        print("Error:", e)