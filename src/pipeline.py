from .groqwrapper import GroqWrapper
from .gspreadwrapper import GspreadWrapper
from .analysis import Analyzer


class Pipeline:
    
    def __init__(self, groq_api_key: str, creds: str, gspread_sheet_id: str, service_email: str):
        self.groq_wrapper = GroqWrapper(api_key=groq_api_key)
        self.gspread_wrapper = GspreadWrapper(creds = creds, sheet_id=gspread_sheet_id, service_email=service_email)


    def run_pipeline(self, df):
        try:
            # Add raw data to Google Sheets
            print("=" * 80)
            print(f"Adding data to spreadsheet")
            print("=" * 80)
            print("\n")
            raw_data_sheet = self.gspread_wrapper.add_spreadsheet(df, work_sheet_name="raw_data")
            
            # Protect the added spreadsheet range
            self.gspread_wrapper.protect_spread_sheet(raw_data_sheet)
            
            # Fetch the spreadsheet values as pandas dataframe
            df_sheet = self.gspread_wrapper.get_spreadsheet_vals_as_pd(worksheet_index=1)
            
            # Preprocessing my texts
            df_sheet["clean_review"] = df_sheet["Review Text"].apply(self.groq_wrapper.preprocess_review)
            
            # Adding another sheet with cleaned reviews
            cleaned_data_sheet = self.gspread_wrapper.add_spreadsheet(df_sheet, work_sheet_name="staging")
            
            # Running groq inference on the test dataframe and adding results to dataframe
            print("=" * 80)
            print(f"Analyzing text")
            print("=" * 80)
            print("\n")
            
            df_sheet["sentiment"], df_sheet["summary"] = zip(*df_sheet["clean_review"].apply(self.groq_wrapper.analyzer) )
            
            # Checking for any failed rows and re-running them
            failed_mask = df_sheet["sentiment"] == "error"

            if failed_mask.any():
                print(f"Re-running {failed_mask.sum()} failed rows...")
                retry_results = df_sheet.loc[failed_mask, "clean_review"].apply(self.groq_wrapper.analyzer)
                df_sheet.loc[failed_mask, "sentiment"], df_sheet.loc[failed_mask, "summary"] = zip(*retry_results)
            
            
            final_df = df_sheet[["Division Name", "Department Name", "Class Name", "sentiment", "summary"]].copy()
            
            final_df["action_needed"] = final_df["sentiment"].apply(lambda x: "yes" if x == "negative" else "no")
            
            # Adding final results to a new worksheet in google sheets
            final_results_sheet = self.gspread_wrapper.add_spreadsheet(final_df, work_sheet_name="processed_data")
            
            analyzer = Analyzer(final_df)
            analyzer.compute_sentiment_statistics()
        
            return final_df
        except Exception as e:
            print("=" * 80)
            print(f"Pipeline error: {e}")
            print("=" * 80)
            return None
        
        