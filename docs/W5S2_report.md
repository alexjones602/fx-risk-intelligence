# AI-Powered FX Risk Intelligence Platform

# Week 5 – Session 2: Value at Risk (VaR) and Expected Shortfall (ES)

## 1. Introduction

The aim of this session was to develop an understanding of quantitative portfolio risk measurement, focusing on Value at Risk (VaR) and Expected Shortfall (ES).

Using the portfolio constructed in Week 5, Session 1, the analysis applied historical simulation to estimate potential financial losses at different confidence levels.

The portfolio consisted of three foreign exchange currency pairs:

- GBP/USD: 40%
- EUR/USD: 35%
- USD/JPY: 25%

A hypothetical portfolio value of $1,000,000 was used throughout the analysis.

The session aimed to:

- Calculate historical Value at Risk at 95% and 99% confidence levels.
- Calculate Expected Shortfall at 95% and 99% confidence levels.
- Compare VaR and ES estimates.
- Examine the distribution of portfolio returns.
- Identify the potential financial impact of extreme negative returns.

## 2. Data Preparation and Portfolio Losses

The analysis used the portfolio return series created during the previous session.

The dataset contained 1,299 daily portfolio return observations, with no missing values.

The daily portfolio returns were converted into monetary gains and losses using the hypothetical portfolio value of $1,000,000.

The following descriptive statistics were calculated:

- Mean daily return: 0.0064%.
- Daily return volatility: 0.3084%.
- Minimum daily return: -1.9806%.
- Maximum daily return: 1.6742%.

The results indicate that the portfolio generated a small positive average daily return over the observation period. However, the minimum return demonstrates that the portfolio was exposed to significant negative movements on individual trading days.

Daily volatility of approximately 0.31% provides an indication of the typical variation in portfolio returns.

## 3. Historical Value at Risk (VaR)

Value at Risk estimates the potential loss on a portfolio over a specified time horizon at a given confidence level.

For this analysis, historical VaR was calculated using the distribution of observed portfolio returns.

Two confidence levels were examined:

- 95% confidence level.
- 99% confidence level.

The 95% VaR represents the estimated daily loss threshold that was not exceeded in approximately 95% of historical observations.

The 99% VaR represents a more extreme loss threshold, which was not exceeded in approximately 99% of historical observations.

### 3.1 VaR Results

The calculated results were:

- 95% VaR: $4,971.18.
- 99% VaR: $8,197.71.

As a percentage of the portfolio value:

- 95% VaR: 0.4971%.
- 99% VaR: 0.8198%.

The results demonstrate that the estimated potential daily loss increases as the confidence level rises.

At the 95% confidence level, the portfolio's estimated daily loss threshold was approximately $4,971.

At the 99% confidence level, this increased to approximately $8,198.

This is expected because a higher confidence level requires the risk measure to account for more extreme negative market movements.

## 4. Expected Shortfall (ES)

Expected Shortfall measures the average loss experienced when losses exceed the corresponding VaR threshold.

Unlike VaR, which identifies a loss threshold, ES provides information about the severity of losses beyond that threshold.

This makes Expected Shortfall particularly useful when assessing exposure to extreme market movements.

Expected Shortfall was calculated at both the 95% and 99% confidence levels using the historical portfolio return distribution.

### 4.1 Expected Shortfall Results

The calculated results were:

- 95% ES: $7,103.58.
- 99% ES: $10,548.26.

As a percentage of the portfolio value:

- 95% ES: 0.7104%.
- 99% ES: 1.0548%.

The results show that average losses in the worst-performing observations were greater than the corresponding VaR estimates.

At the 95% confidence level, the average loss in the worst 5% of observations was approximately $7,104.

At the 99% confidence level, the average loss in the worst 1% of observations was approximately $10,548.

This demonstrates that losses can be considerably larger than the initial VaR threshold during periods of adverse market conditions.

## 5. Comparison of VaR and Expected Shortfall

Comparing VaR and ES provides a more complete understanding of portfolio risk.

