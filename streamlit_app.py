import streamlit as st

# ==========================================
# KONFIGURASI & DATA
# ==========================================

st.set_page_config(
    page_title="Kalkulator Kimia",
    page_icon="⚗️",
    layout="centered"
)

# Data Unsur Periodik (Sumber: IUPAC 2024)
UNSUR = {
    "H": {"nomor": 1, "nama": "Hidrogen", "massa": 1.008},
    "He": {"nomor": 2, "nama": "Helium", "massa": 4.0026},
    "Li": {"nomor": 3, "nama": "Litium", "massa": 6.94},
    "Be": {"nomor": 4, "nama": "Berilium", "massa": 9.0122},
    "B": {"nomor": 5, "nama": "Boron", "massa": 10.81},
    "C": {"nomor": 6, "nama": "Karbon", "massa": 12.011},
    "N": {"nomor": 7, "nama": "Nitrogen", "massa": 14.007},
    "O": {"nomor": 8, "nama": "Oksigen", "massa": 15.999},
    "F": {"nomor": 9, "nama": "Fluor", "massa": 18.998},
    "Ne": {"nomor": 10, "nama": "Neon", "massa": 20.180},
    "Na": {"nomor": 11, "nama": "Natrium", "massa": 22.990},
    "Mg": {"nomor": 12, "nama": "Magnesium", "massa": 24.305},
    "Al": {"nomor": 13, "nama": "Aluminium", "massa": 26.982},
    "Si": {"nomor": 14, "nama": "Silikon", "massa": 28.085},
    "P": {"nomor": 15, "nama": "Fosfor", "massa": 30.974},
    "S": {"nomor": 16, "nama": "Belerang", "massa": 32.06},
    "Cl": {"nomor": 17, "nama": "Klor", "massa": 35.45},
    "Ar": {"nomor": 18, "nama": "Argon", "massa": 39.948},
    "K": {"nomor": 19, "nama": "Kalium", "massa": 39.098},
    "Ca": {"nomor": 20, "nama": "Kalsium", "massa": 40.078},
    "Fe": {"nomor": 26, "nama": "Besi", "massa": 55.845},
    "Cu": {"nomor": 29, "nama": "Tembaga", "massa": 63.546},
    "Zn": {"nomor": 30, "nama": "Seng", "massa": 65.38},
    "Br": {"nomor": 35, "nama": "Brom", "massa": 79.904},
    "Ag": {"nomor": 47, "nama": "Perak", "massa": 107.87},
    "I": {"nomor": 53, "nama": "Iodium", "massa": 126.90},
    "Au": {"nomor": 79, "nama": "Emas", "massa": 196.97},
    "Hg": {"nomor": 80, "nama": "Raksa", "massa": 200.59},
    "Pb": {"nomor": 82, "nama": "Timbal", "massa": 207.2}
}

# ==========================================
# INISIALISASI SESSION STATE
# ==========================================

if 'riwayat' not in st.session_state:
    st.session_state.riwayat = []

# ==========================================
# FUNGSI-FUNGSI LOGIKA
# ==========================================

def simpan_riwayat(data):
    st.session_state.riwayat.insert(0, data)

def hapus_riwayat():
    st.session_state.riwayat = []

def hitung_larutan(mr, volume, molaritas):
    """Rumus: massa = M x (V/1000) x Mr"""
    if mr <= 0 or volume <= 0 or molaritas <= 0:
        return None
    massa = molaritas * (volume / 1000) * mr
    return massa

def hitung_v2(m1, v1, m2):
    """Rumus: V2 = (M1 x V1) / M2"""
    if m1 <= 0 or v1 <= 0 or m2 <= 0:
        return None
    v2 = (m1 * v1) / m2
    return v2

def hitung_v1(m1, m2, v2):
    """Rumus: V1 = (M2 x V2) / M1"""
    if m1 <= 0 or m2 <= 0 or v2 <= 0:
        return None
    v1 = (m2 * v2) / m1
    return v1

def hitung_m2(m1, v1, v2):
    """Rumus: M2 = (M1 x V1) / V2"""
    if m1 <= 0 or v1 <= 0 or v2 <= 0:
        return None
    m2 = (m1 * v1) / v2
    return m2

def hitung_m1(v1, m2, v2):
    """Rumus: M1 = (M2 x V2) / V1"""
    if v1 <= 0 or m2 <= 0 or v2 <= 0:
        return None
    m1 = (m2 * v2) / v1
    return m1

# ==========================================
# TAMPILAN UTAMA
# ==========================================

st.title("Kalkulator Kimia")
st.markdown("---")

tab_larutan, tab_pengenceran, tab_periodik = st.tabs([
    "Pembuatan Larutan", 
    "Pengenceran", 
    "Tabel Periodik"
])

