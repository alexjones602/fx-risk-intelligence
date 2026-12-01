# AI-Powered FX Risk Intelligence Platform

## Week 4 – Session 3: Model Overfitting, Weaknesses and Final Model Selection

## 1. Introduction

The purpose of this session was to evaluate the predictive performance of the machine learning models developed for the AI-Powered FX Risk Intelligence Platform. The analysis focused on identifying potential overfitting, assessing model generalisation and selecting the most appropriate model for forecasting GBP/USD, EUR/USD and USD/JPY.

Two machine learning algorithms were evaluated: Random Forest and XGBoost. Their performance was assessed using historical prediction results and three validation folds, with particular attention given to out-of-sample accuracy and forecast bias.

## 2. Model Evaluation Methodology

The analysis used walk-forward validation to assess how effectively each model could predict observations outside its training data.

Three validation folds were used, with a five-observation training gap. This approach allowed the models to be evaluated across different periods rather than relying on a single train-test split.

The analysis examined the following performance measures:

| Metric | Purpose |
|---|---|
| RMSE | Measures the average magnitude of prediction errors, penalising larger errors |
| MAE | Measures the average absolute difference between actual and predicted values |
| R² | Measures how much variation in the target variable is explained by the model |
| Generalisation Gap | Measures the difference between training and testing RMSE |
| RMSE Ratio | Compares testing RMSE against training RMSE |
| Forecast Bias | Identifies whether predictions systematically overestimate or underestimate actual values |

A final model selection scorecard was produced to compare the performance of both algorithms across all three currency pairs.

## 3. Model Performance Results

The following table presents the average out-of-sample performance across the three validation folds.

| Currency | Model | Test RMSE | Test MAE | Test R² |
|---|---|---:|---:|---:|
| EUR/USD | Random Forest | 0.001909 | 0.001609 | -1.052164 |
| EUR/USD | XGBoost | 0.002012 | 0.001682 | -1.286392 |
| GBP/USD | Random Forest | 0.001643 | 0.001359 | -0.400772 |
| GBP/USD | XGBoost | 0.001664 | 0.001353 | -0.442445 |
| USD/JPY | Random Forest | 0.003421 | 0.002918 | -1.202731 |
| USD/JPY | XGBoost | 0.003537 | 0.003008 | -1.344855 |

Random Forest achieved the lowest test RMSE for all three currency pairs, making it the stronger model under this particular selection criterion.

GBP/USD demonstrated the strongest predictive performance, recording the lowest test RMSE and the least negative R² values. Conversely, USD/JPY produced the highest prediction errors, suggesting that its exchange rate movements were more difficult for the models to forecast.

Importantly, all six test R² values were negative. This indicates that the models performed worse than a simple benchmark that predicts the mean actual value over the relevant test observations. Consequently, although Random Forest performed better relative to XGBoost, neither model demonstrated strong out-of-sample predictive accuracy.

## 4. Overfitting and Generalisation Analysis

The generalisation gap was calculated by comparing training RMSE against testing RMSE.

| Currency | Model | Training RMSE | Testing RMSE | RMSE Gap | RMSE Ratio |
|---|---|---:|---:|---:|---:|
| EUR/USD | Random Forest | 0.001344 | 0.001909 | 0.000565 | 1.421 |
| EUR/USD | XGBoost | 0.001312 | 0.002012 | 0.000700 | 1.538 |
| GBP/USD | Random Forest | 0.001545 | 0.001643 | 0.000099 | 1.064 |
| GBP/USD | XGBoost | 0.001445 | 0.001664 | 0.000219 | 1.151 |
| USD/JPY | Random Forest | 0.001817 | 0.003421 | 0.001604 | 1.871 |
| USD/JPY | XGBoost | 0.001773 | 0.003537 | 0.001764 | 1.978 |

Testing errors were higher than training errors across all currency pairs and both models. This indicates a deterioration in predictive performance when the models were applied to unseen observations.

GBP/USD displayed the smallest generalisation gaps, suggesting more consistent performance between training and testing data. USD/JPY displayed the largest gaps, indicating greater difficulty generalising to unseen data.

XGBoost recorded a larger generalisation gap than Random Forest for all three currency pairs. This suggests that Random Forest demonstrated comparatively better generalisation in this evaluation.

## 5. Forecast Bias Analysis

Forecast bias was examined to determine whether the models systematically overpredicted or underpredicted actual returns.

| Currency | Model | Mean Bias | Overprediction Rate |
|---|---|---:|---:|
| EUR/USD | Random Forest | 0.000831 | 73.71% |
| EUR/USD | XGBoost | 0.000928 | 74.25% |
| GBP/USD | Random Forest | 0.000610 | 70.46% |
| GBP/USD | XGBoost | 0.000552 | 67.48% |
| USD/JPY | Random Forest | 0.001662 | 73.98% |
| USD/JPY | XGBoost | 0.001742 | 73.17% |

Both models displayed positive mean forecast bias and overprediction rates above 67% across all currency pairs.

This indicates a tendency for the models to overestimate actual returns. The highest mean bias was recorded for USD/JPY, reinforcing the earlier finding that this currency pair presented the greatest forecasting difficulty.

## 6. Data and Model Validation

Several validation checks were performed to assess the reliability of the prediction results.

The combined prediction dataset contained 2,214 observations, with 369 predictions for each currency and model combination.

Each combination contained 123 observations per validation fold.

The validation process confirmed:

- No missing values were identified in the prediction dataset.
- All currency pairs contained the expected number of predictions.
- All three validation folds contained 123 observations per model and currency pair.
- RMSE and MAE calculations were independently recalculated and matched the original results.

These checks provide confidence in the consistency of the reported evaluation metrics.

## 7. Final Model Selection

Based on the final model selection scorecard, Random Forest was ranked first for GBP/USD, EUR/USD and USD/JPY because it recorded the lowest test RMSE in each case.

However, this selection should be interpreted as a relative comparison rather than evidence that Random Forest is an accurate forecasting model.

The negative R² values, positive forecast bias and differences between training and testing errors highlight limitations in the predictive performance of both algorithms.

Random Forest is therefore the preferred model for further investigation, but additional refinement and testing would be required before considering it suitable for practical FX forecasting.

## 8. Conclusion

The session demonstrated the importance of evaluating machine learning models beyond their training performance. Although both Random Forest and XGBoost achieved relatively low training errors, their performance deteriorated when applied to unseen observations.

Random Forest consistently outperformed XGBoost in terms of test RMSE and generalisation gap across all three currency pairs. GBP/USD produced the strongest results, while USD/JPY presented the greatest forecasting challenges.

Nevertheless, negative out-of-sample R² values and systematic overprediction indicate that neither model currently provides sufficiently strong predictive performance.

Overall, the findings highlight the importance of walk-forward validation, generalisation analysis and forecast bias assessment when selecting machine learning models for financial time-series applications.

The next stage should focus on improving model robustness and investigating whether additional features, alternative model specifications or different forecasting approaches can improve out-of-sample performance.