
import streamlit as st
import pandas as pd
import plotly.express as px

# ------------------------------------------------------------
# SMART WATER SENSOR SELECTION TOOL
# Engineering decision-support prototype for the VIP project
# ------------------------------------------------------------

st.set_page_config(
    page_title="Smart Water Sensor Selection",
    page_icon="💧",
    layout="wide"
)

st.title("💧 Smart Water Sensor Selection Tool")

st.write(
    "Compare candidate sensors within each measurement category. "
    "Adjust the importance of each engineering criterion and verify "
    "technical evidence before treating any result as a recommendation."
)

st.info(
    "Important: prices are indicative UK retail listings checked in "
    "November 2026. They may change, and some prices cover a circuit "
    "or component rather than a complete probe. Check supplier pages "
    "and manufacturer datasheets before purchasing."
)

# ------------------------------------------------------------
# 1. SENSOR DATABASE
# ------------------------------------------------------------

# Ratings are provisional and illustrative.
# Each criterion is rated from 1 (weak) to 5 (strong).
# For Cost, 5 means lower cost and 1 means higher cost.

sensor_database = {

    "Temperature": [

        {
            "Candidate": "Waterproof DS18B20",
            "Interface": "1-Wire",
            "Indicative price": "£4.40",
            "Price basis": "Waterproof sensor listing",
            "Evidence status": "Verify exact probe sheath/material",
            "Price source": "https://www.mouser.co.uk/",
            "Accuracy": 4,
            "Measurement range": 4,
            "Controller compatibility": 5,
            "Material suitability": 2,
            "Cost": 5,
        },

        {
            "Candidate": "PT100 Class A + MAX31865",
            "Interface": "SPI (MAX31865)",
            "Indicative price": "≈£39.90",
            "Price basis": "Estimated probe + interface",
            "Evidence status": "Research candidate",
            "Price source": "https://thepihut.com/collections/temperature-sensors",
            "Accuracy": 5,
            "Measurement range": 5,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 3,
        },

        {
            "Candidate": "PT1000 RTD + MAX31865 interface",
            "Interface": "SPI",
            "Indicative price": "≈£12.79",
            "Price basis": "RTD element + interface board",
            "Evidence status": "Not a complete waterproof probe",
            "Price source": "https://www.farnell.com/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 4,
        },

        {
            "Candidate": "Industrial PT100 transmitter probe",
            "Interface": "4–20 mA",
            "Indicative price": "£65.99",
            "Price basis": "Industrial probe/transmitter listing",
            "Evidence status": "Verify range and probe material",
            "Price source": "https://www.compelgroup.co.uk/product/pt100-sensor-m20-thermal-resistance-temperature-probe",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 3,
            "Material suitability": 3,
            "Cost": 2,
        },
    ],

    "Turbidity": [

        {
            "Candidate": "DFRobot SEN0710 industrial RS485",
            "Interface": "RS485 Modbus-RTU",
            "Indicative price": "£207.64",
            "Price basis": "Retail listing, incl. VAT",
            "Evidence status": "Verify sample-cell clearance and materials",
            "Price source": "https://robosavvy.co.uk/dfrobot-rs485-industrial-water-quality-turbidity-sensor-0-1000-ntu-df-sen0710.html",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 2,
        },

        {
            "Candidate": "DFRobot SEN0189 analogue turbidity kit",
            "Interface": "Analogue voltage",
            "Indicative price": "£8.70",
            "Price basis": "Sensor kit listing",
            "Evidence status": "Relative turbidity, not calibrated NTU probe",
            "Price source": "https://www.farnell.com/",
            "Accuracy": 2,
            "Measurement range": 2,
            "Controller compatibility": 5,
            "Material suitability": 3,
            "Cost": 5,
        },

        {
            "Candidate": "Dragino DR-TS4000 industrial turbidity probe",
            "Interface": "RS485 Modbus-RTU",
            "Indicative price": "≈£205.56",
            "Price basis": "Retail search listing",
            "Evidence status": "Verify exact model and supplier quote",
            "Price source": "https://wiki.dragino.com/docs/Non-Wireless-Sensors/water-quality/dr-ts200-dr-ts4000-water-turbidity-sensor/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 2,
        },

        {
            "Candidate": "Amphenol TSW-10 optical component",
            "Interface": "Phototransistor / optical circuit",
            "Indicative price": "£7.48",
            "Price basis": "Component only",
            "Evidence status": "Requires optical/mechanical assembly",
            "Price source": "https://uk.farnell.com/",
            "Accuracy": 2,
            "Measurement range": 2,
            "Controller compatibility": 3,
            "Material suitability": 3,
            "Cost": 5,
        },
    ],

    "Conductivity": [

        {
            "Candidate": "DFRobot SEN0706 industrial EC sensor",
            "Interface": "RS485 Modbus-RTU",
            "Indicative price": "£135.10",
            "Price basis": "Retail listing, incl. VAT",
            "Evidence status": "Verify low-conductivity suitability",
            "Price source": "https://robosavvy.co.uk/dfrobot-rs485-industrial-water-electrical-conductivity-ec-sensor-k-1-multi-parameter-pre-calibrated-df-sen0706.html",
            "Accuracy": 4,
            "Measurement range": 4,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 3,
        },

        {
            "Candidate": "Atlas Scientific EZO-EC circuit",
            "Interface": "UART / I2C",
            "Indicative price": "£62.76",
            "Price basis": "Circuit only; probe separate",
            "Evidence status": "Probe and calibration required",
            "Price source": "https://www.robotshop.com/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 5,
            "Material suitability": 3,
            "Cost": 3,
        },

        {
            "Candidate": "DFRobot SEN0451 industrial analogue EC kit",
            "Interface": "Analogue voltage",
            "Indicative price": "£179.89",
            "Price basis": "DigiKey listing, incl. VAT",
            "Evidence status": "Verify calibration and expected conductivity",
            "Price source": "https://www.digikey.co.uk/en/products/detail/dfrobot/SEN0451/16678684",
            "Accuracy": 3,
            "Measurement range": 4,
            "Controller compatibility": 5,
            "Material suitability": 4,
            "Cost": 2,
        },

        {
            "Candidate": "Dragino DR-ECK1.0 industrial EC probe",
            "Interface": "RS485",
            "Indicative price": "£181.00",
            "Price basis": "UK IoT listing",
            "Evidence status": "Verify post-membrane water suitability",
            "Price source": "https://shop.ukiot.io/products/dr-eck1-water-electrical-conductivity-sensor/",
            "Accuracy": 4,
            "Measurement range": 4,
            "Controller compatibility": 4,
            "Material suitability": 3,
            "Cost": 2,
        },
    ],

    "Pressure": [

        {
            "Candidate": "AET 0–10 bar, 4–20 mA",
            "Interface": "4–20 mA",
            "Indicative price": "£55.29",
            "Price basis": "AET listing",
            "Evidence status": "Verify wetted seal and connector",
            "Price source": "https://www.appeng.co.uk/product/aet/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 3,
            "Material suitability": 3,
            "Cost": 5,
        },

        {
            "Candidate": "WIKA A-10, 0–10 bar",
            "Interface": "4–20 mA",
            "Indicative price": "£151.36",
            "Price basis": "RS listing, incl. VAT",
            "Evidence status": "Verify process connection and materials",
            "Price source": "https://uk.rs-online.com/web/p/pressure-sensors/7255948",
            "Accuracy": 5,
            "Measurement range": 5,
            "Controller compatibility": 3,
            "Material suitability": 2,
            "Cost": 2,
        },

        {
            "Candidate": "PUK 0–10 bar pressure transducer",
            "Interface": "4–20 mA",
            "Indicative price": "£114.00",
            "Price basis": "Retail listing",
            "Evidence status": "Confirm exact variant and output",
            "Price source": "https://www.pumpsukonline.co.uk/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 3,
            "Material suitability": 3,
            "Cost": 3,
        },

        {
            "Candidate": "AET 0–10 bar, 0–10 V",
            "Interface": "0–10 V",
            "Indicative price": "£55.29",
            "Price basis": "AET listing",
            "Evidence status": "Check ADC voltage limits",
            "Price source": "https://www.appeng.co.uk/product/aet/",
            "Accuracy": 4,
            "Measurement range": 5,
            "Controller compatibility": 3,
            "Material suitability": 3,
            "Cost": 5,
        },
    ],
}

