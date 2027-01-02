# IIT Data Science Portfolio

A course-aligned refresher in applied data science, machine learning and IoT, following the E&ICT Academy, IIT Guwahati curriculum. The notebooks contain practice examples and practical applications in project management, clinical operations and business. My focus is healthcare technology implementation, clinical operations analytics, and AI adoption.

[Applied projects](https://github.com/asd1298/portfolio-projects) | [Interactive clinic operations dashboard](https://public.tableau.com/app/profile/aashvi.doshi/viz/ClinicOperationsSyntheticPractice/ClinicOperationsSyntheticPractice) | [Notebook checks](https://github.com/asd1298/iit-data-science-portfolio/actions/workflows/notebooks.yml)

The applied projects demonstrate practical deliverables, while this repository documents the underlying technical practice.

## Notebook index

| Notebook | Topics |
|---|---|
| [01: Python Basics: Variables and Operators](IIT_01_Python_Operators.ipynb) | Jupyter, variable types, arithmetic, comparison, assignment, logic, membership, identity, bitwise operators, precedence, and date formatting |
| [02: Strings](IIT_02_Python_Strings.ipynb) | Creation, indexing, slicing, string operations and immutability |
| [03: Lists](IIT_03_Python_Lists.ipynb) | Creation, indexing, slicing, mutation, sorting and list operations |
| [04: Dictionaries](IIT_04_Python_Dictionaries.ipynb) | Key-value pairs, lookup, updates, iteration and conversion |
| [05: Tuples](IIT_05_Python_Tuples.ipynb) | Creation, indexing, immutability, comparison, iteration, membership, count, index, packing/unpacking and deduplication |
| [06: Sets](IIT_06_Python_Sets.ipynb) | Unique values, set operations, union, intersection and differences |
| [07: Conditionals and Loops](IIT_07_Python_Conditionals_Loops.ipynb) | If/else, elif, for/while, iteration and control flow |
| [08: Python Functions](IIT_08_Python_Functions.ipynb) | Function definitions, parameters, return values, formatting and lambda |
| [09: Python Practice](IIT_09_Python_Practice.ipynb) | FizzBuzz, multiple return values and string suffix rules |
| [10: NumPy Arrays](IIT_10_NumPy_Arrays.ipynb) | Array creation, shape, indexing, seeded randomness, arithmetic |
| [11: Pandas Foundations](IIT_11_Pandas_Foundations.ipynb) | Series, DataFrames, selection, missing values and Excel |
| [12: Pandas Operations](IIT_12_Pandas_Operations.ipynb) | Data import, filtering, sorting, grouping, aggregation and charts |
| [13: Pandas Practice](IIT_13_Pandas_Practice.ipynb) | Array and table operations, group counts, filtering and insertion |
| [14: EDA Part 1](IIT_14_Exploratory_Data_Analysis_Part_1.ipynb) | Data types, missing values, correlation, distributions and encoding |
| [15: EDA Part 2](IIT_15_Exploratory_Data_Analysis_Part_2.ipynb) | Data joins, categorical grouping, ratings and profiling |
| [16: Titanic Cabin and Fare EDA](IIT_16_Titanic_Cabin_Fare_EDA.ipynb) | Fictional practice dataset: cabin, fare, survival summaries and outliers |
| [16B: Automated EDA](IIT_16B_Automatic_EDA.ipynb) | Profiling, Sweetviz, D-Tale, reporting workflow and runnable Pandas alternatives |
| [17: Python Data Visualization: Matplotlib](IIT_17_Python_Data_Visualization.ipynb) | Axes, chart types, annotations, styling, grouped bars and polynomial fitting |
| [17B: Python Data Visualization: Seaborn](IIT_17B_Python_Seaborn.ipynb) | Facets, themes, density plots, fitting distributions, swarm, strip, violin and pairplots |
| [17C: Pandas Plotting](IIT_17C_Pandas_Plotting.ipynb) | DataFrame plots, scatter matrices, hexbin, cumulative time series and chart styling |

## Tableau practice library

[Explore the Tableau lesson guides and synthetic workbook datasets](tableau/README.md). Lessons 18 to 22 are intentionally Tableau practice guides (PDFs and Excel data), not missing Python notebooks. Five lesson packs and a live-session supplement progress from foundations through charts, dashboards, tables and filters, and sets, parameters and time series.

## Mathematics, statistics and probability

| Notebook | Topics |
|---|---|
| [23: Scalars, Vectors, Matrices and Text Vectorization](IIT_23_Scalars_Vectors_Matrices_Text_Vectorization.ipynb) | Scalar and vector shapes, matrices, CountVectorizer and term counts |
| [24: NumPy Matrix Operations](IIT_24_NumPy_Matrix_Operations.ipynb) | Axis operations, multiplication, transpose, trace, determinants, powers and eigenvalues |
| [25: Descriptive Statistics](IIT_25_Descriptive_Statistics.ipynb) | Data types, encoding, missingness, central tendency, dispersion and distribution plots |
| [26: Scaling, Sampling and Correlation](IIT_26_Scaling_Sampling_Correlation.ipynb) | Standardization, min-max scaling, sampling, central limit theorem, covariance and correlation |
| [27: Hypothesis Testing and t-Tests](IIT_27_Hypothesis_Testing_and_T_Tests.ipynb) | Null and alternative hypotheses, one-sample, independent Welch and paired t-tests |
| [27B: Test Errors, Critical Values and z-Tests](IIT_27B_Test_Errors_Critical_Values_and_Z_Tests.ipynb) | Type I and II errors, power and z-tests for means and proportions |
| [28: Chi-Square Tests](IIT_28_Chi_Square_Test.ipynb) | Independence, expected counts, goodness of fit, homogeneity and sparse tables |
| [29: Analysis of Variance](IIT_29_Analysis_of_Variance.ipynb) | One-way and two-way ANOVA, replication, interaction and assumptions |
| [30: Normal and Poisson Distributions](IIT_30_Normal_Poisson_Distributions.ipynb) | PDF, PMF, CDF, interval and tail probabilities |
| [31: Probability Rules and Bayes' Theorem](IIT_31_Probability_Rules_Bayes_Theorem.ipynb) | Event rules, joint and conditional probability, priors, likelihood and posterior probabilities |

## Format and reproducibility

Concept definitions, five practice examples per concept, executed outputs below each input, and three applied use cases. Notebook 07 uses fixed example values so it runs unattended; commented interactive alternatives are included.

Use Python 3.12 with a virtual environment or select the equivalent environment in Anaconda/Jupyter:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python scripts/verify_notebooks.py
```

On Windows, activate with `.venv\Scripts\activate` instead. The verification script validates saved outputs, checks for blocking keyboard input, executes the published notebooks in fresh Jupyter kernels, and checks selected numerical results independently. The GitHub Actions workflow runs the same checks without overwriting the notebooks.

Open notebooks with the environment's Python kernel and run cells in order. Saved charts and outputs are intentionally retained for reading on GitHub; the largest notebook is about 1.8 MB, mostly embedded plots. Optional profiling tools in Notebooks 15 and 16B are separate from the reproducible core. Pandas alternatives run without these tools; see [optional EDA setup](requirements/README.md).

Only practice examples and synthetic data are included; original course materials and private records are excluded.

## Machine learning

| Notebook | Topics |
|---|---|
| [32: Introduction to Machine Learning](IIT_32_Introduction_to_Machine_Learning.ipynb) | Learning types, data preparation, model workflow, evaluation, AI and NLP, reinforcement learning basics |
| [33: Linear Regression](IIT_33_Linear_Regression.ipynb) | Least squares, assumptions, advertising and mixed-feature EDA, evaluation and prediction |
| [33B: Linear Regression Diagnostics](IIT_33B_Linear_Regression_Diagnostics.ipynb) | Adjusted R squared, F and t tests, AIC and BIC, residual diagnostics, influence and multicollinearity |
| [33C: Regularization and Generalization](IIT_33C_Regression_Regularization_and_Generalization.ipynb) | Gradient descent, bias and variance, Ridge and Lasso, validation, model persistence |
| [34: Logistic Regression](IIT_34_Logistic_Regression.ipynb) | Sigmoid, log odds, binary loss, thresholds, confusion matrix, ROC and AUC |
| [34B: Classification Workflows](IIT_34B_Classification_Workflows.ipynb) | Passenger-style EDA, categorical encoding, imbalance and SMOTE, multiclass digits and attrition |
| [35: Decision Trees](IIT_35_Decision_Tree.ipynb) | Entropy, Gini, information gain, pruning, multiclass quality and training-only parameter search |
| [36: Random Forest](IIT_36_Random_Forest.ipynb) | Bootstrap sampling, random features, Iris classification, probabilities, OOB, feature importance and cost-sensitive evaluation |
| [37: K-Nearest Neighbors](IIT_37_K_Nearest_Neighbors.ipynb) | Distance metrics, scaling, neighbor weighting, tuning and evaluation |
| [37B: Gaussian Naive Bayes](IIT_37B_Gaussian_Naive_Bayes.ipynb) | Bayes probabilities, Gaussian likelihood, Iris and Wine classification, model assumptions |
| [38: Bagging and Boosting](IIT_38_Bagging_and_Boosting.ipynb) | Voting, bagging, AdaBoost, gradient boosting, XGBoost and model comparison |
| [39: Support Vector Machines](IIT_39_Support_Vector_Machines.ipynb) | Margins, kernels, C, gamma, SVC, regression and novelty detection |
| [40: K-Means Clustering](IIT_40_K_Means_Clustering.ipynb) | Scaling, K-means++, inertia, elbow, silhouette and segment profiles |
| [40B: Hierarchical and Density-Based Clustering](IIT_40B_Hierarchical_and_Density_Based_Clustering.ipynb) | Distance, linkage, dendrograms, DBSCAN, noise and method comparison |
| [41: Handling Imbalanced Data](IIT_41_Handling_Imbalanced_Data.ipynb) | Stratification, class weights, resampling, SMOTETomek, NearMiss and threshold selection |
| [42: Principal Component Analysis](IIT_42_Principal_Component_Analysis.ipynb) | Variance, standardization, projection, reconstruction and cross-validated comparison |

For the full ML exercises on Linux, including XGBoost, SMOTETomek and NearMiss, install `requirements-ml.txt` alongside the core pins:

```bash
python -m pip install -r requirements.txt -r requirements-ml.txt
python -m pip check
```

The optional ML dependency file uses the CPU-only XGBoost wheel on Linux. On other supported platforms, use `xgboost==3.2.0` instead of `xgboost-cpu==3.2.0`; platform-specific installation has not been verified. GitHub Actions installs the full Linux ML environment.
