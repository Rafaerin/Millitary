import streamlit as st

class BusinessMiliter:
    def __init__(self,modal, harga, jumlah_pesanan):
        self.modal = modal
        self.harga = harga
        self.jumlah_pesanan = jumlah_pesanan
        
    def hitung_profit(self):
            profit = (self.harga *self.jumlah_pesanan) - (self.jumlah_pesanan * self.modal)
            return profit   
    
    def hitung_modal_produksi(self):
        modal_produksi = self.modal * self.jumlah_pesanan
        return modal_produksi



st.title("Sistem estimasi Bisnis Militer")

MYmodal = st.number_input("Masukkan modal Produksi Pesawat", min_value=0)
MYharga = st.number_input("Masukkan harga banderol pesawat", min_value=0)
jumlah = st.number_input("Jumlah pesanan Pesawat", min_value=0)


if st.button("Hitung Estimasi"):

    calculate = BusinessMiliter(MYmodal,MYharga,jumlah)
    profit = calculate.hitung_profit()
    modal = calculate.hitung_modal_produksi()

    st.metric("Total Modal Produksi", f"$ {modal}")
    st.info (f"Dengan Pesanan sebesar {jumlah} kita mendapatkan keutungan Bersih sebesar {profit} USD")

    print("44")