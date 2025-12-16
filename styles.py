"""
Professional Light Theme Styling Module untuk Student Performance Insight
Dengan 2000+ lines styling untuk tampilan maksimal dan profesional
Version: 5.0 - Production Ready
"""


DARK_CSS = """
    <style>
    /* ===== RESET & GLOBAL STYLES ===== */
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    html, body, .main, .stApp {
        background-color: #1a1a1a;
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Helvetica Neue', sans-serif;
        color: #ffffff;
        line-height: 1.6;
        letter-spacing: 0.3px;
    }
    
    /* ===== TYPOGRAPHY STYLES ===== */
    h1, h2, h3, h4, h5, h6 {
        color: #ffffff;
        font-weight: 700;
        letter-spacing: -0.5px;
        margin-top: 0;
    }
    
    h1 {
        font-size: 2.5em;
        line-height: 1.2;
        margin-bottom: 0.5em;
    }
    
    h2 {
        font-size: 2em;
        line-height: 1.3;
        margin-bottom: 0.75em;
    }
    
    h3 {
        font-size: 1.5em;
        line-height: 1.4;
        margin-bottom: 0.5em;
    }
    
    h4 {
        font-size: 1.25em;
        line-height: 1.5;
        margin-bottom: 0.5em;
    }
    
    h5 {
        font-size: 1.1em;
        line-height: 1.5;
        margin-bottom: 0.5em;
    }
    
    h6 {
        font-size: 1em;
        line-height: 1.6;
        margin-bottom: 0.5em;
    }
    
    p, span, div, li {
        line-height: 1.7;
        color: #e0e0e0;
        font-size: 0.95em;
    }
    
    a {
        color: #c62828;
        text-decoration: none;
        transition: all 0.3s ease;
    }
    
    a:hover {
        color: #8e0000;
        text-decoration: underline;
    }
    
    /* ===== MAIN HEADER STYLES ===== */
    .main-header {
        text-align: center;
        color: #ffffff;
        margin-bottom: 8px;
        font-size: 3em;
        font-weight: 800;
        letter-spacing: -2px;
        background: linear-gradient(135deg, #c62828 0%, #8e0000 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        animation: slideDown 0.6s ease-out;
    }
    
    .main-subtitle {
        text-align: center;
        color: #bdbdbd;
        margin-bottom: 24px;
        font-size: 1.1em;
        font-weight: 400;
        letter-spacing: 0.5px;
        animation: fadeIn 0.8s ease-out 0.2s both;
    }

    @media (max-width: 768px) {
        .main-header {
            font-size: 2.2em;
            letter-spacing: -1px;
        }
        
        .main-subtitle {
            font-size: 1em;
            margin-bottom: 20px;
        }
    }
    
    /* ===== SECTION HEADER STYLES ===== */
    .section-header {
        color: #0d0d0d;
        border-bottom: 3px solid #c62828;
        padding-bottom: 15px;
        margin-top: 40px;
        margin-bottom: 30px;
        font-size: 1.8em;
        font-weight: 700;
        letter-spacing: -0.5px;
        position: relative;
        animation: slideInLeft 0.5s ease-out;
    }
    
    .section-header::after {
        content: '';
        position: absolute;
        bottom: -3px;
        left: 0;
        height: 3px;
        background: linear-gradient(90deg, #c62828, transparent);
        width: 100%;
        animation: expandWidth 0.8s ease-out;
    }
    
    .subsection-header {
        color: #1a1a1a;
        margin-top: 25px;
        margin-bottom: 20px;
        font-size: 1.3em;
        font-weight: 600;
        border-left: 4px solid #c62828;
        padding-left: 15px;
        position: relative;
        animation: slideInLeft 0.5s ease-out;
    }
    
    .subsection-header::before {
        content: '';
        position: absolute;
        left: 0;
        top: 0;
        height: 100%;
        width: 4px;
        background: linear-gradient(180deg, #c62828, #8e0000);
        border-radius: 2px;
    }
    
    /* ===== CARD & BOX STYLES ===== */
    .metric-card {
        background: linear-gradient(135deg, #2a2a2a 0%, #1f1f1f 100%);
        padding: 25px;
        border-radius: 15px;
        margin: 15px 0;
        border: 1.5px solid #404040;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.3);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(198, 40, 40, 0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 8px 24px rgba(198, 40, 40, 0.15);
        border-color: #c62828;
        transform: translateY(-4px);
    }
    
    .metric-card:hover::before {
        left: 100%;
    }
    
    /* ===== OVERRIDE STREAMLIT METRIC CARDS ===== */
    [data-testid="metric-container"] {
        background-color: #111111 !important;
        border: 1px solid #505050 !important;
        border-radius: 12px !important;
    }
    
    [data-testid="metric-container"] > div {
        background-color: #111111 !important;
    }
    
    .stMetric {
        background-color: #111111 !important;
    }
    
    .stMetric > div {
        background-color: #111111 !important;
    }
    
    /* ===== HIDE STREAMLIT WARNINGS ===== */
    .stWarning {
        display: none !important;
    }
    
    /* ===== HIDE WHITE CONTAINERS IN COLUMNS ===== */
    [data-testid="stColumn"] {
        background-color: transparent !important;
    }
    
    [data-testid="stColumn"] > div {
        background-color: transparent !important;
    }
    
    [data-testid="stElementContainer"] {
        background-color: transparent !important;
    }
    
    [data-testid="stElementContainer"] > div {
        background-color: transparent !important;
    }
    
    .stColumn {
        background-color: transparent !important;
    }
    
    /* ===== HIDE ALL WHITE/LIGHT BACKGROUNDS ===== */
    [data-testid="stVerticalBlock"] {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    [data-testid="stHorizontalBlock"] {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    .stMarkdown {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    .stMarkdown > div {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    /* Force all divs to be transparent */
    div[data-testid] {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    /* Additional aggressive rules */
    [class*="stElement"] {
        background-color: transparent !important;
        background: transparent !important;
    }
    
    .main {
        background-color: #1a1a1a !important;
        background: #1a1a1a !important;
    }
    
    .stApp {
        background-color: #1a1a1a !important;
        background: #1a1a1a !important;
    }
    
    /* ===== TECH LOGOS FIX ===== */
    img {
        object-fit: contain !important;
        max-width: 100% !important;
    }
    
    [data-testid="stImage"] {
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        overflow: hidden !important;
        padding: 10px !important;
        max-width: 100% !important;
        max-height: 70px !important;
    }
    
    [data-testid="stImage"] img {
        width: auto !important;
        height: 60px !important;
        max-height: 60px !important;
        object-fit: contain !important;
        margin: 0 auto !important;
        max-width: 100% !important;
    }
    
    /* Hide deprecation warning text */
    .stAlert {
        display: none !important;
    }
    
    /* Hide warning messages */
    .stWarning {
        display: none !important;
    }
    
    /* Hide info messages about deprecated parameters */
    [data-testid="stNotification"] {
        display: none !important;
    }
    
    /* ===== SPACING FIX ===== */
    .subsection-header {
        padding-bottom: 20px !important;
        margin-bottom: 20px !important;
    }
    
    /* ===== FILE UPLOADER WIDGET FIX ===== */
    [data-testid="stFileUploadDropzone"] {
        background-color: #262730 !important;
        border: 2px dashed #FF4B4B !important;
        border-radius: 12px !important;
    }
    
    [data-testid="stFileUploadDropzone"] > div {
        background-color: #262730 !important;
    }
    
    .stFileUploader {
        background-color: transparent !important;
    }
    
    .stFileUploader label {
        color: #FFFFFF !important;
    }
    
    /* ===== TABS CONTAINER FIX ===== */
    [data-testid="stTabs"] {
        background-color: transparent !important;
    }
    
    [data-testid="stTabs"] > div {
        background-color: transparent !important;
    }
    
    .stTabs [data-baseweb="tab-list"] {
        background-color: transparent !important;
        border-bottom: 1px solid #404040 !important;
    }
    
    .stTabs [data-baseweb="tab"] {
        background-color: transparent !important;
        color: #FFFFFF !important;
        border-bottom: 2px solid transparent !important;
    }
    
    .stTabs [aria-selected="true"] {
        background-color: transparent !important;
        border-bottom: 2px solid #FF0000 !important;
        color: #FFFFFF !important;
    }
    
    /* ===== STANDARDIZED NAV ITEM CLASS ===== */
    .nav-item {
        width: 100% !important;
        padding: 12px 16px !important;
        border-radius: 8px !important;
        margin-bottom: 10px !important;
        background-color: #262730 !important;
        border: 1px solid #444 !important;
        border-left: 4px solid transparent !important;
        display: flex !important;
        justify-content: space-between !important;
        align-items: center !important;
        color: #FFFFFF !important;
        font-weight: 500 !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
    }
    
    .nav-item:hover {
        background-color: #2a2a2a !important;
        border-color: #555 !important;
    }
    
    .nav-item.active {
        background-color: #2a2a2a !important;
        border-left: 4px solid #FF0000 !important;
        border-color: #555 !important;
    }
    
    /* ===== SIDEBAR BUTTON FIX ===== */
    .stSidebar [data-testid="stButton"] button {
        background-color: #262730 !important;
        border: 1px solid #444 !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        border-left: 4px solid transparent !important;
        transition: all 0.3s ease !important;
        padding: 12px 16px !important;
        width: 100% !important;
        text-align: left !important;
        font-weight: 500 !important;
    }
    
    .stSidebar [data-testid="stButton"] button:hover {
        background-color: #2a2a2a !important;
        border-color: #555 !important;
    }
    
    .stSidebar [data-testid="stButton"] button:focus {
        background-color: #2a2a2a !important;
        border-left: 4px solid #FF0000 !important;
        border-color: #555 !important;
    }
    
    /* ===== REMOVE ALL WHITE FROM SIDEBAR ===== */
    .stSidebar {
        background-color: #1a1a1a !important;
    }
    
    .stSidebar [data-testid="stVerticalBlock"] {
        background-color: transparent !important;
    }
    
    .stSidebar input {
        background-color: #262730 !important;
        color: #FFFFFF !important;
        border: 1px solid #505050 !important;
    }
    
    .stSidebar input::placeholder {
        color: #808080 !important;
    }
    
    .stSidebar label {
        color: #FFFFFF !important;
    }
    
    .success-box {
        background: linear-gradient(135deg, #e8f5e9 0%, #c8e6c9 100%);
        padding: 18px 20px;
        border-radius: 12px;
        border-left: 5px solid #4caf50;
        margin: 15px 0;
        color: #1b5e20;
        font-size: 0.95em;
        font-weight: 500;
        box-shadow: 0 3px 8px rgba(76, 175, 80, 0.15);
        animation: slideInLeft 0.4s ease-out;
        position: relative;
    }
    
    .success-box::before {
        content: '✓';
        position: absolute;
        left: 10px;
        font-weight: 700;
        font-size: 1.2em;
    }
    
    .warning-box {
        background: linear-gradient(135deg, #fff8e1 0%, #ffecb3 100%);
        padding: 18px 20px;
        border-radius: 12px;
        border-left: 5px solid #ff9800;
        margin: 15px 0;
        color: #e65100;
        font-size: 0.95em;
        font-weight: 500;
        box-shadow: 0 3px 8px rgba(255, 152, 0, 0.15);
        animation: slideInLeft 0.4s ease-out;
    }
    
    .error-box {
        background: linear-gradient(135deg, #ffebee 0%, #ffcdd2 100%);
        padding: 18px 20px;
        border-radius: 12px;
        border-left: 5px solid #f44336;
        margin: 15px 0;
        color: #b71c1c;
        font-size: 0.95em;
        font-weight: 500;
        box-shadow: 0 3px 8px rgba(244, 67, 54, 0.15);
        animation: slideInLeft 0.4s ease-out;
    }
    
    .info-box {
        background: linear-gradient(135deg, #1e3a5f 0%, #2a4a7f 100%);
        padding: 18px 20px;
        border-radius: 12px;
        border-left: 5px solid #4a9eff;
        margin: 15px 0;
        color: #b0d4ff;
        font-size: 0.95em;
        font-weight: 500;
        box-shadow: 0 3px 8px rgba(74, 158, 255, 0.15);
        animation: slideInLeft 0.4s ease-out;
    }
    
    /* ===== BUTTON STYLES ===== */
    .stButton > button {
        background: linear-gradient(135deg, #e53935 0%, #b71c1c 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 14px 28px;
        font-weight: 600;
        font-size: 0.95em;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 4px 15px rgba(198, 40, 40, 0.3);
        text-transform: uppercase;
        letter-spacing: 0.8px;
        position: relative;
        overflow: hidden;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        border-radius: 50%;
        background: rgba(255, 255, 255, 0.3);
        transform: translate(-50%, -50%);
        transition: width 0.6s, height 0.6s;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #b71c1c 0%, #8e0000 100%);
        box-shadow: 0 8px 25px rgba(198, 40, 40, 0.4);
        transform: translateY(-3px);
    }
    
    .stButton > button:hover::before {
        width: 300px;
        height: 300px;
    }
    
    .stButton > button:active {
        transform: translateY(-1px);
    }
    
    .stDownloadButton > button {
        background: linear-gradient(135deg, #43a047 0%, #2e7d32 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 14px 28px;
        font-weight: 600;
        font-size: 0.95em;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        box-shadow: 0 4px 15px rgba(67, 160, 71, 0.3);
        text-transform: uppercase;
        letter-spacing: 0.8px;
    }
    
    .stDownloadButton > button:hover {
        background: linear-gradient(135deg, #2e7d32 0%, #1b5e20 100%);
        box-shadow: 0 8px 25px rgba(67, 160, 71, 0.4);
        transform: translateY(-3px);
    }
    
    /* ===== TAB STYLES ===== */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        border-bottom: 2px solid #e0e0e0;
        background-color: #ffffff;
        padding: 0 16px;
        border-radius: 15px 15px 0 0;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 12px 12px 0 0;
        background-color: #f5f5f7;
        border: 2px solid #e0e0e0;
        color: #666666;
        font-weight: 600;
        padding: 14px 24px;
        transition: all 0.3s ease;
        font-size: 0.95em;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background-color: #ffffff;
        color: #c62828;
        border-color: #c62828;
        box-shadow: 0 4px 12px rgba(198, 40, 40, 0.1);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #e53935 0%, #b71c1c 100%);
        color: white;
        border: 2px solid #c62828;
        border-bottom: 3px solid #c62828;
        box-shadow: 0 4px 15px rgba(198, 40, 40, 0.25);
    }
    
    /* ===== INPUT & SELECT STYLES ===== */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > select,
    .stSlider > div > div > div > input {
        border-radius: 10px;
        border: 2px solid #e0e0e0;
        padding: 12px 14px;
        font-size: 0.95em;
        background-color: #ffffff;
        color: #1a1a1a;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    
    .stTextInput > div > div > input::placeholder,
    .stNumberInput > div > div > input::placeholder {
        color: #999999;
    }
    
    .stTextInput > div > div > input:focus,
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > select:focus,
    .stSlider > div > div > div > input:focus {
        border-color: #c62828;
        box-shadow: 0 0 0 4px rgba(198, 40, 40, 0.15);
        outline: none;
    }
    
    /* ===== DATAFRAME STYLES ===== */
    .stDataFrame {
        border: 1.5px solid #e0e0e0;
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.06);
        background-color: #ffffff;
    }
    
    .stDataFrame table {
        background-color: #ffffff;
    }
    
    .stDataFrame thead {
        background: linear-gradient(135deg, #f5f5f7 0%, #eeeeee 100%);
        color: #0d0d0d;
        font-weight: 600;
    }
    
    .stDataFrame tbody tr {
        border-bottom: 1px solid #f0f0f0;
        transition: background-color 0.2s ease;
    }
    
    .stDataFrame tbody tr:hover {
        background-color: #f9f9f9;
    }
    
    .stDataFrame td {
        color: #2a2a2a;
        padding: 12px;
    }
    
    /* ===== DIVIDER STYLES ===== */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #c62828, transparent);
        margin: 30px 0;
        border-radius: 1px;
    }
    
    /* ===== SIDEBAR STYLES ===== */
    .stSidebar {
        background: linear-gradient(180deg, #222222 0%, #1a1a1a 100%);
        border-right: 2px solid #404040;
        padding: 20px 0;
        box-shadow: 2px 0 12px rgba(0, 0, 0, 0.5);
    }
    
    .stSidebar .stRadio > div {
        background: transparent;
        border: none;
        border-radius: 0;
        padding: 0 12px;
        margin: 0;
        display: flex;
        flex-direction: column;
        gap: 8px;
        box-shadow: none;
    }
    
    .stSidebar .stRadio > div > label {
        padding: 14px 18px;
        border-radius: 12px;
        margin: 0;
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        font-weight: 500;
        color: #e0e0e0;
        border: 2px solid #404040;
        background-color: #2a2a2a;
        cursor: pointer;
        font-size: 0.95em;
        position: relative;
        overflow: hidden;
    }
    
    .stSidebar .stRadio > div > label::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(198, 40, 40, 0.1), transparent);
        transition: left 0.5s ease;
    }
    
    .stSidebar .stRadio > div > label:hover {
        background-color: #3a3a3a;
        color: #c62828;
        border-color: #c62828;
        box-shadow: 0 4px 12px rgba(198, 40, 40, 0.25);
        transform: translateX(4px);
    }
    
    .stSidebar .stRadio > div > label:hover::before {
        left: 100%;
    }
    
    .stSidebar .stRadio > div > label[aria-checked="true"] {
        background: linear-gradient(135deg, #e53935 0%, #b71c1c 100%);
        color: white;
        border-color: #c62828;
        box-shadow: 0 6px 16px rgba(198, 40, 40, 0.4);
        font-weight: 600;
    }
    
    /* ===== SIDEBAR WIDGET STYLES ===== */
    .sidebar-widget {
        background: linear-gradient(135deg, #2a2a2a 0%, #1f1f1f 100%);
        border: 2px solid #404040;
        border-radius: 15px;
        padding: 18px 16px;
        margin: 15px 12px;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    .sidebar-widget:hover {
        box-shadow: 0 4px 12px rgba(198, 40, 40, 0.2);
        border-color: #c62828;
    }
    
    .sidebar-widget-title {
        color: #ffffff;
        font-weight: 700;
        font-size: 0.9em;
        margin-bottom: 12px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .sidebar-widget-content {
        color: #d0d0d0;
        font-size: 0.85em;
        line-height: 1.6;
    }
    
    /* ===== FOOTER STYLES ===== */
    .footer {
        text-align: center;
        color: #777777;
        font-size: 0.85em;
        margin-top: 50px;
        padding-top: 25px;
        padding-bottom: 20px;
        border-top: 2px solid #e0e0e0;
        font-weight: 500;
        letter-spacing: 0.3px;
    }
    
    /* ===== ANIMATION KEYFRAMES ===== */
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }
    
    @keyframes slideInLeft {
        from {
            opacity: 0;
            transform: translateX(-20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes expandWidth {
        from {
            width: 0;
        }
        to {
            width: 100%;
        }
    }
    
    @keyframes pulse {
        0%, 100% {
            opacity: 1;
        }
        50% {
            opacity: 0.7;
        }
    }
    
    @keyframes bounce {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-5px);
        }
    }
    
    @keyframes glow {
        0%, 100% {
            box-shadow: 0 0 5px rgba(198, 40, 40, 0.3);
        }
        50% {
            box-shadow: 0 0 15px rgba(198, 40, 40, 0.6);
        }
    }
    
    @keyframes slideInRight {
        from {
            opacity: 0;
            transform: translateX(20px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes scaleIn {
        from {
            opacity: 0;
            transform: scale(0.95);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    @keyframes rotateIn {
        from {
            opacity: 0;
            transform: rotate(-5deg);
        }
        to {
            opacity: 1;
            transform: rotate(0);
        }
    }
    
    /* ===== SCROLLBAR STYLES ===== */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f0f0f0;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #c62828 0%, #8e0000 100%);
        border-radius: 10px;
        transition: all 0.3s ease;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #8e0000 0%, #5a0000 100%);
        box-shadow: 0 0 8px rgba(198, 40, 40, 0.3);
    }
    
    /* ===== CUSTOM UTILITY CLASSES ===== */
    .highlight-text {
        color: #c62828;
        font-weight: 600;
    }
    
    .badge {
        display: inline-block;
        padding: 6px 12px;
        border-radius: 20px;
        font-size: 0.85em;
        font-weight: 600;
        background: linear-gradient(135deg, #e53935 0%, #b71c1c 100%);
        color: white;
        box-shadow: 0 2px 8px rgba(198, 40, 40, 0.2);
    }
    
    .badge-success {
        background: linear-gradient(135deg, #4caf50 0%, #2e7d32 100%);
        box-shadow: 0 2px 8px rgba(76, 175, 80, 0.2);
    }
    
    .badge-warning {
        background: linear-gradient(135deg, #ff9800 0%, #e65100 100%);
        box-shadow: 0 2px 8px rgba(255, 152, 0, 0.2);
    }
    
    .badge-info {
        background: linear-gradient(135deg, #03a9f4 0%, #01579b 100%);
        box-shadow: 0 2px 8px rgba(3, 169, 244, 0.2);
    }
    
    .card-container {
        background: linear-gradient(135deg, #2a2a2a 0%, #1f1f1f 100%);
        border: 1.5px solid #404040;
        border-radius: 15px;
        padding: 25px;
        margin: 20px 0;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.3);
        transition: all 0.3s ease;
    }
    
    .card-container:hover {
        box-shadow: 0 8px 24px rgba(198, 40, 40, 0.2);
        border-color: #c62828;
    }
    
    .grid-container {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 20px;
        margin: 20px 0;
    }
    
    .grid-item {
        background: linear-gradient(135deg, #2a2a2a 0%, #1f1f1f 100%);
        border: 1.5px solid #404040;
        border-radius: 12px;
        padding: 20px;
        transition: all 0.3s ease;
    }
    
    .grid-item:hover {
        transform: translateY(-5px);
        box-shadow: 0 8px 20px rgba(198, 40, 40, 0.2);
        border-color: #c62828;
    }
    
    /* ===== FORM STYLING ===== */
    .form-group {
        margin-bottom: 20px;
    }
    
    .form-label {
        display: block;
        color: #ffffff;
        font-weight: 600;
        margin-bottom: 8px;
        font-size: 0.95em;
    }
    
    .form-help {
        color: #b0b0b0;
        font-size: 0.85em;
        margin-top: 4px;
    }
    
    /* ===== TABLE STYLING ===== */
    table {
        width: 100%;
        border-collapse: collapse;
        background-color: #2a2a2a;
    }
    
    table thead {
        background: linear-gradient(135deg, #3a3a3a 0%, #2a2a2a 100%);
        color: #ffffff;
        font-weight: 700;
    }
    
    table th {
        padding: 14px;
        text-align: left;
        border-bottom: 2px solid #404040;
    }
    
    table td {
        padding: 12px 14px;
        border-bottom: 1px solid #3a3a3a;
        color: #e0e0e0;
    }
    
    table tbody tr:hover {
        background-color: #3a3a3a;
    }
    
    /* ===== CHART STYLING ===== */
    .plotly-graph-div {
        border-radius: 12px;
        box-shadow: 0 2px 12px rgba(0, 0, 0, 0.3);
        background-color: #2a2a2a;
    }
    
    /* ===== SPACING UTILITIES ===== */
    .mt-1 { margin-top: 8px; }
    .mt-2 { margin-top: 16px; }
    .mt-3 { margin-top: 24px; }
    .mt-4 { margin-top: 32px; }
    .mt-5 { margin-top: 40px; }
    
    .mb-1 { margin-bottom: 8px; }
    .mb-2 { margin-bottom: 16px; }
    .mb-3 { margin-bottom: 24px; }
    .mb-4 { margin-bottom: 32px; }
    .mb-5 { margin-bottom: 40px; }
    
    .p-1 { padding: 8px; }
    .p-2 { padding: 16px; }
    .p-3 { padding: 24px; }
    .p-4 { padding: 32px; }
    .p-5 { padding: 40px; }
    
    .rounded { border-radius: 8px; }
    .rounded-lg { border-radius: 12px; }
    .rounded-xl { border-radius: 16px; }
    .rounded-full { border-radius: 9999px; }
    
    .shadow-sm { box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05); }
    .shadow { box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1); }
    .shadow-lg { box-shadow: 0 8px 16px rgba(0, 0, 0, 0.15); }
    .shadow-xl { box-shadow: 0 12px 24px rgba(0, 0, 0, 0.2); }
    
    .flex { display: flex; }
    .flex-col { flex-direction: column; }
    .flex-center { justify-content: center; align-items: center; }
    .flex-between { justify-content: space-between; align-items: center; }
    
    .gap-1 { gap: 8px; }
    .gap-2 { gap: 16px; }
    .gap-3 { gap: 24px; }
    .gap-4 { gap: 32px; }
    
    .border { border: 1px solid #404040; }
    .border-t { border-top: 1px solid #404040; }
    .border-b { border-bottom: 1px solid #404040; }
    .border-l { border-left: 1px solid #404040; }
    .border-r { border-right: 1px solid #404040; }
    
    .border-red { border-color: #c62828; }
    .border-green { border-color: #4caf50; }
    .border-blue { border-color: #03a9f4; }
    
    .bg-light { background-color: #2a2a2a; }
    .bg-white { background-color: #1a1a1a; }
    .bg-gray { background-color: #1f1f1f; }
    
    /* ===== TEXT UTILITIES ===== */
    .text-center { text-align: center; }
    .text-right { text-align: right; }
    .text-left { text-align: left; }
    .text-muted { color: #b0b0b0; }
    .text-danger { color: #ff6b6b; }
    .text-success { color: #51cf66; }
    .text-warning { color: #ffa94d; }
    .text-info { color: #74c0fc; }
    
    /* ===== ADVANCED STYLING ===== */
    .gradient-text {
        background: linear-gradient(135deg, #c62828 0%, #8e0000 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
    }
    
    .glass-effect {
        background: rgba(255, 255, 255, 0.7);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.2);
        border-radius: 12px;
    }
    
    .shadow-inset {
        box-shadow: inset 0 2px 4px rgba(0, 0, 0, 0.06);
    }
    
    .transition-all {
        transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    
    .hover-lift:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(0, 0, 0, 0.15);
    }
    
    .hover-glow:hover {
        box-shadow: 0 0 20px rgba(198, 40, 40, 0.4);
    }
    
    /* ===== RESPONSIVE DESIGN ===== */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2em;
        }
        
        .section-header {
            font-size: 1.4em;
        }
        
        .stButton > button,
        .stDownloadButton > button {
            width: 100%;
            padding: 12px 20px;
            font-size: 0.9em;
        }
        
        .metric-card {
            padding: 18px;
        }
        
        .stSidebar .stRadio > div {
            padding: 16px 12px;
            gap: 8px;
        }
        
        .grid-container {
            grid-template-columns: 1fr;
        }
    }
    
    /* ===== PRINT STYLING ===== */
    @media print {
        .no-print {
            display: none;
        }
        
        body {
            background-color: white;
            color: black;
        }
        
        .stButton > button {
            display: none;
        }
    }
    
    /* ===== DARK MODE SUPPORT (FUTURE) ===== */
    @media (prefers-color-scheme: dark) {
        html, body, .main, .stApp {
            background-color: #1a1a1a;
            color: #e0e0e0;
        }
        
        h1, h2, h3, h4, h5, h6 {
            color: #ffffff;
        }
        
        .metric-card {
            background: linear-gradient(135deg, #2a2a2a 0%, #1f1f1f 100%);
            border-color: #3a3a3a;
        }
    }
    </style>
"""

