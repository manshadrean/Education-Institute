import streamlit as st
import pandas as pd
import joblib

try:
    model = joblib.load('model_rf.joblib')
except FileNotFoundError:
    st.error("File model tidak ditemukan")

st.set_page_config(
    page_title="Prediksi Dropout Jaya Jaya Institut",
    page_icon="🎓",
    layout="centered"
)

with st.sidebar:
    st.image('foto-formal.jpg')


st.title("🎓 Jaya Jaya Institut: Dropout Prediction System")
st.markdown("""
Aplikasi ini digunakan untuk memprediksi apakah seorang mahasiswa berisiko mengalami Dropout atau Graduate Lulus
berdasarkan profil dan performa akademik.
""")

st.divider()

st.header("Masukkan Data Mahasiswa")

col1, col2 = st.columns(2)

with col1:
    tuition_fees = st.selectbox("Status SPP (Tuition Fees Up To Date)", options=[0, 1], format_func=lambda x: "Lancar (1)" if x == 1 else "Menunggak (0)")
    scholarship = st.selectbox("Penerima Beasiswa (Scholarship Holder)", options=[0, 1], format_func=lambda x: "Ya (1)" if x == 1 else "Tidak (0)")
    admission_grade = st.number_input("Nilai Ujian Masuk (Admission Grade)", min_value=0.0, max_value=200.0, value=120.0)

with col2:
    sem1_approved = st.number_input("Matkul Lulus Semester 1", min_value=0, max_value=20, value=5)
    sem2_approved = st.number_input("Matkul Lulus Semester 2", min_value=0, max_value=20, value=5)
    age_enrollment = st.number_input("Usia saat Mendaftar", min_value=15, max_value=60, value=20)



if st.button("Prediksi Status Mahasiswa"):
    input_data = pd.DataFrame({
        'Tuition_fees_up_to_date': [tuition_fees],
        'Scholarship_holder': [scholarship],
        'Admission_grade': [admission_grade],
        'Curricular_units_1st_sem_approved': [sem1_approved],
        'Curricular_units_2nd_sem_approved': [sem2_approved],
        'Age_at_enrollment': [age_enrollment]
    })
    
    with st.spinner('Menganalisis data...'):
        try:
            prediction = model.predict(input_data)
            
            st.subheader("Hasil Prediksi:")
            if prediction[0] == 1:
                st.error("Mahasiswa ini diprediksi berisiko DROPOUT")
                st.write("Saran: Segera panggil mahasiswa untuk konseling dan periksa kendala akademik/finansialnya.")
            else:
                st.success("Mahasiswa ini diprediksi akan GRADUATE")
                st.write("Status aman.")
                
        except Exception as e:
            st.error(f"Terjadi kesalahan saat memprediksi")



st.caption('Andrean Firmansyah Dicoding')