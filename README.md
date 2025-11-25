# Google Sheets Automation with gspread + AI summarization


## Introduction
The goal of this project is to build an automated review-analysis pipeline using:

- Python
- Google Sheets (via GSpread)
- Groq LLM (model: openai/gpt-oss-20b)


I am simulating a real-world client project by:

- Cleaning and staging raw data
- Integrating an LLM to classify sentiment and summarize reviews
- Writing processed results back into Google Sheets
- Performing analytical insights and generating actionable findings
- Writing modular, well-documented, testable code
- Ensuring the pipeline is fully idempotent

## Dataset Overview
I am using the Women’s Clothing E-Commerce Review dataset. This dataset contains customer reviews along with multiple metadata fields. Review text has been anonymized; brand replaced with "retailer" for data privacy. The dataset contains about 23485 rows and 11  columns. The column of interest is the `Review text` column which contains the reviews for a purchase. 

**Important notes**:

- Only the first 200 rows will be used

## Project Structure
Explain folders and file responsibilities.

```
automated_review_analysis/
├── captures/
│
├── data/
│
├── src/
│   ├── analysis.py  #Contains the analyzer class that run analysis when a data frame is given
│   ├── gspreadwrapper.py #Contains the GspreadWrapper class which wraps around the gspread api module
│   ├── groqwrapper.py  #Contains the GroqWrapper class which allows us to use a model as a sentiment classifier
│   └── pipeline.py # Orchestrates my workflow gspread -> model -> analysis -> gspread
│
├── tests/
│   ├── analysis.py
│   ├── gspreadwrapper.py
│   ├── groqwrapper.py
│   └── pipeline.py
│
├── README.md
├── main.py
├── pyproject.toml
├── uv.lock
└── .env   (excluded from submission)
```

## Before/After Screenshots
Screenshot of my spreadsheet containing a default worksheet before I run the pipeline:

![Empty sheet before pipeline](captures/sheet-before-screenshot.png)


Screenshot of my raw sheet spreadsheet after I run the pipeline:
![Raw sheet after pipeline](captures/sheet-after-screenshot.png)

Screenshot of my staging sheet after I run the pipeline:
![Raw sheet after pipeline](captures/staging-sheet-after-screenshot.png)

Screenshot of my processed_data sheet after I run the pipeline:
![Raw sheet after pipeline](captures/processed-sheet-after-screenshot.png)
Note: Three (3) more worksheet has been added 
- "raw_data" worksheet which is also protected, 
- "staging" worksheet containing values in the raw data and an extra column "clean review" and 
- the "processed_data" sheet containing the analysis carried out.


**Analysis Summary**
```
================================================================================
SUMMARY STATISTICS
================================================================================
                               Metric              Value
               Total Reviews Analyzed                200
               Total Positive Reviews                122
               Total Negative Reviews                 52
                Total Neutral Reviews                 25
                  Total Error Reviews                  1
          Percentage Positive Reviews              61.0%
          Percentage Negative Reviews              26.0%
           Percentage Neutral Reviews              12.5%
             Percentage Error Reviews               0.5%
   Class with Highest Error Sentiment Fine gauge (6.67%)
Class with Highest Negative Sentiment     Swim (100.00%)
 Class with Highest Neutral Sentiment Outerwear (37.50%)
Class with Highest Positive Sentiment    Sleep (100.00%)
      Total Clothing Classes Analyzed                 14
```

**Sentiment distribution report + key insights.**
-  While sentiment is largely positive, **1 in 4 customers are dissatisfied**, indicating potential issues with product quality, fit, or expectations.
- The **Swim category may be damaging brand perception** and needs to be looked into as it has the highest negative sentiment (100%)
- The **Sleepwear category is a high-performing line** and may be ideal for promotion, expansion, or product bundling.
- Neutral reviews suggest an **“acceptable but unimpressive”** experience. The Outerwear class has the most neutral percentage and maybe, just maybe a  small improvement could turn many of these into **positive reviews**.

## How to Run This Project

You would need a groq api key. If you do not have, you can:
- Go to https://console.groq.com
- Create an account
- Generate a personal API key
- Store the key securely using python-dotenv (.env file)

This project uses **UV** and a `pyproject.toml` file for dependency management — a modern and faster alternative to `pip`. Follow the steps below to set up and run the project successfully.


To successfully authenticate the gspread client, tou must first set up a gspread service account. To do this, follow the steps below:

1. Google Cloud Project Setup:
* Go to the Google Cloud Console and create a new project or select an existing one.
* In the project dashboard, search for and enable the Google Drive API and the Google Sheets API. 
2. Authentication (Service Account Recommended for Bots/Automation):
* Create a Service Account:
Navigate to "APIs & Services > Credentials" in your Google Cloud project.
* Click "+ Create credentials" and select "Service account."
* Provide a name for the service account and click "Create and continue," then "Done."
* Generate a Key:
* Click on the newly created service account.
* Go to the "Keys" tab, click "Add Key," and then "Create new key."
* Select "JSON" as the key type and click "Create." This will download a JSON file containing your service account credentials. Save this file securely in your project directory.
3. Share Google Sheets:
* Open the Google Sheet(s) you want to access with gspread.
* Click "Share" and add the email address of your service account (found in the downloaded JSON file, under client_email) with "Editor" permissions.
---

### ✔ 1. **Clone the Repository**
```bash
git clone https://github.com/king-obobo/Automated-Review-Analysis-Using-Python-GSpread-Groq-LLM.git

cd your-repo-name
```

### Install UV (If Not Already Installed)
```
pip install uv
# OR
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 3. Create & Activate Virtual Environment
```
uv venv venv
uv venv activate
```
### 4. Install Dependencies from `pyproject.toml` & `uv.lock`
```
uv sync
```

### 5. Run the Script
```
uv run main.py
```
