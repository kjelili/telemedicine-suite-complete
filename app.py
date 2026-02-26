"""
Comprehensive Telemedicine and Remote Monitoring Suite
Main Streamlit Application
"""

import streamlit as st
import json
import os
from datetime import datetime, timedelta
import hashlib

# Page configuration
st.set_page_config(
    page_title="Telemedicine Suite",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern CSS styling with vibrant colors and improved UX
st.markdown("""
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* Design tokens (used across ALL pages) */
    :root {
        --bg0: #0b1220;
        --bg1: #0f172a;
        --surface: rgba(255, 255, 255, 0.85);
        --surface2: rgba(255, 255, 255, 0.72);
        --border: rgba(15, 23, 42, 0.10);

        --text: #0f172a;
        --muted: #475569;
        --muted2: #64748b;

        /* Brand (smart/sharp) */
        --p1: #2563eb;   /* blue */
        --p2: #7c3aed;   /* violet */
        --p3: #06b6d4;   /* cyan */
        --p4: #22c55e;   /* green */

        --shadow: 0 14px 40px rgba(2, 6, 23, 0.12);
        --shadow2: 0 20px 55px rgba(2, 6, 23, 0.18);
        --r12: 12px;
        --r16: 16px;
        --r20: 20px;
    }
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }

    /* App background (subtle, colorful, readable) */
    .stApp {
        background:
          radial-gradient(1200px 600px at 10% 0%, rgba(37, 99, 235, 0.14), transparent 60%),
          radial-gradient(900px 500px at 90% 10%, rgba(124, 58, 237, 0.14), transparent 60%),
          radial-gradient(900px 500px at 40% 95%, rgba(6, 182, 212, 0.10), transparent 60%),
          linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
    }

    /* Content container polish */
    .main .block-container {
        max-width: 1250px;
        padding-top: 2.5rem;
        padding-bottom: 3rem;
    }
    
    /* Main Header with Gradient */
    .main-header {
        font-size: 3rem;
        font-weight: 800;
        background: linear-gradient(135deg, var(--p1) 0%, var(--p2) 55%, var(--p3) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        padding: 1.5rem 0;
        margin-bottom: 2rem;
        letter-spacing: -0.02em;
    }
    
    /* Login Card Styling */
    .login-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 3rem;
        border-radius: 20px;
        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.3);
        color: white;
        margin: 2rem 0;
    }
    
    .login-card h2 {
        color: white;
        margin-bottom: 1.5rem;
        font-weight: 700;
    }
    
    /* Metric Cards with Gradient Backgrounds */
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(102, 126, 234, 0.3);
    }
    
    /* Button Styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, var(--p1) 0%, var(--p2) 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 1.5rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 8px 22px rgba(37, 99, 235, 0.18);
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 28px rgba(124, 58, 237, 0.22);
        background: linear-gradient(135deg, var(--p2) 0%, var(--p1) 100%);
    }
    
    /* Sidebar Styling (do NOT mess with width/position — that breaks the native toggle) */
    section[data-testid="stSidebar"],
    div[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0b1220 0%, #0f172a 35%, rgba(37, 99, 235, 0.45) 70%, rgba(124, 58, 237, 0.55) 100%) !important;
    }
    
    /* Sidebar content - ensure it's visible */
    section[data-testid="stSidebar"] > div,
    div[data-testid="stSidebar"] > div {
        background: transparent !important;
    }
    
    /* Sidebar header - BOLD white text */
    section[data-testid="stSidebar"] h1,
    div[data-testid="stSidebar"] h1 {
        color: white !important;
        font-weight: 800 !important;
        text-shadow: 0 3px 15px rgba(0, 0, 0, 0.5) !important;
        background: none !important;
        -webkit-text-fill-color: white !important;
    }
    
    /* Sidebar buttons - GLASSMORPHISM with white text */
    section[data-testid="stSidebar"] .stButton>button,
    div[data-testid="stSidebar"] .stButton>button {
        background: rgba(255, 255, 255, 0.18) !important;
        backdrop-filter: blur(15px) !important;
        -webkit-backdrop-filter: blur(15px) !important;
        color: white !important;
        border: 1px solid rgba(255, 255, 255, 0.28) !important;
        margin-bottom: 0.75rem !important;
        font-weight: 600 !important;
        border-radius: 12px !important;
        box-shadow: 0 10px 28px rgba(2, 6, 23, 0.28) !important;
        transition: all 0.3s ease !important;
    }
    
    section[data-testid="stSidebar"] .stButton>button:hover,
    div[data-testid="stSidebar"] .stButton>button:hover {
        background: rgba(255, 255, 255, 0.26) !important;
        transform: translateX(8px) !important;
        box-shadow: 0 12px 34px rgba(2, 6, 23, 0.34) !important;
        border-color: rgba(255, 255, 255, 0.38) !important;
    }
    
    /* Sidebar text - ALL white for maximum contrast */
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] div,
    section[data-testid="stSidebar"] span,
    div[data-testid="stSidebar"] p,
    div[data-testid="stSidebar"] div,
    div[data-testid="stSidebar"] span {
        color: white !important;
    }
    
    /* Sidebar info boxes - glassmorphism */
    section[data-testid="stSidebar"] .stSuccess,
    section[data-testid="stSidebar"] .stInfo,
    div[data-testid="stSidebar"] .stSuccess,
    div[data-testid="stSidebar"] .stInfo {
        background: rgba(255, 255, 255, 0.2) !important;
        backdrop-filter: blur(15px) !important;
        border: 2px solid rgba(255, 255, 255, 0.4) !important;
        border-left: 4px solid white !important;
        color: white !important;
        border-radius: 12px !important;
    }
    
    /* Success/Info Boxes */
    .stSuccess {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        border-radius: 12px;
        padding: 1rem;
        border-left: 4px solid #00d4aa;
    }
    
    .stInfo {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        border-radius: 12px;
        padding: 1rem;
        border-left: 4px solid #667eea;
    }
    
    /* Form Inputs */
    .stTextInput>div>div>input,
    .stSelectbox>div>div>select {
        border-radius: 12px;
        border: 1px solid rgba(15, 23, 42, 0.12);
        transition: all 0.3s ease;
        background: rgba(255, 255, 255, 0.9);
    }
    
    .stTextInput>div>div>input:focus,
    .stSelectbox>div>div>select:focus {
        border-color: rgba(37, 99, 235, 0.55);
        box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.14);
    }
    
    /* Tabs Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 14px 14px 0 0;
        padding: 12px 24px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--p1) 0%, var(--p2) 100%);
        color: white;
    }
    
    /* Divider Styling */
    hr {
        border: none;
        height: 2px;
        background: linear-gradient(90deg, transparent, #667eea, transparent);
        margin: 1.5rem 0;
    }
    
    /* Card Container */
    .module-card {
        background: rgba(255, 255, 255, 0.92);
        padding: 2rem;
        border-radius: 18px;
        box-shadow: var(--shadow);
        margin: 1.5rem 0;
        border: 1px solid var(--border);
        transition: all 0.3s ease;
    }
    
    .module-card:hover {
        box-shadow: var(--shadow2);
        transform: translateY(-3px);
    }
    
    /* Metric Styling */
    [data-testid="stMetricValue"] {
        font-size: 2rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--p1) 0%, var(--p2) 60%, var(--p3) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    [data-testid="stMetricLabel"] {
        font-weight: 600;
        color: #4a5568;
    }
    
    /* Title Styling */
    h1 {
        background: linear-gradient(135deg, var(--p1) 0%, var(--p2) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 800;
    }
    
    h2, h3 {
        color: #2d3748;
        font-weight: 700;
    }
    
    /* Scrollbar Styling */
    ::-webkit-scrollbar {
        width: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Animation for page load */
    @keyframes fadeIn {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .main .block-container {
        animation: fadeIn 0.5s ease-in;
    }
    
    /* Expander Styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
        border-radius: 10px;
        font-weight: 600;
    }
    
    /* Error Messages */
    .stAlert {
        border-radius: 12px;
        border-left: 4px solid #e53e3e;
    }
    
    /* Hide Streamlit branding (keep header visible — it contains the sidebar toggle) */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}

    /* Keep the header/toggle readable (don’t hide it) */
    [data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0.8);
        backdrop-filter: blur(10px);
    }
    
    /* Additional polish */
    .stMarkdown {
        line-height: 1.6;
    }
    
    /* Form containers */
    .element-container {
        margin-bottom: 1rem;
    }
    
    /* Better spacing */
    .main .block-container {
        padding-top: 3rem;
        padding-bottom: 3rem;
    }
    
    /* Sidebar markdown - ALL white text */
    section[data-testid="stSidebar"] .stMarkdown,
    div[data-testid="stSidebar"] .stMarkdown {
        color: white !important;
    }
    
    section[data-testid="stSidebar"] .stMarkdown p,
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3,
    section[data-testid="stSidebar"] .stMarkdown div,
    div[data-testid="stSidebar"] .stMarkdown p,
    div[data-testid="stSidebar"] .stMarkdown h1,
    div[data-testid="stSidebar"] .stMarkdown h2,
    div[data-testid="stSidebar"] .stMarkdown h3,
    div[data-testid="stSidebar"] .stMarkdown div {
        color: white !important;
    }
    
    /* Beautiful sidebar scrollbar */
    section[data-testid="stSidebar"] ::-webkit-scrollbar,
    div[data-testid="stSidebar"] ::-webkit-scrollbar {
        width: 10px;
    }
    
    section[data-testid="stSidebar"] ::-webkit-scrollbar-track,
    div[data-testid="stSidebar"] ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.1);
        border-radius: 10px;
    }
    
    section[data-testid="stSidebar"] ::-webkit-scrollbar-thumb,
    div[data-testid="stSidebar"] ::-webkit-scrollbar-thumb {
        background: rgba(255, 255, 255, 0.4);
        border-radius: 10px;
    }
    
    section[data-testid="stSidebar"] ::-webkit-scrollbar-thumb:hover,
    div[data-testid="stSidebar"] ::-webkit-scrollbar-thumb:hover {
        background: rgba(255, 255, 255, 0.6);
    }
    
    /* Status indicators */
    .status-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
    }
    
    .status-success {
        background: linear-gradient(135deg, #84fab0 0%, #8fd3f4 100%);
        color: #065f46;
    }
    
    .status-warning {
        background: linear-gradient(135deg, #fbc2eb 0%, #a6c1ee 100%);
        color: #92400e;
    }
    
    .status-info {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        color: #1e40af;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False
if 'user_role' not in st.session_state:
    st.session_state.user_role = None
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'current_page' not in st.session_state:
    st.session_state.current_page = 'Home'

# Data storage directory
# Support for Streamlit Cloud and local deployment
DATA_DIR = "data"
os.makedirs(DATA_DIR, exist_ok=True)

# Ensure data directory is writable (important for Streamlit Cloud)
try:
    test_file = os.path.join(DATA_DIR, ".test")
    with open(test_file, 'w') as f:
        f.write("test")
    os.remove(test_file)
except (IOError, OSError):
    st.warning("⚠️ Data directory may not be writable. Some features may not work correctly.")

@st.cache_data(ttl=60)  # Cache for 60 seconds to improve performance
def load_data(filename):
    """Load data from JSON file"""
    filepath = os.path.join(DATA_DIR, filename)
    try:
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        st.error(f"Error loading {filename}: {str(e)}")
        return []
    return []

def save_data(filename, data):
    """Save data to JSON file"""
    filepath = os.path.join(DATA_DIR, filename)
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        # Clear cache for this file to ensure fresh data on next load
        load_data.clear()
    except IOError as e:
        st.error(f"Error saving {filename}: {str(e)}")
        raise

def hash_password(password):
    """Hash password for storage"""
    return hashlib.sha256(password.encode()).hexdigest()

def init_default_data():
    """Initialize default data if files don't exist"""
    try:
        # Default admin user
        users_file = os.path.join(DATA_DIR, "users.json")
        if not os.path.exists(users_file):
            default_users = [{
                "id": "admin1",
                "username": "admin",
                "password": hash_password("admin123"),
                "role": "admin",
                "name": "System Administrator",
                "email": "admin@telemedicine.com"
            }]
            save_data("users.json", default_users)
        
        # Initialize other data files
        for filename in ["patients.json", "appointments.json", "messages.json", 
                         "vitals.json", "reports.json"]:
            filepath = os.path.join(DATA_DIR, filename)
            if not os.path.exists(filepath):
                save_data(filename, [])
    except Exception as e:
        # Log error but don't crash the app
        st.error(f"Error initializing default data: {str(e)}")

# Initialize default data
init_default_data()

def authenticate(username, password):
    """Authenticate user"""
    users = load_data("users.json")
    hashed_password = hash_password(password)
    
    for user in users:
        if user["username"] == username and user["password"] == hashed_password:
            return user
    return None

def login_page():
    """Login page with modern design"""
    # Main header with gradient
    st.markdown("""
        <div style="text-align: center; padding: 2rem 0;">
            <h1 style="font-size: 4rem; margin-bottom: 0.5rem;">🏥</h1>
            <div class="main-header">Telemedicine Suite</div>
            <p style="font-size: 1.2rem; color: #718096; margin-top: 1rem;">
                Comprehensive Healthcare Management Platform
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        # Login card with gradient background
        st.markdown("""
            <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        padding: 2.5rem; border-radius: 20px; 
                        box-shadow: 0 20px 60px rgba(102, 126, 234, 0.3); 
                        margin: 2rem 0;">
        """, unsafe_allow_html=True)
        
        with st.form("login_form"):
            st.markdown("""
                <h2 style="color: white; text-align: center; margin-bottom: 2rem; font-weight: 700;">
                    Welcome Back
                </h2>
            """, unsafe_allow_html=True)
            
            username = st.text_input("👤 Username", placeholder="Enter your username")
            password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
            
            submit = st.form_submit_button("🚀 Login", use_container_width=True)
            
            if submit:
                user = authenticate(username, password)
                if user:
                    st.session_state.authenticated = True
                    st.session_state.user_role = user["role"]
                    st.session_state.user_id = user["id"]
                    st.session_state.user_name = user.get("name", username)
                    st.rerun()
                else:
                    st.error("❌ Invalid username or password")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Demo credentials card
        st.markdown("""
            <div style="background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%); 
                        padding: 1.5rem; border-radius: 15px; 
                        margin-top: 1.5rem; border-left: 4px solid #667eea;">
                <h4 style="color: #2d3748; margin-bottom: 0.5rem;">📋 Demo Credentials</h4>
                <p style="color: #4a5568; margin: 0;">
                    <strong>Admin:</strong> username: <code>admin</code>, password: <code>admin123</code>
                </p>
            </div>
        """, unsafe_allow_html=True)

def home_page():
    """Home/Dashboard page with modern design"""
    # Welcome header with gradient
    st.markdown(f"""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 15px; 
                    margin-bottom: 2rem; color: white; text-align: center;">
            <h1 style="color: white; margin: 0; font-size: 2.5rem; font-weight: 800;">
                👋 Welcome, {st.session_state.user_name}!
            </h1>
            <p style="color: rgba(255, 255, 255, 0.9); margin-top: 0.5rem; font-size: 1.1rem;">
                {st.session_state.user_role.title()} Dashboard
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Role-based dashboard
    if st.session_state.user_role == "admin":
        st.markdown("### 📊 Admin Dashboard Overview")
        
        # Statistics with colorful cards
        col1, col2, col3, col4 = st.columns(4)
        
        patients = load_data("patients.json")
        appointments = load_data("appointments.json")
        messages = load_data("messages.json")
        vitals = load_data("vitals.json")
        
        # Color gradients for each metric
        metric_colors = [
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)",
            "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"
        ]
        
        metrics_data = [
            ("👥 Total Patients", len(patients), metric_colors[0]),
            ("📅 Upcoming Appointments", len([a for a in appointments if a.get("status") == "scheduled"]), metric_colors[1]),
            ("💬 Unread Messages", len([m for m in messages if not m.get("read", False)]), metric_colors[2]),
            ("📈 Vital Records", len(vitals), metric_colors[3])
        ]
        
        for idx, (col, (label, value, color)) in enumerate(zip([col1, col2, col3, col4], metrics_data)):
            with col:
                st.markdown(f"""
                    <div style="background: {color}; 
                                padding: 1.5rem; border-radius: 15px; 
                                color: white; text-align: center;
                                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
                                transition: transform 0.3s ease;">
                        <div style="font-size: 2.5rem; font-weight: 800; margin-bottom: 0.5rem;">
                            {value}
                        </div>
                        <div style="font-size: 0.9rem; opacity: 0.9;">
                            {label}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        # Quick actions with icons
        st.markdown("### ⚡ Quick Actions")
        col1, col2, col3, col4 = st.columns(4)
        
        quick_actions = [
            ("👥 Manage Users", "Admin Dashboard", "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"),
            ("📊 View Reports", "Reporting & Analytics", "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"),
            ("⚙️ System Settings", "Admin Dashboard", "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"),
            ("💬 View Messages", "Secure Messaging", "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)")
        ]
        
        for idx, (col, (label, page, color)) in enumerate(zip([col1, col2, col3, col4], quick_actions)):
            with col:
                if st.button(label, use_container_width=True, key=f"admin_action_{idx}"):
                    st.session_state.current_page = page
                    st.rerun()
    
    elif st.session_state.user_role in ["patient", "doctor"]:  # Patient or Doctor role
        role_title = "Patient Portal" if st.session_state.user_role == "patient" else "Doctor Portal"
        role_icon = "👤" if st.session_state.user_role == "patient" else "👨‍⚕️"
        
        st.markdown(f"### {role_icon} {role_title}")
        
        # Patient/Doctor statistics
        col1, col2, col3 = st.columns(3)
        
        appointments_data = load_data("appointments.json")
        vitals_data = load_data("vitals.json")
        messages_data = load_data("messages.json")
        
        if st.session_state.user_role == "patient":
            patient_appointments = [a for a in appointments_data 
                                   if a.get("patient_id") == st.session_state.user_id]
            patient_vitals = [v for v in vitals_data 
                             if v.get("patient_id") == st.session_state.user_id]
            patient_messages = [m for m in messages_data 
                               if m.get("recipient_id") == st.session_state.user_id]
        else:  # doctor
            patient_appointments = [a for a in appointments_data 
                                   if a.get("doctor_id") == st.session_state.user_id]
            patient_vitals = vitals_data  # Doctors can see all vitals
            patient_messages = [m for m in messages_data 
                               if m.get("recipient_id") == st.session_state.user_id]
        
        # Colorful metric cards
        patient_metric_colors = [
            "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
            "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)",
            "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"
        ]
        
        patient_metrics = [
            ("📅 My Appointments", len(patient_appointments), patient_metric_colors[0]),
            ("📈 Vital Records", len(patient_vitals), patient_metric_colors[1]),
            ("💬 Unread Messages", len([m for m in patient_messages if not m.get("read", False)]), patient_metric_colors[2])
        ]
        
        for col, (label, value, color) in zip([col1, col2, col3], patient_metrics):
            with col:
                st.markdown(f"""
                    <div style="background: {color}; 
                                padding: 1.5rem; border-radius: 15px; 
                                color: white; text-align: center;
                                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);">
                        <div style="font-size: 2.5rem; font-weight: 800; margin-bottom: 0.5rem;">
                            {value}
                        </div>
                        <div style="font-size: 0.9rem; opacity: 0.9;">
                            {label}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        
        # Quick actions
        st.markdown("### ⚡ Quick Actions")
        col1, col2, col3 = st.columns(3)
        
        patient_actions = [
            ("📅 Book Appointment", "Virtual Consultation", "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"),
            ("📈 View Vitals", "Remote Monitoring", "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"),
            ("💬 Send Message", "Secure Messaging", "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)")
        ]
        
        for idx, (col, (label, page, color)) in enumerate(zip([col1, col2, col3], patient_actions)):
            with col:
                if st.button(label, use_container_width=True, key=f"patient_action_{idx}"):
                    st.session_state.current_page = page
                    st.rerun()

def main():
    """Main application"""
    # Sidebar navigation with modern styling
    with st.sidebar:
        # Sidebar header with DRAMATIC styling
        st.markdown("""
            <div style="text-align: center; padding: 2rem 0; margin-bottom: 2rem; 
                        background: rgba(255, 255, 255, 0.15); 
                        backdrop-filter: blur(20px);
                        border-radius: 15px;
                        border: 2px solid rgba(255, 255, 255, 0.3);
                        box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);">
                <div style="font-size: 4rem; margin-bottom: 0.5rem; filter: drop-shadow(0 4px 8px rgba(0, 0, 0, 0.3));">🏥</div>
                <h1 style="font-size: 2rem; color: white !important; font-weight: 900; margin: 0; 
                           text-shadow: 0 3px 15px rgba(0, 0, 0, 0.5); letter-spacing: -0.5px;">
                    Telemedicine Suite
                </h1>
            </div>
        """, unsafe_allow_html=True)
        
        if st.session_state.authenticated:
            # User info card with DRAMATIC glassmorphism
            st.markdown(f"""
                <div style="background: rgba(255, 255, 255, 0.3) !important; 
                            backdrop-filter: blur(20px) !important;
                            -webkit-backdrop-filter: blur(20px) !important;
                            padding: 1.75rem !important; 
                            border-radius: 18px !important; 
                            margin-bottom: 1.5rem !important; 
                            border: 3px solid rgba(255, 255, 255, 0.4) !important;
                            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2) !important;">
                    <div style="color: white !important; font-weight: 800 !important; 
                               margin-bottom: 0.75rem !important; 
                               font-size: 1.3rem !important; 
                               text-shadow: 0 3px 12px rgba(0, 0, 0, 0.4) !important;">
                        👤 {st.session_state.user_name}
                    </div>
                    <div style="color: rgba(255, 255, 255, 1) !important; 
                               font-size: 1rem !important; 
                               font-weight: 600 !important;
                               text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3) !important;">
                        {st.session_state.user_role.title()}
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Navigation buttons with modern styling
            nav_buttons = [
                ("🏠 Home", "Home"),
            ]
            
            # Role-specific navigation
            if st.session_state.user_role == "admin":
                nav_buttons.extend([
                    ("👥 Admin Dashboard", "Admin Dashboard"),
                    ("📊 Reporting & Analytics", "Reporting & Analytics"),
                ])
            
            # Common navigation
            nav_buttons.extend([
                ("💬 Secure Messaging", "Secure Messaging"),
                ("📹 Virtual Consultation", "Virtual Consultation"),
                ("📈 Remote Monitoring", "Remote Monitoring"),
            ])
            
            # Render navigation buttons (avoid CSS hacks that can break Streamlit)
            for icon_label, page in nav_buttons:
                is_active = st.session_state.current_page == page

                display_label = f"▶ {icon_label}" if is_active else icon_label
                if st.button(display_label, use_container_width=True, key=f"nav_{page}"):
                    st.session_state.current_page = page
                    st.rerun()
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Logout button
            if st.button("🚪 Logout", use_container_width=True, key="logout_btn"):
                st.session_state.authenticated = False
                st.session_state.user_role = None
                st.session_state.user_id = None
                st.session_state.current_page = "Home"
                st.rerun()
        else:
            st.markdown("""
                <div style="background: rgba(255, 255, 255, 0.3) !important; 
                            backdrop-filter: blur(20px) !important;
                            -webkit-backdrop-filter: blur(20px) !important;
                            padding: 1.75rem !important; 
                            border-radius: 18px !important; 
                            text-align: center !important; 
                            border: 3px solid rgba(255, 255, 255, 0.4) !important;
                            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.2) !important;">
                    <p style="margin: 0 !important; font-weight: 700 !important; 
                             color: white !important; 
                             font-size: 1.1rem !important;
                             text-shadow: 0 3px 12px rgba(0, 0, 0, 0.4) !important;">
                        Please login to access the system
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    # Main content area
    if not st.session_state.authenticated:
        login_page()
    else:
        # Route to appropriate page
        if st.session_state.current_page == "Home":
            home_page()
        elif st.session_state.current_page == "Admin Dashboard":
            from modules.admin_dashboard import admin_dashboard_page
            admin_dashboard_page()
        elif st.session_state.current_page == "Secure Messaging":
            from modules.secure_messaging import messaging_page
            messaging_page()
        elif st.session_state.current_page == "Virtual Consultation":
            from modules.virtual_consultation import consultation_page
            consultation_page()
        elif st.session_state.current_page == "Remote Monitoring":
            from modules.remote_monitoring import monitoring_page
            monitoring_page()
        elif st.session_state.current_page == "Reporting & Analytics":
            from modules.reporting_analytics import analytics_page
            analytics_page()
    
if __name__ == "__main__":
    main()
