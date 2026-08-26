# Cement Demand Forecasting and Inventory Optimisation

## Project Overview

This project develops an end-to-end cement demand forecasting and inventory decision-support system for multiple construction sites.

The solution combines operational construction data, weather information, machine-learning forecasting, inventory optimisation, an interactive Plotly Dash dashboard, and Docker containerisation.

The overall aim is to improve cement planning by supporting:

- demand forecasting;
- inventory availability;
- reorder decisions;
- silo-capacity control;
- stockout reduction; and
- management visibility.

---

## Business Problem

Construction sites require adequate cement availability to support planned pours, while excessive inventory can increase storage risk and operational inefficiency.

The project therefore addresses two linked questions:

1. **How much cement is likely to be required?**
2. **Given forecast demand and current inventory, when and how much should be reordered?**

The final model was evaluated over an **8-week (56-day) forecasting period**.

---

## Dataset

The original dataset contained **32,880 site-day records** covering:

- **30 construction sites**
- **3 cement types**
- Period: **January 2022 to December 2024**

Key variables included:

- `site_id`
- `cement_type`
- `planned_pour_tonnes`
- `consumed_tonnes`
- `opening_inventory_tonnes`
- `deliveries_tonnes`
- `closing_inventory_tonnes`
- `rain_mm`
- `avg_temp_c`
- `silo_capacity`

After feature engineering and preparation, the final modelling dataset contained:

- **31,980 observations**
- **18 variables**
- **97.26% of the original records retained**
- **0 remaining missing values**
- **0 duplicate site-date records**

---

## Project Workflow

```text
Raw Cement Data
        ↓
Data Audit and Cleaning
        ↓
Exploratory Data Analysis
        ↓
Feature Engineering
        ↓
Time-Based Train / Validation / Test Split
        ↓
Baseline Forecasting
        ↓
Random Forest
        ↓
Gradient Boosting
        ↓
Weather-Enhanced Gradient Boosting
        ↓
Final Model Testing
        ↓
Inventory Optimisation
        ↓
Reorder Recommendations
        ↓
Interactive Plotly Dash Dashboard
        ↓
Docker Image
        ↓
Docker Container
```

---

## 1. Data Audit and Preparation

The initial data audit examined:

- dataset structure;
- missing values;
- duplicate records;
- date consistency;
- inventory information;
- silo capacity;
- cement consumption; and
- data suitability for modelling.

The original dataset contained **32,880 records**.

Following feature engineering and removal of observations without sufficient historical information for lag and rolling features, the final modelling dataset contained **31,980 records**, representing **97.26% retention** of the original dataset.

The final modelling dataset contained no remaining missing values and no duplicate site-date records.

---

## 2. Exploratory Data Analysis

Exploratory analysis was undertaken to understand patterns and potential drivers of cement demand.

The analysis considered:

- cement consumption over time;
- differences between construction sites;
- cement types;
- planned pour quantities;
- rainfall;
- temperature;
- inventory behaviour; and
- relationships between operational variables and cement consumption.

The analysis indicated that planned construction activity was an important predictor of realised cement demand.

Weather information, particularly rainfall, was also considered because adverse weather can affect construction activity and therefore actual cement consumption.

---

## 3. Feature Engineering

Features were created to represent operational, temporal, historical-demand and weather conditions.

### Operational Features

- Site ID
- Cement type
- Planned pour quantity

### Calendar Features

- Year
- Month
- Week of year
- Day of week
- Quarter
- Weekend indicator

### Historical Demand Features

- 1-day demand lag
- 7-day demand lag
- 14-day demand lag
- 7-day rolling mean
- 30-day rolling mean

### Weather Features

- Rainfall
- Average temperature

The final modelling dataset contained **31,980 observations and 18 variables**.

---

## 4. Time-Based Data Splitting

Because this is a forecasting problem, the dataset was split chronologically rather than randomly.

| Dataset | Period | Records |
|---|---|---:|
| Training | 31 Jan 2022 – 6 Sep 2024 | 28,500 |
| Validation | 7 Sep 2024 – 5 Nov 2024 | 1,800 |
| Test | 6 Nov 2024 – 31 Dec 2024 | 1,680 |

The validation period covered **60 days**, while the final test period covered **56 days**.

This approach ensured that the models were evaluated using future observations that were not used during model training.

---

