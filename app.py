import streamlit as st

st.set_page_config(page_title="Vize / Final Geçme Notu Hesaplayıcı", page_icon="🎓")

st.title("🎓 Vize ve Final Geçme Notu Hesaplayıcı")
st.write("Vize ve final notlarınızı ile ağırlıklarını girerek ağırlıklı ortalamanızı ve geçme durumunuzu hesaplayın.")

col1, col2 = st.columns(2)

with col1:
    vize = st.number_input("Vize Notu (0-100)", min_value=0.0, max_value=100.0, value=50.0, step=0.5)
    vize_agirlik_raw = st.number_input("Vize Ağırlığı (ör. 0.4 veya 40)", min_value=0.0, value=0.4, step=0.05)

with col2:
    final = st.number_input("Final Notu (0-100)", min_value=0.0, max_value=100.0, value=50.0, step=0.5)
    final_agirlik_raw = st.number_input("Final Ağırlığı (ör. 0.6 veya 60)", min_value=0.0, value=0.6, step=0.05)

if st.button("Hesapla", type="primary"):
    vize_agirlik = vize_agirlik_raw
    final_agirlik = final_agirlik_raw

    if vize_agirlik > 1 or final_agirlik > 1:
        vize_agirlik /= 100.0
        final_agirlik /= 100.0

    if abs((vize_agirlik + final_agirlik) - 1.0) > 1e-6:
        st.error("Hata: Vize ve final ağırlıklarının toplamı 1 (veya %100) olmalıdır.")
    else:
        ortalama = (vize * vize_agirlik) + (final * final_agirlik)
        st.metric(label="Ağırlıklı Ortalama", value=f"{ortalama:.2f}")

        if ortalama >= 50 and final >= 50:
            st.success("Durum: GEÇTİ")
        else:
            st.error("Durum: KALDI")
