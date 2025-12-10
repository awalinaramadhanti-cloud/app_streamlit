import streamlit as st

# halaman utama 
st.title ('aplikasi perhitungan luas bangun datar')
st.header('ini buatan anak SI')

menu = st.sidebar.selectbox('Pilih Aplikasi',['luas persegi','luas segitiga','luas lingkaran'])

if menu == 'luas persegi':
    st.write('ini halaman untuk menghitung luas persegi')
    st.image('https://awsimages.detik.net.id/community/media/visual/2022/11/09/keliling-persegi_169.jpeg?w=600&q=90', caption='gambar persegi')
    sisi = st.number_input('silahkan masukkan sisi', min_value=0, )
   if st.button('hitung'):
        luas = sisi * sisi
        st.write(f'luas persegi adalah {luas}')

elif menu == 'luas segitiga':
    st.write('ini halaman untuk menghitung luas segitiga')
    st.image('https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcR8ZrW_QI3ETLPyDXY7tU44HOFZBoibHRcfoA&s',)