## 5. Forecasting Models

Several forecasting approaches were evaluated.

### 30-Day Site Baseline

A simple historical baseline was first established using recent site-level demand.

Validation performance:

- **MAE: 11.11 tonnes**
- **RMSE: 14.73 tonnes**
- **WAPE: 48.78%**

### Random Forest

A Random Forest regression model was then developed using operational and calendar predictors.

Validation performance:

- **MAE: 6.17 tonnes**
- **RMSE: 9.94 tonnes**
- **WAPE: 27.08%**

### Gradient Boosting

Gradient Boosting produced a further improvement.

Validation performance:

- **MAE: 5.99 tonnes**
- **RMSE: 9.75 tonnes**
- **WAPE: 26.29%**

### Weather-Enhanced Gradient Boosting

Rainfall and average temperature were subsequently added to the Gradient Boosting model.

Validation performance:

- **MAE: 4.06 tonnes**
- **RMSE: 6.95 tonnes**
- **WAPE: 17.83%**

This was the strongest validation performance and the weather-enhanced model was therefore selected for final evaluation.

---

## 6. Model Performance Comparison

| Model | MAE (tonnes) | RMSE (tonnes) | WAPE |
|---|---:|---:|---:|
| 30-Day Site Baseline | 11.11 | 14.73 | 48.78% |
| Random Forest | 6.17 | 9.94 | 27.08% |
| Gradient Boosting | 5.99 | 9.75 | 26.29% |
| Weather-Enhanced Gradient Boosting | **4.06** | **6.95** | **17.83%** |

The Weather-Enhanced Gradient Boosting model achieved the best validation performance across all three evaluation metrics.

---

## 7. Final Test Performance

The selected models were subsequently evaluated on the completely unseen **56-day test period from 6 November to 31 December 2024**.

### Operational Gradient Boosting

- **MAE: 6.06 tonnes**
- **RMSE: 9.73 tonnes**
- **WAPE: 25.61%**

### Weather-Enhanced Gradient Boosting

- **MAE: 4.42 tonnes**
- **RMSE: 7.54 tonnes**
- **WAPE: 18.65%**

The weather-enhanced model therefore remained the stronger model on unseen test data.

Its validation WAPE of **17.83%** and final test WAPE of **18.65%** also indicated reasonably consistent performance between validation and unseen test data.

---

## 8. Feature Importance

Random Forest feature importance showed that `planned_pour_tonnes` was the dominant predictor.

The leading features included:

| Feature | Importance |
|---|---:|
| Planned pour tonnes | 0.7816 |
| Week of year | 0.0570 |
| Day of week | 0.0313 |
| Year | 0.0192 |
| Month | 0.0146 |

The analysis indicates that planned construction activity is particularly important for forecasting cement demand, while calendar, site and cement-type information provide additional predictive information.

---

## 9. Inventory Data Quality Assessment

Before generating inventory recommendations, reported inventory values were checked against silo capacity.

The assessment found:

- **978 records** with valid inventory information;
- **702 records** requiring data review; and
- **58.21%** of test observations were eligible for automated inventory optimisation.

Approximately **41.79%** of opening-inventory records exceeded the corresponding reported silo capacity.

Rather than generating potentially misleading recommendations from physically inconsistent records, these observations were classified as:

**Data review**

This provides an additional data-quality control within the decision-support system.

---

## 10. Inventory Optimisation

Forecast demand was converted into site-level inventory recommendations.

A safety-stock allowance of **4.42 tonnes** was incorporated based on the MAE of the final Weather-Enhanced Gradient Boosting model.

Required stock was calculated conceptually as:

```text
Required Stock
    =
Forecast Demand
    +
Safety Stock
```

The initial reorder requirement was determined as:

```text
Reorder Quantity
    =
Maximum of:

0

or

Required Stock - Opening Inventory
```

The recommended delivery was subsequently constrained by the available physical silo capacity.

This prevents the system from recommending a delivery greater than the available storage space.

---

## 11. Inventory Optimisation Results

Across the **1,680 site-day test observations**, the decision-support system produced:

| Inventory Decision | Number of Records |
|---|---:|
| Reorder | 693 |
| No Reorder | 285 |
| Data Review | 702 |
| **Total** | **1,680** |

For eligible observations requiring replenishment:

- **Total recommended delivery: 20,195.21 tonnes**
- **Average recommended delivery: 29.14 tonnes per reorder event**

The system therefore translates demand forecasts into operational replenishment recommendations while accounting for forecast uncertainty, existing inventory and silo capacity.

---

## 12. Interactive Dashboard

An interactive dashboard was developed using **Plotly Dash**.

The dashboard provides management with:

- total site-day observations;
- number of reorder alerts;
- number of no-reorder decisions;
- number of data-review alerts;
- total recommended deliveries;
- construction-site selection;
- actual versus forecast cement demand;
- comparison of operational and weather-enhanced forecasts;
- daily recommended cement deliveries; and
- an inventory decision table.

The inventory decision table displays information including:

- date;
- opening inventory;
- required stock;
- silo capacity;
- recommended delivery; and
- reorder decision.

Selecting a construction site dynamically updates the forecasting chart, reorder chart and inventory decision information.

---

## 13. Docker Containerisation

The Dash application was containerised using Docker to improve portability and reproducibility.

The Docker image was successfully created as:

```text
cement-demand-dashboard:latest
```

### Build the Docker Image

From the main project directory:

```powershell
docker build -f dashboard/Dockerfile -t cement-demand-dashboard .
```

### Run the Docker Container

```powershell
docker run -p 8050:8050 cement-demand-dashboard
```

When the container is running, the dashboard can be accessed locally at:

```text
http://127.0.0.1:8050
```

The dashboard was successfully tested inside the Docker container.

---

## 14. Project Structure

```text
Cement_Demand_Forecasting/
│
├── 01_data_audit.ipynb
├── 02_demand_eda.ipynb
├── 03_feature_engineering.ipynb
├── 04_model_development.ipynb
├── 05_inventory_optimization.ipynb
│
├── data/
│   ├── MIG_Cement_Records (6).db
│   └── processed/
│       └── cement_demand_features.csv
│
├── models/
│
├── outputs/
│   ├── final_test_predictions.csv
│   └── inventory_recommendations.csv
│
├── dashboard/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
└── README.md
```

---

## 15. Technologies Used

The project used:

- Python
- pandas
- NumPy
- scikit-learn
- Random Forest Regression
- Histogram Gradient Boosting Regression
- Plotly
- Dash
- SQLite
- joblib
- Docker
- Jupyter Notebook
- Visual Studio Code

---

## 16. Key Findings

The project demonstrated that machine-learning models substantially improved cement-demand forecasting compared with a simple historical baseline.

The baseline model produced:

- **MAE: 11.11 tonnes**
- **RMSE: 14.73 tonnes**
- **WAPE: 48.78%**

Random Forest improved performance to:

- **MAE: 6.17 tonnes**
- **RMSE: 9.94 tonnes**
- **WAPE: 27.08%**

Gradient Boosting further improved performance to:

- **MAE: 5.99 tonnes**
- **RMSE: 9.75 tonnes**
- **WAPE: 26.29%**

Adding weather information produced the strongest validation results:

- **MAE: 4.06 tonnes**
- **RMSE: 6.95 tonnes**
- **WAPE: 17.83%**

On the final unseen test dataset, the Weather-Enhanced Gradient Boosting model achieved:

- **MAE: 4.42 tonnes**
- **RMSE: 7.54 tonnes**
- **WAPE: 18.65%**

The results demonstrate the value of combining planned construction activity with environmental information when forecasting cement demand.

---

## 17. Conclusion

This project successfully developed an end-to-end cement demand forecasting and inventory optimisation system.

The Weather-Enhanced Gradient Boosting model provided the strongest forecasting performance, achieving a final test **MAE of 4.42 tonnes, RMSE of 7.54 tonnes and WAPE of 18.65%**.

The forecasting results were subsequently converted into inventory decisions. Across the 1,680 test observations, the system generated **693 reorder recommendations, 285 no-reorder decisions and 702 data-review alerts**.

For valid replenishment observations, the system recommended a total delivery of **20,195.21 tonnes**, with an average of **29.14 tonnes per reorder event**.

The final solution integrates:

**data preparation → exploratory analysis → feature engineering → machine learning → demand forecasting → inventory optimisation → interactive dashboard → Docker containerisation.**

The project therefore demonstrates how data science and machine-learning techniques can be translated from predictive modelling into an operational decision-support system for construction-material planning.