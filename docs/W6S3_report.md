# AI-Powered FX Risk Intelligence Platform

# Week 6 – Session 3: Integrating Explainability into FX Risk Outputs

## 1. Introduction

The objective of this session was to integrate explainable artificial intelligence (XAI) into the FX Risk Intelligence Platform, transforming machine-learning forecasts into outputs that can be interpreted and understood by financial risk analysts.

Previous sessions concentrated on developing and evaluating machine-learning models, particularly XGBoost, and investigating their ability to forecast foreign exchange volatility.

This session extended that work by combining local SHAP explanations, financial interpretations, historical volatility analysis and comparative model evaluation into a consolidated FX risk reporting framework.

The ultimate objective was to move beyond producing numerical predictions and develop a platform capable of explaining why a particular volatility forecast was generated and what the results mean from a financial risk perspective.

## 2. Loading the Trained Model and Evaluation Data

The session began by loading the previously trained XGBoost model from:

models/xgboost/xgboost_model.pkl

The model was loaded using Joblib, allowing the existing trained model to be reused without repeating the training process.

The evaluation dataset was subsequently loaded from:

outputs/evaluation/predictions.csv

The dataset contained 181 observations and five columns:

Date

Actual_Volatility

XGBoost_Predicted

Random_Forest_Predicted

GARCH_Predicted

The test dataset was also recovered from the saved SHAP artefact:

outputs/SHAP/X_test_w6.pkl

This provided the feature observations required to calculate local SHAP explanations.

The dataset contained 21 explanatory features covering GBP/USD, EUR/USD and USD/JPY returns, volatility and momentum indicators.

A feature consistency check confirmed that the trained XGBoost model and the test dataset contained the same 21 features.

This was important to ensure that the model received the correct inputs when generating predictions and explanations.

## 3. Local SHAP Explainability

The next stage concentrated on explaining individual model predictions using SHAP (SHapley Additive exPlanations).

A SHAP TreeExplainer was created using the trained XGBoost model:

explainer = shap.TreeExplainer(xgb_model)

SHAP values were then calculated across the 181 test observations.

The resulting SHAP matrix contained 181 observations and 21 features.

Unlike global feature importance, which describes the overall influence of variables across a dataset, local SHAP analysis explains how individual features contribute to a specific prediction.

This allowed the project to investigate the factors influencing the latest GBP/USD volatility forecast.

### 3.1 Latest Prediction Analysis

The latest observation was selected from the test dataset.

The model generated the following results:

Metric

Result

Predicted volatility

0.004443

Baseline prediction

0.00509967

Total SHAP contribution

-0.00065710

The SHAP contributions reconcile the baseline prediction with the final model output.

The negative overall contribution indicates that the combined influence of the explanatory variables reduced the predicted volatility relative to the model's baseline.

### 3.2 Identifying the Main Prediction Drivers

The local SHAP values were ranked according to their absolute contribution to the latest prediction.

The five strongest drivers identified in the analysis were:

Feature

SHAP contribution

GBPUSD_Volatility_60D

-0.001083

GBPUSD_Volatility_20D

-0.000438

USDJPY_Volatility_20D

+0.000404

USDJPY_Return_5D

+0.000252

USDJPY_Volatility_60D

-0.000231

The results demonstrated that the model considered volatility indicators across multiple currency pairs when generating its GBP/USD forecast.

The 60-day GBP/USD volatility indicator produced the largest individual contribution, reducing the forecast relative to the baseline.

USD/JPY medium-term volatility and five-day returns contributed positively, partially offsetting the downward contributions.

This demonstrated how movements in other currency pairs can influence the explanatory behaviour of a multivariate FX forecasting model.

### 3.3 SHAP Waterfall Visualisation

A SHAP waterfall plot was generated to illustrate the contribution of individual features to the latest prediction.

The visualisation showed:

The model's baseline prediction.

Features contributing positively to the forecast.

Features contributing negatively to the forecast.

The final predicted volatility.

