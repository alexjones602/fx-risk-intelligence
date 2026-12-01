# AI-Powered FX Risk Intelligence Platform

## Week 5 – Session 1: Portfolio Construction and Risk

## 1. Introduction

The purpose of this session was to construct a foreign exchange (FX) portfolio using three currency pairs: GBP/USD, EUR/USD and USD/JPY. The analysis examined portfolio performance, risk and diversification using historical daily exchange rate data.

The dataset covered the period from 3 November 2021 to 3 November 2026, containing 1,300 price observations for each currency pair and 1,299 daily return observations.

## 2. Portfolio Construction

An initial investment of $1,000,000 was allocated across the three currency pairs using the following portfolio weights:

| Currency Pair | Portfolio Weight | Initial Allocation |
|---|---:|---:|
| GBP/USD | 40% | $400,000 |
| EUR/USD | 35% | $350,000 |
| USD/JPY | 25% | $250,000 |
| **Total** | **100%** | **$1,000,000** |

Daily currency returns were calculated using percentage changes in exchange rates. Portfolio returns were subsequently calculated using the weighted returns of the three currency pairs.

## 3. Individual Currency Pair Performance

Descriptive statistics were calculated to examine the historical return characteristics of each currency pair.

| Statistic | GBP/USD | EUR/USD | USD/JPY |
|---|---:|---:|---:|
| Mean Return | 0.000003 | -0.000015 | 0.000272 |
| Standard Deviation | 0.005273 | 0.004735 | 0.006198 |
| Minimum Return | -0.041440 | -0.018418 | -0.037250 |
| Median Return | 0.000014 | -0.000211 | 0.000685 |
| Maximum Return | 0.030772 | 0.027919 | 0.025344 |

USD/JPY recorded the highest average daily return and standard deviation, indicating that it experienced the greatest daily volatility of the three currency pairs. EUR/USD recorded the lowest standard deviation, suggesting comparatively lower historical volatility.

## 4. Portfolio Performance

The weighted portfolio return was calculated using the three currency pairs and their respective allocation weights.

The portfolio produced the following descriptive statistics:

| Statistic | Portfolio Return |
|---|---:|
| Mean | 0.000064 |
| Standard Deviation | 0.003084 |
| Minimum | -0.019806 |
| 25th Percentile | -0.001602 |
| Median | 0.000093 |
| 75th Percentile | 0.001865 |
| Maximum | 0.016742 |

The average daily portfolio return was approximately 0.0064%, while the daily standard deviation was 0.3084%. The minimum daily return was -1.9806%, compared with a maximum daily return of 1.6742%.

These results demonstrate that the portfolio experienced both positive and negative daily returns, highlighting the importance of measuring portfolio risk alongside performance.

## 5. Correlation and Diversification

A correlation matrix was produced to examine the relationships between the returns of the three currency pairs.

| Currency Pair | GBP/USD | EUR/USD | USD/JPY |
|---|---:|---:|---:|
| GBP/USD | 1.000 | 0.785 | -0.466 |
| EUR/USD | 0.785 | 1.000 | -0.492 |
| USD/JPY | -0.466 | -0.492 | 1.000 |

The results show a strong positive correlation between GBP/USD and EUR/USD (0.785), indicating that these currency pairs generally moved in the same direction.

In contrast, USD/JPY displayed negative correlations with both GBP/USD (-0.466) and EUR/USD (-0.492). This suggests that USD/JPY may provide diversification benefits within the portfolio, as its returns demonstrated a tendency to move in the opposite direction to the other two currency pairs.

The correlation analysis highlights the importance of considering relationships between assets when constructing a portfolio, rather than focusing exclusively on individual asset returns.

## 6. Portfolio Volatility

Portfolio volatility was calculated using the standard deviation of daily portfolio returns.

The resulting daily volatility was 0.3084%. This was subsequently annualised using the square root of 252 trading days.

The annualised portfolio volatility was approximately 4.8956%.

This provides an estimate of the portfolio's historical annualised return variability and offers a useful measure for assessing overall portfolio risk.

## 7. Cumulative Portfolio Performance

Cumulative portfolio returns were calculated by compounding daily portfolio returns over the observation period.

The cumulative return calculation was:

    (1 + Portfolio_Return).cumprod() - 1

Portfolio values were then calculated by applying cumulative returns to the initial investment of $1,000,000.

Visualisations were produced to examine the cumulative portfolio return and portfolio value over time. These provide a view of how the portfolio developed throughout the historical observation period.

## 8. Conclusion

The analysis successfully constructed a three-currency FX portfolio and evaluated its historical performance, volatility and diversification characteristics.

The correlation analysis identified potential diversification benefits from including USD/JPY alongside GBP/USD and EUR/USD. The portfolio's annualised volatility was approximately 4.8956%, providing an initial measure of its historical risk.

Overall, the findings demonstrate how portfolio construction, correlation analysis and volatility calculations can be used together to assess the relationship between investment returns and risk.

The next stage of the project will build on these findings by examining more advanced portfolio risk measures, including Value at Risk (VaR) and Expected Shortfall (ES).

## 9. Methodological Considerations

The analysis assumes constant portfolio weights throughout the observation period. It also uses weighted daily percentage returns as a simplified representation of portfolio performance.

As the currency pairs have different quote currencies, the results should be interpreted as an educational portfolio exercise rather than a fully converted FX trading book with realised profit and loss.

The final cumulative portfolio return and ending portfolio value should be reported using the final observations from the cumulative return series.