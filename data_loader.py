
import pandas as pd
import streamlit as st

from supabase import create_client


# --------------------------------------------------
# GREENRISE SUPABASE CONFIGURATION
# --------------------------------------------------

ALLOWED_TABLES = {
    "environmental_activities",
    "waste_management",
    "water_quality",
    "environmental_inspections",
    "environmental_incidents"
}


# --------------------------------------------------
# SUPABASE CONNECTION
# --------------------------------------------------

@st.cache_resource
def get_connection():

    supabase_url = st.secrets["SUPABASE_URL"]
    supabase_key = st.secrets["SUPABASE_KEY"]

    return create_client(
        supabase_url,
        supabase_key
    )


# --------------------------------------------------
# LOAD DATABASE TABLES
# --------------------------------------------------

@st.cache_data(ttl=30)
def load_table(table_name):

    if table_name not in ALLOWED_TABLES:
        raise ValueError(
            f"Unsupported database table: {table_name}"
        )

    supabase = get_connection()

    response = (
        supabase
        .table(table_name)
        .select("*")
        .execute()
    )

    dataframe = pd.DataFrame(response.data)

    return dataframe


# --------------------------------------------------
# LOAD ALL GREENRISE MODULES
# --------------------------------------------------

def load_all_data():

    data = {

        "activities": load_table(
            "environmental_activities"
        ),

        "waste": load_table(
            "waste_management"
        ),

        "water": load_table(
            "water_quality"
        ),

        "inspections": load_table(
            "environmental_inspections"
        ),

        "incidents": load_table(
            "environmental_incidents"
        )

    }

    return data


# --------------------------------------------------
# DATABASE SUMMARY
# --------------------------------------------------

def get_database_summary():

    data = load_all_data()

    summary = {

        "activities": len(data["activities"]),

        "waste": len(data["waste"]),

        "water": len(data["water"]),

        "inspections": len(data["inspections"]),

        "incidents": len(data["incidents"])

    }

    summary["total_records"] = sum(
        summary.values()
    )

    return summary


# --------------------------------------------------
# REFRESH DATABASE DATA
# --------------------------------------------------

def refresh_database_data():

    load_table.clear()

    return load_all_data()
