import pandas as pd
import gspread


class GspreadWrapper:
    
    def __init__(self, creds:str, sheet_id: str=None, service_email : str=None):
        self.creds = creds
        self.client = gspread.service_account(filename=self.creds)
        self.sheet_id = sheet_id
        self.service_email = service_email
        
        
    def _get_spreadsheet(self, sheet_id: str) -> gspread.Spreadsheet:
        return self.client.open_by_key(sheet_id)
        
    def _preprocess_dataframe(self, df: pd.DataFrame) -> pd.DataFrame:
        return df.fillna("")
        
        
    def add_spreadsheet(self, df: pd.DataFrame, work_sheet_name: str) -> gspread.Spreadsheet:
        no_of_rows = str(df.shape[0])
        no_of_cols = str(df.shape[1])
        
        spread_sheet = self._get_spreadsheet(self.sheet_id)
        sheet_names = [ws.title for ws in spread_sheet.worksheets()]
        
        # Runs if sheet does not exist
        if work_sheet_name not in sheet_names:
            
            self.spread_sheet = spread_sheet
            
            df = self._preprocess_dataframe(df)
            vals = [df.columns.values.tolist()] + df.values.tolist()
            
            work_sheet = spread_sheet.add_worksheet(title=work_sheet_name, rows=no_of_rows, cols=no_of_cols)
            
            updated_data = work_sheet.update(range_name="A1", values=vals)
            self.updatedRange = updated_data['updatedRange'].split('!')[1]
            
            print("=" * 80)
        
            print(f"Spreadsheet '{work_sheet_name}' added with {no_of_rows} rows and {no_of_cols} columns. Update the range: {self.updatedRange}")
            
            print("=" * 80)
            print("\n")
            
            return work_sheet
        
        # Runs if the sheet already exists
        print("=" * 80)
        print(f"Worksheet '{work_sheet_name}' already exists. Skipping addition and population")
        print("=" * 80)
        print("\n")
        return spread_sheet.worksheet(work_sheet_name)
    
    
    def protect_spread_sheet(self, spread_sheet):
        print("=" * 80)
        print(f"=Protecting range: {self.updatedRange} for service account email")
        print("=" * 80)
        print("\n")
        
        return spread_sheet.add_protected_range(
            name = self.updatedRange,
            description="Sevice Account Protecting raw data",
            editor_users_emails=[self.service_email], warning_only=True)
        
    
    def get_spreadsheet_vals_as_pd(self, worksheet_index) -> pd.DataFrame:
        data = self.spread_sheet.get_worksheet(int(worksheet_index)).get_all_values() 
        headers = data[0]
        values = data[1:]
        
        df = pd.DataFrame(values, columns=headers)
        return df