# ======================
# TAB 1: PEMBUATAN LARUTAN
# ======================
with tab_larutan:
    st.subheader("Hitung Massa Zat Terlarut")
    
    # Tampilkan Rumus
    with st.expander("Lihat Rumus & Referensi"):
        st.markdown("""
        **Rumus Pembuatan Larutan:**
        
        Massa = M x (V/1000) x Mr
        
        Keterangan:
        - M = Molaritas larutan (mol/L)
        - V = Volume larutan (mL)
        - Mr = Massa molar zat (g/mol)
        
        **Sumber Referensi:**
        1. Petrucci, R.H. et al. (2017). General Chemistry: Principles & Modern Applications. Pearson.
        2. Atkin, P. (2020). Chemical Principles. Oxford University Press.
        3. IUPAC (2024). Compendium of Chemical Terminology.
        """)
    
    col1, col2 = st.columns(2)
    with col1:
        mr = st.number_input("Massa Molar (Mr) [g/mol]", min_value=0.0, key="mr_input")
        volume = st.number_input("Volume (V) [mL]", min_value=0.0, key="vol_input")
    with col2:
        molaritas = st.number_input("Konsentrasi (M) [mol/L]", min_value=0.0, key="mol_input")
    
    hitung_btn = st.button("Hitung Massa", type="primary")
    
    if hitung_btn:
        if mr <= 0 or volume <= 0 or molaritas <= 0:
            st.error("Semua nilai harus lebih dari 0!")
        else:
            massa = hitung_larutan(mr, volume, molaritas)
            hasil_teks = "Massa yang dibutuhkan: " + "{:.4f}".format(massa) + " gram"
            st.success(hasil_teks)
            simpan_riwayat("Larutan -> " + hasil_teks)
            st.rerun()

# ======================
# TAB 2: PENGENCERAN
# ======================
with tab_pengenceran:
    st.subheader("Pengenceran Larutan")
    
    subtab_v2, subtab_v1, subtab_m2, subtab_m1 = st.tabs(["Hitung V2", "Hitung V1", "Hitung M2", "Hitung M1"])
    
    # --- Hitung V2 ---
    with subtab_v2:
        st.markdown("Mencari **Volume Akhir (V2)**")
        with st.expander("Lihat Rumus"):
            st.markdown("""
            **Rumus:**
            
            V2 = (M1 x V1) / M2
            
            Berdasarkan persamaan pengenceran: M1 x V1 = M2 x V2
            """)
        
        c1, c2, c3 = st.columns(3)
        with c1:
            m1 = st.number_input("M1 (konsentrasi awal)", key="m1_v2", min_value=0.0)
        with c2:
            v1 = st.number_input("V1 (volume awal) mL", key="v1_v2", min_value=0.0)
        with c3:
            m2 = st.number_input("M2 (konsentrasi akhir)", key="m2_v2", min_value=0.0)
        
        if st.button("Hitung V2", key="btn_v2"):
            if m1 <= 0 or v1 <= 0 or m2 <= 0:
                st.error("Semua nilai harus lebih dari 0!")
            else:
                v2 = hitung_v2(m1, v1, m2)
                hasil = "Volume Akhir (V2) = " + "{:.2f}".format(v2) + " mL"
                st.success(hasil)
                simpan_riwayat("Pengenceran -> " + hasil)
                st.rerun()
    
    # --- Hitung V1 ---
    with subtab_v1:
        st.markdown("Mencari **Volume Awal (V1)**")
        with st.expander("Lihat Rumus"):
            st.markdown("""
            **Rumus:**
            
            V1 = (M2 x V2) / M1
            
            Berdasarkan persamaan pengenceran: M1 x V1 = M2 x V2
            """)
        
        d1, d2, d3 = st.columns(3)
        with d1:
            m1_v1 = st.number_input("M1 (konsentrasi awal)", key="m1_v1", min_value=0.0)
        with d2:
            m2_v1 = st.number_input("M2 (konsentrasi akhir)", key="m2_v1", min_value=0.0)
        with d3:
            v2_v1 = st.number_input("V2 (volume akhir) mL", key="v2_v1", min_value=0.0)
        
        if st.button("Hitung V1", key="btn_v1"):
            if m1_v1 <= 0 or m2_v1 <= 0 or v2_v1 <= 0:
                st.error("Semua nilai harus lebih dari 0!")
            else:
                v1 = hitung_v1(m1_v1, m2_v1, v2_v1)
                hasil = "Volume Awal (V1) = " + "{:.2f}".format(v1) + " mL"
                st.success(hasil)
                simpan_riwayat("Pengenceran -> " + hasil)
                st.rerun()
    
    # --- Hitung M2 ---
    with subtab_m2:
        st.markdown("Mencari **Konsentrasi Akhir (M2)**")
        with st.expander("Lihat Rumus"):
            st.markdown("""
            **Rumus:**
            
            M2 = (M1 x V1) / V2
            
            Berdasarkan persamaan pengenceran: M1 x V1 = M2 x V2
            """)
        
        e1, e2, e3 = st.columns(3)
        with e1:
            m1_m2 = st.number_input("M1 (konsentrasi awal)", key="m1_m2", min_value=0.0)
        with e2:
            v1_m2 = st.number_input("V1 (volume awal) mL", key="v1_m2", min_value=0.0)
        with e3:
            v2_m2 = st.number_input("V2 (volume akhir) mL", key="v2_m2", min_value=0.0)
        
        if st.button("Hitung M2", key="btn_m2"):
            if m1_m2 <= 0 or v1_m2 <= 0 or v2_m2 <= 0:
                st.error("Semua nilai harus lebih dari 0!")
            else:
                m2 = hitung_m2(m1_m2, v1_m2, v2_m2)
                hasil = "Konsentrasi Akhir (M2) = " + "{:.4f}".format(m2) + " M"
                st.success(hasil)
                simpan_riwayat("Pengenceran -> " + hasil)
                st.rerun()
    
    # --- Hitung M1 ---
    with subtab_m1:
        st.markdown("Mencari **Konsentrasi Awal (M1)**")
        with st.expander("Lihat Rumus"):
            st.markdown("""
            **Rumus:**
            
            M1 = (M2 x V2) / V1
            
            Berdasarkan persamaan pengenceran: M1 x V1 = M2 x V2
            """)
        
        f1, f2, f3 = st.columns(3)
        with f1:
            v1_m1 = st.number_input("V1 (volume awal) mL", key="v1_m1", min_value=0.0)
        with f2:
            m2_m1 = st.number_input("M2 (konsentrasi akhir)", key="m2_m1", min_value=0.0)
        with f3:
            v2_m1 = st.number_input("V2 (volume akhir) mL", key="v2_m1", min_value=0.0)
        
        if st.button("Hitung M1", key="btn_m1"):
            if v1_m1 <= 0 or m2_m1 <= 0 or v2_m1 <= 0:
                st.error("Semua nilai harus lebih dari 0!")
            else:
                m1 = hitung_m1(v1_m1, m2_m1, v2_m1)
                hasil = "Konsentrasi Awal (M1) = " + "{:.4f}".format(m1) + " M"
                st.success(hasil)
                simpan_riwayat("Pengenceran -> " + hasil)
                st.rerun()

