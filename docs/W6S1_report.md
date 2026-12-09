# AI-Powered FX Risk Intelligence Platform

# Week 6 – Session 1: Introduction to Explainable AI (XAI)

## 1. Introduction

The objective of this session was to introduce Explainable Artificial Intelligence (XAI) and implement SHAP (SHapley Additive exPlanations) within the existing FX Risk Intelligence Platform.

Previous project sessions focused on developing an XGBoost machine-learning model to predict financial risk using engineered foreign exchange features.

Although the model can generate predictions, understanding the factors influencing those predictions is equally important, particularly in financial risk management.

Explainable AI provides transparency by identifying how individual financial variables contribute to model outputs.

The practical work focused on integrating SHAP with the existing XGBoost model and generating an initial explanation of an individual prediction.

## 2. Environment and Installation

The SHAP library was successfully installed and integrated into the existing Python environment.

The following libraries were imported:

Pandas

NumPy

Matplotlib

SHAP

XGBoost

Installed versions:

Library

Version

Python

3.14.2

SHAP

0.54.1

XGBoost

3.4.1

The environment was successfully validated, confirming that the required libraries were accessible.

## 3. Existing XGBoost Model

The existing XGBoost model developed during Week 3 was successfully loaded using Joblib.

The original model was retained rather than retrained, ensuring consistency with previous project work.

The model was confirmed as an XGBRegressor.

The original chronological training and testing structure was also preserved.

Dataset

Observations

Training

864

Validation

180

Testing

181

Gap between datasets

5

The five-observation gap was originally introduced to reduce target overlap in the financial time-series modelling process.

### 3.1 Predictive Features

The model uses 21 engineered financial features covering three currency pairs:

GBP/USD

One-day returns

Five-day returns

Five-day volatility

Twenty-day volatility

Sixty-day volatility

Five-day momentum

Twenty-day momentum

EUR/USD

One-day returns

Five-day returns

Five-day volatility

Twenty-day volatility

Sixty-day volatility

Five-day momentum

Twenty-day momentum

USD/JPY

One-day returns

Five-day returns

Five-day volatility

Twenty-day volatility

Sixty-day volatility

Five-day momentum

Twenty-day momentum

The original test dataset was exported from the Week 3 notebook and successfully imported into the Week 6 environment.

The resulting dataset contained 181 observations and 21 predictive features.

Feature names and column ordering were successfully validated against the existing XGBoost model.

## 4. SHAP Implementation

SHAP was integrated using its TreeExplainer functionality, which is specifically suited to tree-based machine-learning models such as XGBoost.

The following implementation was used:

explainer = shap.TreeExplainer(model)

shap_values = explainer(X_test)

SHAP successfully calculated the contribution of every feature across all test observations.

The resulting SHAP output had the following dimensions:

Measurement

Result

Test observations

181

Predictive features

21

Total feature contributions

3,801

This established the foundation for both local and global model interpretation.

## 5. Individual Prediction Analysis

The first test observation was selected to demonstrate how SHAP explains an individual model prediction.

The baseline prediction was:

0.00509967

The baseline represents the expected model output used as the starting point for calculating individual feature contributions.

### 5.1 Feature Contributions

The following table presents the five largest contributions in absolute terms for the first observation.

Feature

SHAP Contribution

Direction

EURUSD_Volatility_60D

-0.000571

Negative

GBPUSD_Volatility_60D

-0.000429

Negative

USDJPY_Return_5D

+0.000332

Positive

GBPUSD_Volatility_5D

+0.000291

Positive

GBPUSD_Volatility_20D

-0.000273

Negative

Positive SHAP values increase the model output relative to its baseline, whereas negative values decrease it.

### 5.2 Interpretation

The results highlighted several interesting relationships within the model.

Long-term volatility

EUR/USD and GBP/USD sixty-day volatility produced the two largest negative contributions.

This indicates that these variables reduced the predicted output for the selected observation.

Short-term volatility

GBP/USD five-day volatility increased the prediction, whereas its twenty-day and sixty-day volatility reduced it.

This demonstrates that the model responds differently to volatility measured over different time horizons.

Currency returns

USD/JPY five-day returns produced a positive contribution, increasing the model output relative to its baseline.

These results demonstrate how multiple financial indicators contribute to individual model predictions.

However, SHAP contributions describe the model's learned relationships and should not be interpreted as evidence of causal relationships between financial variables and market risk.

## 6. SHAP Prediction Validation

An important part of the implementation was verifying that the SHAP contributions accurately reconstructed the original XGBoost prediction.

The following relationship was used:

Model prediction = Baseline prediction + Sum of SHAP contributions.

The actual prediction verification produced:

Measurement

Result

XGBoost prediction

0.0044767177

SHAP reconstructed prediction

0.004476715

Difference

0.00000000279

The negligible difference confirms that the SHAP decomposition accurately reproduces the XGBoost model output.

The individual contribution values displayed in the notebook were rounded for presentation. Therefore, summing those rounded values may produce a slightly different result from the reconstruction using the full-precision SHAP values.

## 7. SHAP Visualisation

A SHAP waterfall chart was generated for the first test observation.

The visualisation demonstrates how individual financial features influence the model prediction.

The chart identifies:

The baseline prediction.

Features increasing the prediction.

Features decreasing the prediction.

The final model output.

The waterfall chart highlighted the influence of longer-term volatility and shorter-term currency returns.

The visualisation was successfully saved to:

outputs/W6S1_shap_waterfall.png

This provides a visual explanation of an individual XGBoost prediction and establishes the foundation for incorporating explainability into future risk outputs.

## 8. Key Findings

The session successfully demonstrated that SHAP can be integrated with the existing XGBoost FX risk model.

The main findings were:

The existing XGBoost model was successfully connected to SHAP without retraining.

The original 181-observation test dataset was preserved.

All 21 predictive features were successfully validated.

SHAP calculated 3,801 individual feature contributions.

Longer-term volatility variables were influential in the first individual explanation.

Different volatility horizons produced different contributions to the model output.

The SHAP prediction reconstruction closely matched the original XGBoost prediction.

A waterfall visualisation was successfully generated and saved.

An important distinction is that these findings relate to one individual observation. They do not yet establish which features are most important across the entire test dataset.