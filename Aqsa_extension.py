import streamlit as st
import pandas as pd

def show_aqsa_extension():
    st.subheader("Compare 2 Wells")

    st.write("Pick any 2 wells to see which one is better.")

    data = {
        "Well A": {"Oil": 500, "Water": 50, "Gas": 2.5},
        "Well B": {"Oil": 700, "Water": 80, "Gas": 3.2},
        "Well C": {"Oil": 450, "Water": 30, "Gas": 1.0},
        "Well D": {"Oil": 600, "Water": 65, "Gas": 2.0},
        "Well E": {"Oil": 350, "Water": 25, "Gas": 1.5},
    }

    col1, col2 = st.columns(2)
    with col1:
        well1 = st.selectbox("Choose Well 1", list(data.keys()), index=0)
    with col2:
        well2 = st.selectbox("Choose Well 2", list(data.keys()), index=1)

    w1 = data[well1]
    w2 = data[well2]

    wc1 = w1["Water"] / (w1["Oil"] + w1["Water"]) * 100
    wc2 = w2["Water"] / (w2["Oil"] + w2["Water"]) * 100

    st.write("---")

    c1, c2, c3 = st.columns(3)
    c1.metric(f"{well1} Oil", f"{w1['Oil']} STB/day")
    c2.metric(f"{well2} Oil", f"{w2
