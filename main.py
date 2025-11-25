from src.pipeline import Pipeline
from src.analysis import Analyzer
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    
    # Setting my path to credentials to authenticate gspread client
    creds = "credentials/credentials.json"

    # Getting sheet id from environment variable
    sheet_id = os.getenv("TEST_SHEET_ID")
    api_key = os.getenv("GROQ_API_KEY")

    # Loading in my service account email from environment variable
    service_account_email = os.getenv("SERVICE_ACCOUNT_EMAIL")

    # Reading the data
    df = pd.read_csv("data/Womens Clothing E-Commerce Reviews.csv")

    # Now let us limit our dataframe to first 200 rows
    df_limited = df.iloc[:200].copy()
    
    pipeline = Pipeline(groq_api_key=api_key, creds=creds, gspread_sheet_id=sheet_id, service_email=service_account_email)
    
    try:
        final_df = pipeline.run_pipeline(df_limited)
        print("=========Pipeline executed successfully.=============")
        print("\n")
    except Exception as e:
        print(f"Pipeline execution failed with error: {e}")
    
    
if __name__ == "__main__":
    main()