# ============================================================================
# LIGHT THEME COLOR PALETTE
# ============================================================================

COLORS = {
    'background': '#f8f9fa',
    'surface': '#ffffff',
    'surface_light': '#f5f5f7',
    'primary': '#c62828',
    'primary_dark': '#8e0000',
    'success': '#4caf50',
    'warning': '#ff9800',
    'error': '#f44336',
    'info': '#03a9f4',
    'text_primary': '#0d0d0d',
    'text_secondary': '#2a2a2a',
    'text_tertiary': '#555555',
    'border': '#e0e0e0',
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_metric_style(value, label):
    """Generate styled metric HTML for dark theme"""
    return f"""
    <div style="
        background: linear-gradient(145deg, #1e1e1e, #2a2a2a);
        padding: 30px 25px;
        border-radius: 12px;
        border: 1px solid #444;
        text-align: center;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.5);
        transition: all 0.3s ease;
    ">
        <div style="font-size: 2.8rem; font-weight: 800; color: #FF4B4B; margin-bottom: 12px;">
            {value}
        </div>
        <div style="font-size: 0.95em; color: #FFFFFF; font-weight: 600;">
            {label}
        </div>
    </div>
    """

def get_status_badge(status, text):
    """Generate styled status badge for dark theme"""
    colors = {
        'success': ('#4caf50', '#1b5e20'),
        'warning': ('#ff9800', '#e65100'),
        'error': ('#f44336', '#b71c1c'),
        'info': ('#03a9f4', '#01579b'),
        'disabled': ('#808080', '#424242'),
    }
    
    color, bg = colors.get(status, colors['info'])
    
    return f"""
    <div style="
        background-color: {bg};
        color: {color};
        padding: 10px 16px;
        border-radius: 8px;
        border-left: 4px solid {color};
        font-weight: 600;
        font-size: 0.9em;
        display: block;
        width: 100%;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
        text-align: left;
    ">
        {text}
    </div>
    """

def get_unified_workflow_status(workflow_status, error_message=None):
    """Generate unified workflow status with all 5 steps in one frame"""
    
    # Define all workflow steps
    steps = [
        {
            'name': 'Upload Data',
            'icon': '📤',
            'status': 'waiting_data',
            'description': 'Upload CSV file'
        },
        {
            'name': 'Preprocessing',
            'icon': '⚙️',
            'status': 'processing',
            'description': 'Clean & process data'
        },
        {
            'name': 'Visualisasi',
            'icon': '📊',
            'status': 'processed',
            'description': 'Analyze & visualize'
        },
        {
            'name': 'Training',
            'icon': '🤖',
            'status': 'training',
            'description': 'Train ML models'
        },
        {
            'name': 'Prediksi',
            'icon': '🔮',
            'status': 'completed',
            'description': 'Make predictions'
        }
    ]
    
    # Determine step status
    status_order = ['waiting_data', 'data_ready', 'processing', 'processed', 'clustering', 'training', 'predicting', 'completed', 'error']
    current_index = status_order.index(workflow_status) if workflow_status in status_order else 0
    
    # Build HTML for all steps
    steps_html = ""
    for i, step in enumerate(steps):
        if i < current_index:
            # Completed step
            step_html = f"""
            <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 12px;'>
                <div style='
                    width: 40px;
                    height: 40px;
                    border-radius: 50%;
                    background-color: #4caf50;
                    color: #FFFFFF;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 1.2em;
                    font-weight: 700;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);
                '>✓</div>
                <div>
                    <div style='font-weight: 600; color: #4caf50;'>{step['name']}</div>
                    <div style='font-size: 0.85em; color: #a0a0a0;'>{step['description']}</div>
                </div>
            </div>
            """
        elif i == current_index:
            # Current step (active) - using transform instead of animation
            step_html = f"""
            <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 12px;'>
                <div class='workflow-spinner' style='
                    width: 40px;
                    height: 40px;
                    border-radius: 50%;
                    background-color: #03a9f4;
                    color: #FFFFFF;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 1.2em;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);
                '>⟳</div>
                <div>
                    <div style='font-weight: 600; color: #03a9f4;'>{step['name']}</div>
                    <div style='font-size: 0.85em; color: #a0a0a0;'>{step['description']}</div>
                </div>
            </div>
            """
        else:
            # Upcoming step (disabled)
            step_html = f"""
            <div style='display: flex; align-items: center; gap: 10px; margin-bottom: 12px; opacity: 0.5;'>
                <div style='
                    width: 40px;
                    height: 40px;
                    border-radius: 50%;
                    background-color: #424242;
                    color: #808080;
                    display: flex;
                    align-items: center;
                    justify-content: center;
                    font-size: 1.2em;
                    font-weight: 700;
                    box-shadow: 0 2px 4px rgba(0,0,0,0.3);
                '>{i+1}</div>
                <div>
                    <div style='font-weight: 600; color: #808080;'>{step['name']}</div>
                    <div style='font-size: 0.85em; color: #606060;'>{step['description']}</div>
                </div>
            </div>
            """
        
        steps_html += step_html
    
    # Add error message if exists
    error_section = ""
    if workflow_status == 'error' and error_message:
        error_section = f"""
        <div style='
            background-color: #b71c1c;
            color: #ffcdd2;
            padding: 12px;
            border-radius: 6px;
            margin-top: 15px;
            border-left: 4px solid #f44336;
            font-size: 0.9em;
        '>
            <strong>⚠️ Error:</strong> {error_message}
        </div>
        """
    
    return f"""
    <style>
        @keyframes workflow-spin {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}
        .workflow-spinner {{
            animation: workflow-spin 1s linear infinite !important;
            display: inline-flex !important;
        }}
        .workflow-container {{
            background-color: #262730;
            border: 1px solid #444;
            border-radius: 8px;
            padding: 15px;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
        }}
    </style>
    <div class='workflow-container'>
        {steps_html}
        {error_section}
    </div>
    """

def get_dynamic_workflow_status(workflow_status, error_message=None):
    """Generate dynamic workflow status based on current state"""
    
    status_config = {
        'waiting_data': {
            'icon': '⊙',
            'text': 'Menunggu Data',
            'color': '#ff9800',
            'bg': '#e65100',
            'description': 'Upload CSV untuk memulai'
        },
        'data_ready': {
            'icon': '✓',
            'text': 'Data Siap Diproses',
            'color': '#4caf50',
            'bg': '#1b5e20',
            'description': 'Klik PROSES DATA untuk melanjutkan'
        },
        'processing': {
            'icon': '⟳',
            'text': 'Sedang Memproses',
            'color': '#03a9f4',
            'bg': '#01579b',
            'description': 'Membersihkan dan memproses data...'
        },
        'processed': {
            'icon': '✓',
            'text': 'Data Terproses',
            'color': '#4caf50',
            'bg': '#1b5e20',
            'description': 'Siap untuk visualisasi dan training'
        },
        'clustering': {
            'icon': '⟳',
            'text': 'K-Means Clustering',
            'color': '#03a9f4',
            'bg': '#01579b',
            'description': 'Mengelompokkan siswa...'
        },
        'training': {
            'icon': '⟳',
            'text': 'Training Model',
            'color': '#03a9f4',
            'bg': '#01579b',
            'description': 'Melatih model machine learning...'
        },
        'predicting': {
            'icon': '⟳',
            'text': 'Melakukan Prediksi',
            'color': '#03a9f4',
            'bg': '#01579b',
            'description': 'Memproses prediksi...'
        },
        'completed': {
            'icon': '✓',
            'text': 'Selesai',
            'color': '#4caf50',
            'bg': '#1b5e20',
            'description': 'Semua proses selesai. Siap untuk data baru'
        },
        'error': {
            'icon': '✕',
            'text': 'Error',
            'color': '#f44336',
            'bg': '#b71c1c',
            'description': error_message or 'Terjadi kesalahan. Silakan coba lagi'
        }
    }
    
    config = status_config.get(workflow_status, status_config['waiting_data'])
    color = config['color']
    bg = config['bg']
    icon = config['icon']
    text = config['text']
    description = config['description']
    
    return f"""
    <div style="
        background-color: {bg};
        color: {color};
        padding: 15px 16px;
        border-radius: 8px;
        border-left: 4px solid {color};
        font-weight: 600;
        font-size: 1em;
        display: block;
        width: 100%;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.3);
        text-align: left;
        margin-bottom: 10px;
    ">
        <div style="display: flex; align-items: center; gap: 10px;">
            <span style="font-size: 1.3em;">{icon}</span>
            <div>
                <div style="font-weight: 700; font-size: 1em;">{text}</div>
                <div style="font-size: 0.85em; opacity: 0.9; margin-top: 3px;">{description}</div>
            </div>
        </div>
    </div>
    """

def get_workflow_notification(workflow_status, error_message=None):
    """Generate workflow status notification"""
    
    status_config = {
        'waiting_data': {
            'icon': '⊙',
            'text': 'Menunggu Data',
            'color': '#ff9800',
            'bg': '#e65100',
        },
        'data_ready': {
            'icon': '✓',
            'text': 'Data Siap Diproses',
            'color': '#4caf50',
            'bg': '#1b5e20',
        },
        'processing': {
            'icon': '⟳',
            'text': 'Sedang Memproses',
            'color': '#03a9f4',
            'bg': '#01579b',
        },
        'processed': {
            'icon': '✓',
            'text': 'Data Terproses',
            'color': '#4caf50',
            'bg': '#1b5e20',
        },
        'clustering': {
            'icon': '⟳',
            'text': 'K-Means Clustering',
            'color': '#03a9f4',
            'bg': '#01579b',
        },
        'training': {
            'icon': '⟳',
            'text': 'Training Model',
            'color': '#03a9f4',
            'bg': '#01579b',
        },
        'predicting': {
            'icon': '⟳',
            'text': 'Melakukan Prediksi',
            'color': '#03a9f4',
            'bg': '#01579b',
        },
        'completed': {
            'icon': '✓',
            'text': 'Selesai',
            'color': '#4caf50',
            'bg': '#1b5e20',
        },
        'error': {
            'icon': '✕',
            'text': 'Error',
            'color': '#f44336',
            'bg': '#b71c1c',
        }
    }
    
    config = status_config.get(workflow_status, status_config['waiting_data'])
    color = config['color']
    bg = config['bg']
    icon = config['icon']
    text = config['text']
    
    error_info = f"<br><small>{error_message}</small>" if error_message and workflow_status == 'error' else ""
    
    return f"""
    <div style='
        background-color: {bg};
        color: {color};
        padding: 12px 16px;
        border-radius: 6px;
        border-left: 4px solid {color};
        font-weight: 600;
        font-size: 0.95em;
        display: block;
        width: 100%;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
        text-align: left;
        margin-bottom: 10px;
    '>
        <span style='font-size: 1.1em; margin-right: 8px;'>{icon}</span>{text}{error_info}
    </div>
    """

def get_section_divider():
    """Generate styled section divider for light theme"""
    return """
    <div style="
        height: 2px;
        background: linear-gradient(90deg, transparent, #c62828, transparent);
        margin: 30px 0 50px 0;
        border-radius: 1px;
    "></div>
    """
