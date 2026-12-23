# ==========================================
# AI-POWERED FX RISK INTELLIGENCE PLATFORM
# Week 7 - Session 2
# Structured Outputs and Risk Analysis
# ==========================================

# Import the libraries needed
import os 
import pandas as pd
import numpy as np
import json
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel
from typing import Literal

# Load the API key from the .env file
load_dotenv()

# Connect to OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("Successfully connected to OpenAI.")

# 1. Financial risk data
risk_data = {"portfolio": {"name": "FX Currency Portfolio",
                           "portfolio_value": 100000,
                           "currency": "USD"},
            "volatility": {"GBPUSD": 0.085,
                           "EURUSD": 0.072,
                           "USDJPY": 0.114},
            "correlation": {"GBPUSD_EURUSD": 0.82,
                            "GBPUSD_USDJPY": -0.35,
                            "EURUSD_USDJPY": -0.28},
            "var": {"confidence_level": 0.95,
                    "time_horizon_days": 1,
                    "var_amount": 12500}}
print(risk_data)

# Convert dictionary to JSON
json_data = json.dumps(risk_data,indent=4)
print(json_data)

# Save to a file
with open("risk_data.json", "w") as file:
    json.dump(risk_data,file,indent=4)
print("Financial risk data saved.")

# 2. Define structured output
class RiskReport(BaseModel):
    overall_risk_level: Literal["Low","Moderate","High","Critical"]
    executive_summary: str
    volatility_assessment: str
    correlation_assessment: str
    var_assessment: str
    key_risks: list[str]
    monitoring_actions: list[str]
    gbpusd_volatility: float
    eurusd_volatility: float
    usdjpy_volatility: float
    portfolio_var: float

# 3. Create AI instructions
system_instructions = """

You are a financial risk analyst specialising
in foreign exchange markets and portfolio risk.

You will receive structured financial risk data.

Your task is to analyse:

1. Portfolio volatility
2. Currency pair correlations
3. Value at Risk (VaR)
4. Overall portfolio risk

Instructions:

- Use only the financial data provided.
- Do not invent financial figures.
- Do not recalculate the supplied risk metrics.
- Interpret the figures accurately.
- Explain the implications of high volatility.
- Identify potential concentration risks.
- Explain the limitations of VaR.
- Provide practical monitoring actions.
- Distinguish between observed results and assumptions.
- Do not present recommendations as guaranteed outcomes.

Risk classifications:

Low: Generally low measured risk.

Moderate: Some elevated risk indicators.

High: Materially elevated risk indicators.

Critical: Exceptionally elevated risk indicators.

Your response must follow the supplied
structured output format.

"""

# 4. Send data to OpenAI
response = client.chat.completions.parse(
    model="gpt-4o-mini",
    messages=[
        {"role": "system",
         "content": system_instructions
        },
        {"role": "user",
         "content": ("Analyse the following financial "
                "risk data and generate a portfolio "
                "risk report:\n\n"
                + json.dumps(risk_data, indent=4))}
    ],
    response_format=RiskReport
)
print("AI risk analysis completed.")

# 5. Retrieve AI response
message = response.choices[0].message
if message.refusal:
    raise RuntimeError(f"OpenAI refused the request: {message.refusal}")
if message.parsed is None:
    raise RuntimeError("No structured risk report was returned.")
risk_report = message.parsed
print(risk_report)

# 6. Display risk report
print("\n")
print("=" * 50)
print("FX Portfolio Risk Report")
print("=" * 50)

print("\nOverall Risk Level:")
print(risk_report.overall_risk_level)

print("\nExecutive summary:")
print(risk_report.executive_summary)

print("\nVolatility assessment:")
print(risk_report.volatility_assessment)

print("\nCorrelation assessment:")
print(risk_report.correlation_assessment)

print("\nVAR assessment:")
print(risk_report.var_assessment)

print("\nKey risks:")
for risk in risk_report.key_risks:
    print("-", risk)

print("\nMonitoring actions:")
for action in risk_report.monitoring_actions:
    print("-", action)
print("\n" + "=" * 50)

# 7. Validate input data
def validate_risk_data(data):

    # Check portfolio value
    portfolio_value = data["portfolio"]["portfolio_value"]
    if portfolio_value <= 0:
        raise ValueError("Invalid portfolio value")

    # Check volatility
    for pair, volatility in data["volatility"].items():
        if not 0 <= volatility:
            raise ValueError(f"Invalid volatility for {pair}")

    # Check correlation
    for pair, correlation in data["correlation"].items():
        if not -1 <= correlation <= 1:
            raise ValueError(f"Invalid correlation for {pair}")

    # Check VaR
    var_amount = data["var"]["var_amount"]
    if var_amount < 0:
        raise ValueError("VaR cannot be negative")

    # Check confidence level
    confidence = data["var"]["confidence_level"]
    if not 0 < confidence < 1:
        raise ValueError("Invalid VaR confidence level")

    print("Financial input validation passed")
validate_risk_data(risk_data)

# 8. Validate AI output 
def validate_ai_output(report, original_data):
    import math 
    checks = {"GBPUSD volatility": (report.gbpusd_volatility, original_data["volatility"]["GBPUSD"]),
              "EURUSD volatility": (report.eurusd_volatility, original_data["volatility"]["EURUSD"]),
              "USDJPY volatility": (report.usdjpy_volatility, original_data["volatility"]["USDJPY"]),
              "Portfolio VaR": (report.portfolio_var, original_data["var"]["var_amount"])}
    all_valid = True
    for metric, values in checks.items():
        ai_value, python_value = values
        if not math.isclose(ai_value,python_value,rel_tol=1e-9,abs_tol=1e-9):
            print(f"Failed: {metric}")
            print("Python:", python_value)
            print("AI:", ai_value)
            all_valid = False
        else:
            print(f"Passed: {metric}")
        if all_valid:
            print("\nAll numerical checks passed.")
        else:
            raise ValueError("AI output does not match Python calculations.")
validate_ai_output(risk_report, risk_data)

# 9. Export risk report

# Convert Pydantic model into dictionary
report_dictionary = risk_report.model_dump()

# Save as JSON
with open("outputs/ai_risk_report.json","w") as file:
    json.dump(report_dictionary,file,indent=4)
print("Risk report successfully saved")

# 10. Additional data quality checks
def check_data_quality(data):
    issues = []

    # Check volatility
    for pair, value in data["volatility"].items():
        if not np.isfinite(value):
            issues.append(f"{pair}: Missing or infinite volatility")
        elif value < 0:
            issues.append(f"{pair}: Negative volatility")

    # Check correlations
    for pair, value in data["correlation"].items():
        if not np.isfinite(value):
            issues.append(f"{pair}: Invalid correlation")
        elif value < -1 or value > 1:
            issues.append(f"{pair}: Correlation outside valid range")

    # Check VaR
    var_value = data["var"]["var_amount"]
    if not np.isfinite(var_value):
        issues.append("VaR is missing or infinite")
    if issues:
        print("DATA quality issues found:")
        for issue in issues:
            print("-", issue)
        return False
    else:
        print("All data quality checks passed.")
        return True
check_data_quality(risk_data)