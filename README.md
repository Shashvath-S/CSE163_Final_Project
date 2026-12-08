# Where does Hearing Difficulty and Language Barriers Overlap Among 65+ Adults in King County

Setup:
* Python 3 with libraries pandas, geopandas, seaborn, matplotlib, scipy, requests, and python-dotenv (if want to refetch ACS data)
* Clone Repo onto your device

Python Files:
* main.py: runs whole project in order
* download_acs.py: fetches ACS tables from Census API and saves them as CSVs
* clean_data.py: removes missing data and creates the columns needed with the data for analysis
* test_data.py: asserts that there are no negative codes, 482 unique tracts with 11-digit GEOIDs are there, percentages are between 0 and 100, and every tract matches a corresponding TIGER tract
* create_plots.py: Creates the plots needed for the EDA
* test_clean_data.py: tests if the calculations done for the created columns were correct
* validity.py: plots histogram, finds skew values, zero share counts, and computes Pearson/Spearman correlations
* rq3.py: Finds top quartile for Spanish and AAPI limited-English and hearing difficulty among adults aged 65+, marks them, and maps the corresponding tracts and overlap tracts
* rq3_test.py: Tests rq3.py functions on a manually created dataset to check that the marked top quartile tracts are accurate

How to run:
1. Install MiniConda
2. In the project's root folder, create the virtual environment with the following code in the terminal:
   conda env create -f environment.yml
3. Activate it in the terminal: conda activate cse163
4. Unzip the data files into project root folder
5. Run python main.py in the terminal. It uses the saved CSVs, does not refetch the data with the API key.

If you want to refetch the data:
1. Get a free key at https://api.census.gov/data/key_signup.html
2. Save it in an .env file that is saved in project root folder, with variable name CENSUS_API_KEY=your_key
3. Delete the following two files: data/b16004_raw.csv and data/b18102_raw.csv
4. Run python main.py in the terminal
