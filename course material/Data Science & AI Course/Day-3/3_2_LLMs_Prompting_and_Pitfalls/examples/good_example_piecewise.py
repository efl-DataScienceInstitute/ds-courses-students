"""GOOD EXAMPLE (slide 6): the same task, built piece by piece.

    1. load the points from the CSV file
    2. compute the summary statistics
    3. compute the pass rate
    4. print a short report

Ask the LLM for ONE function at a time, read the answer,
test it with a tiny example and only then moved on. 
The prompt used for each function is written above it.
"""

import csv
import statistics

PASS_THRESHOLD = 50


# Prompt 1: "Write a Python function load_points(path) that reads a CSV
# file with the columns 'student' and 'points' and returns the points as
# a list of floats. Use only the csv module. Keep it short."
def load_points(path):
    """Return the points column of a CSV file as a list of floats."""
    with open(path, newline='', encoding='utf-8') as file:
        return [float(row['points']) for row in csv.DictReader(file)]


# Prompt 2: "Write a function summary(points) that returns a dict with
# count, mean, median, min and max of a list of numbers. Use the
# statistics module. No classes."
def summary(points):
    """Return basic descriptive statistics of a list of numbers."""
    return {
        'count': len(points),
        'mean': statistics.mean(points),
        'median': statistics.median(points),
        'min': min(points),
        'max': max(points),
    }


# Prompt 3: written by hand, it was faster than prompting.
def pass_rate(points, threshold=PASS_THRESHOLD):
    """Return the share of points >= threshold in percent."""
    passed = [p for p in points if p >= threshold]
    return len(passed) / len(points) * 100


# Quick checks with numbers we can compute in our head
assert summary([1, 2, 3])['mean'] == 2
assert pass_rate([40, 50, 60, 70]) == 75


if __name__ == '__main__':
    points = load_points('grades.csv')
    for name, value in summary(points).items():
        print(f'{name:>6}: {value:.1f}')
    print(f'passed: {pass_rate(points):.1f} %')
