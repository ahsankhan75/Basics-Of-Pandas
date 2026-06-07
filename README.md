# Basics of Pandas — Galactic Census Data Analysis

A hands-on data analysis project built around a sci-fi narrative: you are a cadet for the **Intergalactic Federation of Planets (IFP)**, tasked with cleaning, analyzing, and organizing corrupted census data from 200 planets across four star systems. The project is implemented as a Jupyter notebook with 21 graded exercises, backed by automated tests via **Otter Grader**.

This repository is designed to be read in two ways:

1. **As a learning resource** — understand the Pandas theory behind each operation and see how it was applied to real (messy) data.
2. **As a navigable codebase** — follow the file structure, datasets, notebook cells, and test suite to reproduce or extend the work.

---

## Table of Contents

- [Project Overview](#project-overview)
- [What This Project Accomplishes](#what-this-project-accomplishes)
- [Learning Objectives](#learning-objectives)
- [Tech Stack](#tech-stack)
- [Project Structure — How to Navigate](#project-structure--how-to-navigate)
- [Datasets](#datasets)
- [Getting Started](#getting-started)
- [How to Run the Project](#how-to-run-the-project)
- [Pandas Theory & Application](#pandas-theory--application)
  - [Phase 1: Loading & Exploring Data](#phase-1-loading--exploring-data)
  - [Phase 2: Data Cleaning & Standardization](#phase-2-data-cleaning--standardization)
  - [Phase 3: Filtering & Subsetting](#phase-3-filtering--subsetting)
  - [Phase 4: Feature Engineering](#phase-4-feature-engineering)
  - [Phase 5: Merging Datasets](#phase-5-merging-datasets)
  - [Phase 6: GroupBy & Aggregation](#phase-6-groupby--aggregation)
  - [Phase 7: Pivot Tables](#phase-7-pivot-tables)
- [Question-by-Question Reference](#question-by-question-reference)
- [Key Variables Produced](#key-variables-produced)
- [Concept Map](#concept-map)
- [Troubleshooting](#troubleshooting)
- [Future Extensions](#future-extensions)

---

## Project Overview

The IFP received a transmission containing planetary census data, but **solar flares corrupted the transmission**. The data arrives with:

- Inconsistent column naming (spaces, mixed casing, whitespace)
- Abbreviated categorical values (`Milky W.` instead of `Milky Way`)
- Missing numeric entries (20 null values across `Tech Level` and `Atmosphere Quality`)
- A separate political factions file that must be joined to the main census

Your job — and the purpose of this project — is to use **Pandas** to transform raw CSV files into actionable intelligence: safe havens, elite economic zones, rebel strongholds, system-level statistics, and cross-dimensional pivot summaries.

All work lives in a single notebook (`Pandas_Basics.ipynb`), with correctness verified by 21 test files in `tests/`.

---

## What This Project Accomplishes

| Area | What Was Done |
|------|---------------|
| **Data ingestion** | Loaded two CSV files into Pandas DataFrames |
| **Exploratory analysis** | Computed shape, descriptive statistics, and null counts |
| **Data cleaning** | Standardized column names, index labels, and categorical values |
| **Indexing** | Set `planet_name` as the DataFrame index for fast lookups |
| **Filtering** | Boolean masks, `.loc`, `.iloc`, and compound conditions |
| **Feature engineering** | Created `development_index` and `crime_level` columns |
| **Merging** | Joined census data with political faction metadata |
| **Aggregation** | `groupby`, custom `.agg()`, `value_counts`, and filtered group stats |
| **Pivot tables** | Multi-metric and multi-dimensional summaries |
| **Validation** | Every question auto-graded with Otter Grader (all tests passing) |

---

## Learning Objectives

By completing this project, you gain practical experience with:

- Reading CSV data with `pd.read_csv()`
- Inspecting DataFrame structure (`.shape`, `.describe()`, `.columns`)
- String operations on column names (`.str.strip()`, `.str.lower()`, `.str.replace()`)
- Index management (`.set_index()`, index-based lookups)
- Missing data detection (`.isnull().sum()`)
- Value replacement and standardization
- Boolean indexing and compound filters (`&`, `|`)
- Positional vs. label-based indexing (`.iloc` vs `.loc`)
- Derived feature creation (column arithmetic, `pd.cut()`)
- Merging DataFrames on index/column keys
- `groupby` with aggregation, filtering, and `head()` per group
- `pivot_table()` for cross-tabulated summaries

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3** | Runtime environment |
| **Pandas** | Core data manipulation library |
| **Jupyter Notebook** | Interactive development and narrative |
| **Otter Grader** | Automated test-based grading (`otter.Notebook()`) |

### Dependencies

```bash
pip install pandas otter-grader jupyter
```

---

## Project Structure — How to Navigate

```
Basics of Pandas/
│
├── Pandas_Basics.ipynb      # ★ Main deliverable — all 21 questions & solutions
├── galactic_census.csv      # Primary dataset (200 planets, 8 features)
├── planet_factions.csv      # Secondary dataset (political metadata)
├── tests/                   # Otter Grader test definitions (q01–q21)
│   ├── q01.py               # Tests for Question 1
│   ├── q02.py               # Tests for Question 2
│   ├── ...
│   ├── q18a.py              # Sub-question 18a
│   ├── q18b.py              # Sub-question 18b
│   ├── q18c.py              # Sub-question 18c
│   └── q21.py               # Tests for Question 21
└── README.md                # This file
```

### Where to Start as a Visitor

| If you want to… | Go here |
|-----------------|---------|
| See the full narrative and all solutions | `Pandas_Basics.ipynb` — read top to bottom |
| Understand the raw input data | `galactic_census.csv` and `planet_factions.csv` |
| Verify what a specific answer must satisfy | `tests/qXX.py` matching that question number |
| Understand grading criteria | Each test file contains doctest assertions |
| Re-run a single question's check | Run the `grader.check("qXX")` cell in the notebook |

### Notebook Cell Map

The notebook follows a strict repeating pattern for each question:

```
[Markdown]  Question description
[Code]      Your solution
[Code]      grader.check("qXX")  →  validates against tests/qXX.py
```

**Setup cells (run these first):**

| Cell | Content |
|------|---------|
| Introduction | Assignment narrative and context |
| Install | `# !pip install otter-grader` (uncomment if needed) |
| Imports | `import pandas as pd`, `import otter`, `grader = otter.Notebook()` |

**Analysis cells (Questions 1–21):** Each question builds on the state of `df` or `merged_df` from prior questions. Order matters — run cells sequentially.

### Test File Anatomy

Each file in `tests/` follows the Otter Grader format:

```python
test = {
    "name": "qXX",
    "points": <score>,
    "suites": [{
        "cases": [{
            "code": r"""
            >>> <assertion about your variable>
            True
            """,
            "type": "doctest"
        }]
    }]
}
```

To understand what a question expects **without running the notebook**, open the corresponding `tests/qXX.py` and read the doctest assertions.

---

## Datasets

### `galactic_census.csv`

The primary dataset. **200 rows** (planets) × **8 columns**.

| Column (raw name) | Column (after cleaning) | Type | Description |
|-------------------|-------------------------|------|-------------|
| Planet Name | `planet_name` (becomes index) | string | Unique planet identifier, e.g. `Planet-102-Alpha` |
| Star System | `star_system` | string | One of four systems (abbreviated in raw data) |
| Livability Score | `livability_score` | float | How habitable the planet is (0–10 scale) |
| Tech Level | `tech_level` | float | Technological advancement (10 missing values) |
| Resource Index | `resource_index` | float | Natural resource abundance |
| Atmosphere Quality | `atmosphere_quality` | float | Air/environment quality (10 missing values) |
| Trade Volume | `trade_volume` | float | Economic trade activity |
| Crime Rate | `crime_rate` | float | Crime level (lower is safer) |

**Raw star system values (before cleaning):**

- `Milky W.` → standardized to `Milky Way`
- `Androm.` → `Andromeda`
- `Triangulum` → `Triangulum Galaxy`
- `Centauri` → `Alpha Centauri`

**Missing data:** 20 total nulls — 10 in `Tech Level`, 10 in `Atmosphere Quality`.

### `planet_factions.csv`

Political metadata for each planet. **200 rows** × **3 columns**.

| Column | Type | Description |
|--------|------|-------------|
| Planet Name | string | Join key (matches census `planet_name`) |
| Ruling Faction | string | Political entity: Rebel Alliance, Trade Federation, Independent, Galactic Empire |
| Federation ID | int | Numeric federation registry ID (1–200) |

> **Note:** This file retains its original column naming (spaces, title case). The merge in Question 13b handles the naming mismatch deliberately.

---

## Getting Started

### Prerequisites

- Python 3.8+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/<your-username>/basics-of-pandas.git
cd "Basics of Pandas"

# Install dependencies
pip install pandas otter-grader jupyter
```

### Launch the Notebook

```bash
jupyter notebook Pandas_Basics.ipynb
```

Or open `Pandas_Basics.ipynb` directly in VS Code, Cursor, or JupyterLab.

---

## How to Run the Project

1. **Open** `Pandas_Basics.ipynb`
2. **Run the setup cell** — imports Pandas and initializes Otter Grader
3. **Run cells in order** — each question modifies `df` or creates new variables that later questions depend on
4. **After each solution**, run the `grader.check("qXX")` cell
5. **Expected output:** `qXX results: All test cases passed!` for all 21 questions

> **Important:** Do not skip questions or run cells out of order. Questions 4–12 modify `df` in place. Questions 13a–13b create `merged_df`, which Questions 14–21 depend on.

---

## Pandas Theory & Application

This section explains the **theory** behind each major Pandas concept and **how it was applied** in this project.

---

### Phase 1: Loading & Exploring Data

#### Theory

A **DataFrame** is Pandas' core two-dimensional, labeled data structure — think of it as a spreadsheet with named rows and columns. When you load a CSV:

- Each **row** is an observation (one planet)
- Each **column** is a feature (livability, tech level, etc.)
- `.shape` returns `(rows, columns)` as a tuple
- `.describe()` computes summary statistics for numeric columns: count, mean, standard deviation, min, quartiles, max

#### Application (Questions 1–2)

```python
df = pd.read_csv("galactic_census.csv")   # Load 200×8 DataFrame
df_shape = df.shape                        # (200, 8)
summary_stats = df.describe()              # Descriptive statistics
```

**Why it matters:** Before cleaning anything, you establish the dataset's dimensions and numeric distribution. This baseline tells you the data is complete in row count but may have anomalies in value ranges — setting up the need for deeper inspection in Phase 2.

---

### Phase 2: Data Cleaning & Standardization

#### Theory

Real-world data is rarely analysis-ready. Common issues and their Pandas remedies:

| Problem | Pandas Solution |
|---------|-----------------|
| Messy column names | `.columns.str.strip()`, `.str.lower()`, `.str.replace()` |
| Wrong index | `.set_index()` to use a natural key (planet name) |
| Missing values | `.isnull().sum()` to count per column |
| Inconsistent categories | `.str.replace()` or `.map()` with a dictionary |

**Column name cleaning** uses vectorized string accessors (`.str`), which apply the string method to every column name at once — far more efficient than a loop.

**Setting an index** converts a column into row labels, enabling `.loc["Planet-102-Alpha"]` style lookups.

#### Application (Questions 3–8)

```python
# Q3: Standardize column names
df.columns = df.columns.str.strip()
df.columns = df.columns.str.lower()
df.columns = df.columns.str.replace(' ', '_')

# Q4: Planet name as index
df = df.set_index("planet_name")

# Q5: Audit missing data
null_per_col = df.isnull().sum()          # 10 nulls each in tech_level, atmosphere_quality

# Q6: Standardize star system names
df['star_system'] = df['star_system'].str.replace('Milky W.', 'Milky Way')
# ... (and three more replacements)

# Q7–Q8: Explore categories
unique_systems = df['star_system'].unique()
system_counts = df['star_system'].value_counts()
```

**Why it matters:** Standardized names prevent silent bugs (e.g., referencing `Livability Score` after renaming to `livability_score`). The index change makes every subsequent filter and merge keyed on planet identity rather than integer position. Null auditing quantifies exactly how much imputation or dropping might be needed in a production pipeline.

---

### Phase 3: Filtering & Subsetting

#### Theory

**Boolean indexing** creates a mask — a Series of `True`/`False` values aligned with DataFrame rows. Rows where the mask is `True` are returned.

```python
df[df['column'] > threshold]                    # Simple filter
df[(condition_a) & (condition_b)]             # Compound (AND)
df[(condition_a) | (condition_b)]             # Compound (OR)
```

**`.iloc`** — **i**nteger **loc**ation: select by row/column *position* (0-based, end-exclusive slicing like Python lists).

**`.loc`** — label-based: select by index label and column name.

| Accessor | Selects by | Example |
|----------|-----------|---------|
| `.iloc` | Position | `.iloc[5:10]` → rows at positions 5,6,7,8,9 |
| `.loc` | Label | `.loc["Planet-102-Alpha", "trade_volume"]` |

#### Application (Questions 9–10, 14–16)

```python
# Q9: Safe havens — compound boolean filter
safe_havens = df[(df['livability_score'] >= 8.0) & (df['crime_rate'] <= 1.0)].index

# Q10: Positional slice after sorting
top_traders_slice = df.sort_values(by='trade_volume', ascending=False).iloc[5:10]

# Q14: Filter merged data, return list of index labels
rebel_bases = merged_df[
    (merged_df['Ruling Faction'] == 'Rebel Alliance') & 
    (merged_df['livability_score'] > 7.0)
].index.tolist()

# Q16: Label-based row and column selection
subset_check = merged_df.loc[merged_df.index[:3], ['star_system', 'Ruling Faction', 'trade_volume']]
```

**Why it matters:** Filtering translates business questions ("Which planets are safe?") into executable queries. Understanding `.iloc` vs `.loc` prevents off-by-one errors and ensures you select the *right* rows when the index is non-sequential (as it is after Q4).

---

### Phase 4: Feature Engineering

#### Theory

**Feature engineering** creates new columns from existing ones to capture derived meaning. Two techniques used here:

1. **Arithmetic combination** — sum relevant metrics into a composite score
2. **Binning / discretization** — `pd.cut()` divides a continuous variable into labeled categories

```python
pd.cut(series, bins=[...], labels=[...])
```

`pd.cut` is inclusive of the left boundary and exclusive of the right by default, which is why the bins use `-inf` and `inf` as outer edges.

#### Application (Questions 11–12, 18b)

```python
# Q11: Development Index
df['development_index'] = (
    df['livability_score'] + df['tech_level'] + 
    df['resource_index'] + df['atmosphere_quality']
)

# Q12: Percentage of "elite" planets in Milky Way & Andromeda
milky_andromeda = df[(df['star_system'] == 'Milky Way') | (df['star_system'] == 'Andromeda')]
elite = milky_andromeda[
    (milky_andromeda['development_index'] >= 25) &
    ((milky_andromeda['tech_level'] >= 8.0) | (milky_andromeda['resource_index'] >= 4.0)) &
    (milky_andromeda['trade_volume'] >= 50)
]
elite_planet_pct = (len(elite) / len(milky_andromeda)) * 100   # ≈ 3.3%

# Q18b: Crime level categorization
merged_df['crime_level'] = pd.cut(
    merged_df['crime_rate'],
    bins=[-float('inf'), 2, 4, float('inf')],
    labels=['Low', 'Moderate', 'High']
)
```

**Why it matters:** Raw columns alone don't answer strategic questions. A `development_index` synthesizes four quality signals into one ranking metric. Binning `crime_rate` into tiers enables group-level analysis that would be noisy on continuous values.

---

### Phase 5: Merging Datasets

#### Theory

When data lives in multiple tables, **merging** combines them on a shared key — analogous to SQL `JOIN`.

```python
df.merge(other, left_on='col', right_on='col')   # Column-to-column
df.merge(other, left_index=True, right_on='col') # Index-to-column
```

Key concepts:

- **Left DataFrame** — the one you call `.merge()` on
- **Right DataFrame** — the one passed as the argument
- **Join key** — the column(s) or index used to match rows
- After merging, you may need `.set_index()` to restore a preferred index

#### Application (Questions 13a–13b)

```python
# Q13a: Load factions
factions = pd.read_csv("planet_factions.csv")

# Q13b: Merge census (index = planet_name) with factions (column = Planet Name)
merged_df = df.merge(factions, left_index=True, right_on='Planet Name')
merged_df = merged_df.set_index('Planet Name')
```

**Result:** A 200-row DataFrame with 10 columns — the original 8 census features plus `development_index`, `Ruling Faction`, and `Federation ID`.

**Why it matters:** The census alone cannot answer political questions ("Where are the Rebel Alliance bases?"). Merging enriches the dataset while preserving the one-row-per-planet grain.

---

### Phase 6: GroupBy & Aggregation

#### Theory

The **Split-Apply-Combine** pattern:

1. **Split** — divide data into groups (e.g., by `star_system`)
2. **Apply** — run a function on each group (mean, count, custom)
3. **Combine** — stitch results into a new DataFrame/Series

```python
df.groupby('column').agg(metric=('col', 'func'))
df.groupby('column').mean()
df.groupby('column').size()
df.groupby('column').head(n)       # Top n rows per group (after sorting)
```

**Filtered group operations** (Q18c): compute a group-level statistic, identify groups meeting a threshold, then filter the original DataFrame to only those groups.

#### Application (Questions 17–19, 18a–18c)

```python
# Q17: Per-system aggregated stats
system_stats = merged_df.groupby('star_system').agg(
    count=('star_system', 'size'),
    mean_livability=('livability_score', 'mean'),
    mean_trade=('trade_volume', 'mean')
).sort_values('mean_livability', ascending=False)

# Q18a: Count rich planets (resource_index >= 4) per system
rich_planet_counts = merged_df[merged_df['resource_index'] >= 4.0].groupby('star_system').size()

# Q18b: Mean trade & livability by system AND crime level
crime_level_stats = merged_df.groupby(['star_system', 'crime_level'])[
    ['trade_volume', 'livability_score']
].mean()

# Q18c: Keep only systems with avg livability > 5.5
avg_livability = merged_df.groupby('star_system')['livability_score'].mean()
habitable_systems = avg_livability[avg_livability > 5.5].index
habitable_systems_df = merged_df[merged_df['star_system'].isin(habitable_systems)]

# Q19: Top 3 tech planets per system
top3_tech = merged_df.sort_values('tech_level', ascending=False).groupby('star_system').head(3)[
    ['tech_level', 'star_system']
]
```

**Why it matters:** GroupBy transforms planet-level data into system-level intelligence. The IFP can now compare galaxies, identify resource-rich clusters, and profile crime-trade relationships at a meaningful granularity.

---

### Phase 7: Pivot Tables

#### Theory

A **pivot table** reshapes data to show an aggregation of values across two or more dimensions. It is syntactic sugar over `groupby`:

```python
df.pivot_table(
    values='metric',        # Column(s) to aggregate
    index='row_dim',        # Row grouping
    columns='col_dim',      # Column grouping (optional)
    aggfunc='mean'          # Aggregation function(s)
)
```

You can pass:

- Multiple `values` → multi-level columns
- Multiple `aggfunc` → multi-level column headers
- `index` and `columns` from different categorical fields → cross-tabulation

#### Application (Questions 20–21)

```python
# Q20: Trade volume summary per star system
pivot_trade = merged_df.pivot_table(
    values='trade_volume',
    index='star_system',
    aggfunc=['mean', 'median', 'max']
)

# Q21: Cross-analysis of faction × system across three metrics
faction_system_analysis = merged_df.pivot_table(
    values=['livability_score', 'tech_level', 'crime_rate'],
    index='Ruling Faction',
    columns='star_system',
    aggfunc='mean'
)
```

**Result (Q21):** A 4×12 DataFrame — 4 ruling factions as rows, 12 columns (3 metrics × 4 star systems).

**Why it matters:** Pivot tables are the fastest way to produce publication-ready summary tables. Question 21's output lets you compare, for example, average `tech_level` of the Rebel Alliance in the Milky Way vs. Alpha Centauri in a single view.

---

## Question-by-Question Reference

| Q# | Topic | Key Function(s) | Output Variable | Tests |
|----|-------|-----------------|-----------------|-------|
| 1 | Load data | `pd.read_csv()` | `df`, `df_shape` | `tests/q01.py` |
| 2 | Descriptive stats | `.describe()` | `summary_stats` | `tests/q02.py` |
| 3 | Clean column names | `.columns.str.*` | `df` (in-place) | `tests/q03.py` |
| 4 | Set index | `.set_index()` | `df` | `tests/q04.py` |
| 5 | Null detection | `.isnull().sum()` | `null_per_col` | `tests/q05.py` |
| 6 | Value standardization | `.str.replace()` | `df` (in-place) | `tests/q06.py` |
| 7 | Unique values | `.unique()` | `unique_systems` | `tests/q07.py` |
| 8 | Value counts | `.value_counts()` | `system_counts` | `tests/q08.py` |
| 9 | Boolean filter | boolean mask | `safe_havens` | `tests/q09.py` |
| 10 | Positional slice | `.sort_values()`, `.iloc` | `top_traders_slice` | `tests/q10.py` |
| 11 | Feature creation | column arithmetic | `df['development_index']` | `tests/q11.py` |
| 12 | Compound filter + % | boolean mask, `len()` | `elite_planet_pct` | `tests/q12.py` |
| 13a | Load second dataset | `pd.read_csv()` | `factions` | `tests/q13a.py` |
| 13b | Merge DataFrames | `.merge()`, `.set_index()` | `merged_df` | `tests/q13b.py` |
| 14 | Post-merge filter | boolean mask, `.tolist()` | `rebel_bases` | `tests/q14.py` |
| 15 | Multi-condition filter | boolean mask | `old_tech_worlds` | `tests/q15.py` |
| 16 | Label-based selection | `.loc` | `subset_check` | `tests/q16.py` |
| 17 | GroupBy + agg | `.groupby().agg()` | `system_stats` | `tests/q17.py` |
| 18a | Filtered GroupBy | `.groupby().size()` | `rich_planet_counts` | `tests/q18a.py` |
| 18b | Binning + GroupBy | `pd.cut()`, `.groupby()` | `crime_level_stats` | `tests/q18b.py` |
| 18c | Filter by group stat | `.groupby().mean()`, `.isin()` | `habitable_systems_df` | `tests/q18c.py` |
| 19 | Top-N per group | `.groupby().head()` | `top3_tech` | `tests/q19.py` |
| 20 | Pivot table | `.pivot_table()` | `pivot_trade` | `tests/q20.py` |
| 21 | Multi-dim pivot | `.pivot_table()` | `faction_system_analysis` | `tests/q21.py` |

---

## Key Variables Produced

After running the full notebook, these are the primary artifacts in memory:

```
df                      # Cleaned census (indexed by planet_name, 8+1 columns)
df_shape                # (200, 8)
summary_stats           # describe() output
null_per_col            # Series of null counts
unique_systems          # ndarray of 4 star systems
system_counts           # planets per system
safe_havens             # Index of safe planets
top_traders_slice       # Rows 5–9 by trade_volume rank
elite_planet_pct        # ~3.3%
factions                # Raw factions DataFrame
merged_df               # 200×10 merged DataFrame
rebel_bases             # list of planet names
old_tech_worlds         # list of planet names
subset_check            # 3-row, 3-column .loc slice
system_stats            # 4×3 groupby summary
rich_planet_counts      # Series per system
crime_level_stats       # 12×2 multi-index groupby
habitable_systems_df    # Filtered merged_df
top3_tech               # Top 3 tech planets per system
pivot_trade             # Trade volume pivot (mean/median/max)
faction_system_analysis # 4×12 faction×system pivot
```

---

## Concept Map

```
                    ┌─────────────┐
                    │  CSV Files  │
                    └──────┬──────┘
                           │ pd.read_csv()
                    ┌──────▼──────┐
                    │     df      │
                    └──────┬──────┘
           ┌───────────────┼───────────────┐
           │               │               │
    ┌──────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐
    │   Cleaning  │ │  Filtering  │ │  Features   │
    │  (Q3–Q8)    │ │  (Q9–Q10)   │ │  (Q11–Q12)  │
    └──────┬──────┘ └──────┬──────┘ └──────┬──────┘
           │               │               │
           └───────────────┼───────────────┘
                           │ .merge()
                    ┌──────▼──────┐
                    │  merged_df  │
                    └──────┬──────┘
           ┌───────────────┼───────────────┐
           │               │               │
    ┌──────▼──────┐ ┌──────▼──────┐ ┌──────▼──────┐
    │  Filtering  │ │   GroupBy   │ │   Pivot     │
    │  (Q14–Q16)  │ │  (Q17–Q19)  │ │  (Q20–Q21)  │
    └─────────────┘ └─────────────┘ └─────────────┘
```

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `grader.check()` fails on Q3+ | You likely skipped Q3 column renaming. Re-run from Q3 onward. |
| `merged_df` not found | Run Q13a and Q13b before Q14+. |
| `KeyError` on column name | Check whether you're using cleaned names (`livability_score`) vs raw (`Livability Score`). |
| `FutureWarning` on Q18b groupby | Harmless pandas deprecation warning about `observed=False`. Does not affect test results. |
| Otter not installed | Uncomment and run `# !pip install otter-grader` in the notebook. |
| Tests pass but results look wrong | Compare your variable against assertions in `tests/qXX.py`. |

---

## Future Extensions

Ideas for building on this project:

- **Impute missing values** in `tech_level` and `atmosphere_quality` (mean, median, or model-based)
- **Visualize** system_stats and pivot tables with Matplotlib or Seaborn
- **Export** cleaned `merged_df` to Parquet or SQLite
- **Add unit tests** with pytest alongside Otter doctests
- **Build a CLI** that runs the full pipeline from raw CSV to summary reports
- **Create a Dash/Streamlit dashboard** for interactive galactic census exploration

---

## Author

**Ahsan Khan** — Data analysis assignment demonstrating foundational Pandas skills through an interactive, narrative-driven Jupyter notebook.

---

*All 21 Otter Grader test cases pass. Run `Pandas_Basics.ipynb` top to bottom to reproduce the full analysis.*
