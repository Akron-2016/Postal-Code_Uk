import streamlit as st
import sqlite3
import re
import pandas as pd

# Database path (same as Drive if deployed properly)
db_path = "uk_lookup.db"

def clean_postcode(pc):
    return re.sub(r"\s+", "", str(pc).upper())

st.title("UK Postcode Lookup System")

postcode = st.text_input("Enter Full Postcode")

if postcode:
    postcode = clean_postcode(postcode)

    conn = sqlite3.connect(db_path)

    query = """
    SELECT p.Local_Authority_Code,
           l.Local_Authority_Name,
           l.Region
    FROM postcodes p
    LEFT JOIN local_authorities l
    ON p.Local_Authority_Code = l.Local_Authority_Code
    WHERE p.Postcode = ?
    """

    result = conn.execute(query, (postcode,)).fetchone()
    conn.close()

    if result:
        df = pd.DataFrame([result], columns=[
            "Local Authority Code",
            "Local Authority Name",
            "Region Name"
        ])
        st.table(df)
    else:
        st.warning("No Result Found")
