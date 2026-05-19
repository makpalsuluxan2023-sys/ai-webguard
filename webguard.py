# webguard.py
import streamlit as st

# Тақырып
st.title("AI WebGuard – Заңсыз сайттарды анықтау жүйесі 🔐")

# URL енгізу жолы
url = st.text_input("Сайт URL енгізіңіз:")

# Тексеру батырмасы
if st.button("Тексеру"):
    if url:
        url_lower = url.lower()  # кіші әріпке айналдырамыз

        # Қарапайым сүзгі
        danger_words = ["casino", "bet", "invest"]
        if any(word in url_lower for word in danger_words):
            st.error("⚠ ҚАУІПТІ САЙТ!")
        else:
            st.success("✅ ҚАУІПСІЗ немесе күмәнсіз")
    else:
        st.warning("❗ URL енгізіңіз")