# ------------------------------------------------------------
# 2. EVALUATION CRITERIA
# ------------------------------------------------------------

criteria = [
    "Accuracy",
    "Measurement range",
    "Controller compatibility",
    "Material suitability",
    "Cost",
]

st.sidebar.header("⚙️ Evaluation Settings")

st.sidebar.write(
    "Adjust how important each criterion is. "
    "These sliders change the weighting of the criteria, "
    "not the sensor's individual ratings."
)

default_weights = {
    "Accuracy": 30,
    "Measurement range": 20,
    "Controller compatibility": 25,
    "Material suitability": 15,
    "Cost": 10,
}

weights = {}

for criterion in criteria:
    weights[criterion] = st.sidebar.slider(
        criterion,
        min_value=0,
        max_value=100,
        value=default_weights[criterion],
        help=f"Importance assigned to {criterion.lower()}."
    )

weight_total = sum(weights.values())

if weight_total == 0:
    st.error("Set at least one criterion weight above zero.")
    st.stop()

normalised_weights = {
    key: value / weight_total
    for key, value in weights.items()
}

# ------------------------------------------------------------
# 3. SELECT SENSOR CATEGORY
# ------------------------------------------------------------

category = st.selectbox(
    "Select sensor category",
    list(sensor_database.keys())
)