The waterfall plot provided a visual explanation of how the model moved from its baseline prediction to the final forecast of 0.004443.

This was particularly useful for translating the underlying machine-learning calculations into information that could be reviewed by a financial risk analyst.

## 4. Translating SHAP Results into Financial Interpretations

A further objective was to convert technical SHAP outputs into financial explanations.

A Python function was developed to identify:

The relevant currency pair.

The financial indicator.

The direction of the SHAP contribution.

The magnitude of the contribution.

The function translated technical feature names into financial terminology.

For example:

GBPUSD_Volatility_60D

was interpreted as the 60-day volatility indicator for GBP/USD.

The function then determined whether the feature increased or reduced the model's predicted volatility based on the sign of its SHAP value.

This produced automatically generated financial explanations for the five strongest local prediction drivers.

The resulting explanations were exported into:

outputs/SHAP/session3_financial_interpretations.csv

The five strongest drivers were also exported into:

outputs/SHAP/session3_top_five_drivers.csv

This created a reusable mechanism for converting individual model explanations into analyst-readable information.

Importantly, these explanations describe the model's behaviour rather than proving that the underlying market variables caused the forecast movement.

## 5. Historical Volatility Analysis and Risk Classification

The next stage investigated the historical volatility distribution using the recovered evaluation dataset.

The objective was to establish a statistical basis for classifying the latest volatility forecast.

The actual volatility distribution contained 181 observations.

The following descriptive statistics were identified:

Statistic

Actual volatility

Mean

0.003703

Standard deviation

0.001605

Minimum

0.001069

25th percentile

0.002548

Median

0.003192

75th percentile

0.004681

Maximum

0.008539

### 5.1 Establishing Risk Thresholds

Percentile-based thresholds were calculated from the actual evaluation observations.

Percentile

Volatility threshold

50th

0.003192

80th

0.005108

95th

0.007156

A provisional four-level classification framework was introduced:

Low: At or below the 50th percentile.

Moderate: Above the 50th and up to the 80th percentile.

High: Above the 80th and up to the 95th percentile.

Very High: Above the 95th percentile.

### 5.2 Latest Risk Assessment

The latest XGBoost prediction was 0.004443.

When compared with the historical volatility distribution, this corresponded to approximately the 69.1st percentile.

Consequently, the latest forecast was classified as:

Moderate volatility risk.

This classification provided a simple way to translate the numerical model output into a more accessible risk indicator.

The thresholds are provisional and require further calibration using historical training-period data and an appropriate financial risk appetite framework before operational use.

## 6. Model Performance Evaluation

An important part of the session was assessing whether the XGBoost model was actually the strongest forecasting model within the platform.

The evaluation dataset contained predictions from three different approaches:

XGBoost

Random Forest

GARCH

All three models were evaluated against the same 181 actual volatility observations.

The following performance metrics were calculated:

Mean Absolute Error (MAE).

Root Mean Squared Error (RMSE).

R-squared.

Forecast bias.

### 6.1 Comparative Model Results

Model

MAE

RMSE

R²

GARCH

0.001430

0.001708

-0.13879

XGBoost

0.001620

0.001929

-0.45185

Random Forest

0.001801

0.002072

-0.67590

The results established that GARCH achieved the lowest MAE and RMSE, making it the strongest of the three models on the evaluation sample.

XGBoost ranked second, while Random Forest produced the highest forecasting errors.

### 6.2 Forecast Bias

The average forecast biases were:

Model

Forecast bias

GARCH

+0.000810

XGBoost

+0.000830

Random Forest

+0.001019

All three models demonstrated positive forecast bias, meaning they overestimated actual volatility on average.

Random Forest displayed the largest average overprediction.

### 6.3 Interpreting the Negative R-squared Results

An important finding was that all three models produced negative R-squared values.

This indicates that each model performed worse than a simple benchmark predicting the evaluation sample's actual mean volatility for every observation.

Although GARCH was the strongest relative performer, the negative R-squared results indicate that none of the models had demonstrated satisfactory predictive performance.

