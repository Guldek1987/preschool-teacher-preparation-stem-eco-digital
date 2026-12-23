# Preschool Teacher Preparation for STEM, Environmental Education and Digital Technologies

**Coverage, unmet need and association with self-efficacy: a secondary analysis of three OECD surveys**

![Python](https://img.shields.io/badge/python-3.11-blue)
![Data](https://img.shields.io/badge/data-OECD%20TALIS%20public--use%20files-lightgrey)
![Design](https://img.shields.io/badge/design-cross--sectional%20survey%20analysis-green)

## Introduction

Learning environments that combine STEM, environmental education and digital technologies expect preschool teachers to be prepared in three areas at once. This repository contains the data files, code and results of a study that asks how widely pre-primary staff are prepared in these areas, where their need for training remains unmet, and whether preparation in an area is associated with self-efficacy, orientation or practice in that same area.

The study is a statistical analysis of survey data. It uses design-based estimation, latent class analysis, nested regressions, random-effects meta-analysis, measurement invariance testing and sensitivity analyses.

**Main findings**

- **Digital tools are the weakest part of preparation.** Among trained staff, initial training covered digital tools for 56.6 %, the environment for 77.9 % and content areas for 89.6 %. Unmet need is highest for digital tools (34.8 % of all staff).
- **Preparation is associated with the outcome of the same area.** The association is strongest for digital tools: +0.35 SD in digital self-efficacy, positive in all 14 education systems.
- **The digital association is reproduced elsewhere.** It appears among lower-secondary teachers in 55 education systems (+0.44 SD) and in Kazakhstan (+0.40 SD).
- **Evidence on STEM subjects is partial.** Preparation in mathematics is associated with numeracy practices on average over eight systems, but not in every system.
- **Combining the areas is related to practice in one case only.** Recent professional development that covered all three areas is associated with more frequent numeracy practices beyond the sum of the single areas (+0.34 SD). No such gain is found for initial training or for overall self-efficacy. This analysis was added after the first results were known.

All results are associations in cross-sectional self-reports. They do not show causal effects, and no child outcomes were measured.

## Dataset

### Sources

The study uses public-use files of three surveys conducted by the Organisation for Economic Co-operation and Development (OECD). The surveys are analysed separately and are never pooled.

| Survey | Role in the study | Population | Education systems | Respondents | Centres or schools |
|---|---|---|---:|---:|---:|
| [TALIS Starting Strong 2024](https://www.oecd.org/en/data/datasets/TALIS-Starting-Strong-Database.html) | Main analysis | Pre-primary staff (ISCED 02) | 14 | 16,120 | 3,059 |
| [TALIS Starting Strong 2018](https://www.oecd.org/en/data/datasets/TALIS-Starting-Strong-Database.html) | Replication for STEM subjects | Pre-primary staff (ISCED 02) | 8 | 10,244 | 1,854 |
| [TALIS 2024](https://www.oecd.org/en/data/datasets/talis-2024-database.html) | Replication for digital tools; Kazakhstan benchmark | Lower-secondary teachers (ISCED 2) | 55 | 194,521 | 11,766 |
| of which Kazakhstan | | Lower-secondary teachers (ISCED 2) | 1 | 7,360 | 377 |

### Files

The official files hold several hundred variables. The notebooks read four compact files with the variables used in the study, for all respondents of the populations above. Values, variable names and codes are those of the OECD; they are described in [`dataset/README.md`](dataset/README.md).

| File in `dataset/` | Official OECD archive | Records | Size |
|---|---|---:|---:|
| `talis_starting_strong_2024_staff.csv.gz` | [`SSGINTS2_csv.zip`](https://webfs.oecd.org/talis/2024/3S/SSGINTS2_csv.zip) (5 MB) | 16,120 | 0.9 MB |
| `talis_starting_strong_2024_leaders.csv.gz` | [`SLGINTS2_csv.zip`](https://webfs.oecd.org/talis/2024/3S/SLGINTS2_csv.zip) (1 MB) | 3,048 | < 0.1 MB |
| `talis_starting_strong_2018_staff.csv.gz` | [`TALIS-Starting-Strong-Combined-STATA.zip`](https://webfs.oecd.org/talis/TALIS-Starting-Strong-Combined-STATA.zip) (7 MB) | 10,244 | 0.4 MB |
| `talis_2024_teachers.csv.gz` | [`TALIS2024_teachers_NoESE_CSV.zip`](https://webfs.oecd.org/talis/2024/core/TALIS2024_teachers_NoESE_CSV.zip) (157 MB) | 194,521 | 7.0 MB |

### Download and setup

**1. Get the repository and install the packages** (Python 3.11):

```bash
git clone https://github.com/Guldek1987/preschool-teacher-preparation-stem-eco-digital.git
cd preschool-teacher-preparation-stem-eco-digital
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

**2. Prepare the data with one command:**

```bash
python dataset/download_data.py
```

This step is required: the largest file, `talis_2024_teachers.csv.gz`, is not stored in the repository because of its size, and notebooks 05 and 06 need it. The other three files are included. The command checks the four files in `dataset/`. If a file is missing, it downloads the official archive from the OECD server, selects the respondents and variables of the study and saves the file under the name that the notebooks expect. The download takes several minutes, depending on the connection. No file has to be moved by hand. To prepare all four files again from the official archives (about 170 MB), run:

```bash
python dataset/download_data.py --rebuild
```

The folder then has this structure:

```text
dataset/
├── download_data.py                              download and preparation of the data
├── README.md                                     variables and codes
├── talis_starting_strong_2024_staff.csv.gz
├── talis_starting_strong_2024_leaders.csv.gz
├── talis_starting_strong_2018_staff.csv.gz
├── talis_2024_teachers.csv.gz                    created by download_data.py
├── processed/                                    files written by the notebooks
└── raw/                                          official archives, only after a download
```

If the OECD server cannot be reached by the script, download the archives with the links in the table above, place them unchanged in `dataset/raw/` and run the command again.

**3. Run the notebooks.** Either open them in JupyterLab and run them in order from 01 to 06:

```bash
jupyter lab
```

or run all six in this order with one command (about ten minutes on a laptop):

```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb
```

The notebooks write the tables to `artifacts/` and the figures to `figures/`. Random seeds are fixed.

### Measures

| Area | Question on initial training and professional development (PD) | Outcome of the same area |
|---|---|---|
| Digital tools | Using digital resources and tools to facilitate working with children | Digital self-efficacy (one item, 1–4) |
| Content areas | Children's early learning of content areas (language, numeracy, science, art) | Numeracy practices (OECD scale, five items) |
| Environment | Children's interest to care for the environment | Importance attached to this interest (one item, 1–5) |

### Points to keep in mind

- STEM is not a separate item in the 2024 survey. It is represented by content areas and numeracy practices, and by the separate items on mathematics and science of 2018.
- Kazakhstan did not take part in TALIS Starting Strong. The results for Kazakhstan describe lower-secondary teachers, not preschool teachers.
- Scale means are not compared between education systems, because scalar measurement invariance is rejected.

### Citation and terms of the data

OECD (2025), *Results from TALIS Starting Strong 2024*, [doi:10.1787/20af08c0-en](https://doi.org/10.1787/20af08c0-en); OECD (2019), *Providing Quality Early Childhood Education and Care: Results from the Starting Strong Survey 2018*, [doi:10.1787/301005d1-en](https://doi.org/10.1787/301005d1-en); OECD (2025), *Results from TALIS 2024: The State of Teaching*, [doi:10.1787/90df6235-en](https://doi.org/10.1787/90df6235-en). The data are the property of the OECD and are subject to the [OECD Terms and Conditions](https://www.oecd.org/en/about/terms-conditions.html). The compact files serve to reproduce this study; the interpretation is that of the authors, not of the OECD. For new research, please use the complete files of the OECD.

## Study design

![Data preparation and analysis](figures/1_Data_preparation_and_analysis.png)

*Figure 1. Data sources, preparation steps and analyses.*

![Conceptual model](figures/2_Conceptual_model_of_area-specific_preparation.png)

*Figure 2. Conceptual model. Preparation in each area is compared with the outcome of the same area (solid arrows) and with the outcomes of the other areas (dashed arrows).*

| Component | Approach |
|---|---|
| Sampling design | Final weights; 92 (Starting Strong) or 100 (TALIS 2024) balanced repeated replicates with Fay's factor 0.5; equal contribution of each education system |
| Main model | Weighted regression of the standardised outcome on initial training and recent PD in the area, breadth of all other preparation, participation indicators, education, experience, role and system fixed effects |
| Differences between systems | System-specific estimates, DerSimonian–Laird random-effects meta-analysis, prediction intervals |
| Preparation profiles | Latent class analysis of six indicators |
| Combination of areas | Full-factorial model with all products of the three areas; self-efficacy without the item on digital tools |
| Sensitivity | Seven specifications, multiple imputation, leave-one-system-out, E-values, within-system standardisation, three estimators on identical samples, six treatments of values missing by design |
| Comparability of scales | Multi-group confirmatory factor analysis |
| Multiple testing | Holm correction within each family of tests |

## Results

### 1. Preparation is uneven, and digital tools show the largest gap

| Area | Initial training (%) | Recent PD (%) | High need for PD (%) | Unmet need (%) |
|---|---:|---:|---:|---:|
| Digital tools | 56.6 | 46.5 | 22.8 | **34.8** |
| Environment | 77.9 | 51.0 | 16.8 | 24.6 |
| Content areas | 89.6 | 61.2 | 18.4 | 25.5 |

*Averages of 14 education systems. Initial training: staff with a programme preparing them to work with children. Recent PD: participants in PD during the last 12 months. Need: all staff. Unmet need: moderate or high need without PD on the area in the last 12 months.*

All three areas were part of initial training for 48.2 % of trained staff. Unmet need is highest for digital tools in 13 of the 14 systems.

<p align="center"><img src="figures/6_Unmet_need_for_professional_development.png" width="480" alt="Unmet need by education system and area"></p>

*Figure 6. Unmet need for PD by education system (%). ENV: environment; DIG: digital tools; CON: content areas.*

### 2. Preparation is associated with the outcome of the same area

| Outcome | Preparation | Coefficient (SD) | 95 % CI | p (Holm) |
|---|---|---:|---|---:|
| Digital self-efficacy | Initial training: digital tools | **+0.346** | [0.286, 0.405] | < 0.001 |
| Digital self-efficacy | Recent PD: digital tools | **+0.344** | [0.283, 0.405] | < 0.001 |
| Numeracy practices | Initial training: content areas | +0.033 | [−0.064, 0.131] | 0.505 |
| Numeracy practices | Recent PD: content areas | **+0.133** | [0.059, 0.207] | < 0.001 |
| Importance of environment | Initial training: environment | **+0.157** | [0.092, 0.222] | < 0.001 |
| Importance of environment | Recent PD: environment | **+0.139** | [0.071, 0.208] | < 0.001 |

*TALIS Starting Strong 2024, 14 systems, breadth of preparation held constant. The coefficient of recent PD in content areas falls to +0.064 without Colombia.*

The pattern is area-specific for digital tools and the environment: preparation in these areas is related most strongly to the outcome of the same area when all six indicators are entered together. Numeracy practices do not show this specificity; preparation in the environment is related to them about as strongly as recent PD in content areas.

<p align="center"><img src="figures/7_Specificity_of_the_associations.png" width="560" alt="Matrix of coefficients by area of preparation and outcome"></p>

*Figure 7. Coefficients of the six preparation indicators for three outcomes (SD). DSE: digital self-efficacy; NUM: numeracy practices; ENV: importance of environmental interest.*

### 3. The digital association is reproduced in other data

| Data | Preparation | Coefficient (SD) | 95 % CI |
|---|---|---:|---|
| TALIS 2024, 55 systems | Prepared for digital tools | +0.442 | [0.425, 0.460] |
| TALIS 2024, 55 systems | Professional learning on digital tools | +0.379 | [0.360, 0.398] |
| TALIS 2024, Kazakhstan | Prepared for digital tools | +0.402 | [0.313, 0.492] |
| TALIS 2024, Kazakhstan | Professional learning on digital tools | +0.208 | [0.090, 0.327] |
| Starting Strong 2018, 8 systems | Initial training in mathematics (numeracy practices) | +0.189 | [0.098, 0.279] |
| Starting Strong 2018, 8 systems | PD in mathematics (numeracy practices) | +0.100 | [0.011, 0.189] |

For mathematics the coefficients differ between systems, and the random-effects means do not exclude zero (+0.09 [−0.06, 0.24] and +0.10 [−0.01, 0.20]).

![Evidence across the three data sets](figures/13_Evidence_synthesis_across_three_data_sets.png)

*Figure 13. Associations between preparation in an area and the outcome of the same area in the three data sets (SD, 95 % confidence intervals).*

### 4. Kazakhstan: wide participation, high remaining need

| Lower-secondary teachers, TALIS 2024 | Kazakhstan (%) | Average of 55 systems (%) | Rank |
|---|---:|---:|---:|
| Prepared for digital tools by initial education | 72.7 | 49.6 | 9 |
| Digital topics in professional learning | 91.2 | 73.9 | 6 |
| High need for professional learning on digital tools | 46.8 | 22.5 | 4 |
| Unmet need (need without digital topics in professional learning) | 7.3 | 16.2 | 48 |

![Digital tools in teacher preparation](figures/11_Digital_tools_in_teacher_preparation_55_systems.png)

*Figure 11. Preparation, professional learning and need in digital tools, 55 education systems.*

### 5. Combining the three areas: a gain for recent PD and numeracy practices only

| Outcome | Preparation | Beyond the sum of the areas (SD) | p (Holm) | All three areas against none (SD) |
|---|---|---|---:|---|
| Self-efficacy (nine items) | Initial training | +0.467 [0.159, 0.774] | 0.009 | −0.037 [−0.155, 0.082] |
| Self-efficacy (nine items) | Recent PD | +0.041 [−0.143, 0.224] | 0.664 | +0.069 [−0.016, 0.153] |
| Numeracy practices | Initial training | +0.182 [−0.111, 0.475] | 0.448 | +0.107 [−0.008, 0.222] |
| Numeracy practices | Recent PD | **+0.342** [0.153, 0.531] | 0.002 | **+0.243** [0.156, 0.330] |

*Full-factorial model with all products of the three areas, 95 % confidence intervals in brackets. Self-efficacy is scored without the item on digital tools, which is the outcome of digital preparation.*

For recent PD and numeracy practices the gain is above zero in all seven specifications and without any single system. It comes from the pairs that include content areas, not from a specific effect of all three. For initial training and self-efficacy the products only offset negative coefficients of single areas, so staff with all three areas do not differ from staff with none.

![Outcomes by pattern of areas covered](figures/14_Outcomes_by_pattern_of_areas_covered.png)

*Figure 14. Self-efficacy and numeracy practices by pattern of areas covered, relative to staff with none of the three areas: (a) initial training; (b) recent PD.*

### 6. Checks of the conclusions

| Check | Result |
|---|---|
| Regressions and mixed models on identical samples | Same conclusions for five of the six main coefficients; the sample changes the mixed models by at most 0.007 SD |
| Self-efficacy without the item on digital tools | The coefficient of digital training falls from 0.089 to 0.040 SD and is no longer different from zero |
| Six treatments of values missing by design | The main coefficients change by at most 0.016 SD |
| Reproduction from a clean copy | With the packages of `requirements.txt`, all 16 result tables, the analytic files and all 26 figures are identical to the published ones |

## Repository structure

```text
├── README.md
├── requirements.txt
├── dataset/                 data files, variable list and download_data.py
│   └── processed/           analytic file, latent classes and coefficients passed between notebooks
├── notebooks/               six notebooks and the shared module utils.py
├── artifacts/               result tables (CSV, unrounded)
└── figures/                 figures (PNG, 350 dpi)
```

| Notebook | Content |
|---|---|
| [`01_sample_measures_and_analytic_variables`](notebooks/01_sample_measures_and_analytic_variables.ipynb) | Sample, missing data, reliability, intraclass correlations, analytic variables |
| [`02_coverage_profiles_and_unmet_need`](notebooks/02_coverage_profiles_and_unmet_need.ipynb) | Coverage, co-occurrence, 14 topics, latent classes, need, logistic models |
| [`03_preparation_self_efficacy_and_practices`](notebooks/03_preparation_self_efficacy_and_practices.ipynb) | Nested regressions, specificity, meta-analysis, mixed models, mediation, integration |
| [`04_robustness_and_sensitivity`](notebooks/04_robustness_and_sensitivity.ipynb) | Alternative specifications, imputation, leave-one-system-out, E-values |
| [`05_replication_stem_and_kazakhstan`](notebooks/05_replication_stem_and_kazakhstan.ipynb) | STEM subjects in 2018; Kazakhstan and 55 systems in 2024 |
| [`06_measurement_invariance_and_synthesis`](notebooks/06_measurement_invariance_and_synthesis.ipynb) | Measurement invariance, within-system standardisation, synthesis, additional checks of the conclusions |

Files that start with `S` are supplementary results of the notebooks. The Supplementary Materials of the article link its tables and figures to these files.

<details>
<summary><b>Result tables in <code>artifacts/</code></b></summary>

| Table | File | Content | Notebook |
|---:|---|---|---|
| 1 | [`Table_1_sample_characteristics.csv`](artifacts/Table_1_sample_characteristics.csv) | Characteristics of the pre-primary sample | 04 |
| 3 | [`Table_3_scale_reliability.csv`](artifacts/Table_3_scale_reliability.csv) | Reliability of the multi-item scales | 01 |
| 4 | [`Table_4_intraclass_correlations.csv`](artifacts/Table_4_intraclass_correlations.csv) | Intraclass correlations | 01 |
| 5 | [`Table_5_measurement_invariance.csv`](artifacts/Table_5_measurement_invariance.csv) | Measurement invariance of the outcome scales | 06 |
| 7 | [`Table_7_coverage_and_need.csv`](artifacts/Table_7_coverage_and_need.csv) | Coverage and need in three areas | 02 |
| 8 | [`Table_8_latent_classes.csv`](artifacts/Table_8_latent_classes.csv) | Latent classes of preparation | 02 |
| 9 | [`Table_9_own_area_associations.csv`](artifacts/Table_9_own_area_associations.csv) | Associations with the outcome of the same area, models M2–M4 | 03 |
| 10 | [`Table_10_meta_analysis_14_systems.csv`](artifacts/Table_10_meta_analysis_14_systems.csv) | Meta-analysis of 14 system-specific estimates | 03 |
| 11 | [`Table_11_integration_terms.csv`](artifacts/Table_11_integration_terms.csv) | Integration terms | 03 |
| 12 | [`Table_12_e_values.csv`](artifacts/Table_12_e_values.csv) | E-values | 04 |
| 13 | [`Table_13_within_system_standardisation.csv`](artifacts/Table_13_within_system_standardisation.csv) | Outcomes standardised within each system | 06 |
| 14 | [`Table_14_stem_subjects_2018.csv`](artifacts/Table_14_stem_subjects_2018.csv) | Preparation in four subject areas and numeracy practices, 2018 | 05 |
| 15 | [`Table_15_kazakhstan_benchmark.csv`](artifacts/Table_15_kazakhstan_benchmark.csv) | Digital tools: Kazakhstan, Uzbekistan, Azerbaijan and the average of 55 systems | 05 |
| 16 | [`Table_16_replication_55_systems_kazakhstan.csv`](artifacts/Table_16_replication_55_systems_kazakhstan.csv) | Associations in 55 systems and in Kazakhstan | 05 |
| 17 | [`Table_17_evidence_synthesis.csv`](artifacts/Table_17_evidence_synthesis.csv) | Associations across the three data sets | 06 |
| 18 | [`Table_18_h3_final_assessment.csv`](artifacts/Table_18_h3_final_assessment.csv) | Combination of the three areas, full-factorial model | 06 |

Numbers 2 and 6 belong to descriptions of the data sets and of the models, which contain no estimates and have no file here.

</details>

<details>
<summary><b>Figures in <code>figures/</code></b></summary>

| Figure | File |
|---:|---|
| 1 | [`1_Data_preparation_and_analysis.png`](figures/1_Data_preparation_and_analysis.png) |
| 2 | [`2_Conceptual_model_of_area-specific_preparation.png`](figures/2_Conceptual_model_of_area-specific_preparation.png) |
| 3 | [`3_Preparation_in_three_areas_by_education_system.png`](figures/3_Preparation_in_three_areas_by_education_system.png) |
| 4 | [`4_Need_against_recent_supply_for_14_topics.png`](figures/4_Need_against_recent_supply_for_14_topics.png) |
| 5 | [`5_Preparation_profiles_by_latent_class.png`](figures/5_Preparation_profiles_by_latent_class.png) |
| 6 | [`6_Unmet_need_for_professional_development.png`](figures/6_Unmet_need_for_professional_development.png) |
| 7 | [`7_Specificity_of_the_associations.png`](figures/7_Specificity_of_the_associations.png) |
| 8 | [`8_System-specific_coefficients_and_pooled_estimate.png`](figures/8_System-specific_coefficients_and_pooled_estimate.png) |
| 9 | [`9_Confirmatory_coefficients_under_seven_specifications.png`](figures/9_Confirmatory_coefficients_under_seven_specifications.png) |
| 10 | [`10_Subject-specific_preparation_and_numeracy_practices.png`](figures/10_Subject-specific_preparation_and_numeracy_practices.png) |
| 11 | [`11_Digital_tools_in_teacher_preparation_55_systems.png`](figures/11_Digital_tools_in_teacher_preparation_55_systems.png) |
| 12 | [`12_System-specific_coefficients_55_systems.png`](figures/12_System-specific_coefficients_55_systems.png) |
| 13 | [`13_Evidence_synthesis_across_three_data_sets.png`](figures/13_Evidence_synthesis_across_three_data_sets.png) |
| 14 | [`14_Outcomes_by_pattern_of_areas_covered.png`](figures/14_Outcomes_by_pattern_of_areas_covered.png) |
| S1 | [`S1_Item_non-response_by_education_system.png`](figures/S1_Item_non-response_by_education_system.png) |
| S2 | [`S2_Distributions_of_the_outcomes.png`](figures/S2_Distributions_of_the_outcomes.png) |
| S3 | [`S3_Number_of_areas_covered_by_education_system.png`](figures/S3_Number_of_areas_covered_by_education_system.png) |
| S4 | [`S4_Association_between_topics_of_initial_training.png`](figures/S4_Association_between_topics_of_initial_training.png) |
| S5 | [`S5_Latent_classes_by_education_system.png`](figures/S5_Latent_classes_by_education_system.png) |
| S6 | [`S6_System-level_need_and_coverage.png`](figures/S6_System-level_need_and_coverage.png) |
| S7 | [`S7_Bivariate_correlations.png`](figures/S7_Bivariate_correlations.png) |
| S8 | [`S8_Outcomes_by_number_of_areas_covered.png`](figures/S8_Outcomes_by_number_of_areas_covered.png) |
| S9 | [`S9_Outcomes_of_preparation_profiles.png`](figures/S9_Outcomes_of_preparation_profiles.png) |
| S10 | [`S10_Factor_loadings_across_systems.png`](figures/S10_Factor_loadings_across_systems.png) |
| S13 | [`S13_Three_estimators_on_identical_samples.png`](figures/S13_Three_estimators_on_identical_samples.png) |
| S14 | [`S14_Treatments_of_structural_missing_values.png`](figures/S14_Treatments_of_structural_missing_values.png) |

</details>

## Limitations

- The data are cross-sectional self-reports: reverse direction, self-selection into courses and common-method variance are possible.
- Preparation indicators record whether a topic was covered, not its depth or quality.
- Digital self-efficacy and environmental orientation of preschool staff are measured with one item each.
- The environmental association rests on one data set.
- Metric invariance of the numeracy scale is borderline; scalar invariance is rejected for all scales.
- The hypotheses were not pre-registered, the replication tests were formulated after exploratory analyses of the same files, and the final assessment of the combination of areas was added after the first results were known.

## Citation

An article describing this study is in preparation. Until it is published, please cite this repository and the OECD sources listed above.
