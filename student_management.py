import streamlit as st
import numpy as np
import pandas as pd
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title=" Marks Analyzer Dashboard",
    page_icon="📊",
    layout="centered"
)

# ---------------- TITLE ----------------
st.title("📊 Student Marks Analyzer Dashboard")
st.markdown(
    "*An interactive **NumPy + Pandas** based data analysis app*"
)

st.divider()

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙️ Settings")

passing_marks = st.sidebar.slider(
    "Select Passing Marks",
    min_value=30,
    max_value=50,
    value=40
)

show_raw_data = st.sidebar.checkbox("Show Raw Data")

# ---------------- USER INPUT ----------------
st.subheader("✏️ Enter Student Marks")

marks_input = st.text_input(
    "Enter marks separated by commas",
    placeholder="Example: 78, 85, 90, 66, 72"
)

# ---------------- BUTTON ----------------
if st.button("🔍 Analyze Marks"):

    if marks_input.strip() == "":
        st.error("❌ Please enter some marks")
    else:
        try:
            # Convert input
            marks_list = list(map(int, marks_input.split(",")))
            marks_array = np.array(marks_list)

            with st.spinner("Analyzing data..."):
                time.sleep(3)

            st.success("✅ Analysis Completed")
            st.divider()

            # ---------------- NUMPY SUMMARY ----------------
            st.subheader("📈 Overall Summary")

            col1, col2, col3 = st.columns(3)

            col1.metric("Average", round(marks_array.mean(), 2))
            col2.metric("Maximum", marks_array.max())
            col3.metric("Minimum", marks_array.min())

            st.divider()

            # ---------------- PANDAS DATAFRAME ----------------
            df = pd.DataFrame({
                "Student_ID": range(1, len(marks_array) + 1),
                "Marks": marks_array
            })

            # Result column
            df["Result"] = df["Marks"].apply(
                lambda x: "Pass ✅" if x >= passing_marks else "Fail ❌"
            )

            # Grade system
            df["Grade"] = pd.cut(
                df["Marks"],
                bins=[0, 40, 60, 80, 100],
                labels=["F", "C", "B", "A"]
            )

            # Topper
            topper_marks = df["Marks"].max()
            topper_id = df[df["Marks"] == topper_marks]["Student_ID"].values[0]

            # ---------------- METRICS ----------------
            st.subheader("📊 Performance Metrics")

            col4, col5, col6 = st.columns(3)

            col4.metric("Total Students", len(df))
            col5.metric("Passed", df[df["Result"] == "Pass ✅"].shape[0])
            col6.metric("Failed", df[df["Result"] == "Fail ❌"].shape[0])

            st.info(f"🏆 **Topper:** Student {topper_id} with {topper_marks} marks")

            st.divider()

            # ---------------- DATA VIEW ----------------
            st.subheader("📋 Student Data")

            st.dataframe(df, use_container_width=True)

            # ---------------- DOWNLOAD ----------------
            csv = df.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="⬇️ Download Result as CSV",
                data=csv,
                file_name="student_results.csv",
                mime="text/csv"
            )

            # ---------------- VISUALIZATION ----------------
            st.subheader("📉 Visual Analysis")

            tab1, tab2, tab3 = st.tabs(
                ["Bar Chart", "Line Chart", "Grade Distribution"]
            )

            with tab1:
                st.bar_chart(df["Marks"])

            with tab2:
                st.line_chart(df["Marks"])

            with tab3:
                grade_count = df["Grade"].value_counts()
                st.bar_chart(grade_count)

            # ---------------- RAW DATA ----------------
            if show_raw_data:
                st.subheader("🧾 Raw Data (Debug View)")
                st.write(marks_array)

        except ValueError:
            st.error("❌ Please enter only numbers separated by commas")

# ---------------- FOOTER ----------------
st.divider()
st.caption("🚀 Built by Yuvika using NumPy, Pandas & Streamlit")