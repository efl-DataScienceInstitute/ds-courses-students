"""BAD EXAMPLE (slide 5): result of ONE big prompt.

Prompt that was given to the LLM:

    "Write a Python program that analyses the grades of my students
     from a CSV file, computes all relevant statistics, creates plots
     and writes a report."

Run it with:  python bad_one_big_prompt.py --input grades.csv
"""

import argparse
import logging
import sys
from dataclasses import dataclass, field
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
)
logger = logging.getLogger('GradeAnalyzer')

DEFAULT_CONFIG = {
    'pass_threshold': 50,
    'outlier_z_score': 2.0,
    'remove_outliers': True,
    'grade_boundaries': {1: 90, 2: 80, 3: 65, 4: 50},
    'plot_style': 'ggplot',
    'figure_size': (10, 6),
    'histogram_bins': 10,
    'report_decimals': 2,
}


class GradeAnalysisError(Exception):
    """Raised when the grade analysis cannot be completed."""


@dataclass
class StatisticsResult:
    """Container for all computed statistics."""

    count: int = 0
    mean: float = 0.0
    median: float = 0.0
    std: float = 0.0
    minimum: float = 0.0
    maximum: float = 0.0
    pass_rate: float = 0.0
    quartiles: dict = field(default_factory=dict)
    grade_distribution: dict = field(default_factory=dict)


class DataLoader:
    """Loads and validates grade data from CSV files."""

    REQUIRED_COLUMNS = ['student', 'points']

    def __init__(self, path):
        self.path = Path(path)

    def load(self):
        if not self.path.exists():
            logger.warning('File %s not found, creating sample data',
                           self.path)
            self._create_sample_file()
        try:
            data = pd.read_csv(self.path)
        except pd.errors.ParserError as error:
            raise GradeAnalysisError(f'Could not parse file: {error}')
        self._validate(data)
        logger.info('Loaded %d rows from %s', len(data), self.path)
        return data

    def _validate(self, data):
        missing = [c for c in self.REQUIRED_COLUMNS if c not in data.columns]
        if missing:
            raise GradeAnalysisError(f'Missing columns: {missing}')
        data['points'] = pd.to_numeric(data['points'], errors='coerce')
        data.dropna(subset=['points'], inplace=True)

    def _create_sample_file(self):
        rng = np.random.default_rng(42)
        points = np.clip(rng.normal(68, 15, 30), 0, 100).round()
        points[[3, 17]] = [12, 18]  # two students who struggled
        sample = pd.DataFrame({
            'student': [f'Student {i + 1}' for i in range(len(points))],
            'points': points,
        })
        sample.to_csv(self.path, index=False)


class OutlierFilter:
    """Removes statistical outliers using the z-score method."""

    def __init__(self, z_threshold):
        self.z_threshold = z_threshold

    def apply(self, data):
        z_scores = np.abs(
            (data['points'] - data['points'].mean()) / data['points'].std()
        )
        filtered = data[z_scores < self.z_threshold]
        logger.debug('Removed %d outliers', len(data) - len(filtered))
        return filtered


class StatisticsCalculator:
    """Computes descriptive statistics for the grade data."""

    def __init__(self, config):
        self.config = config

    def compute(self, data):
        points = data['points']
        result = StatisticsResult()
        result.count = int(points.count())
        result.mean = float(points.mean())
        result.median = float(points.median())
        result.std = float(points.std())
        result.minimum = float(points.min())
        result.maximum = float(points.max())
        result.pass_rate = float(
            (points >= self.config['pass_threshold']).mean() * 100
        )
        result.quartiles = {
            q: float(points.quantile(q)) for q in (0.25, 0.5, 0.75)
        }
        result.grade_distribution = self._grade_distribution(points)
        return result

    def _grade_distribution(self, points):
        distribution = {grade: 0 for grade in range(1, 6)}
        for value in points:
            distribution[self._to_grade(value)] += 1
        return distribution

    def _to_grade(self, value):
        for grade, boundary in self.config['grade_boundaries'].items():
            if value >= boundary:
                return grade
        return 5


class PlotGenerator:
    """Creates and saves plots of the grade data."""

    def __init__(self, config, output_dir):
        self.config = config
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        plt.style.use(self.config['plot_style'])

    def histogram(self, data):
        fig, ax = plt.subplots(figsize=self.config['figure_size'])
        ax.hist(data['points'], bins=self.config['histogram_bins'])
        ax.set_xlabel('Points')
        ax.set_ylabel('Number of students')
        ax.set_title('Distribution of points')
        path = self.output_dir / 'histogram.png'
        fig.savefig(path)
        plt.close(fig)
        return path

    def boxplot(self, data):
        fig, ax = plt.subplots(figsize=self.config['figure_size'])
        ax.boxplot(data['points'])
        ax.set_ylabel('Points')
        path = self.output_dir / 'boxplot.png'
        fig.savefig(path)
        plt.close(fig)
        return path


class ReportWriter:
    """Writes a text report with all results."""

    def __init__(self, config):
        self.decimals = config['report_decimals']

    def write(self, result, plot_paths, path):
        lines = ['GRADE ANALYSIS REPORT', '=' * 21, '']
        for name, value in vars(result).items():
            if isinstance(value, float):
                value = round(value, self.decimals)
            lines.append(f'{name:>20}: {value}')
        lines.append('')
        lines.extend(f'Plot saved to {p}' for p in plot_paths)
        Path(path).write_text('\n'.join(lines), encoding='utf-8')
        print('\n'.join(lines))


class GradeAnalyzer:
    """Orchestrates loading, filtering, statistics, plots and report."""

    def __init__(self, input_path, output_dir, config=None):
        self.config = {**DEFAULT_CONFIG, **(config or {})}
        self.loader = DataLoader(input_path)
        self.outlier_filter = OutlierFilter(self.config['outlier_z_score'])
        self.calculator = StatisticsCalculator(self.config)
        self.plotter = PlotGenerator(self.config, output_dir)
        self.writer = ReportWriter(self.config)
        self.output_dir = Path(output_dir)

    def run(self):
        data = self.loader.load()
        if self.config['remove_outliers']:
            data = self.outlier_filter.apply(data)
        result = self.calculator.compute(data)
        plots = [self.plotter.histogram(data), self.plotter.boxplot(data)]
        self.writer.write(result, plots, self.output_dir / 'report.txt')
        return result


def parse_arguments(argv):
    parser = argparse.ArgumentParser(description='Analyse student grades.')
    parser.add_argument('--input', default='grades.csv')
    parser.add_argument('--output', default='output')
    parser.add_argument('--verbose', action='store_true')
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_arguments(argv if argv is not None else sys.argv[1:])
    if args.verbose:
        logger.setLevel(logging.DEBUG)
    try:
        GradeAnalyzer(args.input, args.output).run()
    except GradeAnalysisError as error:
        logger.error(error)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())

