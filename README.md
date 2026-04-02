# Proyek Akhir: Menyelesaikan Permasalahan Institusi Pendidikan

## Business Understanding

Jaya Jaya Institut merupakan salah satu institusi pendidikan perguruan yang telah berdiri sejak tahun 2000. Hingga saat ini ia telah mencetak banyak lulusan dengan reputasi yang sangat baik. Akan tetapi, terdapat banyak juga siswa yang tidak menyelesaikan pendidikannya alias dropout.

Jumlah dropout yang tinggi ini tentunya menjadi salah satu masalah yang besar untuk sebuah institusi pendidikan. Oleh karena itu, Jaya Jaya Institut ingin mendeteksi secepat mungkin siswa yang mungkin akan melakukan dropout sehingga dapat diberi bimbingan khusus.

### Permasalahan Bisnis

Jaya Jaya Institut adalah institusi pendidikan tinggi yang telah berdiri sejak tahun 2000 dan memiliki reputasi baik dalam mencetak lulusan berkualitas. Namun, di balik pencapaian tersebut, institusi saat ini menghadapi tantangan serius berupa tingginya tingkat mahasiswa yang putus kuliah.
tingginya angka dropout ini bukan sekadar masalah statistik akademik biasa, melainkan ancaman krusial bagi keberlangsungan bisnis institusi yang memicu berbagai risiko jangka panjang:

- Kerugian Finansial yang Signifikan
- Ancaman Penurunan Reputasi dan Akreditasi
- Inefisiensi Alokasi Sumber Daya

### Cakupan Proyek

Proyek ini bertujuan untuk mengeksplorasi data historis HR, mengidentifikasi akar permasalahan tingginya attrition rate, dan merancang solusi.

1. Data Preprocessing & Pembersihan
2. Exploratory Data Analysis (EDA)
3. Pemodelan Machine Learning
4. Perancangan Business Dashboard

### Persiapan

