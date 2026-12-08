
import streamlit as st
import pandas as pd
import plotly.express as px

from data_loader import (
    load_all_data,
    get_database_summary,
    refresh_database_data
)


# =========================================================
# GREENRISE ENVIRONMENTAL MANAGEMENT SYSTEM
# DASHBOARD CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="GreenRise | Environmental Management System",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# GREENRISE VISUAL THEME
# =========================================================


st.markdown("""
<style>

/* MAIN PAGE BACKGROUND */
.stApp {
    background-color: #E8F0E5;
    color: #344B3D;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background-color: #174D32;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label,
[data-testid="stSidebar"] span {
    color: #F4F1E8 !important;
}

/* SIDEBAR NAVIGATION */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent;
    border-radius: 8px;
    padding: 7px 10px;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background-color: #326B46;
}

/* HEADINGS */
h1, h2, h3 {
    color: #174D32 !important;
}

/* GENERAL TEXT */
.stApp p,
.stApp label,
.stApp [data-testid="stCaptionContainer"] {
    color: #344B3D;
}

/* METRIC CARDS */
div[data-testid="stMetric"] {
    background-color: #F4F1E8;
    border: 1px solid #CBDCCB;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 3px 10px rgba(23, 77, 50, 0.06);
}

div[data-testid="stMetricLabel"] {
    color: #477A52 !important;
}

div[data-testid="stMetricValue"] {
    color: #174D32 !important;
}

/* CONTENT CONTAINERS */
div[data-testid="stDataFrame"],
div[data-testid="stPlotlyChart"] {
    background-color: #F4F1E8;
    border-radius: 12px;
    padding: 8px;
}

/* HERO SECTION */
.gr-hero {
    background: linear-gradient(115deg, #174D32, #477A52);
    padding: 32px;
    border-radius: 16px;
    color: #F4F1E8;
    margin-bottom: 25px;
    box-shadow: 0 5px 16px rgba(23, 77, 50, 0.12);
}

.gr-hero h1 {
    color: #FFFFFF !important;
    font-size: 34px;
}

.gr-hero p {
    color: #E8F0E5 !important;
    font-size: 16px;
}

/* INFORMATION CARDS */
.gr-card {
    background-color: #F4F1E8;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #CBDCCB;
}

/* BUTTONS */
.stButton > button,
.stDownloadButton > button {
    background-color: #477A52;
    color: #FFFFFF;
    border: none;
    border-radius: 9px;
    font-weight: 600;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background-color: #174D32;
    color: #FFFFFF;
    border: none;
}

/* FOOTER */
.gr-footer {
    background-color: #DCE8D8;
    text-align: center;
    padding: 28px 12px;
    margin-top: 40px;
    border-radius: 14px;
    color: #344B3D;
    font-size: 13px;
}

.gr-footer strong {
    color: #174D32;
}

/* DIVIDERS */
hr {
    border-color: #CBDCCB;
}

</style>
""", unsafe_allow_html=True)



# =========================================================
# HELPER FUNCTIONS
# =========================================================

def show_table(dataframe, title=None):

    if title:
        st.subheader(title)

    if dataframe.empty:
        st.info("No records have been entered in this section yet.")
        return

    st.dataframe(
        dataframe,
        use_container_width=True,
        hide_index=True
    )


