# Retail Sales Forecasting — ML Model Comparison

## 1. Project Objective

The objective is to build a machine learning model
that predicts retail sales revenue using historical
monthly sales data.

## 2. Dataset Overview

- Source: Online Retail Cleaned Dataset
- Original transaction records: 530,104
- Monthly observations: 13
- ML-ready records: 11
- Training records: 8
- Testing records: 3

## 3. Feature Engineering

The following features were created:

- Year
- MonthNumber
- MonthSin
- MonthCos
- PreviousMonthRevenue
- RevenueTwoMonthsAgo

Target variable: TotalRevenue

## 4. Models Tested

### Model 1: Linear Regression

Baseline chronological evaluation.

- MAE: 380048.57
- RMSE: 474558.12
- R2 Score: -0.7621

### Model 2: Seasonal Linear Regression

Additional seasonal features were introduced.

- MAE: 382844.71
- RMSE: 461132.15
- R2 Score: -0.6638

### Model 3: Random Forest Regressor

A Random Forest model was trained using
100 estimators and maximum depth of 3.

- MAE: 400416.30
- RMSE: 465449.86
- R2 Score: -0.6951

## 5. Model Comparison

| Model | MAE | RMSE | R2 |
|---|---:|---:|---:|
| Linear Regression | 380048.57 | 474558.12 | -0.7621 |
| Seasonal Linear Regression | 382844.71 | 461132.15 | -0.6638 |
| Random Forest | 400416.30 | 465449.86 | -0.6951 |

## 6. Final Findings

Seasonal Linear Regression achieved the lowest
RMSE and highest R2 score among the three models.

However, all models produced negative R2 scores
on the chronological test set.

The results indicate that the current dataset
is insufficient for reliable sales forecasting.

## 7. Limitations

- Only 13 months of historical observations.
- Only 11 records available after feature engineering.
- Only 3 observations used for testing.
- Limited historical information for identifying
  seasonal and long-term patterns.

## 8. Conclusion

The project successfully implemented and compared
Linear Regression and Random Forest models.

The experiment demonstrates the machine learning
workflow, feature engineering, model training,
prediction and evaluation.

More historical data is required to develop
a reliable retail sales forecasting model.

## Future Sales Prediction

The Linear Regression model was used to generate an experimental
sales forecast for January 2012.

- Predicted Month: January 2012
- Predicted Revenue: 498,578.30
- Model Used: Linear Regression

### Forecast Visualization

The historical revenue trend and January 2012 predicted revenue
are shown in `visualizations/future_sales_forecast.png`.

### Forecast Limitations

The dataset contains only 13 monthly observations, and December
2011 contains partial-month data. The model also showed weak
performance on the chronological test dataset.

Therefore, this forecast is experimental and should not be
treated as a reliable business prediction.