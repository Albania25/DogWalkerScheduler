import streamlit as st
import pandas as pd
import os
from datetime import datetime

FILENAME = "dog_schedule.csv"

# Kontrollo nëse ekziston file CSV, nëse jo krijo
if not os.path.exists(FILENAME):
    df = pd.DataFrame(columns=["Data", "Klienti", "Qeni", "Ora"])
    df.to_csv(FILENAME, index=False)

# Lexo të dhënat
def load_data():
    return pd.read_csv(FILENAME)

# Ruaj të dhënat
def save_data(df):
    df.to_csv(FILENAME, index=False)

st.set_page_config(page_title="Dog Walker Scheduler", page_icon="🐶")
st.title("🐕 Dog Walker Scheduler & Tracker")

menu = ["Shiko Shetitjet", "Shto Shetitje", "Fshi/Perditëso Shetitje"]
choice = st.sidebar.selectbox("Menu", menu)

# --- SHIKO SHETITJET ---
if choice == "Shiko Shetitjet":
    st.subheader("📅 Lista e Shetitjeve")
    df = load_data()

    filter_today = st.checkbox("Shfaq vetëm shetitjet e sotme")
    if filter_today:
        sot = datetime.now().strftime("%Y-%m-%d")
        df = df[df["Data"] == sot]

    if df.empty:
        st.info("Nuk ka shetitje të regjistruara.")
    else:
        st.dataframe(df)

# --- SHTO SHETITJE ---
elif choice == "Shto Shetitje":
    st.subheader("➕ Shto një klient dhe shetitje")
    emri = st.text_input("Emri i klientit")
    qen = st.text_input("Emri i qenit")
    ora = st.text_input("Ora e shetitjes (p.sh. 10:00)")
    data = st.date_input("Data e shetitjes", datetime.now())

    if st.button("Shto Shetitje"):
        if emri and qen and ora:
            df = load_data()
            new_entry = pd.DataFrame(
                {"Data":[data.strftime("%Y-%m-%d")], 
                 "Klienti":[emri], 
                 "Qeni":[qen], 
                 "Ora":[ora]}
            )
            df = pd.concat([df, new_entry], ignore_index=True)
            save_data(df)
            st.success(f"Shetitja për {emri} ({qen}) u shtua në {ora}, {data}.")
        else:
            st.error("Plotëso të gjitha fushat!")

# --- FSHI / PERDITËSO ---
elif choice == "Fshi/Perditëso Shetitje":
    st.subheader("🗑️ Fshi ose ✏️ Perditëso Shetitje")
    df = load_data()

    if df.empty:
        st.warning("Nuk ka të dhëna për të ndryshuar.")
    else:
        row_to_edit = st.selectbox("Zgjidh shetitjen për të modifikuar", df.index, 
                                   format_func=lambda x: f"{df.loc[x, 'Data']} - {df.loc[x, 'Klienti']} ({df.loc[x, 'Qeni']}) në {df.loc[x, 'Ora']}")
        
        col1, col2 = st.columns(2)

        with col1:
            if st.button("🗑️ Fshi"):
                df = df.drop(index=row_to_edit)
                save_data(df)
                st.success("Shetitja u fshi me sukses.")

        with col2:
            emri_new = st.text_input("Emri i ri i klientit", df.loc[row_to_edit, "Klienti"])
            qen_new = st.text_input("Emri i ri i qenit", df.loc[row_to_edit, "Qeni"])
            ora_new = st.text_input("Ora e re", df.loc[row_to_edit, "Ora"])
            data_new = st.date_input("Data e re", datetime.strptime(df.loc[row_to_edit, "Data"], "%Y-%m-%d"))

            if st.button("✏️ Perditëso"):
                df.loc[row_to_edit, "Klienti"] = emri_new
                df.loc[row_to_edit, "Qeni"] = qen_new
                df.loc[row_to_edit, "Ora"] = ora_new
                df.loc[row_to_edit, "Data"] = data_new.strftime("%Y-%m-%d")
                save_data(df)
                st.success("Shetitja u përditësua me sukses.")
                