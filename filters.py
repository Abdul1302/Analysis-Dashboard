# filters.py - All filtering logic and sidebar controls for the COVID-19 dashboard

import pandas as pd  # Work with tabular data
import streamlit as st  # Build the sidebar controls


def filter_data(
    df: pd.DataFrame,
    regions: list | None = None,
    countries: list | None = None,
    start_date=None,
    end_date=None,
) -> pd.DataFrame:
    """Return only the rows that match the selected filters.

    Any filter left empty (None or []) is ignored.
    """
    # Make sure the date column holds real datetime values
    dates = pd.to_datetime(df["Date_reported"])

    # Start with every row selected
    mask = pd.Series(True, index=df.index)

    # Keep only the selected WHO regions
    if regions:
        mask &= df["WHO_region"].isin(regions)

    # Keep only the selected countries
    if countries:
        mask &= df["Country"].isin(countries)

    # Keep rows on or after the start date
    if start_date:
        mask &= dates >= pd.to_datetime(start_date)

    # Keep rows on or before the end date
    if end_date:
        mask &= dates <= pd.to_datetime(end_date)

    return df[mask]


def get_regions(df: pd.DataFrame) -> list:
    """Return a sorted list of WHO regions for the dropdown."""
    return sorted(df["WHO_region"].dropna().unique())


def get_countries(df: pd.DataFrame, regions: list | None = None) -> list:
    """Return a sorted list of countries, limited to the selected regions."""
    # Narrow down by region first, if any region is selected
    df = filter_data(df, regions=regions)
    return sorted(df["Country"].dropna().unique())


def sidebar_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Show the filter controls in the sidebar and return the filtered data."""
    st.sidebar.header("Filters")

    # WHO region dropdown (multiple selection)
    regions = st.sidebar.multiselect("WHO Region", get_regions(df))

    # Country dropdown, showing only countries from the selected regions
    countries = st.sidebar.multiselect("Country", get_countries(df, regions))

    # Find the first and last date available in the data
    dates = pd.to_datetime(df["Date_reported"])
    min_date, max_date = dates.min().date(), dates.max().date()

    # Date range picker
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date,
    )

    # While the user is still picking, only the start date may be available
    start_date = date_range[0] if len(date_range) > 0 else None
    end_date = date_range[1] if len(date_range) > 1 else None

    return filter_data(df, regions, countries, start_date, end_date)