st.divider()

st.subheader(f"1. {category} Candidate Sensor Database")

st.caption(
    "Edit the 1–5 ratings and eligibility checks only after "
    "checking the relevant manufacturer datasheets. "
    "A rating of 5 is strongest. For Cost, 5 means lower cost."
)

df = pd.DataFrame(sensor_database[category])

eligibility_columns = [
    "Range verified",
    "Accuracy verified",
    "Controller compatible",
    "Wetted materials verified",
]

for col in eligibility_columns:
    df[col] = False

editable_columns = [
    "Candidate",
    "Interface",
    "Indicative price",
    "Price basis",
    "Evidence status",
    "Accuracy",
    "Measurement range",
    "Controller compatibility",
    "Material suitability",
    "Cost",
    *eligibility_columns,
]

edited_df = st.data_editor(
    df[editable_columns],
    use_container_width=True,
    hide_index=True,
    disabled=[
        "Candidate",
        "Interface",
        "Indicative price",
        "Price basis",
        "Evidence status",
    ],
    column_config={
        "Accuracy": st.column_config.NumberColumn(
            "Accuracy / 5", min_value=1, max_value=5, step=1
        ),
        "Measurement range": st.column_config.NumberColumn(
            "Range / 5", min_value=1, max_value=5, step=1
        ),
        "Controller compatibility": st.column_config.NumberColumn(
            "Compatibility / 5", min_value=1, max_value=5, step=1
        ),
        "Material suitability": st.column_config.NumberColumn(
            "Material / 5", min_value=1, max_value=5, step=1
        ),
        "Cost": st.column_config.NumberColumn(
            "Cost / 5", min_value=1, max_value=5, step=1
        ),
        "Range verified": st.column_config.CheckboxColumn(
            "Range verified"
        ),
        "Accuracy verified": st.column_config.CheckboxColumn(
            "Accuracy verified"
        ),
        "Controller compatible": st.column_config.CheckboxColumn(
            "Controller compatible"
        ),
        "Wetted materials verified": st.column_config.CheckboxColumn(
            "Materials verified"
        ),
    },
    key=f"editor_{category}",
)

# ------------------------------------------------------------
# 4. CALCULATE WEIGHTED SCORES
# ------------------------------------------------------------

def calculate_score(row):
    return sum(
        float(row[criterion]) * normalised_weights[criterion]
        for criterion in criteria
    )


results = edited_df.copy()

results["Weighted score (/5)"] = results.apply(
    calculate_score,
    axis=1
)

