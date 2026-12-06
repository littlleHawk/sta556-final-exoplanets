""" Downloads the confirmed expolanet data from the NASA Exoplanet Archive

Data is pulled here and downloaded once because the table updates as new
exoplanets are confirmed. Provenence documentation is found alongside the
data in `data/raw`.

The `pscomppars` table is used instead of `ps` because it has collapsed
data based on the `default-flg` parameter in `ps`. `ps` has multiple rows
per planet, `defult_flg=1` indicates the defalt row of planetary data.

Data Dictionary: https://exoplanetarchive.ipac.caltech.edu/docs/API_PS_columns.html
"""

import datetime
from pathlib import Path

import pandas as pd
import requests

# Archive uses SQL-Like TAP queries
TAP_BASE = " https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query="

# After reading through data dictionary, these are the columns relevant to the analysis:
# Looking at planetary mass v.s. host mass and orbital radius. 
# Comparing these by discovery method
COLUMNS = ["pl_name", "hostname", "discoverymethod",
           "disc_year", "pl_orbper", "pl_rade", "pl_bmasse",
           "pl_orbsmax", "st_mass", "st_rad", "st_teff", "sy_dist", "sy_snum",
           "sy_pnum"]

QUERY = f"SELECT {', '.join(COLUMNS)} FROM pscomppars"

def fetch_data(query:str, out_dir:Path = Path("data/raw"), timeout:int = 120) -> None:
    # Run query
    response = requests.get(url = TAP_BASE, 
                            params={"query":query, "format": "csv"},
                            timeout= timeout)
    response.raise_for_status()

    # Set paths
    csv_path = out_dir/"planets_raw.csv"
    meta_path = out_dir/"provenance.txt"
    
    # get CSV from the query
    csv_path.write_bytes(response.content)
    
    # and metadata (for provenance)
    newline_char= b"\n"
    metadata = (
        f"Source: {TAP_BASE}\n"
        f"Query: {query}\n"
        f"Retrieved: {datetime.datetime.now()}\n"
        # number of rows is the number of newlines in the CSV, which is read in as bytes
        # if there are no rows, the value would be -1, so return 0
        f"Rows: {max(response.content.count(newline_char)-1, 0)}\n"    
    )
    # Write Metadata to file and store in data/raw dir
    meta_path.write_text(metadata)

def load_data(data_dir:Path = Path("data/raw"), refresh = False) -> pd.DataFrame:
    # set path
    csv_path = data_dir/"planets_raw.csv"
    # download/load data if the data is not already there
    if not csv_path.exists() or refresh == True:
        fetch_data(query=QUERY)
    # read CSV and return as pandas df
    return pd.read_csv(csv_path)


