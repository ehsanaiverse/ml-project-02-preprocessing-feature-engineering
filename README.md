# Project 02: Data Cleaning and Feature Engineering with a scikit-learn Pipeline

This project turns the raw EPA `vehicles.csv` file into clean, **model-ready features** with a scikit-learn `Pipeline` and `ColumnTransformer`. A simple sanity check then shows that the engineered features help a model predict fuel economy. This is **Project 2 of 15** in my Machine Learning portfolio, which uses one dataset throughout.

![Model comparison](results/figures/chart3_model_comparison.png)

## 1. Project Overview

| | |
|---|---|
| **Goal** | Clean the raw data, create useful features, and build a reusable preprocessing Pipeline |
| **Techniques** | Missing-value cleaning, feature engineering, imputation, one-hot encoding, scaling, Pipeline, ColumnTransformer, group train/test split |
| **Sanity-check models** | DummyRegressor vs LinearRegression (raw vs engineered features) |
| **Target** | `comb08`, combined fuel economy in miles per gallon (MPG) |
| **Tools** | Python, pandas, NumPy, Matplotlib, scikit-learn, Jupyter Notebook |
| **Notebook** | [`notebooks/02_preprocessing_feature_engineering.ipynb`](notebooks/02_preprocessing_feature_engineering.ipynb) |

## 2. Dataset

