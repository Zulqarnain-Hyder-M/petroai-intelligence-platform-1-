mport streamlit as st
import pandas as pd
import plotly.express as px

def show_aqsa_well_details(df):
    st.header("🔍 Individual Well Details - by Aqsa")
    st.write("Select one well to see its full production details and recommendation.")

    # --- Find well column (works with any name: Well, WELL, Well Name) ---
    well_col = None
    for col in df.columns:
        if "well" in col.lower():
            well_col = col
            break
    if well_col is None:
        st.error("Well column not found in data.")
        return

    # --- Find other columns ---
    def find_col(keywords):
        for col in df.columns:
            low = col.lower()
            if any(k in low for k in keywords):
                return col
        return None

    oil_col = find_col(["oil"])
    water_col = find_col(["water"])
    gas_col = find_col(["gas"])
    date_col = find_col(["date", "time", "month", "year"])

    # --- 1. Select Well ---
    well_list = sorted(df[well_col].dropna().unique().tolist())
    selected_well = st.selectbox("Select a Well:", well_list)

    well_data = df[df[well_col] == selected_well].copy()
    if well_data.empty:
        st.warning("No data for this well.")
        return

    # --- 2. Calculate Totals ---
    total_oil = well_data[oil_col].sum() if oil_col else 0
    total_water = well_data[water_col].sum() if water_col else 0
    total_gas = well_data[gas_col].sum() if gas_col else 0
    avg_oil = well_data[oil_col].mean() if oil_col else 0

    total_liquid = total_oil + total_water
    water_cut = (total_water / total_liquid * 100) if total_liquid > 0 else 0

    # --- 3. Highest Production ---
    highest_oil = 0
    highest_date = "Not available"
    if oil_col:
        idx = well_data[oil_col].idxmax()
        highest_oil = well_data.loc[idx, oil_col]
        if date_col:
            highest_date = str(well_data.loc[idx, date_col])

    # --- 4. Show Boxes ---
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Oil", f"{total_oil:,.0f}")
    c2.metric("Total Water", f"{total_water:,.0f}")
    c3.metric("Total Gas", f"{total_gas:,.0f}")
    c4.metric("Water Cut %", f"{water_cut:.1f}%")

    st.markdown("---")
    c5, c6, c7 = st.columns(3)
    c5.metric("Average Oil / Day", f"{avg_oil:,.0f}")
    c6.metric("Highest Oil in One Day", f"{highest_oil:,.0f}")
    c7.metric("Highest Production Date", highest_date)

    # --- 5. Chart Over Time ---
    st.subheader(f"📈 Production Trend - {selected_well}")
    if date_col and oil_col:
        chart_df = well_data[[date_col, oil_col]].copy()
        if water_col:
            chart_df[water_col] = well_data[water_col]
        fig = px.line(chart_df, x=date_col, y=[oil_col] + ([water_col] if water_col else []),
                      labels={"value": "Production", "variable": "Type"},
                      title=f"Oil vs Water Trend for {selected_well}")
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Date column not found, so trend chart cannot be shown.")

    # --- 6. Full Table ---
    st.subheader("📋 Full Details Table")
    st.dataframe(well_data, use_container_width=True)

    # --- 7. Recommendation (like in main app) ---
    st.subheader("💡 Recommendation")
    if water_cut > 80:
        st.error(f"⚠️ HIGH WATER CUT - {selected_well} has {water_cut:.1f}% water cut. Recommendation: Check for water shut-off / workover. This well is producing too much water.")
    elif water_cut > 60:
        st.warning(f"⚠️ MEDIUM WATER CUT - {selected_well} has {water_cut:.1f}% water cut. Recommendation: Monitor closely. Consider optimisation.")
    elif avg_oil < 50:
        st.warning(f"⚠️ LOW PRODUCTION - {selected_well} average oil is only  {avg_oil:.0f}. Recommendation: Check if stimulation / cleaning is needed.")
    else:
        st.success(f"✅ GOOD WELL - {selected_well} is healthy. Water cut is {water_cut:.1f}% and production is stable. Recommendation: Continue normal production, no action needed.")

    st.caption("Feature 2 created by Aqsa - Individual Well Details")