results["Suitability (%)"] = (
    results["Weighted score (/5)"] / 5 * 100
)

results["Eligible"] = results[eligibility_columns].all(axis=1)

results = results.sort_values(
    by=["Eligible", "Weighted score (/5)"],
    ascending=[False, False]
).reset_index(drop=True)

# ------------------------------------------------------------
# 5. EVALUATION RESULTS
# ------------------------------------------------------------

st.divider()

st.subheader("2. Evaluation Results")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Candidates evaluated",
    len(results)
)

col2.metric(
    "Eligible candidates",
    int(results["Eligible"].sum())
)

if results["Eligible"].any():

    best = results[results["Eligible"]].iloc[0]

    col3.metric(
        "Top eligible candidate",
        best["Candidate"]
    )

else:

    col3.metric(
        "Verified recommendation",
        "Pending"
    )

if not results["Eligible"].any():

    st.warning(
        "No candidate has passed all eligibility checks. "
        "This does not mean the sensors are unsuitable. "
        "It means the required technical evidence has not "
        "yet been confirmed in all four eligibility fields."
    )

else:

    st.success(
        f"Current highest-scoring eligible option: "
        f"**{best['Candidate']}** "
        f"({best['Suitability (%)']:.1f}% suitability). "
        "This is a decision-support result, not an automatic "
        "purchasing approval."
    )

# ------------------------------------------------------------
# 6. CANDIDATE RANKING
# ------------------------------------------------------------

st.subheader("3. Candidate Ranking")

display_columns = [
    "Candidate",
    "Indicative price",
    "Weighted score (/5)",
    "Suitability (%)",
    "Eligible",
]

st.dataframe(
    results[display_columns].style.format({
        "Weighted score (/5)": "{:.2f}",
        "Suitability (%)": "{:.1f}%"
    }),
    use_container_width=True,
    hide_index=True
)

fig = px.bar(
    results.sort_values(
        "Suitability (%)",
        ascending=True
    ),
    x="Suitability (%)",
    y="Candidate",
    orientation="h",
    title=f"{category}: weighted suitability scores",
    range_x=[0, 100],
    text_auto=".1f"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ------------------------------------------------------------
# 7. ENGINEERING CRITERIA AND WEIGHTS
# ------------------------------------------------------------

st.subheader("4. Engineering Criteria and Weights")

weight_table = pd.DataFrame({
    "Criterion": criteria,
    "Slider value": [weights[c] for c in criteria],
    "Normalised weight (%)": [
        normalised_weights[c] * 100
        for c in criteria
    ],
})

st.dataframe(
    weight_table.style.format({
        "Normalised weight (%)": "{:.1f}%"
    }),
    use_container_width=True,
    hide_index=True
)

st.caption(
    f"Slider values currently total {weight_total}. "
    "The app normalises them automatically before calculating scores, "
    "so the values do not need to add to 100."
)

# ------------------------------------------------------------
# 8. PRICE AND EVIDENCE NOTES
# ------------------------------------------------------------

st.subheader("5. Price and Evidence Notes")

for _, row in results.iterrows():

    st.markdown(
        f"- **{row['Candidate']} — {row['Indicative price']}** "
        f"({row['Price basis']}; evidence: {row['Evidence status']})"
    )

# ------------------------------------------------------------
# 9. EXPORT EVALUATION
# ------------------------------------------------------------

st.subheader("6. Export Evaluation")

export_df = results.copy()

csv = export_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label=f"Download {category} evaluation (CSV)",
    data=csv,
    file_name=f"{category.lower()}_sensor_evaluation.csv",
    mime="text/csv",
)

# ------------------------------------------------------------
# 10. FOOTER
# ------------------------------------------------------------

st.divider()

st.caption(
    "Smart Water Sensor Selection System | "
    "Engineering Decision Support | VIP Project"
)

st.caption(
    "All initial ratings are illustrative. Confirm exact model variants, "
    "technical specifications, prices, probe requirements, wetted materials "
    "and compatibility using manufacturer datasheets and supplier quotations "
    "before making a purchase."
)
