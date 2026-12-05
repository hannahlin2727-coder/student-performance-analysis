# Student Performance: Statistical Analysis & Visualization

This project looks at mathematics grades from two Portuguese secondary schools. It asks two questions: how closely do first-period grades track final grades, and do more students finish above or below where they started? [Read the notebook](analysis.ipynb).

## View the results

You can read `analysis.ipynb` on GitHub. To view the same analysis in a browser, download and extract the repository ZIP, then open `report.html`. No Python installation is needed to read the saved report.

## Findings

- **Final grades.** Across 395 students, the mean was 10.42 out of 20 (SD 4.58). The median was 11, and the middle half of grades fell between 8 and 14.
- **First-period and final grades.** Pearson’s correlation was 0.801 (two-sided *p* ≈ 9 × 10⁻⁹⁰). A one-point higher first-period grade corresponded to a 1.11-point higher fitted final grade. The line accounted for 64.2% of the variation in final grades in this sample.
- **Changes within students.** 143 students finished higher than they started, 159 finished lower, and 93 had the same grade. An exact paired sign test on the students whose grades changed gave *p* = 0.3881. The counts give little evidence that either direction was more common.

![Each circle marks a first-period and final grade pair. Larger circles represent more students. The fitted line slopes upward, with a cluster of zero final grades below it.](figures/03-grade-relationship.png)

## Data and methods

Paulo Cortez (2008), *Student Performance*, UCI Machine Learning Repository. The original data come from school reports and questionnaires. I used the mathematics file (`student-mat.csv`), included here unchanged. G1, G2, and G3 are the first-period, second-period, and final grades. [Dataset and codebook](https://doi.org/10.24432/C5TG7T) · [Download archive](https://archive.ics.uci.edu/static/public/320/student+performance.zip)

I checked all 33 columns for missing values and compared full rows for duplicates. Neither check turned up any records to remove. I used a count plot to inspect the distribution of final grades and a correlation matrix to compare the three periods. The regression uses the first-period grade alone. The sign test compares each student with their own starting grade and leaves out ties.

## Limits

The scatterplot shows one reason to be cautious with the fitted line. Although all students had positive first-period grades, 38 had a recorded final grade of zero. Those zeros are within the published scale. They form the lower diagonal band in the residual plot, where the spread around the line is uneven.

The two grades come from the same course. Their association cannot tell us whether raising an early grade would cause a higher final grade. The usual Pearson p-value assumes independent students and a bivariate normal distribution, an imperfect fit for these bounded scores. The sign test also assumes independence across students. Shared teachers or grading practices could affect both tests. I did not evaluate prediction accuracy on new students or at other schools.

## Reproduce the analysis

Tested with Python 3.14.4. From the repository folder on macOS or Linux, run:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m notebook analysis.ipynb
```

On Windows, create the environment with `py -3.14 -m venv .venv` and activate it in PowerShell with `.\.venv\Scripts\Activate.ps1`. In Jupyter, choose the environment’s Python kernel and select **Restart Kernel and Run All Cells**. The CSV is included. Every run recreates the four PNG files in `figures/`.

To run all cells and update the notebook, HTML report, and four figures:

```sh
python run_analysis.py
```

## Licenses

Original code is released under the [MIT License](LICENSE). The included dataset is credited to Paulo Cortez and redistributed under [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/). Figures are derived from that dataset.
