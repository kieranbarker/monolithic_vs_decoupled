import time

import pandas as pd
import streamlit as st

st.set_page_config(page_title="Decoupled Demo", layout="wide")
st.title("📊 Sales Dashboard (Decoupled)")

multiplier = st.slider("Select Region Multiplier", 1, 10, 5)

start = time.time()

# FAST WORK: Simply load the pre-calculated slice from our tiny lookup table
df_cube = pd.read_parquet("precalculated_cubes.parquet")
summary = df_cube[df_cube["Multiplier"] == multiplier]

elapsed = time.time() - start

st.success(f"⚡ UI Query & Render Time: **{elapsed * 1000:.1f} milliseconds**")
st.bar_chart(summary.set_index("Category"))