VaR identifies the estimated loss threshold, whereas ES measures the average loss beyond that threshold.

The results are summarised below.

| Risk Measure | Confidence Level | Estimated Loss (USD) | Portfolio Risk (%) |
|---|---|---:|---:|
| VaR | 95% | $4,971.18 | 0.4971% |
| VaR | 99% | $8,197.71 | 0.8198% |
| Expected Shortfall | 95% | $7,103.58 | 0.7104% |
| Expected Shortfall | 99% | $10,548.26 | 1.0548% |

The difference between ES and VaR was:

- 95% confidence level: $2,132.40.
- 99% confidence level: $2,350.56.

Expected Shortfall was higher than VaR at both confidence levels, demonstrating that the average loss during the most adverse observations was greater than the estimated VaR threshold.

This highlights an important limitation of VaR: it does not indicate how severe losses may become once the threshold has been exceeded.

## 6. Portfolio Return Distribution

The portfolio return distribution was examined to understand the frequency and range of daily gains and losses.

The analysis identified:

- A mean daily return of approximately 0.0064%.
- Daily volatility of approximately 0.3084%.
- A minimum daily return of approximately -1.9806%.
- A maximum daily return of approximately 1.6742%.

The distribution demonstrates that although average daily returns were positive, the portfolio experienced both positive and negative market movements.

The minimum observed return was substantially larger in magnitude than the average daily return, highlighting the potential impact of adverse market conditions.

This reinforces the importance of measuring downside risk rather than relying solely on average returns and volatility.

## 7. Analysis of the Worst 5% of Returns

The analysis isolated the worst 5% of historical portfolio returns to examine the portfolio's performance during its most adverse observations.

This represented 65 observations from the dataset.

The average return across these observations was approximately -0.71%.

For a hypothetical portfolio valued at $1,000,000, this equated to an average loss of approximately $7,103.58.

This result is consistent with the calculated 95% Expected Shortfall.

The analysis demonstrates that the portfolio's average loss during its worst-performing observations was greater than the 95% VaR estimate.

This provides further evidence that Expected Shortfall offers additional information about the severity of downside risk.

## 8. Limitations of the Analysis

Although historical VaR and Expected Shortfall provide useful measures of portfolio risk, several limitations should be considered.

### 8.1 Reliance on Historical Data

Historical simulation assumes that previous market behaviour provides a useful indication of potential future losses.

However, foreign exchange markets can experience unexpected economic, political and financial events that are not represented in historical observations.

### 8.2 Changing Market Conditions

Currency volatility and correlations can change over time.

The historical distribution may therefore not accurately represent future market conditions, particularly during periods of financial instability.

### 8.3 VaR Does Not Measure Extreme Loss Severity

VaR identifies a loss threshold but does not explain how large losses may become beyond that threshold.

Expected Shortfall addresses this limitation by calculating the average loss in the tail of the distribution.

### 8.4 Historical Simulation Does Not Guarantee Future Performance

The analysis is based on historical observations and should not be interpreted as a guarantee of future portfolio performance.

Additional approaches, including stress testing and scenario analysis, would provide a broader assessment of potential portfolio risk.

## 9. Conclusion and Key Findings

This session successfully applied historical simulation to calculate Value at Risk and Expected Shortfall for the three-currency FX portfolio.

The analysis demonstrated that:

- The portfolio generated an average daily return of approximately 0.0064%.
- Daily portfolio volatility was approximately 0.3084%.
- The 95% VaR was approximately $4,971.
- The 99% VaR was approximately $8,198.
- The 95% Expected Shortfall was approximately $7,104.
- The 99% Expected Shortfall was approximately $10,548.

The comparison between VaR and ES demonstrated that Expected Shortfall provides a more comprehensive assessment of downside risk by measuring the average severity of losses beyond the VaR threshold.

The session developed practical experience in applying quantitative risk measurement techniques to a multi-currency portfolio.

These methods provide an important foundation for the next stage of the FX Risk Intelligence Platform, where additional risk techniques can be introduced to assess portfolio resilience under adverse market conditions.