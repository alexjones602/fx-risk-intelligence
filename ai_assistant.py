# ==========================================
# AI-POWERED FX RISK INTELLIGENCE PLATFORM
# WEEK 7 - SESSION 1
# OpenAI API & Prompt Engineering
# ==========================================

# Import the libraries we need
import os 
import pandas as pd
import numpy as np
import json
from dotenv import load_dotenv
from openai import OpenAI

# Load the API key from the .env file
load_dotenv()

# Connect to OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
print("Successfully connected to OpenAI.")

# Test our first request to OpenAI
response = client.responses.create(
    model="gpt-6.2-sol",
    input="Explain foreign exchange risk in simple terms. Give me three examples."
)

# Display the AI response
print("\nMy first AI response:")
print(response.output_text)

# Load the cleaned FX dataset
df = pd.read_csv("data/processed/cleaned_fx_data.csv")

# Display dataset information
print("\nFX Dataset information:")
print("Dataset shape:", df.shape)
print("\nColumn names:")
print(df.columns.tolist())
print("\nFirst five observations:")
print(df.head())

# Identify the three currency pairs
currency_pairs = ["GBPUSD_Close","EURUSD_Close","USDJPY_Close"]

# Calculate daily percentage returns
for pair in currency_pairs:
    df[pair + "_Return"] = (df[pair].pct_change() * 100)

# Display the latest returns
print("\nLatest daily FX returns:")
print(df[["Date","GBPUSD_Close_Return","EURUSD_Close_Return","USDJPY_Close_Return"]].tail())

# Calculate 30-Day rolling volatility
for pair in currency_pairs:
    returns = df[pair + "_Return"]
    df[pair + "_Volatility"] = (returns.rolling(window=30).std() * np.sqrt(252))

# Display the latest volatility
print("\nLatest FX volaitlity:")
print(df[["Date","GBPUSD_Close_Volatility","EURUSD_Close_Volatility","USDJPY_Close_Volatility"]].tail())

# Check missing values
print("\nMissing values:")
print(df.isnull().sum())

# Count invalid OHLC observations
print("\nInvalid OHLC records:")
ohlc_flags = ["GBPUSD_OHLC_Invalid","EURUSD_OHLC_Invalid","USDJPY_OHLC_Invalid"]
for flag in ohlc_flags:
    invalid_count = df[flag].sum()
    print(f"{flag}: {invalid_count}")

# Get the latest observation
latest = df.iloc[-1]

# Get the observation 30 trading days earlier
previous = df.iloc[-31]

# Create an empty dictionary
fx_summary = {}

# Extract financial information
for pair in currency_pairs:
    fx_summary[pair] = {
        "Latest Price": round(latest[pair], 5),
        "30 Day Return (%)": round((latest[pair] / previous[pair] - 1) * 100, 3),
        "30 Day Volatility (%)": round(latest[pair + "_Volatility"], 2)
}

# Display the summary
print("\nFX summary for AI analysis")
print(fx_summary)

# Prepare financial information for OpenAI
quality_summary = {}
for flag in ohlc_flags:
    quality_summary[flag] = int(df[flag].sum())
ai_input = {
    "data_as_of": str(latest["Date"]),
    "currency_pairs": fx_summary,
    "data_quality": quality_summary
}

# Convert financial information into JSON
financial_data = json.dumps(ai_input,indent=2,default=float)

# Send financial information to OpenAI
response = client.responses.create(
    model="gpt-6.2-sol",
    instructions="""
    You are a professional foreign exchange
    risk analyst working within an institutional
    financial risk intelligence platform.

    Analyse the supplied FX financial data.

    Your analysis must include:

    1. Executive summary.
    2. Analysis of GBP/USD, EUR/USD and USD/JPY.
    3. Comparison of 30-day returns.
    4. Comparison of annualised volatility.
    5. Identification of the currency pair with
       the highest observed volatility.
    6. Data quality observations.
    7. Potential foreign exchange risk implications.

    Distinguish historical observations from
    forward-looking expectations.

    Do not invent financial information.
    Do not interpret volatility as directional movement.
    Highlight any limitations in the data.

    Write in professional financial risk language.

    """,

    input=f"""

    Please analyse the following FX financial data:

    {financial_data}

    Produce a structured FX risk assessment.

    """
)


# Display the AI-generated report
print("\n===================================")
print("AI Generated FX Risk Assessment:")
print("===================================")

print(response.output_text)

from pathlib import Path

# Create outputs folder if it doesn't exist
output_folder = Path("outputs")
output_folder.mkdir(exist_ok=True)

# Save the AI report
report_file = output_folder / "fx_risk_assessment.txt"
report_file.write_text(
    response.output_text,
    encoding="utf-8"
)
print("\nAI risk assessment saved successfully.")
print("Saved to:", report_file)