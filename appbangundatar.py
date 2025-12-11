import streamlit as st
import math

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
    st.write ('ini halaman untuk menghitung luas segitiga')
    st.markdown('Luas segitiga')
    st.image('https://i.pinimg.com/736x/23/68/8f/23688fae74cad764e35739f4a194a3ee.jpg', caption='Gambar luas segitiga')
    alas = st.number_input('masukkaan angka alas segitiga', min_value=0)
    tinggi = st.number_input('masukkan angka tinggi segitiga', min_value=0)
    if st.button('hitung'):
        luas = 0.5 * alas * tinggi
        st.write(f'luas segitiga adalah {luas}')
elif menu == 'luas lingkaran':
    st.write ('ini halaman untuk menghitung luas lingkaran')
    st.markdown('luas lingkaran')
    st.image('https://i.pinimg.com/736x/e3/ec/fc/e3ecfc747bbfe1186aa4992e19ea8596.jpg', caption='gambar luas lingkaran')
    r = st.number_input('masukkan nilai jari jari lingkaran', min_value=0)

    if st.button ('hitung'):
        Luas = math.pi * (r**2)
        st.success (f'luas lingkaran adalah {Luas}')