def show_count_chart(dataframe, column, title):

    if dataframe.empty or column not in dataframe.columns:
        st.info("There is not enough information to display this chart.")
        return

    values = (
        dataframe[column]
        .fillna("Not specified")
        .astype(str)
        .replace("", "Not specified")
        .value_counts()
        .reset_index()
    )

    values.columns = [column, "Records"]

    if values.empty:
        st.info("No information available for this chart.")
        return

    fig = px.bar(
        values,
        x=column,
        y="Records",
        title=title,
        color="Records",
        color_continuous_scale=["#A8D5B0", "#174D32"],
        text="Records"
    )

    
    fig.update_layout(
        plot_bgcolor="#F4F1E8",
        paper_bgcolor="#F4F1E8",
        font=dict(
            family="Arial",
            color="#174D32",
            size=13
        ),
        title_font=dict(
            color="#174D32",
            size=18
        ),
        xaxis=dict(
            title="",
            showgrid=False,
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        yaxis=dict(
            title="Number of records",
            gridcolor="#DCE8D8",
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        showlegend=False
    )


    
    fig.update_layout(
        plot_bgcolor="#F4F1E8",
        paper_bgcolor="#F4F1E8",
        font=dict(
            family="Arial",
            color="#174D32",
            size=13
        ),
        title_font=dict(
            color="#174D32",
            size=18
        ),
        legend=dict(
            font=dict(color="#344B3D")
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        config={"displayModeBar": False}
    )



def show_pie_chart(dataframe, column, title):

    if dataframe.empty or column not in dataframe.columns:
        st.info("There is not enough information to display this chart.")
        return

    values = (
        dataframe[column]
        .fillna("Not specified")
        .astype(str)
        .replace("", "Not specified")
        .value_counts()
        .reset_index()
    )

    values.columns = [column, "Records"]

    if values.empty:
        st.info("No information available for this chart.")
        return

    fig = px.pie(
        values,
        names=column,
        values="Records",
        title=title,
        hole=0.45,
        color_discrete_sequence=[
            "#174D32",
            "#39834D",
            "#83B88A",
            "#B8D8BD",
            "#DCE9DE",
            "#E8B86D"
        ]
    )

    st.plotly_chart(fig, use_container_width=True)


def show_download(dataframe, filename, label):

    if dataframe.empty:
        st.caption("No records available for download.")
        return

    csv = dataframe.to_csv(index=False).encode("utf-8")

    st.download_button(
        label=label,
        data=csv,
        file_name=filename,
        mime="text/csv"
    )


def show_quantity_chart(dataframe, category_column, title):

    required = {category_column, "Quantity", "Unit"}

    if dataframe.empty or not required.issubset(dataframe.columns):
        st.info("Quantity information is not available.")
        return

    working = dataframe.copy()

    working["Quantity"] = pd.to_numeric(
        working["Quantity"],
        errors="coerce"
    )

    working = working.dropna(subset=["Quantity"])

    if working.empty:
        st.info("No valid numerical quantities are available.")
        return

    working[category_column] = (
        working[category_column]
        .fillna("Not specified")
        .astype(str)
    )

    working["Unit"] = (
        working["Unit"]
        .fillna("Unspecified unit")
        .astype(str)
    )

    totals = (
        working
        .groupby([category_column, "Unit"], as_index=False)["Quantity"]
        .sum()
    )

    fig = px.bar(
        totals,
        x=category_column,
        y="Quantity",
        color="Unit",
        barmode="group",
        title=title,
        text_auto=".2f",
        color_discrete_sequence=[
            "#174D32",
            "#39834D",
            "#83B88A",
            "#E8B86D"
        ]
    )

    
    fig.update_layout(
        plot_bgcolor="#F4F1E8",
        paper_bgcolor="#F4F1E8",
        font=dict(
            family="Arial",
            color="#174D32",
            size=13
        ),
        title_font=dict(
            color="#174D32",
            size=18
        ),
        xaxis=dict(
            title="",
            showgrid=False,
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        yaxis=dict(
            title="Recorded quantity",
            gridcolor="#DCE8D8",
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        legend=dict(
            font=dict(color="#344B3D")
        )
    )


    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:15px 5px;">
        <h1 style="color:#174D32; margin-bottom:0;">🌿 GreenRise</h1>
        <p style="font-size:12px;">Environmental Management System</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Environmental Activities",
            "Waste Management",
            "Water Management",
            "Environmental Inspections",
            "Incidents & Corrective Actions",
            "Analytics & Reports",
            "About GreenRise"
        ]
    )

    st.divider()

    if st.button("🔄 Refresh Dashboard Data", use_container_width=True):
        refresh_database_data()
        st.rerun()

    st.caption("GreenRise Environmental Management System")
    st.caption("Sensi Ward, Kisii County, Kenya")


# =========================================================
# LOAD LIVE DATABASE INFORMATION
# =========================================================

try:

    data = load_all_data()
    summary = get_database_summary()

    activities = data["activities"]
    waste = data["waste"]
    water = data["water"]
    inspections = data["inspections"]
    incidents = data["incidents"]

except Exception as error:

    st.error("Unable to connect to the GreenRise database.")

    st.code(str(error))

    st.info(
        "Please confirm that the existing database is available "
        "in the 05_Python folder."
    )

    st.stop()


# =========================================================
# PAGE 1: OVERVIEW
# =========================================================

if page == "Overview":

    st.markdown("""
    <div class="gr-hero">
        <h1>🌿 GreenRise Environmental Management System</h1>
        <p>
        Monitoring environmental activities, waste management,
        water resources, inspections and community environmental incidents.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Environmental Management Overview")

    st.write(
        "Welcome to the GreenRise Environmental Management System. "
        "This dashboard presents information recorded across the "
        "organisation's environmental management activities."
    )

    # Main indicators

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        summary["total_records"]
    )

    col2.metric(
        "Environmental Activities",
        summary["activities"]
    )

    col3.metric(
        "Waste Records",
        summary["waste"]
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Water Records",
        summary["water"]
    )

    col5.metric(
        "Environmental Inspections",
        summary["inspections"]
    )

    col6.metric(
        "Environmental Incidents",
        summary["incidents"]
    )

    st.divider()

    st.subheader("Environmental Records Distribution")

    overview_data = pd.DataFrame({
        "Environmental Module": [
            "Activities",
            "Waste Management",
            "Water Management",
            "Inspections",
            "Incidents"
        ],
        "Records": [
            summary["activities"],
            summary["waste"],
            summary["water"],
            summary["inspections"],
            summary["incidents"]
        ]
    })

    fig = px.bar(
        overview_data,
        x="Environmental Module",
        y="Records",
        color="Environmental Module",
        text="Records",
        title="Records Across GreenRise Environmental Modules",
        color_discrete_sequence=[
            "#174D32",
            "#39834D",
            "#83B88A",
            "#B8D8BD",
            "#E8B86D"
        ]
    )

    
    fig.update_layout(
        plot_bgcolor="#F4F1E8",
        paper_bgcolor="#F4F1E8",
        font=dict(
            family="Arial",
            color="#174D32",
            size=13
        ),
        title_font=dict(
            color="#174D32",
            size=18
        ),
        xaxis=dict(
            title="",
            showgrid=False,
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        yaxis=dict(
            title="Number of records",
            gridcolor="#DCE8D8",
            zeroline=False,
            tickfont=dict(color="#344B3D")
        ),
        showlegend=False
    )


    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            activities,
            "Environmental Pillar",
            "Activities by Environmental Pillar"
        )

    with col2:
        show_count_chart(
            incidents,
            "Status",
            "Environmental Incidents by Status"
        )

    st.divider()

    st.subheader("Recent Environmental Activities")

    if not activities.empty:

        recent = activities.copy()

        if "Activity Date" in recent.columns:

            recent["_sort_date"] = pd.to_datetime(
                recent["Activity Date"],
                errors="coerce"
            )

            recent = recent.sort_values(
                "_sort_date",
                ascending=False,
                na_position="last"
            )

            recent = recent.drop(columns=["_sort_date"])

        show_table(recent.head(5))

    else:

        st.info("No environmental activities have been recorded yet.")


# =========================================================
# PAGE 2: ENVIRONMENTAL ACTIVITIES
# =========================================================

elif page == "Environmental Activities":

    st.title("🌱 Environmental Activities")

    st.write(
        "Monitor environmental programmes, community activities, "
        "participation and recorded outcomes."
    )

    st.metric(
        "Total Environmental Activities",
        len(activities)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            activities,
            "Environmental Pillar",
            "Activities by Environmental Pillar"
        )

    with col2:

        if "Target Group" in activities.columns:
            show_count_chart(
                activities,
                "Target Group",
                "Activities by Target Group"
            )

    if "Participants" in activities.columns:

        participants = pd.to_numeric(
            activities["Participants"],
            errors="coerce"
        )

        st.metric(
            "Total Recorded Participants",
            int(participants.sum()) if participants.notna().any() else 0
        )

    st.divider()

    show_table(
        activities,
        "Environmental Activities Register"
    )

    show_download(
        activities,
        "GreenRise_Environmental_Activities.csv",
        "Download Activities CSV"
    )


# =========================================================
# PAGE 3: WASTE MANAGEMENT
# =========================================================

elif page == "Waste Management":

    st.title("♻️ Waste Management")

    st.write(
        "Review waste sources, types, recorded quantities, "
        "collection approaches and disposal or recycling methods."
    )

    st.metric(
        "Total Waste Management Records",
        len(waste)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            waste,
            "Waste Type",
            "Waste Records by Waste Type"
        )

    with col2:
        show_count_chart(
            waste,
            "Collection Method",
            "Waste Records by Collection Method"
        )

    st.divider()

    show_quantity_chart(
        waste,
        "Waste Type",
        "Recorded Waste Quantities by Type and Unit"
    )

    st.info(
        "Quantities are grouped by their recorded units. "
        "Different units are not combined into one total."
    )

    st.divider()

    show_table(
        waste,
        "Waste Management Register"
    )

    show_download(
        waste,
        "GreenRise_Waste_Management.csv",
        "Download Waste Management CSV"
    )


# =========================================================
# PAGE 4: WATER MANAGEMENT
# =========================================================

elif page == "Water Management":

    st.title("💧 Water Management")

    st.write(
        "Review recorded water sources, water usage, "
        "quantities and monitoring locations."
    )

    st.metric(
        "Total Water Management Records",
        len(water)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            water,
            "Water Source",
            "Records by Water Source"
        )

    with col2:
        show_count_chart(
            water,
            "Water Usage",
            "Records by Water Usage"
        )

    st.divider()

    show_quantity_chart(
        water,
        "Water Source",
        "Recorded Water Quantities by Source and Unit"
    )

    st.divider()

    show_table(
        water,
        "Water Management Register"
    )

    show_download(
        water,
        "GreenRise_Water_Management.csv",
        "Download Water Management CSV"
    )


# =========================================================
# PAGE 5: ENVIRONMENTAL INSPECTIONS
# =========================================================

elif page == "Environmental Inspections":

    st.title("🔎 Environmental Inspections")

    st.write(
        "Review environmental inspection records, identified issues, "
        "risk levels, observations and corrective actions."
    )

    st.metric(
        "Total Environmental Inspections",
        len(inspections)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            inspections,
            "Risk Level",
            "Inspections by Risk Level"
        )

    with col2:
        show_count_chart(
            inspections,
            "Environmental Issue",
            "Inspections by Environmental Issue"
        )

    st.divider()

    show_table(
        inspections,
        "Environmental Inspection Register"
    )

    show_download(
        inspections,
        "GreenRise_Environmental_Inspections.csv",
        "Download Inspections CSV"
    )


# =========================================================
# PAGE 6: INCIDENTS AND CORRECTIVE ACTIONS
# =========================================================

elif page == "Incidents & Corrective Actions":

    st.title("🚨 Incidents & Corrective Actions")

    st.write(
        "Monitor reported environmental incidents, their severity, "
        "responsible persons, status and corrective actions."
    )

    st.metric(
        "Total Environmental Incidents",
        len(incidents)
    )

    st.divider()

    col1, col2 = st.columns(2)

    with col1:
        show_count_chart(
            incidents,
            "Severity",
            "Environmental Incidents by Severity"
        )

    with col2:
        show_pie_chart(
            incidents,
            "Status",
            "Environmental Incidents by Status"
        )

    st.divider()

    show_table(
        incidents,
        "Environmental Incidents Register"
    )

    show_download(
        incidents,
        "GreenRise_Environmental_Incidents.csv",
        "Download Incidents CSV"
    )


# =========================================================
# PAGE 7: ANALYTICS AND REPORTS
# =========================================================

elif page == "Analytics & Reports":

    st.title("📊 Analytics & Reports")

    st.write(
        "Explore environmental management records and download "
        "individual module datasets for reporting."
    )

    st.subheader("Environmental Management Summary")

    report_summary = pd.DataFrame({
        "Environmental Module": [
            "Environmental Activities",
            "Waste Management",
            "Water Management",
            "Environmental Inspections",
            "Environmental Incidents"
        ],
        "Number of Records": [
            summary["activities"],
            summary["waste"],
            summary["water"],
            summary["inspections"],
            summary["incidents"]
        ]
    })

    show_table(report_summary)

    st.metric(
        "Total Environmental Management Records",
        summary["total_records"]
    )

    st.divider()

    st.subheader("Download Environmental Reports")

    col1, col2 = st.columns(2)

    with col1:

        show_download(
            activities,
            "GreenRise_Environmental_Activities.csv",
            "Download Activities"
        )

        show_download(
            waste,
            "GreenRise_Waste_Management.csv",
            "Download Waste Records"
        )

        show_download(
            water,
            "GreenRise_Water_Management.csv",
            "Download Water Records"
        )

    with col2:

        show_download(
            inspections,
            "GreenRise_Environmental_Inspections.csv",
            "Download Inspection Records"
        )

        show_download(
            incidents,
            "GreenRise_Environmental_Incidents.csv",
            "Download Incident Records"
        )

    st.divider()

    st.subheader("Environmental Data Overview")

    fig = px.pie(
        report_summary,
        names="Environmental Module",
        values="Number of Records",
        hole=0.45,
        color_discrete_sequence=[
            "#174D32",
            "#39834D",
            "#83B88A",
            "#B8D8BD",
            "#E8B86D"
        ]
    )

    st.plotly_chart(fig, use_container_width=True)


# =========================================================
# PAGE 8: ABOUT GREENRISE
# =========================================================

elif page == "About GreenRise":

    st.title("🌿 About GreenRise")

    st.markdown("""
    ## GreenRise CBO

    **People Rise. Nature Revives. Futures Thrive.**

    GreenRise is a youth-led community-based organisation
    advancing environmental sustainability and community resilience.

    Our work is rooted in Sensi Ward, Kitutu Chache North,
    Kisii County, Kenya.

    ### Our Key Programme Areas

    - Climate Action & Environmental Sustainability
    - Climate-Smart Aquaculture & Aquaponics
    - Women & Youth Empowerment
    - Financial Literacy & Inclusion
    - Sexual and Reproductive Health and Rights (SRHR)

    ### About This System

    The GreenRise Environmental Management System provides
    a central platform for recording, organising, monitoring
    and reporting environmental management information.

    The system currently covers:

    1. Environmental Activities
    2. Waste Management
    3. Water Management
    4. Environmental Inspections
    5. Environmental Incidents and Corrective Actions

    The dashboard reads information from the GreenRise
    environmental management database.
    """)

    st.divider()

    st.subheader("Our Commitment")

    st.success(
        "Supporting informed environmental action, "
        "community participation and sustainable development."
    )




# =========================================================
# GREENRISE FOOTER
# =========================================================

st.html("""
<div style="
    background: linear-gradient(135deg, #123D29, #23633D, #174D32);
    padding: 38px 20px;
    margin-top: 45px;
    border-radius: 16px;
    border: 1px solid #477A52;
    box-shadow: 0 6px 20px rgba(23, 77, 50, 0.18);
    text-align: center;
    font-family: Arial, sans-serif;
">

    <h2 style="
        color: #FFFFFF;
        font-size: 28px;
        font-weight: 700;
        margin: 0 0 8px 0;
    ">
        🌿 GreenRise
    </h2>

    <p style="
        color: #C6E6B9;
        font-size: 16px;
        font-weight: 600;
        margin: 0 0 18px 0;
    ">
        People Rise. Nature Revives. Futures Thrive.
    </p>

    <p style="
        color: #FFFFFF;
        font-size: 15px;
        font-weight: 600;
        margin-bottom: 14px;
    ">
        Environmental Management System
    </p>

    <p style="
        color: #E8F0E5;
        font-size: 13px;
        line-height: 1.8;
        max-width: 750px;
        margin: 0 auto 18px auto;
    ">
        A youth-led initiative advancing environmental sustainability
        and community resilience in Sensi Ward, Kisii County, Kenya.
    </p>

    <div style="
        width: 65px;
        height: 2px;
        background-color: #83B88A;
        margin: 20px auto;
    "></div>

    <p style="
        color: #DCE8D8;
        font-size: 12px;
        margin-bottom: 12px;
    ">
        © 2026 GreenRise CBO. All rights reserved.
    </p>

    <p style="
        color: #C6E6B9;
        font-size: 13px;
        font-weight: 600;
        margin-bottom: 0;
    ">
        Developed by GreenRise | Powered by Mike Ajanja #Ajanjalabs
    </p>

</div>
""")