# ======================
# TAB 3: TABEL PERIODIK
# ======================
with tab_periodik:
    st.subheader("Data Unsur Periodik")
    
    # Referensi Sumber
    with st.expander("Sumber Referensi Data"):
        st.markdown("""
        Data massa atom dan nomor atom diperoleh dari:
        
        1. IUPAC (International Union of Pure and Applied Chemistry)
           - https://www.iupac.org/
           
        2. NIST (National Institute of Standards and Technology)
           - https://www.nist.gov/pml/periodic-table-data
           - Atomic Weights and Isotopic Compositions
        
        3. Petrucci, R.H. et al. (2017)
           - General Chemistry: Principles & Modern Applications
           - Pearson Education
        
        4. Atkins, P. & Jones, L. (2010)
           - Chemical Principles: The Essential Concepts
           - W.H. Freeman
        """)
    
    # Pencarian
    cari = st.text_input("Cari Unsur (Simbol atau Nama)", "")
    
    if cari:
        hasil_cari = {}
        for k, v in UNSUR.items():
            if cari.lower() in k.lower() or cari.lower() in v['nama'].lower():
                hasil_cari[k] = v
        
        if hasil_cari:
            for simbol in sorted(hasil_cari.keys()):
                data = hasil_cari[simbol]
                info = simbol + " - " + data['nama'] + "\n"
                info = info + "Nomor Atom: " + str(data['nomor']) + "\n"
                info = info + "Massa Atom: " + str(data['massa']) + " g/mol"
                st.info(info)
        else:
            st.warning("Unsur tidak ditemukan!")
    else:
        st.info("Masukkan kata kunci untuk mencari unsur.")
        st.write("Gunakan fitur pencarian di atas untuk melihat detail unsur.")

# ==========================================
# SIDEBAR: RIWAYAT
# ==========================================

st.sidebar.title("Riwayat")
st.sidebar.markdown("---")

if len(st.session_state.riwayat) == 0:
    st.sidebar.write("Belum ada riwayat perhitungan.")
else:
    for i, item in enumerate(st.session_state.riwayat):
        st.sidebar.text("- " + item)
    
    st.sidebar.markdown("---")
    if st.sidebar.button("Hapus Riwayat", type="primary"):
        hapus_riwayat()
        st.rerun()

# ==========================================
# FOOTER
# ==========================================
st.markdown("---")
st.caption("Kalkulator Kimia Sederhana | Dibuat dengan Streamlit")
