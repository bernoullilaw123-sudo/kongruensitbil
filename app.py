import streamlit as st

# --- Fungsi Dasar Perhitungan Modulo ---

def hitung_modulo(a, m):
    """Menghitung hasil operasi modulo: a mod m."""
    if m == 0:
        return "Modulus tidak boleh nol."
    return a % m

# --- Fungsi Pengujian Sifat Kongruensi ---

def cek_sifat_refleksi(a, m):
    """Cek Sifat Refleksi: a ≡ a (mod m)"""
    return (a % m) == (a % m)

def cek_sifat_simetri(a, b, m):
    """Cek Sifat Simetri: Jika a ≡ b (mod m), maka b ≡ a (mod m)."""
    return (a % m) == (b % m)

def cek_sifat_transitif(a, b, c, m):
    """Cek Sifat Transitif: Jika a ≡ b (mod m) dan b ≡ c (mod m), maka a ≡ c (mod m)."""
    cond1 = (a % m) == (b % m)
    cond2 = (b % m) == (c % m)
    cond3 = (a % m) == (c % m)
    
    # Sifat ini benar jika (cond1 AND cond2) menghasilkan cond3
    # Dalam konteks lab, kita hanya perlu cek apakah semua sisa bagi sama.
    return cond1 and cond2 and cond3

def cek_sifat_penjumlahan(a, b, c, d, m):
    """Cek Sifat Penjumlahan: Jika a ≡ b (mod m) dan c ≡ d (mod m), maka a+c ≡ b+d (mod m)."""
    
    # Cek premis (harus kongruen)
    if (a % m) != (b % m) or (c % m) != (d % m):
        return None # Kasus tidak memenuhi premis

    # Cek kesimpulan
    lhs = (a + c) % m
    rhs = (b + d) % m
    return lhs == rhs, lhs, rhs

def cek_sifat_perkalian(a, b, c, d, m):
    """Cek Sifat Perkalian: Jika a ≡ b (mod m) dan c ≡ d (mod m), maka a*c ≡ b*d (mod m)."""
    
    # Cek premis (harus kongruen)
    if (a % m) != (b % m) or (c % m) != (d % m):
        return None # Kasus tidak memenuhi premis
        
    # Cek kesimpulan
    lhs = (a * c) % m
    rhs = (b * d) % m
    return lhs == rhs, lhs, rhs

# --- Fungsi Utama Streamlit ---

def main():
    st.set_page_config(
        page_title="Virtual Lab Kongruensi Teori Bilangan",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🔢 Virtual Lab Kongruensi Teori Bilangan")
    st.markdown("Eksplorasi konsep modulo dan sifat-sifat dasar kongruensi secara interaktif.")

    st.sidebar.header("⚙️ Konfigurasi Utama")
    
    # Input Modulus global
    M = st.sidebar.number_input(
        "Pilih Modulus ($m$)",
        min_value=2,
        max_value=20,
        value=5,
        step=1,
        help="Modulus yang digunakan dalam semua perhitungan."
    )
