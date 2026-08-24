import streamlit as st
import time
import numpy as np

st.set_page_config(page_title="Plotting Demo", page_icon=":bar_chart:", layout="wide")

st.markdown("# Plotting Demo Bar")
st.sidebar.header("Plotting Demo")

progress_bar = st.sidebar.progress(25)
status_text = st.sidebar.empty()
last_rows = np.random.randn(1, 1)
chart = st.line_chart(last_rows)

for i in range(1, 101):
    new_rows = last_rows[-1, :] + np.random.randn(5, 1).cumsum(axis=0)
    status_text.text("%i%% Complete" % i)
    chart.add_rows(new_rows)
    last_rows = new_rows
    time.sleep(0.05)

progress_bar.empty()