- **Source:** U.S. EPA and U.S. DOE, [FuelEconomy.gov](https://www.fueleconomy.gov/feg/download.shtml)
- **File:** `vehicles.csv.zip`, downloaded on 28 Nov 2026 (50,744 rows x 84 columns, model years 1984-2027)
- **Used here:** 43,226 normal gasoline vehicles, model years 1984-2026. Electric cars are excluded because their fuel economy is measured in MPGe, a different unit.
- **License:** public domain (U.S. government data). This project is not endorsed by EPA or DOE.

The full dataset is not stored in this repository. Download it with `python src/download_data.py`. A 500-row sample is included in `data/sample/`. See [`data/README.md`](data/README.md).

## 3. Key Concepts (in simple words)

| Concept | What it means |
|---|---|
| **Missing values** | Empty cells (`NaN`) and the code `-1` ("not available"). We turn `-1` into `NaN` so that pandas and scikit-learn recognise it as missing. |
| **Feature engineering** | Creating new input columns that describe the data better, e.g. the number of gears taken from the text `"Automatic (S6)"`. |
| **Imputation** (`SimpleImputer`) | Filling missing values: numbers with the **median**, text with the **most frequent** value. |
| **One-hot encoding** (`OneHotEncoder`) | Turning a text category into 0/1 columns. `trans_type = "Manual"` becomes `trans_type_Automatic = 0` and `trans_type_Manual = 1`. |
| **Scaling** (`StandardScaler`) | Rescaling each numeric column to mean 0 and standard deviation 1, so that columns like `year` (≈ 2000) and `displ` (≈ 3) are comparable. |
| **ColumnTransformer** | Applies different preparation steps to numeric and text columns. |
| **Pipeline** | Chains all steps and the model into one object. Everything is learned from the **training data only**, and the same steps are applied to new data. |
| **Group split** (`GroupShuffleSplit`) | Keeps all rows of the same car model (`baseModel`) in either training or test, so the model is tested on car models it has never seen. |
| **DummyRegressor** | A "no skill" baseline that always predicts the average. A real model must beat it. |
| **LinearRegression** | Learns a straight-line formula: MPG = a + b·year + c·displ + ... It chooses the weights that make the squared prediction errors as small as possible. |

## 4. Steps

1. **Load** the data with pandas.
2. **Clean missing values:** replace `""` and `-1` with `NaN`.
3. **Filter** to normal gasoline vehicles, model years ≤ 2026.
4. **Remove leakage columns** (see the table below).
5. **Engineer 5 features:**

   | New feature | Made from | Example |
   |---|---|---|
   | `trans_type` | `trany` (first word) | `"Automatic (S6)"` -> `Automatic` |
   | `n_gears` | `trany` (first number) | `"Automatic (S6)"` -> `6` |
   | `vehicle_type` | `VClass` (35 labels -> 5 types) | `"Small Sport Utility Vehicle 4WD"` -> `SUV` |
   | `displ_per_cyl` | `displ / cylinders` | 3.0 L / 6 -> `0.5` |
   | `is_turbo` | `tCharger` | `"T"` -> `1`, empty -> `0` |

6. **Split** 80/20 by `baseModel` groups (`random_state=42`).
7. **Build the Pipeline:**
   - numeric columns -> median imputer -> StandardScaler;
   - text columns -> most-frequent imputer -> OneHotEncoder;
   - both combined in a ColumnTransformer, followed by the model.
8. **Sanity check:** compare DummyRegressor, LinearRegression on raw features (`year`, `displ`, `cylinders`), and LinearRegression on all 9 engineered features.

## 5. Leakage Control

**Data leakage** means giving the model inputs that already contain the answer. These columns are never used as inputs:

| Excluded column | Why it leaks `comb08` |
|---|---|
| `city08` | city MPG: `comb08` is calculated from it |
| `highway08` | highway MPG: `comb08` is calculated from it |
| `co2` | tailpipe CO2 per mile, calculated from fuel used per mile |
| `co2TailpipeGpm` | another version of the same CO2 value |
| `fuelCost08` | yearly fuel cost, calculated from MPG |
| `barrels08` | yearly barrels of oil, calculated from MPG |
| `eng_dscr` | free-text engine notes that contain hints from the test results |

## 6. Results

### Cleaning

![Missing values before and after cleaning](results/figures/chart1_missing_before_after.png)

- **195,958 hidden `-1` values** were turned into `NaN`.
- `co2`, `feScore` and `ghgScore` looked complete, but are actually about 63% missing.
- After the Pipeline, the 9 input columns become **20 numeric columns with 0 missing values**.

### Engineered feature example

![MPG by number of gears](results/figures/chart2_mpg_by_gears.png)

- From 5 to 9 gears, median MPG rises from 20 to 22.
- 10-gear vehicles are mostly pickups and SUVs (71%), so their MPG is lower.
- The "1 gear" bar is a known weakness of the simple rule: these 44 vehicles are CVTs written as `"AV-S1"`.

### Sanity check (test set: 8,460 rows of car models never seen in training)

| Model | MAE (MPG) | RMSE (MPG) | R² |
|---|---|---|---|
| DummyRegressor (always predicts the average) | 3.590 | 4.549 | -0.009 |
| LinearRegression, raw features (3) | 2.078 | 2.652 | 0.657 |
| **LinearRegression, engineered features (9)** | **1.633** | **2.109** | **0.783** |

- **MAE:** average prediction error in MPG (lower is better).
- **RMSE:** like MAE, but large errors count more (lower is better).
- **R²:** share of the variation in MPG that the model explains (1 = perfect, 0 = no better than the average).

![Predicted vs actual](results/figures/chart4_predicted_vs_actual.png)

Most predictions are close to the perfect-prediction line. The straight-line model struggles at the extremes: very efficient small cars and very large engines such as the 8-litre Dodge Viper.

## 7. Conclusion

- Cleaning, feature engineering and a Pipeline turned the raw EPA file into clean, fully numeric features without leakage.
- With the engineered features, the **same LinearRegression model made 21% smaller errors** (MAE 2.08 -> 1.63 MPG).
- **Limitations:**
  - the simple `n_gears` rule misreads 44 CVTs as "1 gear";
  - LinearRegression cannot model curved relationships;
  - the results come from one train/test split.
- **Next:** Project 03, Linear and Polynomial Regression of fuel consumption.

## 8. How to Run

### Option A: VS Code (on your computer)

```bash
git clone https://github.com/ehsanaiverse/ml-project-02-preprocessing-feature-engineering.git
cd ml-project-02-preprocessing-feature-engineering
python -m venv .venv
.venv\Scripts\activate            # on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/download_data.py
```

Then open `notebooks/02_preprocessing_feature_engineering.ipynb` in VS Code (with the Python and Jupyter extensions installed), select the `.venv` kernel, and click **Run All**.

### Option B: Google Colab

1. In Colab, choose **File -> Open notebook -> GitHub** and open `notebooks/02_preprocessing_feature_engineering.ipynb` from this repository.
2. Insert a new code cell at the very top, paste the following, and run it:

```
!git clone https://github.com/ehsanaiverse/ml-project-02-preprocessing-feature-engineering.git
%cd ml-project-02-preprocessing-feature-engineering
!python src/download_data.py
%cd notebooks
```

3. Choose **Runtime -> Run all**. No GPU is needed.

**Quick test without downloading:** set `USE_SAMPLE = True` in Step 2 of the notebook to use the 500-row sample. The scores will differ, because the sample is small.

## Repository Structure

```
ml-project-02-preprocessing-feature-engineering/
├── README.md
├── requirements.txt
├── .gitignore
├── notebooks/
│   └── 02_preprocessing_feature_engineering.ipynb
├── src/
│   └── download_data.py
├── data/
│   ├── README.md
│   ├── raw/                         # full dataset goes here (not uploaded to GitHub)
│   └── sample/
│       └── vehicles_sample_500.csv
└── results/
    └── figures/                     # the 4 charts
```

## Attribution

Data: U.S. EPA / U.S. DOE, FuelEconomy.gov (public domain).
Author: Ehsan Ullah, BS Artificial Intelligence, Machine Learning course project, 2026.
