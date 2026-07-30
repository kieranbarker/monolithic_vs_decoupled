# Demo: Monolithic vs. Decoupled

The goal is to show that changing the system architecture can improve performance without changing the user's end result.

This demo uses a [Streamlit](https://streamlit.io/) dashboard as an alternative to [Power BI](https://www.microsoft.com/en-us/power-platform/products/power-bi/).

## Setup

1. Create a virtual environment:
    - Windows: `py -m venv venv`
    - macOS/Linux: `python3 -m venv venv`
2. Activate the virtual environment:
    - Windows: `.\venv\Scripts\Activate.ps1`
    - macOS/Linux: `. venv/bin/activate`
3. Install `pip-tools`:
    - Windows: `py -m pip install pip-tools`
    - macOS/Linux: `python3 -m pip install pip-tools`
4. Install the dependencies:
    - `pip-sync`

## Part 1

Show the monolith:

1. Start the dashboard:
    - `streamlit run monolith.py`

## Part 2

Show the decoupled app:

1. Run the ETL job:
    - Windows: `py etl_job.py`
    - macOS/Linux: `python3 etl_job.py`
2. Start the dashboard:
    - `streamlit run decoupled.py`