Sumber data: [data.csv](https://github.com/dicodingacademy/dicoding_dataset/blob/main/students_performance/data.csv)

Setup environment:

1. Membuat virtual environment menggunakan conda
   1. Buka terminal atau PowerShell
   2. Jalankan :
      conda create --name customer-segmentation python=3.14
   3. Akkifkan virtual environment dengan menjalankan perintah berikut:
      conda activate customer-segmentation
   4. Instal semua library yang dibutuhkan menggunakan perintah

2. Menginstal Dependency / Library
   jalankan perintah di terminal :
   pip install -r requirements.txt

3. jalankan docker
   docker cp metadata:/metabase.db/metabase.db.mv.db ./

```
docker :
email : root123@gmail.com
pass : root123
```

## Business Dashboard

Analisis Mahasiswa Dropout Menggunakan metabase:
Berikut adalah penjelasan visualisasi yang ditampilkan beserta tujuannya:

1. Jumlah Graduate dan Dropout (Bar Chart):
   Menampilkan perbandingan jumlah keseluruhan mahasiswa yang berhasil lulus sekitar 1.200 mahasiswa dan yang mengalami dropout sekitar 600 mahasiswa.
   Tujuan: Berfungsi sebagai Key Performance Indicator utama untuk memantau gambaran besar seberapa tinggi tingkat dropout secara keseluruhan di institusi.
2. Semester 1 - 1stApproved (Line Chart):
   Menampilkan distribusi jumlah mata kuliah yang berhasil diluluskan mahasiswa di semester pertama.
   Tujuan: Mengidentifikasi kemampuan adaptasi awal mahasiswa.
3. Semester 2 - 2nd Sem Approved and Status (Line Chart):
   Menampilkan tren yang sama dengan semester 1 untuk performa di semester kedua.
   Tujuan: Mendeteksi keberlanjutan krisis akademik. Visualisasi ini membuktikan bahwa mahasiswa yang tidak diselamatkan di semester 1 akan mengalami krisis yang semakin parah di semester 2.
4. Nilai Penerimaan / Admission Grade (100% Stacked Bar Chart):
   Memvisualisasikan proporsi mahasiswa yang lulus biru vs dropout merah berdasarkan rentang nilai ujian masuk mereka.
   Tujuan: Memvalidasi bahwa kesiapan kognitif awal memengaruhi ketahanan mahasiswa. Terlihat jelas bahwa rentang nilai masuk terendah (80-100) memiliki risiko dropout paling parah, melampaui 50%.
5. SPP Nunggak (Bar Chart):
   Membandingkan total distribusi mahasiswa yang menunggak pembayaran kuliah dengan mahasiswa yang pembayarannya lancar.
   Tujuan: Memantau skala masalah finansial di kalangan mahasiswa.

(http://localhost:3000/public/dashboard/c1809927-c91b-42f2-9893-011657180903)

## Menjalankan Sistem Machine Learning

Jelaskan cara menjalankan protoype sistem machine learning yang telah dibuat. Selain itu, sertakan juga link untuk mengakses prototype tersebut.

```
   conda activate --nameenv
   pip install -r requirements.txt
   streamlit run app.py

```

http://localhost:8501/

## Conclusion

Proyek ini telah menerapkanMachine Learning untuk menganalisis dan memprediksi tingginya attrition rate di Jaya Jaya Institut. Berikut adalah kesimpulan dari proyek ini:

Pemodelan Machine Learning telah dilakukan menggunakan algoritma Random Forest Classifier. Model ini menunjukkan performa prediksi yang baik.
Berdasarkan fitur dari model yang telah dilatih, ditemukan bahwa keputusan Dropout tidak terjadi secara acak. Terdapat faktor pendorong utama yang paling memengaruhi tingkat Dropout:
-Model ini dievaluasi menggunakan metrik Accuracy, Precision, Recall, dan F1-Score. Berdasarkan pengujian pada data uji, model menunjukkan performa prediksi yang sangat cemerlang dengan mencetak Akurasi Keseluruhan (Overall Accuracy) sebesar 92.56%.
-Model ini berhasil mencatatkan nilai Precision sebesar 93%, Recall sebesar 88%, dan F1-Score sebesar 90%. Nilai Recall yang mencapai 88% membuktikan bahwa model mampu mendeteksi sebagian besar 88% mahasiswa yang secara aktual berstatus dropout.
Faktor Pendorong Utama (Feature Importance):

- Curricular units approved (Semester 1 & 2): Performa akademik di tahun pertama merupakan faktor paling krusial. Mahasiswa yang gagal meluluskan mata kuliah di semester awal memiliki probabilitas tertinggi untuk dropout.
- Tuition fees up to date: Pembayaran administrasi yang teratur merupakan faktor terbesar kedua. Mahasiswa yang kesulitan atau menunggak pembayaran SPP sangat rentan untuk berhenti kuliah.
- Admission Grade: Nilai ujian seleksi masuk juga turut memengaruhi. Kesiapan kognitif mahasiswa sebelum memulai perkuliahan berdampak pada kemampuan adaptasi mereka terhadap kurikulum kampus.

Melalui proses Exploratory Data Analysis (EDA) dan Business Dashboard, teridentifikasi profil dan karakteristik umum Dropout yang paling rentan:

- Faktor Akademik Awal: Terdapat lonjakan kritis mahasiswa yang tidak berhasil meluluskan satu pun mata kuliah (berada di titik 0) pada Semester 1 maupun Semester 2. Kelompok ini adalah demografi yang paling darurat untuk diberikan bimbingan akademik.
- Faktor Kesiapan Kognitif: Mahasiswa yang diterima dengan nilai ujian masuk di rentang paling bawah, yakni 80 hingga 100, mencatatkan persentase dropout yang sangat parah hingga melampaui 50%.
- Faktor Finansial: Terdapat ratusan mahasiswa yang masuk ke dalam kategori menunggak SPP. Indikator keterlambatan pembayaran ini selaras dengan profil mahasiswa yang pada akhirnya terpaksa meninggalkan institusi.

### Rekomendasi Action Items (Optional)

Berikan beberapa rekomendasi action items yang harus dilakukan perusahaan guna menyelesaikan permasalahan atau mencapai target mereka.
-Tawarkan program seperti skema cicilan bulanan, penangguhan sementara, atau arahkan mereka ke program beasiswa darurat kampus agar mereka tidak terpaksa mundur murni karena kendala ekonomi sesaat.

- Jika di Ujian Tengah Semester (UTS) atau akhir Semester 1 seorang mahasiswa terdeteksi gagal di banyak mata kuliah,Dosen wajib memanggil mahasiswa tersebut untuk sesi konseling guna mencari tahu akar masalahnya.
- Wajibkan kelompok mahasiswa ini untuk mengikuti Program kelas fondasi dasar selama masa orientasi (1-2 bulan pertama)
