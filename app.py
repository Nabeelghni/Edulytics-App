import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.model_selection import train_test_split
# Removed LogisticRegression and RandomForestClassifier imports as per requirements
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import warnings
import io
import openpyxl
from datetime import datetime
import json
import base64
import os
import time
from styles import DARK_CSS, COLORS, get_metric_style, get_status_badge, get_section_divider, get_dynamic_workflow_status, get_unified_workflow_status, get_workflow_notification

warnings.filterwarnings('ignore')

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================
def get_img_as_base64(file_path):
    """Mengubah file gambar menjadi string base64 untuk HTML"""
    try:
        with open(file_path, "rb") as f:
            data = f.read()
        return base64.b64encode(data).decode()
    except Exception:
        return None

# ============================================================================
# PAGE CONFIG
# ============================================================================
st.set_page_config(
    page_title="Edulytics",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply light theme styling
st.markdown(DARK_CSS, unsafe_allow_html=True)

# Set matplotlib light theme
plt.style.use('default')
sns.set_palette("husl")

# ============================================================================
# SESSION STATE
# ============================================================================
if 'df' not in st.session_state:
    st.session_state.df = None
if 'df_processed' not in st.session_state:
    st.session_state.df_processed = None
if 'scaler' not in st.session_state:
    st.session_state.scaler = None
if 'kmeans_model' not in st.session_state:
    st.session_state.kmeans_model = None
if 'kmeans_scaler' not in st.session_state:
    st.session_state.kmeans_scaler = None
if 'use_scaler' not in st.session_state:
    st.session_state.use_scaler = False
# Removed best_model_name as it's not needed for K-Means only
if 'data_uploaded' not in st.session_state:
    st.session_state.data_uploaded = False
if 'menu' not in st.session_state:
    st.session_state.menu = "Home"
if 'preprocessing_done' not in st.session_state:
    st.session_state.preprocessing_done = False
if 'visualization_done' not in st.session_state:
    st.session_state.visualization_done = False
if 'model_trained' not in st.session_state:
    st.session_state.model_trained = False
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False
if 'current_step' not in st.session_state:
    st.session_state.current_step = None
if 'processing' not in st.session_state:
    st.session_state.processing = False
if 'kmeans_loading' not in st.session_state:
    st.session_state.kmeans_loading = False
if 'training_loading' not in st.session_state:
    st.session_state.training_loading = False
if 'prediction_loading' not in st.session_state:
    st.session_state.prediction_loading = False
if 'prediction_history' not in st.session_state:
    st.session_state.prediction_history = []
if 'workflow_status' not in st.session_state:
    st.session_state.workflow_status = "waiting_data"  # waiting_data, data_ready, processing, processed, clustering, training, predicting, completed, error
if 'workflow_error_message' not in st.session_state:
    st.session_state.workflow_error_message = None
if 'cluster_label_map' not in st.session_state:
    st.session_state.cluster_label_map = None
if 'last_personal_analysis' not in st.session_state:
    st.session_state.last_personal_analysis = None

# ============================================================================
# UTILITY FUNCTIONS
# ============================================================================

@st.cache_data
def load_csv(file):
    try:
        return pd.read_csv(file)
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None

@st.cache_data
def load_excel(file):
    try:
        return pd.read_excel(file)
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None

def convert_excel_to_csv(excel_file):
    try:
        df = pd.read_excel(excel_file)
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        csv_buffer.seek(0)
        return csv_buffer.getvalue(), df
    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None, None

def export_to_excel(df):
    output = io.BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Data', index=False)
    output.seek(0)
    return output.getvalue()

def export_to_json(data):
    return json.dumps(data, indent=2, default=str).encode()

def get_data_summary(df):
    return {
        'rows': df.shape[0],
        'columns': df.shape[1],
        'missing_values': df.isnull().sum().sum(),
        'duplicates': df.duplicated().sum(),
        'memory_usage': df.memory_usage(deep=True).sum() / 1024**2
    }

# ============================================================================
# DYNAMIC EXPLANATION FUNCTIONS
# ============================================================================

def generate_upload_explanation(df):
    """Generate penjelasan dinamis untuk step upload"""
    total_rows = len(df)
    total_cols = len(df.columns)
    missing = df.isnull().sum().sum()
    duplicates = df.duplicated().sum()
    
    explanation = f"""
    **Analisis Data yang Diupload:**
    
    - **Total Baris**: {total_rows} siswa
    - **Total Kolom**: {total_cols} atribut
    - **Missing Values**: {missing} ({missing/len(df)/len(df.columns)*100:.1f}% dari total data)
    - **Duplikat**: {duplicates} baris
    
    **Interpretasi**:
    """
    
    if missing > 0:
        explanation += f"\n- Ada {missing} nilai kosong yang perlu diisi"
    if duplicates > 0:
        explanation += f"\n- Ada {duplicates} baris duplikat yang perlu dihapus"
    if total_rows < 30:
        explanation += f"\n- Data terbatas ({total_rows} siswa), hasil mungkin kurang representatif"
    else:
        explanation += f"\n- Data cukup ({total_rows} siswa) untuk analisis yang akurat"
    
    return explanation

def generate_preprocessing_explanation(df_raw, df_clean, stats):
    """Generate penjelasan dinamis untuk preprocessing"""
    numeric_cols = df_clean.select_dtypes(include=[np.number]).columns.tolist()
    
    explanation = f"""
    **Hasil Pembersihan Data:**
    
    **Statistik Pembersihan**:
    - Duplikat dihapus: {stats['duplicates_removed']} baris
    - Missing values diisi: {stats['missing_values_filled']} nilai
    - Baris tersisa: {len(df_clean)} dari {len(df_raw)} ({len(df_clean)/len(df_raw)*100:.1f}%)
    
    **Feature Engineering**:
    - Kolom baru: `Nilai_Akhir` (rata-rata semua nilai)
    - Kolom baru: `Status_Remedial` (flag untuk siswa berisiko)
    
    **Statistik Nilai Akhir**:
    """
    
    if 'Nilai_Akhir' in df_clean.columns:
        nilai_akhir = df_clean['Nilai_Akhir']
        explanation += f"""
    - Rata-rata: {nilai_akhir.mean():.2f}
    - Minimum: {nilai_akhir.min():.2f}
    - Maksimum: {nilai_akhir.max():.2f}
    - Standar Deviasi: {nilai_akhir.std():.2f}
    """
    
    if 'Status_Remedial' in df_clean.columns:
        remedial_count = (df_clean['Status_Remedial'] == 1).sum()
        remedial_pct = remedial_count / len(df_clean) * 100
        explanation += f"""
    
    **Status Remedial**:
    - Berisiko Remedial: {remedial_count} siswa ({remedial_pct:.1f}%)
    - Aman: {len(df_clean) - remedial_count} siswa ({100-remedial_pct:.1f}%)
    """
    
    return explanation

def generate_visualization_explanation(df, viz_type):
    """Generate penjelasan dinamis untuk visualisasi"""
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    
    explanation = f"""
    **Penjelasan Visualisasi {viz_type}:**
    """
    
    if viz_type == "Histogram":
        explanation += """
    
    **Tujuan**: Melihat distribusi nilai untuk setiap kolom
    
    **Apa yang ditampilkan**:
    - Frekuensi kemunculan nilai
    - Bentuk distribusi (normal, skewed, bimodal, dll)
    - Outlier atau nilai ekstrem
    
    **Interpretasi**:
    """
        for col in numeric_cols[:3]:
            col_data = df[col]
            skewness = col_data.skew()
            if abs(skewness) < 0.5:
                dist_type = "distribusi normal"
            elif skewness > 0:
                dist_type = "distribusi right-skewed (ekor ke kanan)"
            else:
                dist_type = "distribusi left-skewed (ekor ke kiri)"
            explanation += f"\n- **{col}**: {dist_type} (skewness: {skewness:.2f})"
    
    elif viz_type == "Correlation Heatmap":
        explanation += """
    
    **Tujuan**: Melihat hubungan antar variabel
    
    **Apa yang ditampilkan**:
    - Korelasi Pearson antara setiap pasang variabel
    - Warna merah = korelasi positif kuat
    - Warna biru = korelasi negatif kuat
    - Warna putih = tidak ada korelasi
    
    **Interpretasi**:
    """
        corr_matrix = df[numeric_cols].corr()
        strong_corr = []
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                corr_val = corr_matrix.iloc[i, j]
                if abs(corr_val) > 0.7:
                    strong_corr.append((corr_matrix.columns[i], corr_matrix.columns[j], corr_val))
        
        if strong_corr:
            explanation += "\n**Korelasi Kuat**:"
            for col1, col2, corr in strong_corr[:3]:
                explanation += f"\n- {col1} ↔ {col2}: {corr:.3f}"
        else:
            explanation += "\n- Tidak ada korelasi kuat antar variabel"
    
    elif viz_type == "Scatter Plot":
        explanation += """
    
    **Tujuan**: Melihat relasi antara 2 variabel
    
    **Apa yang ditampilkan**:
    - Titik-titik data di plot 2D
    - Pola hubungan linear atau non-linear
    - Outlier atau data anomali
    
    **Interpretasi**:
    - Titik membentuk garis ↑ = korelasi positif
    - Titik membentuk garis ↓ = korelasi negatif
    - Titik tersebar acak = tidak ada hubungan
    """
    
    elif viz_type == "Bar Chart":
        explanation += """
    
    **Tujuan**: Membandingkan nilai antar kategori
    
    **Apa yang ditampilkan**:
    - Tinggi bar = nilai variabel
    - Perbandingan antar kategori
    - Ranking atau urutan nilai
    
    **Interpretasi**:
    - Bar tinggi = nilai besar
    - Bar pendek = nilai kecil
    - Perbedaan tinggi = variasi besar
    """
    
    return explanation

def generate_training_explanation(df, X, y):
    """Generate penjelasan dinamis untuk training"""
    explanation = f"""
    **Penjelasan Training Model:**
    
    **Data yang Digunakan**:
    - Total sampel: {len(df)} siswa
    - Features (input): {X.shape[1]} variabel
    - Target (output): Status Remedial (0=Aman, 1=Berisiko)
    
    **Distribusi Target**:
    """
    
    remedial_count = (y == 1).sum()
    aman_count = (y == 0).sum()
    explanation += f"""
    - Berisiko Remedial: {remedial_count} ({remedial_count/len(y)*100:.1f}%)
    - Aman: {aman_count} ({aman_count/len(y)*100:.1f}%)
    """
    
    if remedial_count / len(y) > 0.7 or remedial_count / len(y) < 0.3:
        explanation += "\n- Data tidak seimbang, perlu perhatian khusus"
    else:
        explanation += "\n- Data seimbang untuk training yang baik"
    
    explanation += """
    
    **Proses Training**:
    1. **K-Means Clustering**: Mengelompokkan siswa ke 3 kategori performa (Low, Average, High Performance)
    2. **Analisis Cluster**: Menganalisis karakteristik setiap kelompok siswa
    """
    
    return explanation

def generate_prediction_explanation(input_data, prediction, probability):
    """Generate penjelasan dinamis untuk prediksi"""
    explanation = f"""
    **Hasil Prediksi Siswa:**
    
    **Data Input**:
    """
    
    for col in input_data.columns:
        explanation += f"\n- {col}: {input_data[col].values[0]}"
    
    explanation += f"""
    
    **Hasil Prediksi**:
    """
    
    if prediction == 1:
        explanation += f"""
    - **Status**: BERISIKO REMEDIAL
    - **Probabilitas Berisiko**: {probability[1]:.1%}
    - **Probabilitas Aman**: {probability[0]:.1%}
    
    **Rekomendasi**:
    - Siswa ini membutuhkan perhatian khusus
    - Pertimbangkan program remedial atau tutoring
    - Monitor perkembangan secara berkala
    - Identifikasi area yang perlu diperbaiki
    """
    else:
        explanation += f"""
    - **Status**: AMAN
    - **Probabilitas Aman**: {probability[0]:.1%}
    - **Probabilitas Berisiko**: {probability[1]:.1%}
    
    **Rekomendasi**:
    - Siswa dalam kondisi baik
    - Pertahankan performa saat ini
    - Dukung untuk mencapai prestasi lebih tinggi
    - Libatkan dalam program pengayaan
    """
    
    return explanation

# ============================================================================
# DATA VALIDATION & FEATURE ENGINEERING
# ============================================================================

def validate_csv_format(df):
    """Validate if CSV has required columns (accepts both lowercase and PascalCase)"""
    # Accept both formats
    required_cols_pascalcase = ['Kehadiran', 'Jam_Belajar', 'Nilai_Tugas', 'Nilai_Kuis', 'Nilai_UAS']
    required_cols_lowercase = ['kehadiran', 'jam_belajar_per_minggu', 'nilai_tugas', 'nilai_kuis', 'nilai_ujian']
    
    # Check if has PascalCase columns
    has_pascalcase = all(col in df.columns for col in required_cols_pascalcase)
    
    # Check if has lowercase columns
    has_lowercase = all(col in df.columns for col in required_cols_lowercase)
    
    # Accept if either format is present
    if has_pascalcase or has_lowercase:
        return True, "Format CSV valid"
    
    # If neither format, show error
    return False, "CSV harus memiliki kolom: kehadiran, jam_belajar_per_minggu, nilai_tugas, nilai_kuis, nilai_ujian"

def preprocess_data(df):
    """Clean and preprocess data"""
    df_clean = df.copy()
    
    # Rename columns to standardized format
    column_mapping = {
        'nilai_tugas': 'Nilai_Tugas',
        'nilai_kuis': 'Nilai_Kuis',
        'nilai_ujian': 'Nilai_UAS',
        'kehadiran': 'Kehadiran',
        'jam_belajar_per_minggu': 'Jam_Belajar',
        'aktivitas_online': 'Aktivitas_Online',
        'pengumpulan_tugas_tepat_waktu': 'Pengumpulan_Tugas',
        'remedial': 'Status_Remedial',
        'id_siswa': 'ID_Siswa'
    }
    
    # Apply column mapping
    for old_col, new_col in column_mapping.items():
        if old_col in df_clean.columns:
            df_clean = df_clean.rename(columns={old_col: new_col})
    
    # Count before
    rows_before = len(df_clean)
    duplicates_count = df_clean.duplicated().sum()
    
    # Remove duplicates
    df_clean = df_clean.drop_duplicates()
    
    # Fill missing values with mean for numeric columns
    numeric_cols = df_clean.select_dtypes(include=['number']).columns
    for col in numeric_cols:
        if df_clean[col].isnull().sum() > 0:
            df_clean[col].fillna(df_clean[col].mean(), inplace=True)
    
    # Count after
    rows_after = len(df_clean)
    
    return df_clean, {
        'rows_removed': rows_before - rows_after,
        'duplicates_removed': duplicates_count,
        'missing_values_filled': df.isnull().sum().sum()
    }

def add_features(df):
    """Add feature engineering: Nilai_Akhir and Status_Remedial"""
    df_features = df.copy()
    
    # Calculate Nilai_Akhir (average of available grades)
    grade_cols = ['Nilai_Tugas', 'Nilai_Kuis', 'Nilai_UAS']
    available_grade_cols = [col for col in grade_cols if col in df_features.columns]
    
    if available_grade_cols:
        df_features['Nilai_Akhir'] = df_features[available_grade_cols].mean(axis=1)
    else:
        df_features['Nilai_Akhir'] = 0
    
    # Determine Status_Remedial (1 if Nilai_Akhir < 70, else 0)
    if 'Status_Remedial' not in df_features.columns:
        df_features['Status_Remedial'] = (df_features['Nilai_Akhir'] < 70).astype(int)
    
    return df_features

def compute_performance_score(df):
    available = []
    weights = []

    if 'Kehadiran' in df.columns:
        available.append(df['Kehadiran'].astype(float))
        weights.append(0.2)
    if 'Jam_Belajar' in df.columns:
        available.append((df['Jam_Belajar'].astype(float) * 5.0))
        weights.append(0.1)
    if 'Nilai_Tugas' in df.columns:
        available.append(df['Nilai_Tugas'].astype(float))
        weights.append(0.2)
    if 'Nilai_Kuis' in df.columns:
        available.append(df['Nilai_Kuis'].astype(float))
        weights.append(0.2)
    if 'Nilai_UAS' in df.columns:
        available.append(df['Nilai_UAS'].astype(float))
        weights.append(0.3)

    if not available:
        return pd.Series([0.0] * len(df), index=df.index)

    total_w = float(sum(weights))
    score = pd.Series([0.0] * len(df), index=df.index)
    for s, w in zip(available, weights):
        score = score + (s * (w / total_w))
    return score

def prepare_ml_data(df):
    """Prepare data for ML training"""
    try:
        if len(df) < 10:
            return None, None, "Data tidak cukup untuk melakukan training model. Minimal 10 baris data."
        
        # Features and target - use available columns
        feature_cols = ['Kehadiran', 'Jam_Belajar', 'Nilai_Tugas', 'Nilai_Kuis', 'Nilai_UAS']
        available_cols = [col for col in feature_cols if col in df.columns]
        
        if len(available_cols) < 4:
            return None, None, "Kolom fitur tidak cukup untuk training model"
        
        X = df[available_cols]
        y = df['Status_Remedial']
        
        return X, y, None
    except Exception as e:
        return None, None, f"Error preparing data: {str(e)}"

def create_export_dropdown(df, filename_prefix="data"):
    selected_key = f"export_selected_{filename_prefix}"
    timestamp_key = f"export_timestamp_{filename_prefix}"
    selectbox_key = f"export_select_{filename_prefix}"
    form_key = f"export_form_{filename_prefix}"
    download_key = f"download_{filename_prefix}"

    if selected_key not in st.session_state:
        st.session_state[selected_key] = None
    if timestamp_key not in st.session_state:
        st.session_state[timestamp_key] = None

    with st.form(key=form_key, clear_on_submit=False):
        export_format = st.selectbox(
            "Ekspor Data",
            ["Pilih format ekspor...", "CSV", "Excel", "JSON"],
            key=selectbox_key,
            help="Pilih format untuk mengekspor data"
        )
        submit_export = st.form_submit_button("Siapkan Unduhan", use_container_width=True)

    if submit_export:
        if export_format == "Pilih format ekspor...":
            st.warning("Silakan pilih format export terlebih dahulu.")
            st.session_state[selected_key] = None
            st.session_state[timestamp_key] = None
        else:
            st.session_state[selected_key] = export_format
            st.session_state[timestamp_key] = datetime.now().strftime("%Y%m%d_%H%M%S")

    chosen = st.session_state.get(selected_key)
    ts = st.session_state.get(timestamp_key)
    if chosen and ts:
        try:
            filename = f"{filename_prefix}_{ts}"
            download_key = f"download_{filename_prefix}_{chosen}_{ts}"
            st.markdown("<div style='margin-top: 10px; color: #bdbdbd;'>Klik tombol di bawah untuk mengunduh.</div>", unsafe_allow_html=True)

            data_bytes = None
            mime = None
            ext = None
            label = None

            if chosen == "CSV":
                csv_buffer = io.StringIO()
                df.to_csv(csv_buffer, index=False)
                data_bytes = csv_buffer.getvalue().encode("utf-8")
                mime = "text/csv"
                ext = "csv"
                label = "Unduh CSV"
            elif chosen == "Excel":
                data_bytes = export_to_excel(df)
                mime = "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                ext = "xlsx"
                label = "Unduh Excel"
            elif chosen == "JSON":
                data_bytes = export_to_json(df.to_dict('records'))
                mime = "application/json"
                ext = "json"
                label = "Unduh JSON"

            if data_bytes is not None and mime and ext and label:
                st.download_button(
                    label=label,
                    data=data_bytes,
                    file_name=f"{filename}.{ext}",
                    mime=mime,
                    key=download_key,
                    use_container_width=True,
                )

                b64 = base64.b64encode(data_bytes).decode("utf-8")
                st.markdown(
                    f"<div style='margin-top: 8px; font-size: 0.9em; color: #bdbdbd;'>Jika tombol unduh tidak bekerja, gunakan: <a href='data:{mime};base64,{b64}' download='{filename}.{ext}' style='color: #60a5fa; text-decoration: underline;'>Link Unduhan Alternatif</a></div>",
                    unsafe_allow_html=True,
                )
        except Exception as e:
            st.error(f"Gagal menyiapkan file export: {str(e)}")
# SIDEBAR
# ============================================================================
with st.sidebar:
    # APLIKASI TITLE
    st.markdown("""
    <div style='
        background-color: #1E1E1E; 
        padding: 20px; 
        border-radius: 10px; 
        text-align: center; 
        margin-bottom: 20px;
    '>
        <h3 style='color: #FFFFFF; margin: 0;'>Edulytics</h3>
        <p style='color: #AAAAAA; margin: 5px 0 0 0;'>Sistem Analisis & Prediksi</p>
    </div>
    """, unsafe_allow_html=True)
    
    # MENU UTAMA (DALAM 1 FRAME BESAR) - DENGAN STYLING SEPERTI GAMBAR
    st.markdown("""
    <div class='sidebar-widget' style='padding: 0;'>
        <div style='
            background-color: #262730; 
            border: 1px solid #444; 
            border-radius: 8px; 
            padding: 10px; 
            text-align: center;
            width: 100%;
            margin-bottom: 10px;
            display: block;
            margin: 0 auto 10px auto;'>
            <span style='color: white; font-weight: bold; font-size: 0.9em;'>MENU UTAMA</span>
        </div>
        <div style='padding: 15px; display: flex; flex-direction: column; gap: 10px;'>
    """, unsafe_allow_html=True)
    
    # Tentukan menu yang bisa diakses - WORKFLOW URUTAN
    available_menus = ["Home", "Dataset", "Analisis Data Pribadi"]
    workflow_menus = ["Home", "Dataset", "Preprocessing", "Training Data", "Visualisasi Data"]
    
    # Step 1: Data uploaded → unlock Preprocessing
    if st.session_state.data_uploaded:
        if "Preprocessing" not in available_menus:
            available_menus.insert(2, "Preprocessing")
    
    # Step 2: Preprocessing done → unlock Training Data
    if st.session_state.preprocessing_done:
        if "Training Data" not in available_menus:
            available_menus.insert(3, "Training Data")
    
    # Step 3: Training done → unlock Visualisasi Data
    if st.session_state.get('kmeans_trained', False):
        if "Visualisasi Data" not in available_menus:
            available_menus.insert(4, "Visualisasi Data")
    
    # Buat menu dengan styling yang sejajar
    st.markdown("<div style='margin-bottom: 10px; color: #ccc; font-weight: bold;'>Workflow Utama</div>", unsafe_allow_html=True)
    
    # Tampilkan menu workflow utama
    for menu_item in workflow_menus:
        is_available = menu_item in available_menus
        
        if is_available:
            if st.button(
                f"{menu_item}",
                key=f"menu_{menu_item}",
                use_container_width=True,
                help=f"Buka {menu_item}",
                type="secondary" if menu_item != st.session_state.get("menu") else "primary"
            ):
                st.session_state.menu = menu_item
        else:
            st.markdown(f"""
            <div class='nav-item' style='color: #808080; cursor: not-allowed; opacity: 0.7; margin-bottom: 5px;'>
              <span>{menu_item}</span>
              <span style='font-size: 1.2em;'>🔒</span>
            </div>
            """, unsafe_allow_html=True)
    
    # Garis pemisah
    st.markdown("<hr style='margin: 15px 0; border-color: #444;'>", unsafe_allow_html=True)
    
    # Tampilkan menu Analisis Data Pribadi
    st.markdown("<div style='margin: 15px 0 10px 0; color: #ccc; font-weight: bold;'>Analisis Siswa</div>", unsafe_allow_html=True)
    
    if st.button(
        "Analisis Data Pribadi",
        key="menu_analisis_data_pribadi",
        use_container_width=True,
        help="Buka Analisis Data Pribadi",
        type="secondary" if st.session_state.get("menu") != "Analisis Data Pribadi" else "primary"
    ):
        st.session_state.menu = "Analisis Data Pribadi"
    
    st.markdown("</div></div>", unsafe_allow_html=True)
    
    # Get menu from session state
    menu = st.session_state.get("menu", "Home")
    
    # Modal notification
    if st.session_state.get("show_modal", False):
        st.warning(f"{st.session_state.get('modal_message', '')}")
        if st.button("Tutup", key="close_modal"):
            st.session_state.show_modal = False
            st.rerun()
    
    st.markdown(get_section_divider(), unsafe_allow_html=True)
    
    # INFO WIDGET
    st.markdown("""
    <div class='sidebar-widget'>
        <div class='sidebar-widget-title'>Informasi</div>
        <div class='sidebar-widget-content' style='padding: 15px; line-height: 1.9;'>
            <div style='margin-bottom: 10px;'><span style='font-weight: 600; color: #FFFFFF;'>Aplikasi:</span> <span style='color: #d0d0d0;'>Edulytics</span></div>
            <div style='margin-bottom: 10px;'><span style='font-weight: 600; color: #FFFFFF;'>Versi:</span> <span style='color: #d0d0d0;'>5.0 (Production Ready)</span></div>
            <div style='margin-bottom: 10px;'><span style='font-weight: 600; color: #FFFFFF;'>Tema:</span> <span style='color: #d0d0d0;'>Dark Mode</span></div>
            <div><span style='font-weight: 600; color: #FFFFFF;'>Status:</span> <span style='color: #4caf50; font-weight: 600;'>● Active</span></div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown(get_section_divider(), unsafe_allow_html=True)
    
    # USER HISTORY WIDGET
    if st.session_state.prediction_history:
        st.markdown("""
        <div class='sidebar-widget'>
            <div class='sidebar-widget-title'>Riwayat Prediksi</div>
            <div class='sidebar-widget-content' style='padding: 15px; display: flex; flex-direction: column; gap: 8px;'>
        """, unsafe_allow_html=True)
        
        # Show last 5 predictions
        for i, pred in enumerate(st.session_state.prediction_history[-5:]):
            status = "Aman" if pred['prediction'] == 0 else "Berisiko"
            status_color = "#4caf50" if pred['prediction'] == 0 else "#ef4444"
            time_str = pred['timestamp'].strftime('%H:%M')
            
            st.markdown(f"""
            <div style='background: #1a1a1a; padding: 10px; border-radius: 8px; border-left: 3px solid {status_color};'>
                <small style='color: #999;'>{time_str}</small>
                <div style='color: {status_color}; font-weight: 600; margin-top: 4px;'>{status}</div>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div></div>", unsafe_allow_html=True)
        st.markdown(get_section_divider(), unsafe_allow_html=True)
    
    # QUICK STATS WIDGET
    st.markdown("""
    <div class='sidebar-widget'>
        <div class='sidebar-widget-title'>Quick Stats</div>
        <div class='sidebar-widget-content'>
    """, unsafe_allow_html=True)
    
    if st.session_state.data_uploaded and st.session_state.df is not None:
        st.write(f"**Baris:** {st.session_state.df.shape[0]}")
        st.write(f"**Kolom:** {st.session_state.df.shape[1]}")
    else:
        st.write("Belum ada data")
    
    st.markdown("</div></div>", unsafe_allow_html=True)

# ============================================================================
# WORKFLOW NOTIFICATION (Display at top of main content)
# ============================================================================
st.markdown("<h1 class='main-header'>Edulytics</h1><div class='main-subtitle'>Educational Analytics</div>", unsafe_allow_html=True)

if st.session_state.workflow_status != "waiting_data":
    st.markdown(get_workflow_notification(st.session_state.workflow_status, st.session_state.workflow_error_message), unsafe_allow_html=True)

# ============================================================================
# PAGE 0: HOME
# ============================================================================
if menu == "Home":
    st.markdown("<h2 class='section-header'>Ringkasan Aplikasi</h2>", unsafe_allow_html=True)

    # INTRO SECTION
    col_left, col_right = st.columns([2, 1])
    with col_left:
        st.markdown(
            """
            ### Edulytics
            Aplikasi analisis dan prediksi **performa belajar siswa** berbasis Machine Learning yang dirancang untuk membantu institusi pendidikan dalam:
            
            - **Mengelola dan membersihkan data** nilai siswa dari berbagai sumber
            - **Menganalisis pola performa** dan kehadiran untuk identifikasi tren
            - **Membuat model prediksi** untuk keputusan akademik yang lebih baik
            - **Visualisasi data interaktif** untuk pemahaman yang lebih mendalam
            """
        )
    with col_right:
        st.markdown(
            """
            #### Informasi Singkat
            - **Domain:** Pendidikan
            - **Jenis:** Analisis & Prediksi
            - **Metode ML:** 
              - K-Means Clustering
            - **Output:** Cluster, visualisasi interaktif
            """
        )
    
    st.markdown(get_section_divider(), unsafe_allow_html=True)

    # FITUR UTAMA (3 KARTU)
    st.markdown("<h3 class='subsection-header'>  Fitur Utama Aplikasi</h3>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown("""
        <div style='
            background: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
            height: 100%;
            border-left: 4px solid #ff4444;
        '>
            <h4 style='margin: 0 0 10px 0; color: #FFFFFF;'>Analisis Data</h4>
            <p style='margin: 0; color: #CCCCCC; font-size: 0.9em;'>Lihat statistik deskriptif, korelasi Pearson, distribusi nilai, dan deteksi outlier secara interaktif dan real-time.</p>
        </div>
        """, unsafe_allow_html=True)
    with c2:
        st.markdown("""
        <div style='
            background: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
            height: 100%;
            border-left: 4px solid #ff4444;
        '>
            <h4 style='margin: 0 0 10px 0; color: #FFFFFF;'>K-Means Clustering</h4>
            <p style='margin: 0; color: #CCCCCC; font-size: 0.9em;'>Kelompokkan siswa berdasarkan karakteristik performa menggunakan algoritma K-Means.</p>
        </div>
        """, unsafe_allow_html=True)
    with c3:
        st.markdown("""
        <div style='
            background: #1E1E1E;
            border-radius: 10px;
            padding: 20px;
            height: 100%;
            border-left: 4px solid #ff4444;
        '>
            <h4 style='margin: 0 0 10px 0; color: #FFFFFF;'>Visualisasi Interaktif</h4>
            <p style='margin: 0; color: #CCCCCC; font-size: 0.9em;'>Buat berbagai grafik interaktif untuk eksplorasi pola nilai siswa.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(get_section_divider(), unsafe_allow_html=True)

    # CARA KERJA (6 LANGKAH)
    st.markdown("<h3 class='subsection-header'>  Cara Kerja Aplikasi</h3>", unsafe_allow_html=True)
    step_col1, step_col2 = st.columns(2)
    with step_col1:
        st.markdown("**01. Upload Data**  ")
        st.write("Unggah dataset performa siswa (CSV/Excel) pada menu **Dataset**. Aplikasi akan otomatis memvalidasi dan menampilkan preview data.")
        st.markdown("**02. Preprocessing**  ")
        st.write("Bersihkan data: hapus duplikat, tangani missing values, dan normalisasi jika dibutuhkan untuk kualitas data yang lebih baik.")
        st.markdown("**03. Analisis Data**  ")
        st.write("Lihat statistik, korelasi, dan distribusi nilai untuk memahami kondisi kelas secara menyeluruh.")
    with step_col2:
        st.markdown("**04. K-Means Clustering**  ")
        st.write("Kelompokkan siswa berdasarkan karakteristik performa menggunakan algoritma K-Means.")
        st.markdown("**05. Visualisasi Data**  ")
        st.write("Buat berbagai grafik interaktif (scatter, line, bar, pie, violin) untuk eksplorasi pola nilai siswa.")
        st.markdown("**06. Analisis Siswa**  ")
        st.write("Gunakan form interaktif untuk menganalisis performa per siswa berdasarkan hasil clustering.")

    st.markdown(get_section_divider(), unsafe_allow_html=True)

    st.markdown("<h3 class='subsection-header'>  Teknologi yang Digunakan</h3>", unsafe_allow_html=True)
    
    tech_cols = st.columns(4, gap="small")
    
    tech_stack = [
        {"img_path": os.path.join("assets", "Logo bahasa pemograman-alat", "Logo_python.png"), "mime": "image/png", "name": "Python", "desc": "Bahasa Pemrograman"},
        {"img_path": os.path.join("assets", "Logo bahasa pemograman-alat", "streamlit-seeklogo.png"), "mime": "image/png", "name": "Streamlit", "desc": "Web Framework"},
        {"img_path": os.path.join("assets", "Logo bahasa pemograman-alat", "scikit-learn.svg"), "mime": "image/svg+xml", "name": "Scikit-learn", "desc": "Machine Learning"},
        {"img_path": None, "mime": None, "name": "Plotly", "desc": "Visualisasi Data"}
    ]
    
    for i, tech in enumerate(tech_stack):
        with tech_cols[i]:
            icon_html = "<div style='height: 28px;'></div>"
            if tech.get("img_path"):
                img_b64 = get_img_as_base64(tech["img_path"])
                if img_b64:
                    icon_html = f"<img src='data:{tech['mime']};base64,{img_b64}' style='height: 28px; width: auto; display: block; margin: 0 auto;'/>"
            st.markdown(f"""
            <div style='
                text-align: center; 
                padding: 15px; 
                background: #1E1E1E; 
                border-radius: 10px; 
                height: 100%;
                border-left: 3px solid #ff4444;
            '>
                <div style='height: 28px; display: flex; align-items: center; justify-content: center;'>{icon_html}</div>
                <div style='font-weight: 600; margin: 8px 0; color: #FFFFFF;'>{tech['name']}</div>
                <div style='font-size: 0.85em; color: #AAAAAA;'>{tech['desc']}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown(get_section_divider(), unsafe_allow_html=True)

    st.markdown("<h3 class='subsection-header'>  Pertanyaan yang Sering Diajukan (FAQ)</h3>", unsafe_allow_html=True)
    
    with st.expander("Berapa banyak data yang dibutuhkan untuk analisis yang akurat?"):
        st.markdown("""
        **Jawaban:** Minimal 30 baris data untuk hasil yang representatif. Semakin banyak data, semakin akurat model machine learning.
        - 30-50 baris: Analisis dasar
        - 50-100 baris: Analisis menengah
        - 100+ baris: Analisis komprehensif
        """)
    
    with st.expander("Format CSV apa yang didukung?"):
        st.markdown("""
        **Jawaban:** Aplikasi mendukung 2 format nama kolom:
        
        **Format 1 (Lowercase):**
        - kehadiran
        - jam_belajar_per_minggu
        - nilai_tugas
        - nilai_kuis
        - nilai_ujian
        
        **Format 2 (PascalCase):**
        - Kehadiran
        - Jam_Belajar
        - Nilai_Tugas
        - Nilai_Kuis
        - Nilai_UAS
        """)
    
    with st.expander("Apa itu K-Means Clustering?"):
        st.markdown("""
        **Jawaban:** K-Means adalah algoritma untuk mengelompokkan data menjadi K cluster. Dalam aplikasi ini:
        - Mengelompokkan siswa menjadi 3 kategori: Low Performance, Average, High Performance
        - Membantu identifikasi pola performa siswa
        - Berguna untuk strategi pembelajaran yang berbeda per kelompok
        """)
    
    with st.expander("Bisa export hasil analisis?"):
        st.markdown("""
        **Jawaban:** Ya! Aplikasi mendukung export dalam 3 format:
        - **CSV**: Format teks yang bisa dibuka di Excel
        - **Excel**: Format spreadsheet (.xlsx)
        - **JSON**: Format data terstruktur
        
        Tombol export ada di setiap tahap analisis.
        """)
    
    with st.expander("Bagaimana jika ada error saat processing?"):
        st.markdown("""
        **Jawaban:** Jika terjadi error:
        1. Baca pesan error dengan teliti
        2. Periksa format CSV Anda
        3. Pastikan semua kolom yang diperlukan ada
        4. Klik tombol "Coba Lagi" untuk retry
        5. Hubungi support jika masalah berlanjut
        """)

    st.markdown(get_section_divider(), unsafe_allow_html=True)


# ============================================================================
# PAGE 1: DATASET
# ============================================================================
elif menu == "Dataset":
    st.markdown("<h2 class='section-header'>Upload & Kelola Dataset</h2>", unsafe_allow_html=True)
    
    # CSS untuk Dark File Uploader
    st.markdown("""
    <style>
    [data-testid="stFileUploader"] {
        background-color: transparent !important;
    }
    
    [data-testid="stFileUploader"] section {
        background-color: #262730 !important;
        border: 2px dashed #555 !important;
        border-radius: 12px !important;
        padding: 40px !important;
    }
    
    [data-testid="stFileUploader"] section > div {
        color: #FFFFFF !important;
    }
    
    [data-testid="stFileUploader"] section p {
        color: #a0a0a0 !important;
    }
    
    [data-testid="stFileUploader"] button {
        background-color: #3a3a3a !important;
        border: 1px solid #505050 !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
    }
    
    [data-testid="stFileUploader"] button:hover {
        background-color: #4a4a4a !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("<h4 style='color: #FFFFFF; margin-bottom: 20px;'>Unggah Data Siswa</h4>", unsafe_allow_html=True)
    
    with st.expander("Panduan Penggunaan", expanded=True):
        st.markdown("""
        **Langkah-langkah penggunaan aplikasi:**
        <div style='display: flex; margin-bottom: 10px;'><span style='color: #ff4444; font-weight: bold; margin-right: 10px;'>1.</span><div><b>Unggah Dataset</b> - Masukkan file data siswa (format .csv)</div></div>
        <div style='display: flex; margin-bottom: 10px;'><span style='color: #ff4444; font-weight: bold; margin-right: 10px;'>2.</span><div><b>Preprocessing</b> - Bersihkan dan persiapkan data</div></div>
        <div style='display: flex; margin-bottom: 10px;'><span style='color: #ff4444; font-weight: bold; margin-right: 10px;'>3.</span><div><b>Training Data</b> - Latih model K-Means Clustering</div></div>
        <div style='display: flex; margin-bottom: 15px;'><span style='color: #ff4444; font-weight: bold; margin-right: 10px;'>4.</span><div><b>Visualisasi</b> - Lihat pola, tren, dan hasil clustering</div></div>
        """, unsafe_allow_html=True)
    
    # File Uploader
    csv_file = st.file_uploader(
        "Seret file CSV ke sini atau klik untuk memilih file",
        type=["csv"],
        label_visibility="collapsed"
    )
    
    if csv_file is not None:
        try:
            with st.spinner("Memproses file CSV..."):
                df = load_csv(csv_file)
                
                if df is not None:
                    # Store the uploaded data
                    st.session_state.df = df
                    st.session_state.data_uploaded = True
                    
                    # Show success message
                    st.success("File berhasil diunggah!")
                    
                    # Show data preview
                    st.markdown("<h4 style='color: #FFFFFF; margin: 20px 0 10px 0;'>Preview Data</h4>", unsafe_allow_html=True)
                    st.dataframe(df.head(), use_container_width=True)
                    
                    # Validate CSV format
                    is_valid, message = validate_csv_format(df)
                    if not is_valid:
                        error_msg = f"""
                        **Format CSV Tidak Valid!**
                        
                        **Kolom yang Diperlukan:**
                        - Kehadiran (atau kehadiran)
                        - Jam_Belajar (atau jam_belajar_per_minggu)
                        - Nilai_Tugas (atau nilai_tugas)
                        - Nilai_Kuis (atau nilai_kuis)
                        - Nilai_UAS (atau nilai_ujian)
                        
                        **Kolom yang Ditemukan di File Anda:**
                        {', '.join(df.columns)}
                        
                        **Solusi:**
                        1. Pastikan file CSV memiliki kolom-kolom di atas
                        2. Periksa ejaan dan format nama kolom
                        3. Coba upload file lagi
                        """
                        st.error(error_msg)
                        st.session_state.workflow_status = "error"
                        st.session_state.workflow_error_message = "Format CSV tidak valid. Silakan periksa kolom yang dibutuhkan."
                    else:
                        st.success("Format file valid!")
                        
                        # Show data info
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Baris", len(df))
                        with col2:
                            st.metric("Total Kolom", len(df.columns))
                        with col3:
                            st.metric("Missing Values", df.isnull().sum().sum())
                        
                        # Process Data Button
                        if st.button("Lanjut ke Preprocessing", type="primary", use_container_width=True):
                            with st.spinner("Menyiapkan data..."):
                                should_rerun = False
                                try:
                                    # Process data
                                    df_clean, _ = preprocess_data(df)
                                    df_engineered = add_features(df_clean)
                                    
                                    # Save to session state
                                    st.session_state.df_processed = df_engineered
                                    st.session_state.preprocessing_done = True

                                    # Reset error status (agar notifikasi lama tidak ikut tampil)
                                    st.session_state.workflow_status = "preprocessing_done"
                                    st.session_state.workflow_error_message = None
                                    
                                    # Auto-redirect to Preprocessing page
                                    st.session_state.menu = "Preprocessing"
                                    st.toast("Data berhasil diproses. Mengarahkan ke halaman Preprocessing...")
                                    time.sleep(1)
                                    should_rerun = True
                                    
                                except Exception as e:
                                    if type(e).__name__ == "RerunException":
                                        raise
                                    st.error(f"Terjadi kesalahan saat memproses data: {str(e)}")
                                    st.toast("Gagal memproses data. Silakan coba lagi.")
                                    st.session_state.workflow_status = "error"
                                    st.session_state.workflow_error_message = str(e)
                                if should_rerun:
                                    st.rerun()
                else:
                    st.error("Gagal memuat file. Pastikan file tidak rusak dan formatnya benar.")
                    st.session_state.workflow_status = "error"
                    st.session_state.workflow_error_message = "Gagal memuat file. Pastikan file tidak rusak."
                    
        except Exception as e:
            if type(e).__name__ == "RerunException":
                raise
            st.error(f"Terjadi kesalahan: {str(e)}")
            st.toast("Terjadi kesalahan saat memproses file. Silakan coba lagi.")
            
            st.error(f"""
            **Error saat memproses data:**
            
            **Pesan Error:** {str(e)}
            
            **Apa yang bisa Anda lakukan:**
            1. Periksa format CSV Anda
            2. Pastikan semua kolom yang diperlukan ada
            3. Coba upload file lagi
            4. Hubungi support jika masalah berlanjut
            """)
            if st.button("Coba Lagi", key="retry_processing", use_container_width=True):
                st.session_state.workflow_status = "waiting_data"
                st.session_state.workflow_error_message = None
                st.rerun()
    
    # STEP 3: NEXT BUTTON (if preprocessing done)
    if st.session_state.preprocessing_done and st.session_state.get("current_step") == "preprocessing_done":
        # Auto-redirect is now handled in the processing step
        pass
        
        st.markdown(get_section_divider(), unsafe_allow_html=True)
        
        st.markdown("<h4 style='margin-bottom: 15px; color: #0d0d0d;'>Export Data</h4>", unsafe_allow_html=True)
        create_export_dropdown(st.session_state.df, "data_original")


# ============================================================================
# PAGE 2: PREPROCESSING
# ============================================================================
elif menu == "Preprocessing":
    st.markdown("<h2 class='section-header'>Preprocessing Data</h2>", unsafe_allow_html=True)
    
    if not st.session_state.data_uploaded or st.session_state.df is None:
        st.warning("Silakan upload data CSV terlebih dahulu di menu Dataset")
    else:
        with st.spinner("Memproses data..."):
            try:
                # Process data
                df_clean, _ = preprocess_data(st.session_state.df)
                df_processed = add_features(df_clean)
                
                # Save to session state
                st.session_state.df_processed = df_processed
                st.session_state.preprocessing_done = True
                st.session_state.visualization_done = False
                
                # Auto-redirect to Training page
                st.session_state.menu = "Training Data"
                st.rerun()
                
            except Exception as e:
                st.error(f"Error saat memproses data: {str(e)}")
                st.toast("Gagal melakukan preprocessing. Silakan coba lagi.")
                
                if st.button("Coba Lagi", key="retry_preprocessing", use_container_width=True):
                    st.session_state.workflow_status = "waiting_data"
                    st.rerun()


# ============================================================================
# PAGE 3: VISUALISASI DATA
# ============================================================================
elif menu == "Visualisasi Data":
    st.markdown("<h2 class='section-header'>Visualisasi & Analisis Data</h2>", unsafe_allow_html=True)
    
    # Penjelasan
    with st.expander("Penjelasan Step 3: Visualisasi Data", expanded=False):
        st.markdown("""
        **Tujuan**: Memahami pola dan hubungan dalam data melalui visualisasi
        
        **Jenis Visualisasi**:
        1. **Histogram**: Melihat distribusi nilai (apakah normal, skewed, dll)
        2. **Correlation Heatmap**: Melihat hubungan antar variabel
        3. **Scatter Plot**: Melihat relasi antara 2 variabel
        4. **Bar Chart**: Membandingkan nilai antar kategori
        
        **Mengapa penting**:
        - Visualisasi memudahkan pemahaman pola data
        - Membantu identifikasi outlier dan anomali
        - Memberikan insight awal sebelum modeling
        - Memvalidasi asumsi untuk machine learning
        """)
    
    if st.session_state.df_processed is None:
        st.warning("Silakan lakukan preprocessing terlebih dahulu di menu Dataset")
    elif not st.session_state.get('kmeans_trained', False):
        st.warning("Silakan lakukan training K-Means Clustering terlebih dahulu di menu Training Data")
        if st.button("Ke Halaman Training", use_container_width=True, type="primary"):
            st.session_state.menu = "Training Data"
            st.rerun()
    else:
        df = st.session_state.df_processed
        numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
        
        st.markdown("<h4 style='color: #FFFFFF;'>Pilih Jenis Visualisasi</h4>", unsafe_allow_html=True)
        viz_type = st.selectbox("", ["Histogram", "Correlation Heatmap", "Scatter Plot", "Bar Chart"], label_visibility="collapsed")
        
        try:
            if viz_type == "Histogram":
                col = st.selectbox("Pilih Kolom", numeric_cols)
                fig = px.histogram(df, x=col, title=f"Histogram: {col}", template="plotly_dark", nbins=30)
                fig.update_layout(height=600)
                st.plotly_chart(fig, use_container_width=True)
                st.success("Histogram berhasil ditampilkan")
            
            elif viz_type == "Correlation Heatmap":
                fig = go.Figure(data=go.Heatmap(z=df[numeric_cols].corr().values, x=numeric_cols, y=numeric_cols, colorscale='RdBu'))
                fig.update_layout(title="Correlation Heatmap", height=600, template="plotly_dark")
                st.plotly_chart(fig, use_container_width=True)
                st.success("Correlation Heatmap berhasil ditampilkan")
            
            elif viz_type == "Scatter Plot":
                col1, col2 = st.columns(2)
                with col1:
                    x = st.selectbox("Sumbu X", numeric_cols)
                with col2:
                    y = st.selectbox("Sumbu Y", numeric_cols, index=1 if len(numeric_cols) > 1 else 0)
                
                fig = px.scatter(df, x=x, y=y, title=f"Scatter Plot: {x} vs {y}", template="plotly_dark")
                fig.update_layout(height=600)
                st.plotly_chart(fig, use_container_width=True)
                st.success("Scatter Plot berhasil ditampilkan")
            
            elif viz_type == "Bar Chart":
                col = st.selectbox("Pilih Kolom", numeric_cols)
                fig = px.bar(df, y=col, title=f"Bar Chart: {col}", template="plotly_dark")
                fig.update_layout(height=600)
                st.plotly_chart(fig, use_container_width=True)
                st.success("Bar Chart berhasil ditampilkan")
            
            # Dynamic explanation
            st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #FFFFFF;'>Interpretasi Visualisasi</h4>", unsafe_allow_html=True)
            dynamic_explanation = generate_visualization_explanation(df, viz_type)
            st.markdown(dynamic_explanation)
            
            st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #FFFFFF;'>Langkah Selanjutnya</h4>", unsafe_allow_html=True)
            
            col1, col2 = st.columns([1, 1])
            with col1:
                if st.button("Kembali ke Training", use_container_width=True, key="btn_back_to_training"):
                    st.session_state.menu = "Training Data"
                    st.rerun()
            with col2:
                if st.button("Analisis Data Pribadi", use_container_width=True, key="btn_to_analysis", type="primary"):
                    st.session_state.menu = "Analisis Data Pribadi"
                    st.rerun()
        
        except Exception as e:
            st.error(f"Terjadi kesalahan saat menampilkan visualisasi: {str(e)}")
            st.toast("Gagal menampilkan visualisasi. Silakan coba lagi.")

# ============================================================================
# PAGE 4: TRAINING DATA
# ============================================================================
elif menu == "Training Data":
    st.markdown("<h2 class='section-header'>K-Means Clustering</h2>", unsafe_allow_html=True)
    
    # Penjelasan
    with st.expander("Penjelasan K-Means Clustering", expanded=True):
        st.markdown("""
        **Tujuan**: Mengelompokkan siswa berdasarkan karakteristik performa mereka
        
        **Apa yang dilakukan**:
        - **K-Means Clustering**: Mengelompokkan siswa ke dalam 3 kategori performa
           - Low Performance: Siswa dengan performa rendah
           - Average: Siswa dengan performa sedang
           - High Performance: Siswa dengan performa tinggi
        
        **Fitur yang digunakan**:
        - Kehadiran
        - Jam Belajar
        - Nilai Tugas
        - Nilai Kuis
        - Nilai UAS
        
        **Mengapa penting**:
        - Mengidentifikasi pola dan kelompok siswa dengan karakteristik serupa
        - Membantu dalam pengambilan keputusan yang lebih terarah
        - Memungkinkan intervensi yang lebih tepat sasaran
        """)
    
    if st.session_state.df_processed is None:
        st.warning("Silakan lakukan preprocessing terlebih dahulu di menu Preprocessing")
    else:
        df = st.session_state.df_processed.copy()
        
        # Validate data
        X, y, error_msg = prepare_ml_data(df)
        if error_msg:
            st.error(f"{error_msg}")
        else:
            # Only show K-Means section
            st.markdown("<h4 style='color: #FFFFFF;'>K-Means Clustering (K=3)</h4>", unsafe_allow_html=True)
            st.info("Mengelompokkan siswa menjadi 3 kategori: Low Performance, Average, High Performance")
        
            if st.button("Jalankan K-Means Clustering", use_container_width=True, key="btn_kmeans", type="primary", disabled=st.session_state.kmeans_loading):
                st.session_state.kmeans_loading = True
                with st.spinner("Melakukan K-Means Clustering..."):
                    try:
                        # Prepare features for clustering - use available columns
                        feature_cols = ['Kehadiran', 'Jam_Belajar', 'Nilai_Tugas', 'Nilai_Kuis', 'Nilai_UAS']
                        available_cols = [col for col in feature_cols if col in df.columns]
                        X_cluster = df[available_cols].copy()
                        
                        # Scale features
                        scaler_cluster = StandardScaler()
                        X_scaled = scaler_cluster.fit_transform(X_cluster)
                        
                        # Train K-Means with k=3
                        kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
                        clusters = kmeans.fit_predict(X_scaled)
                        
                        # Store model and scaler
                        st.session_state.kmeans_model = kmeans
                        st.session_state.kmeans_scaler = scaler_cluster  # Store scaler for future use
                        df['Cluster'] = clusters
                        
                        perf_score = compute_performance_score(df)
                        if perf_score is not None and len(perf_score) == len(df):
                            df['_perf_score'] = perf_score
                            cluster_order = (
                                df.groupby('Cluster')['_perf_score']
                                .mean()
                                .sort_values()
                                .index
                                .tolist()
                            )
                            label_order = ['Low Performance', 'Average', 'High Performance']
                            label_map = {cluster_order[i]: label_order[i] for i in range(min(3, len(cluster_order)))}
                            df = df.drop(columns=['_perf_score'], errors='ignore')
                        else:
                            label_map = {0: 'Low Performance', 1: 'Average', 2: 'High Performance'}

                        st.session_state.cluster_label_map = label_map
                        df['Cluster_Label'] = df['Cluster'].map(label_map)
                        
                        # Store processed data
                        st.session_state.df_processed = df
                        
                        st.success("K-Means Clustering selesai!")
                        st.toast("K-Means clustering berhasil! Siswa telah dikelompokkan.")
                        st.session_state.workflow_status = "training_complete"
                        st.session_state.kmeans_trained = True
                        st.session_state.training_done = True
                        
                        # Show success message and auto-redirect
                        st.success("Training selesai! Mengarahkan ke halaman Visualisasi...")
                        time.sleep(1.5)  # Short delay for user to see the message
                        st.session_state.menu = "Visualisasi Data"
                        st.rerun()
                        
                        # Show cluster distribution
                        st.markdown("<h4 style='color: #FFFFFF; margin-top: 25px;'>Distribusi Cluster</h4>", unsafe_allow_html=True)
                        
                        # Create metrics row
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            count_low = int((df['Cluster_Label'] == 'Low Performance').sum())
                            st.metric("Low Performance", count_low, help="Siswa dengan performa rendah")
                        with col2:
                            count_avg = int((df['Cluster_Label'] == 'Average').sum())
                            st.metric("Average", count_avg, help="Siswa dengan performa sedang")
                        with col3:
                            count_high = int((df['Cluster_Label'] == 'High Performance').sum())
                            st.metric("High Performance", count_high, help="Siswa dengan performa tinggi")
                        
                        # Visualize clusters
                        st.markdown("<h4 style='color: #FFFFFF; margin-top: 25px;'>Visualisasi Cluster</h4>", unsafe_allow_html=True)
                        
                        # Create tabs for different visualizations
                        viz_tab1, viz_tab2 = st.tabs(["Nilai Akhir vs Kehadiran", "Nilai Tugas vs Kuis"])
                        
                        with viz_tab1:
                            fig1 = px.scatter(df, x='Nilai_Akhir', y='Kehadiran', 
                                            color='Cluster_Label',
                                            title="Hubungan Nilai Akhir dan Kehadiran",
                                            labels={"Nilai_Akhir": "Nilai Akhir", 
                                                   "Kehadiran": "Persentase Kehadiran"},
                                            color_discrete_map={
                                                'Low Performance': '#ef4444', 
                                                'Average': '#ff9800', 
                                                'High Performance': '#4caf50'
                                            },
                                            template="plotly_dark",
                                            hover_data=['Nilai_Tugas', 'Nilai_Kuis', 'Nilai_UAS'])
                            fig1.update_layout(legend_title_text='Kategori')
                            st.plotly_chart(fig1, use_container_width=True)
                        
                        with viz_tab2:
                            if 'Nilai_Tugas' in df.columns and 'Nilai_Kuis' in df.columns:
                                fig2 = px.scatter(df, x='Nilai_Tugas', y='Nilai_Kuis',
                                                color='Cluster_Label',
                                                title="Hubungan Nilai Tugas dan Kuis",
                                                labels={"Nilai_Tugas": "Nilai Tugas", 
                                                       "Nilai_Kuis": "Nilai Kuis"},
                                                color_discrete_map={
                                                    'Low Performance': '#ef4444', 
                                                    'Average': '#ff9800', 
                                                    'High Performance': '#4caf50'
                                                },
                                                template="plotly_dark",
                                                hover_data=['Nilai_Akhir', 'Kehadiran'])
                                fig2.update_layout(legend_title_text='Kategori')
                                st.plotly_chart(fig2, use_container_width=True)
                            else:
                                st.warning("Data nilai tugas atau kuis tidak tersedia untuk visualisasi.")
                        
                        st.session_state.kmeans_loading = False
                        
                        # Add export dropdown for cluster results
                        st.markdown("<h4 style='color: #FFFFFF; margin-top: 25px;'>Ekspor Hasil Clustering</h4>", unsafe_allow_html=True)
                        create_export_dropdown(df, "hasil_clustering")
                        
                    except Exception as e:
                        st.error(f"Error saat training K-Means: {str(e)}")
                        st.toast("Gagal melakukan K-Means clustering. Silakan coba lagi.")
                        st.session_state.workflow_status = "error"
                        st.session_state.workflow_error_message = str(e)
                st.session_state.kmeans_loading = False
            
            # Show message if K-Means hasn't been run yet
            if not st.session_state.get('kmeans_trained', False):
                st.info("Silakan jalankan K-Means Clustering terlebih dahulu untuk melihat visualisasi data.")
            
            # Add next steps section
            if st.session_state.get('kmeans_trained', False):
                st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
                
                st.markdown("<h4 style='color: #FFFFFF;'>Langkah Selanjutnya</h4>", unsafe_allow_html=True)
                st.info("Anda dapat melanjutkan ke Analisis Data Pribadi untuk menganalisis siswa secara individual.")
                
                if st.button("Lihat Visualisasi Data", use_container_width=True, key="btn_go_to_viz", type="primary"):
                    st.session_state.menu = "Visualisasi Data"
                    st.rerun()
                    
                if st.button("Analisis Data Pribadi", use_container_width=True, key="btn_go_to_analysis"):
                    st.session_state.menu = "Analisis Data Pribadi"
                    st.rerun()

# ============================================================================
# PAGE 5: ANALISIS DATA PRIBADI
# ============================================================================
elif menu == "Analisis Data Pribadi":
    st.markdown("<h2 class='section-header'>Prediksi Risiko Remedial Siswa</h2>", unsafe_allow_html=True)
    
    # Penjelasan
    with st.expander("Tentang Analisis Data Pribadi", expanded=True):
        st.markdown("""
        **Tujuan**: Menganalisis performa siswa secara individual
        
        **Apa yang dapat Anda lakukan**:
        - Input data siswa (kehadiran, jam belajar, nilai-nilai)
        - Lihat prediksi status remedial
        - Dapatkan rekomendasi berdasarkan hasil analisis
        
        **Mengapa penting**:
        - Identifikasi dini siswa yang membutuhkan bantuan
        - Memungkinkan intervensi proaktif
        - Dukungan pendidikan yang lebih personal
        - Meningkatkan kesuksesan siswa
        """)
    
    if st.session_state.df_processed is None:
        st.warning("Silakan lakukan preprocessing data terlebih dahulu di menu Dataset")
    elif not st.session_state.get('kmeans_trained', False):
        st.warning("Silakan jalankan K-Means Clustering terlebih dahulu di menu Training Data")
    else:
        st.markdown("<h4 style='color: #FFFFFF;'>Input Data Siswa untuk Analisis</h4>", unsafe_allow_html=True)
        st.info("Masukkan data siswa untuk memprediksi apakah siswa berisiko remedial atau aman")
        
        # Input form
        col1, col2 = st.columns(2)
        with col1:
            kehadiran = st.slider("Kehadiran (%)", 0, 100, 85, key="slider_kehadiran")
            jam_belajar = st.slider("Jam Belajar per Minggu", 0.0, 20.0, 5.0, key="slider_jam")
        
        with col2:
            nilai_tugas = st.slider("Nilai Tugas (0-100)", 0, 100, 75, key="slider_tugas")
            nilai_kuis = st.slider("Nilai Kuis (0-100)", 0, 100, 75, key="slider_kuis")
            nilai_uas = st.slider("Nilai UAS (0-100)", 0, 100, 75, key="slider_uas")

        analyze_clicked = st.button("Analisis Siswa", use_container_width=True, key="btn_analyze", type="primary")

        if analyze_clicked:
            try:
                # Prepare input data for K-Means prediction
                input_data = pd.DataFrame({
                    'Kehadiran': [kehadiran],
                    'Jam_Belajar': [jam_belajar],
                    'Nilai_Tugas': [nilai_tugas],
                    'Nilai_Kuis': [nilai_kuis],
                    'Nilai_UAS': [nilai_uas]
                })
                
                # Scale the input data using the same scaler
                input_scaled = st.session_state.kmeans_scaler.transform(input_data)
                
                # Predict cluster
                cluster = st.session_state.kmeans_model.predict(input_scaled)[0]
                label_map = st.session_state.get('cluster_label_map')
                if not label_map and st.session_state.get('df_processed') is not None:
                    df_ref = st.session_state.df_processed
                    if 'Cluster' in df_ref.columns:
                        perf_ref = compute_performance_score(df_ref)
                        df_tmp = df_ref.copy()
                        df_tmp['_perf_score'] = perf_ref
                        cluster_order = (
                            df_tmp.groupby('Cluster')['_perf_score']
                            .mean()
                            .sort_values()
                            .index
                            .tolist()
                        )
                        label_order = ['Low Performance', 'Average', 'High Performance']
                        label_map = {cluster_order[i]: label_order[i] for i in range(min(3, len(cluster_order)))}
                        st.session_state.cluster_label_map = label_map

                if not label_map:
                    label_map = {0: 'Low Performance', 1: 'Average', 2: 'High Performance'}

                cluster_label = label_map.get(cluster, f"Cluster {cluster}")
                
                # Calculate distance to cluster centers
                distances = st.session_state.kmeans_model.transform(input_scaled)[0]
                
                # Calculate final score (weighted average of all features)
                weights = [0.2, 0.1, 0.2, 0.2, 0.3]  # Weights for each feature
                final_score = (kehadiran * weights[0] + 
                             (jam_belajar * 5) * weights[1] +  # Scale 0-20 to 0-100
                             nilai_tugas * weights[2] + 
                             nilai_kuis * weights[3] + 
                             nilai_uas * weights[4])
                
                # Determine status based on final score
                status = ""
                if final_score >= 75:
                    status = "Baik"
                elif final_score >= 60:
                    status = "Cukup"
                else:
                    status = "Perlu Perhatian"

                st.session_state.last_personal_analysis = {
                    'input_data': input_data,
                    'cluster': int(cluster),
                    'cluster_label': cluster_label,
                    'distances': distances.tolist(),
                    'final_score': float(final_score),
                    'status': status,
                    'kehadiran': int(kehadiran),
                    'jam_belajar': float(jam_belajar),
                    'nilai_tugas': int(nilai_tugas),
                    'nilai_kuis': int(nilai_kuis),
                    'nilai_uas': int(nilai_uas),
                    'timestamp': datetime.now(),
                }
                
                st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='color: #FFFFFF;'>Hasil Analisis</h4>", unsafe_allow_html=True)
                
                # Show analysis result
                col1, col2 = st.columns(2)
                with col1:
                    # Cluster information
                    if status == "Perlu Perhatian":
                        st.markdown("""
                        <div style='background: linear-gradient(135deg, #c62828 0%, #b71c1c 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #ff5252;'>
                            <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA RENDAH</div>
                            <div style='font-size: 1.1em; color: #ffcdd2; margin: 10px 0;'>Siswa</div>
                            <div style='font-size: 0.9em; color: #ffcdd2;'>Siswa membutuhkan perhatian khusus dan bimbingan intensif</div>
                        </div>
                        """, unsafe_allow_html=True)
                    elif status == "Cukup":
                        st.markdown("""
                        <div style='background: linear-gradient(135deg, #f57f17 0%, #f9a825 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #ffc107;'>
                            <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA SEDANG</div>
                            <div style='font-size: 1.1em; color: #fff8e1; margin: 10px 0;'>Siswa</div>
                            <div style='font-size: 0.9em; color: #fff8e1;'>Siswa memiliki potensi untuk ditingkatkan dengan bimbingan yang tepat</div>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown("""
                        <div style='background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #4caf50;'>
                            <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA TINGGI</div>
                            <div style='font-size: 1.1em; color: #c8e6c9; margin: 10px 0;'>Siswa</div>
                            <div style='font-size: 0.9em; color: #c8e6c9;'>Pertahankan dan tingkatkan terus prestasinya!</div>
                        </div>
                        """, unsafe_allow_html=True)
                
                with col2:
                    # Show metrics
                    st.markdown("<h5 style='color: #FFFFFF;'>Metrik Kinerja</h5>", unsafe_allow_html=True)
                    st.metric("Nilai Akhir", f"{(nilai_tugas + nilai_kuis + nilai_uas) / 3:.1f}")
                    st.metric("Status", status)
                    st.metric("Kategori Cluster", cluster_label)
                    st.metric("Jarak ke Pusat Cluster", f"{distances[cluster]:.2f}")
                    
                    # Show progress bars for each metric
                    st.markdown("<h5 style='color: #FFFFFF; margin-top: 20px;'>Detail Nilai</h5>", unsafe_allow_html=True)
                    
                    def create_metric_bar(label, value, color):
                        return f"""
                        <div style='margin-bottom: 10px;'>
                            <div style='display: flex; justify-content: space-between; margin-bottom: 5px;'>
                                <span style='color: #ccc;'>{label}</span>
                                <span style='color: #fff; font-weight: 500;'>{value}/100</span>
                            </div>
                            <div style='height: 10px; background: #333; border-radius: 5px; overflow: hidden;'>
                                <div style='height: 100%; width: {value}%; background: {color};'></div>
                            </div>
                        </div>
                        """
                    
                    st.markdown(create_metric_bar("Kehadiran", kehadiran, "#4caf50"), unsafe_allow_html=True)
                    st.markdown(create_metric_bar("Nilai Tugas", nilai_tugas, "#2196f3"), unsafe_allow_html=True)
                    st.markdown(create_metric_bar("Nilai Kuis", nilai_kuis, "#9c27b0"), unsafe_allow_html=True)
                    st.markdown(create_metric_bar("Nilai UAS", nilai_uas, "#ff9800"), unsafe_allow_html=True)
                
                st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='color: #FFFFFF;'>Data Input Siswa</h4>", unsafe_allow_html=True)
                st.dataframe(input_data, use_container_width=True)
                
                # Recommendations based on cluster
                st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='color: #FFFFFF;'>Rekomendasi</h4>", unsafe_allow_html=True)
                
                if status == "Perlu Perhatian":
                    st.warning("""
                    **Rekomendasi untuk Peningkatan:**
                    - Berikan bimbingan belajar tambahan
                    - Tingkatkan frekuensi latihan soal
                    - Pantau perkembangan belajar secara berkala
                    - Berikan motivasi dan dukungan ekstra
                    - Komunikasikan dengan orang tua/wali
                    """)
                elif status == "Cukup":
                    st.info("""
                    **Saran Pengembangan:**
                    - Pertahankan konsistensi belajar
                    - Fokus pada materi yang kurang dikuasai
                    - Ikuti program pengayaan
                    - Tingkatkan jam belajar mandiri
                    - Manfaatkan sumber belajar tambahan
                    """)
                else:
                    st.success("""
                    **Strategi Pemantapan:**
                    - Pertahankan prestasi yang sudah dicapai
                    - Ikuti program pengayaan
                    - Konsisten dalam kehadiran dan latihan
                    - Eksplorasi materi tambahan
                    """)
                
                # Save to analysis history
                if 'analysis_history' not in st.session_state:
                    st.session_state.analysis_history = []
                
                st.session_state.analysis_history.append({
                    'timestamp': datetime.now(),
                    'cluster': cluster_label,
                    'kehadiran': kehadiran,
                    'jam_belajar': jam_belajar,
                    'nilai_tugas': nilai_tugas,
                    'nilai_kuis': nilai_kuis,
                    'nilai_uas': nilai_uas,
                    'final_score': final_score,
                    'status': status
                })
                
                # Export analysis results
                st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
                st.markdown("<h4 style='color: #FFFFFF;'>Ekspor Hasil Analisis</h4>", unsafe_allow_html=True)
                
                # Create export data
                export_data = pd.DataFrame([{
                    'Kehadiran (%)': kehadiran,
                    'Jam Belajar/Minggu': jam_belajar,
                    'Nilai Tugas': nilai_tugas,
                    'Nilai Kuis': nilai_kuis,
                    'Nilai UAS': nilai_uas,
                    'Nilai Akhir': (nilai_tugas + nilai_kuis + nilai_uas) / 3,
                    'Kategori': cluster_label,
                    'Status': status,
                    'Skor Akhir': f"{final_score:.1f}"
                }])

                create_export_dropdown(export_data, "analisis_siswa")
                
                # Show success message
                st.toast("Analisis siswa selesai!")
                
            except Exception as e:
                st.error(f"Error saat analisis: {str(e)}")
                st.toast("Error saat analisis. Silakan coba lagi.")
                st.session_state.workflow_status = "error"  # ← Update status
                st.session_state.workflow_error_message = str(e)
                st.session_state.prediction_loading = False

        if (not analyze_clicked) and st.session_state.get('last_personal_analysis') is not None:
            analysis = st.session_state.last_personal_analysis
            input_data = analysis['input_data']
            cluster = int(analysis['cluster'])
            cluster_label = analysis['cluster_label']
            distances = np.array(analysis['distances'])
            status = analysis['status']
            kehadiran = int(analysis['kehadiran'])
            jam_belajar = float(analysis['jam_belajar'])
            nilai_tugas = int(analysis['nilai_tugas'])
            nilai_kuis = int(analysis['nilai_kuis'])
            nilai_uas = int(analysis['nilai_uas'])
            final_score = float(analysis['final_score'])

            st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #FFFFFF;'>Hasil Analisis</h4>", unsafe_allow_html=True)

            col1, col2 = st.columns(2)
            with col1:
                if status == "Perlu Perhatian":
                    st.markdown("""
                    <div style='background: linear-gradient(135deg, #c62828 0%, #b71c1c 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #ff5252;'>
                        <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA RENDAH</div>
                        <div style='font-size: 1.1em; color: #ffcdd2; margin: 10px 0;'>Siswa</div>
                        <div style='font-size: 0.9em; color: #ffcdd2;'>Siswa membutuhkan perhatian khusus dan bimbingan intensif</div>
                    </div>
                    """, unsafe_allow_html=True)
                elif status == "Cukup":
                    st.markdown("""
                    <div style='background: linear-gradient(135deg, #f57f17 0%, #f9a825 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #ffc107;'>
                        <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA SEDANG</div>
                        <div style='font-size: 1.1em; color: #fff8e1; margin: 10px 0;'>Siswa</div>
                        <div style='font-size: 0.9em; color: #fff8e1;'>Siswa memiliki potensi untuk ditingkatkan dengan bimbingan yang tepat</div>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown("""
                    <div style='background: linear-gradient(135deg, #1b5e20 0%, #2e7d32 100%); padding: 25px; border-radius: 12px; text-align: center; border-left: 5px solid #4caf50;'>
                        <div style='font-size: 1.3em; font-weight: 700; color: #FFFFFF;'>PERFORMA TINGGI</div>
                        <div style='font-size: 1.1em; color: #c8e6c9; margin: 10px 0;'>Siswa</div>
                        <div style='font-size: 0.9em; color: #c8e6c9;'>Pertahankan dan tingkatkan terus prestasinya!</div>
                    </div>
                    """, unsafe_allow_html=True)

            with col2:
                st.markdown("<h5 style='color: #FFFFFF;'>Metrik Kinerja</h5>", unsafe_allow_html=True)
                st.metric("Nilai Akhir", f"{(nilai_tugas + nilai_kuis + nilai_uas) / 3:.1f}")
                st.metric("Status", status)
                st.metric("Kategori Cluster", cluster_label)
                st.metric("Jarak ke Pusat Cluster", f"{distances[cluster]:.2f}")

            st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #FFFFFF;'>Rekomendasi</h4>", unsafe_allow_html=True)

            if status == "Perlu Perhatian":
                st.warning("""
                **Rekomendasi untuk Peningkatan:**
                - Berikan bimbingan belajar tambahan
                - Tingkatkan frekuensi latihan soal
                - Pantau perkembangan belajar secara berkala
                - Berikan motivasi dan dukungan ekstra
                - Komunikasikan dengan orang tua/wali
                """)
            elif status == "Cukup":
                st.info("""
                **Saran Pengembangan:**
                - Pertahankan konsistensi belajar
                - Fokus pada materi yang kurang dikuasai
                - Ikuti program pengayaan
                - Tingkatkan jam belajar mandiri
                - Manfaatkan sumber belajar tambahan
                """)
            else:
                st.success("""
                **Strategi Pemantapan:**
                - Pertahankan prestasi yang sudah dicapai
                - Ikuti program pengayaan
                - Konsisten dalam kehadiran dan latihan
                - Eksplorasi materi tambahan
                """)

            st.markdown("<hr style='margin: 30px 0; border: 1px solid #444;'>", unsafe_allow_html=True)
            st.markdown("<h4 style='color: #FFFFFF;'>Ekspor Hasil Analisis</h4>", unsafe_allow_html=True)

            export_data = pd.DataFrame([{
                'Kehadiran (%)': kehadiran,
                'Jam Belajar/Minggu': jam_belajar,
                'Nilai Tugas': nilai_tugas,
                'Nilai Kuis': nilai_kuis,
                'Nilai UAS': nilai_uas,
                'Nilai Akhir': (nilai_tugas + nilai_kuis + nilai_uas) / 3,
                'Kategori': cluster_label,
                'Status': status,
                'Skor Akhir': f"{final_score:.1f}"
            }])

            create_export_dropdown(export_data, "analisis_siswa")

# ============================================================================
# FOOTER
# ============================================================================
st.markdown(get_section_divider(), unsafe_allow_html=True)
st.markdown("<p class='footer'>Edulytics v5.0 | Educational Analytics | Production Ready | Akuisisi Data Project</p>", unsafe_allow_html=True)
