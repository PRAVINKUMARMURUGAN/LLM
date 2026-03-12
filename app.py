import streamlit as st
import pandas as pd

# -----------------------------
# RankGenAI Title
# -----------------------------
st.set_page_config(page_title="RankGenAI", layout="wide")

st.title("🏆 RankGenAI - State Board Rank Generator")
st.write("Calculate cutoff marks, generate rank and create rank card.")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.header("Student Information")

name = st.sidebar.text_input("Enter Student Name")

maths = st.sidebar.number_input("Maths Marks", 0, 200, 0)
physics = st.sidebar.number_input("Physics Marks", 0, 200, 0)
chemistry = st.sidebar.number_input("Chemistry Marks", 0, 200, 0)

generate = st.sidebar.button("Generate Rank Card")

# -----------------------------
# Sample Dataset for Ranking
# -----------------------------
data = {
    "Name": ["Arun", "Bala", "Charan", "Divya", "Esha"],
    "Maths": [190, 185, 170, 200, 180],
    "Physics": [180, 175, 165, 190, 170],
    "Chemistry": [185, 180, 160, 195, 175]
}

df = pd.DataFrame(data)

# -----------------------------
# Cutoff Calculation
# -----------------------------
def calculate_cutoff(m, p, c):
    return (m / 2) + (p / 4) + (c / 4)

# -----------------------------
# Generate Rank
# -----------------------------
if generate:

    cutoff = calculate_cutoff(maths, physics, chemistry)
    total = maths + physics + chemistry

    # Add cutoff to dataset
    df["Cutoff"] = calculate_cutoff(df["Maths"], df["Physics"], df["Chemistry"])
    df["Total"] = df["Maths"] + df["Physics"] + df["Chemistry"]

    # Add new student
    new_student = pd.DataFrame({
        "Name": [name],
        "Maths": [maths],
        "Physics": [physics],
        "Chemistry": [chemistry],
        "Cutoff": [cutoff],
        "Total": [total]
    })

    df = pd.concat([df, new_student], ignore_index=True)

    # Ranking
    df = df.sort_values(by="Total", ascending=False)
    df["Rank"] = range(1, len(df) + 1)

    student_rank = df[df["Name"] == name]["Rank"].values[0]

    # -----------------------------
    # Rank Card Output
    # -----------------------------
    st.subheader("🎓 Rank Card")

    col1, col2 = st.columns(2)

    with col1:
        st.write("**Student Name:**", name)
        st.write("**Maths:**", maths)
        st.write("**Physics:**", physics)
        st.write("**Chemistry:**", chemistry)

    with col2:
        st.write("**Total Marks:**", total)
        st.write("**Cutoff Marks:**", round(cutoff, 2))
        st.write("**State Rank:**", student_rank)

    # -----------------------------
    # Ranking Table
    # -----------------------------
    st.subheader("📊 Ranking Table")

    st.dataframe(df)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")
st.write("RankGenAI - Automated Rank & Cutoff Generator")