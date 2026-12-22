# Data files

The files contain the variables used in the notebooks, taken without changes from the public-use files of the OECD. Sources, terms and links are given in the [main README](../README.md#dataset). Variable names are those of the OECD.

**Preparing the files.** Run `python dataset/download_data.py` from the root folder of the repository. Missing files are prepared from the official OECD archives, which are stored in `dataset/raw/`; `--rebuild` prepares all files again.

**Common codes.** Items: 8 = not administered, 9 = omitted or invalid; 6 = logically not applicable (questions on the content of training or PD put only to staff who took part in it). OECD scale scores: 9998 = not administered, 9999 = omitted.

## `talis_starting_strong_2024_staff.csv.gz` (16,120 records)

Pre-primary staff (ISCED 02) in 14 education systems.

| Variables | Content | Values |
|---|---|---|
| `CNTRY`, `IDCNTPOP`, `IDSETTING`, `IDSTAFF` | Education system, country-population code, centre, staff member | identifiers assigned by the OECD |
| `QUESTIONNAIRETYPE` | Form of the questionnaire | 1 leader, 2 staff, 3–4 combined |
| `S2SETCHD` | Programme preparing to work with children | 1 yes, 2 no |
| `S2SNOPD` | No PD in the last 12 months | 1 no PD, 0 any PD |
| `SS2G14A`–`N` | Topics of initial training; C content areas, E environment, H digital tools | 1 yes, 2 no |
| `SS2G16A`–`O` | Topics of PD in the last 12 months; D content areas, F environment, I digital tools | 1 yes, 2 no |
| `SS2G19A`–`O` | Need for PD; D content areas, F environment, I digital tools | 1 none to 4 high |
| `SS2G24A`–`J` | Self-efficacy; H use of digital resources and tools | 1 not at all to 4 a lot |
| `SS2G25K` | Importance of children's interest to care for the environment | 1 very low to 5 very high |
| `SS2G30A`–`F` | Numeracy practices in the most recent week | 1–5 |
| `SS2G47M` | Strain from lacking technical skills for digital tools | 1 not at all to 4 a lot |
| `S2PRONUR`, `S2SELF` | OECD scales: numeracy practices, overall self-efficacy | scale scores |
| `S2SISCED`, `S2SEXPGR`, `S2SROLEGR`, `S2SEMPGR` | Education, experience, role, employment status | grouped |
| `S2SNUMCHDTG`, `S2SPRPTGDIS` | Size of the group; share of disadvantaged children | grouped |
| `STAFFWGT`, `SRWGT1`–`SRWGT92` | Final weight and replicate weights | |

## `talis_starting_strong_2024_leaders.csv.gz` (3,048 records)

Leaders of pre-primary centres; linked to staff by `IDCNTPOP` and `IDSETTING`.

| Variables | Content |
|---|---|
| `SL2G37A`, `SL2G37B` | Frequency of excursions to outdoor areas; frequency of activities on caring for the environment |
| `SL2G42D` | Shortage or inadequacy of digital resources and tools |

## `talis_starting_strong_2018_staff.csv.gz` (10,244 records)

Pre-primary staff (ISCED 02) in eight education systems. The official file is in Stata format; in the training and PD items its missing-value code for "logically not applicable" is written as 6, and other missing values are empty.

| Variables | Content | Values |
|---|---|---|
| `CNTRY`, `IDCENTRE`, `IDSTAFF` | Education system, centre, staff member | identifiers assigned by the OECD |
| `SS1G10` | Completed a programme preparing to work with children | 1 yes, 2 no |
| `SS1G12A`–`Q` | Elements of the programme; I literacy, J mathematics, K science, L arts | 1 yes, 2 no |
| `SS1G14A`–`Q` | Topics of PD in the last 12 months, same letters | 1 yes, 2 no |
| `SS1G16I`–`L` | Need for PD in the four subject areas | 1 none to 4 high |
| `SS1G09`, `SS1G06B` | Highest level of education; years of experience in the sector | |
| `S1PRONU` | OECD scale: facilitating numeracy development | scale score |
| `STAFFWGT`, `SRWGT1`–`SRWGT92` | Final weight and replicate weights | |

## `talis_2024_teachers.csv.gz` (194,521 records)

Lower-secondary teachers (ISCED 2) in 55 education systems, including Kazakhstan (`KAZ`).

| Variables | Content | Values |
|---|---|---|
| `CNTRY`, `IDSCHOOL`, `IDTEACH` | Education system, school, teacher | identifiers assigned by the OECD |
| `TT4G07A`–`G` | How well initial education prepared the teacher; A subject content, B subject pedagogy, F digital tools | 1 not at all to 4 a lot |
| `TT4G21A`–`O`, `S` | Topics of professional learning; E and F digital tools | 1 yes, 2 no |
| `TT4G24E` | Need for professional learning on the pedagogical use of digital tools | 1 none to 4 high |
| `TT4G27M`, `TT4G33A`–`G` | Digital self-efficacy: single item; items of the scale (asked on two of three forms) | 1 not at all to 4 a lot |
| `T4SEDRT`, `T4SEINS` | OECD scales: digital self-efficacy; self-efficacy in instruction | scale scores |
| `TT4G04`, `T4TYEXPTT` | Type of first teaching qualification; experience (grouped) | |
| `TCHWGT`, `TRWGT1`–`TRWGT100` | Final weight and replicate weights | |

## `processed/`

| File | Written by | Used by |
|---|---|---|
| `staff_analytic.csv.gz` | notebook 01 | notebooks 02, 03, 04, 06 |
| `latent_classes.csv` | notebook 02 | notebooks 03, 04, 06 |
| `coefficients_main_data.csv` | notebook 04 | notebook 06 |
| `coefficients_replication_data.csv` | notebook 05 | notebook 06 |