This finding is important because it highlights the difference between identifying the best model within a group and establishing whether that model is sufficiently accurate for financial risk applications.

Further investigation is required into forecast alignment, target construction, volatility persistence and model performance during periods of market stress.

## 7. Actual Versus Predicted Volatility Visualisation

A time-series chart was created to compare actual GBP/USD volatility with XGBoost predictions.

The original visualisation was subsequently improved by:

Converting the date column into a datetime format.

Introducing monthly date intervals.

Improving chart dimensions.

Rotating date labels.

Improving the presentation of the legend and grid.

Saving the visualisation at 300 DPI.

The chart demonstrated that the XGBoost forecasts were considerably smoother than the actual volatility observations.

Actual volatility experienced more pronounced fluctuations, including periods of elevated volatility that were not fully reflected in the model's predictions.

This was consistent with the lower standard deviation of XGBoost predictions compared with actual volatility.

The observation suggests that the model may struggle to capture sudden changes in market conditions.

The improved visualisation was saved as:

outputs/SHAP/session3_actual_vs_predicted_clean.png

## 8. Integrating the Results into a Consolidated FX Risk Report

The final stage involved developing a Python reporting process that combined the outputs from the preceding exercises.

A standalone HTML report was generated using Python, Pandas, Base64 encoding and HTML/CSS.

The report incorporated:

Executive summary.

Latest GBP/USD volatility forecast.

Baseline prediction and SHAP contribution.

Historical volatility analysis.

Provisional risk classification.

Comparative model performance.

Actual versus predicted volatility visualisation.

Local SHAP waterfall plot.

Five strongest prediction drivers.

Automated financial interpretations.

Model limitations.

Recommendations for further development.

The report also embedded the generated visualisations directly into the HTML document using Base64 encoding.

This meant that the report could be opened independently in a web browser without requiring the original image files to be loaded separately.

The intended output location was:

outputs/SHAP/FX_Risk_Intelligence_Session_3.html

The reporting process brought together the forecasting, explainability and evaluation components into a single analyst-oriented deliverable.

## 9. Key Findings

The session produced several important findings.

Finding 1 – Local explainability

SHAP successfully identified the individual features influencing the latest XGBoost prediction, allowing the model's output to be explained in terms of relevant FX market indicators.

Finding 2 – Cross-currency influences

The latest GBP/USD prediction was influenced by indicators from GBP/USD and USD/JPY, demonstrating the value of incorporating multiple currency pairs into the forecasting framework.

Finding 3 – Moderate volatility classification

The latest XGBoost prediction of 0.004443 corresponded to approximately the 69.1st percentile of the evaluation distribution, resulting in a provisional moderate-risk classification.

Finding 4 – GARCH outperformed the machine-learning models

GARCH achieved the lowest MAE and RMSE, making it the strongest relative forecasting model in the evaluation.

Finding 5 – Forecasting limitations

All three models produced negative R-squared values and positive forecast bias. Further model development and validation are therefore necessary.

Finding 6 – Integrated reporting

The session established a framework for combining model predictions, local explanations, financial interpretations and risk classifications into a consolidated HTML report.

## 10. Limitations and Further Development

Although the session successfully integrated explainability into the FX Risk Intelligence Platform, several areas require further work.

Forecasting accuracy

The negative R-squared values indicate that forecasting accuracy needs to improve.

Further investigation should examine model parameters, feature engineering, volatility persistence and forecast alignment.

Risk threshold calibration

The volatility thresholds were derived from the evaluation sample.

Future work should establish thresholds using an appropriate historical reference period and ensure that the classification is suitable for the intended financial risk application.

Stress-period performance

Additional testing is required to establish how the models perform during significant market disruptions and periods of elevated volatility.

Multi-currency explainability

Although the latest GBP/USD prediction incorporated features from three currency pairs, further work is required to generate and compare local explanations for EUR/USD and USD/JPY.

Model governance

Future development should incorporate monitoring of forecast errors, model drift, forecast bias and changes in explanatory feature importance.