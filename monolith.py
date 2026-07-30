import time

import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Monolith Demo", layout="wide")
st.title("📊 Sales Dashboard (Monolith)")

multiplier = st.slider("Select Region Multiplier", 1, 10, 5)

with st.spinner("Processing 5,000,000 raw rows in UI thread..."):
    start = time.time()

    # HEAVY WORK: Re-generating/re-computing huge raw dataset on every slider change
    time.sleep(1.5)  # Simulate expensive database/pandas calculation
    data = pd.DataFrame(
        {
            "Category": np.random.choice(["A", "B", "C", "D"], size=5_000_000),
            "Value": np.random.randn(5_000_000) * multiplier,
        }
    )
    summary = data.groupby("Category")["Value"].sum().reset_index()

    elapsed = time.time() - start

st.error(f"⏱️ UI Compute & Render Time: **{elapsed:.2f} seconds**")
st.bar_chart(summary.set_index("Category"))
