import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json
import os
from datetime import datetime
import hashlib

# Get base directory of the app
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

st.set_page_config(
    page_title="SegmentPro - Customer Intelligence Platform",
    page_icon="🛍️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Persistent storage file for authentication
AUTH_FILE = ".streamlit/auth_session.json"

# Create .streamlit directory if it doesn't exist
os.makedirs(".streamlit", exist_ok=True)

# Function to save authentication session
def save_auth_session():
    """Save authentication state to file"""
    auth_data = {
        "authenticated": st.session_state.authenticated,
        "username": st.session_state.username
    }
    with open(AUTH_FILE, "w") as f:
        json.dump(auth_data, f)

# Function to load authentication session
def load_auth_session():
    """Load authentication state from file"""
    if os.path.exists(AUTH_FILE):
        try:
            with open(AUTH_FILE, "r") as f:
                auth_data = json.load(f)
                return auth_data.get("authenticated", False), auth_data.get("username", None)
        except:
            return False, None
    return False, None

# Function to clear authentication session
def clear_auth_session():
    """Clear authentication session file"""
    if os.path.exists(AUTH_FILE):
        os.remove(AUTH_FILE)

# Initialize session state
if 'authenticated' not in st.session_state:
    auth_state, username = load_auth_session()
    st.session_state.authenticated = auth_state
    st.session_state.username = username
if 'username' not in st.session_state:
    st.session_state.username = None
if 'users' not in st.session_state:
    st.session_state.users = {}
if 'show_signin' not in st.session_state:
    st.session_state.show_signin = False
if 'show_signup' not in st.session_state:
    st.session_state.show_signup = False

# Simple password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Authentication functions
def register_user(username, email, password):
    if username in st.session_state.users:
        return False, "Username already exists"
    st.session_state.users[username] = {
        "email": email,
        "password": hash_password(password)
    }
    return True, "Account created successfully!"

def login_user(username, password):
    if username not in st.session_state.users:
        return False, "Username not found"
    if st.session_state.users[username]["password"] != hash_password(password):
        return False, "Incorrect password"
    return True, "Login successful!"

# Professional CSS with animations
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        margin: 0;
        padding: 0;
        font-family: 'Poppins', sans-serif;
    }
    
    /* Navigation Bar Styling */
    .navbar {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        height: 70px;
        background: white;
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding: 0 40px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
        z-index: 1000;
        animation: slideDown 0.6s ease-out;
    }
    
    @keyframes slideDown {
        from {
            transform: translateY(-100%);
            opacity: 0;
        }
        to {
            transform: translateY(0);
            opacity: 1;
        }
    }
    
    .navbar-brand {
        display: flex;
        align-items: center;
        gap: 12px;
        font-size: 1.8em;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-decoration: none;
        transition: transform 0.3s ease;
    }
    
    .navbar-brand:hover {
        transform: scale(1.05);
    }
    
    .navbar-buttons {
        display: flex;
        gap: 12px;
        align-items: center;
    }
    
    .nav-btn {
        padding: 10px 24px;
        border: 2px solid #667eea;
        background: transparent;
        color: #667eea;
        border-radius: 25px;
        font-weight: 600;
        font-size: 0.9em;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
    }
    
    .nav-btn:hover {
        background: #667eea;
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.3);
    }
    
    .nav-btn-primary {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: 2px solid transparent;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .nav-btn-primary:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Landing Page Styling */
    .landing-container {
        margin-top: 0;
        min-height: 80vh;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        padding: 60px 20px;
        position: relative;
        overflow: hidden;
    }
    
    .landing-container::before {
        content: '';
        position: absolute;
        width: 400px;
        height: 400px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 50%;
        top: -50px;
        right: -50px;
        animation: float 6s ease-in-out infinite;
    }
    
    .landing-container::after {
        content: '';
        position: absolute;
        width: 300px;
        height: 300px;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 50%;
        bottom: -50px;
        left: -50px;
        animation: float 8s ease-in-out infinite reverse;
    }
    
    @keyframes float {
        0%, 100% {
            transform: translateY(0px);
        }
        50% {
            transform: translateY(30px);
        }
    }
    
    .hero-content {
        text-align: center;
        z-index: 2;
        animation: fadeInUp 0.8s ease-out;
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .hero-icon {
        font-size: 4em;
        margin-bottom: 20px;
        animation: bounce 2s ease-in-out infinite;
    }
    
    @keyframes bounce {
        0%, 100% {
            transform: translateY(0);
        }
        50% {
            transform: translateY(-20px);
        }
    }
    
    .hero-title {
        font-size: 3.5em;
        font-weight: 700;
        color: white;
        margin-bottom: 15px;
        letter-spacing: -1px;
        text-shadow: 0 4px 20px rgba(0, 0, 0, 0.2);
    }
    
    .hero-subtitle {
        font-size: 1.3em;
        color: rgba(255, 255, 255, 0.9);
        margin-bottom: 40px;
        font-weight: 300;
        letter-spacing: 0.5px;
    }
    
    /* Modal/Dialog Styling */
    .auth-modal {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.5);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 2000;
        animation: fadeIn 0.3s ease-out;
        pointer-events: auto;
    }
    
    @keyframes fadeIn {
        from {
            opacity: 0;
        }
        to {
            opacity: 1;
        }
    }
    
    .auth-modal-content {
        background: white;
        border-radius: 20px;
        padding: 50px 40px;
        max-width: 450px;
        width: 90%;
        box-shadow: 0 25px 50px rgba(0, 0, 0, 0.3);
        animation: slideUp 0.4s ease-out;
        position: relative;
        pointer-events: auto;
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(50px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .modal-header {
        text-align: center;
        margin-bottom: 30px;
        animation: fadeInDown 0.6s ease-out;
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .modal-header h2 {
        font-size: 2em;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 10px;
        font-weight: 700;
    }
    
    .modal-header p {
        color: #999;
        font-size: 0.95em;
        font-weight: 400;
    }
    
    .close-btn {
        position: absolute;
        top: 20px;
        right: 20px;
        background: none;
        border: none;
        font-size: 1.5em;
        cursor: pointer;
        color: #999;
        transition: color 0.3s ease;
    }
    
    .close-btn:hover {
        color: #667eea;
    }
    
    .form-group {
        margin-bottom: 20px;
        animation: fadeInUp 0.6s ease-out both;
    }
    
    .form-group:nth-child(2) {
        animation-delay: 0.1s;
    }
    
    .form-group:nth-child(3) {
        animation-delay: 0.2s;
    }
    
    .form-group:nth-child(4) {
        animation-delay: 0.3s;
    }
    
    .form-group label {
        display: block;
        color: #333;
        margin-bottom: 8px;
        font-weight: 600;
        font-size: 0.95em;
    }
    
    .form-group input {
        width: 100%;
        padding: 12px 15px;
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        font-size: 1em;
        transition: all 0.3s ease;
        box-sizing: border-box;
    }
    
    .form-group input:focus {
        outline: none;
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        background-color: #f8f9ff;
    }
    
    .submit-btn {
        width: 100%;
        padding: 12px;
        margin-top: 25px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 10px;
        font-size: 1em;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
    }
    
    .submit-btn:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.4);
    }
    
    .submit-btn:active {
        transform: translateY(0);
    }
    
    .toggle-auth {
        text-align: center;
        margin-top: 20px;
        color: #666;
        font-size: 0.95em;
    }
    
    .toggle-auth .auth-link {
        color: #667eea;
        font-weight: 600;
        cursor: pointer;
        transition: color 0.3s ease;
    }
    
    .toggle-auth .auth-link:hover {
        color: #764ba2;
    }
    
    .toggle-auth a {
        color: #667eea;
        cursor: pointer;
        text-decoration: none;
        font-weight: 600;
    }
    
    .toggle-auth a:hover {
        color: #764ba2;
    }
    
    .auth-button {
        width: 100%;
        padding: 12px 20px;
        background: white;
        color: #667eea;
        border: 2px solid white;
        border-radius: 25px;
        font-weight: 600;
        font-size: 0.95em;
        cursor: pointer;
        transition: all 0.3s ease;
        text-decoration: none;
    }
    
    .auth-button:hover {
        background: rgba(255, 255, 255, 0.9);
        transform: translateY(-2px);
        box-shadow: 0 8px 20px rgba(255, 255, 255, 0.3);
    }
    
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 40px;
        border-radius: 10px;
        margin-bottom: 30px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.1);
    }
    
    .segment-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
        padding: 25px;
        border-radius: 10px;
        margin: 10px 0;
        box-shadow: 0 8px 20px rgba(245, 87, 108, 0.3);
    }
    
    .info-box {
        background: #f0f2f6;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #667eea;
        margin: 10px 0;
    }
    
    .success-box {
        background: #d4edda;
        color: #155724;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #28a745;
    }
    
    .feature-highlight {
        background: #e7f3ff;
        padding: 15px;
        border-radius: 8px;
        border-left: 5px solid #2196F3;
        margin: 10px 0;
    }
    
    .metric-container {
        display: flex;
        gap: 20px;
        margin: 20px 0;
        flex-wrap: wrap;
    }
    
    hr {
        margin: 30px 0;
        border: 0;
        height: 2px;
        background: linear-gradient(to right, #667eea, #764ba2);
    }
    
    .logout-btn {
        position: fixed;
        top: 80px;
        right: 20px;
        padding: 10px 20px;
        background: #f5576c;
        color: white;
        border: none;
        border-radius: 25px;
        cursor: pointer;
        font-weight: 600;
        box-shadow: 0 4px 10px rgba(245, 87, 108, 0.3);
        z-index: 999;
    }
    
    .logout-btn:hover {
        background: #e84555;
    }
</style>
""", unsafe_allow_html=True)

# Navigation bar and authentication modal functions
def show_navbar():
    """Display the professional navigation bar"""
    nav_html = """
    <div class="navbar">
        <div class="navbar-brand">
            <span style="font-size: 1.5em;">🛍️</span>
            SegmentPro
        </div>
        <div class="navbar-buttons" id="navButtons">
        </div>
    </div>
    """
    st.markdown(nav_html, unsafe_allow_html=True)

def show_navbar_authenticated():
    """Display navbar with logout button for authenticated users"""
    col1, col2, col3 = st.columns([3, 1, 1])
    
    with col1:
        st.markdown("""
        <div style='margin-top: 15px; margin-left: 20px;'>
            <div class="navbar-brand" style='display: inline-block; margin: 0; padding: 0;'>
                <span style="font-size: 1.5em;">🛍️</span>
                SegmentPro
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div style='margin-top: 20px; text-align: right; color: #667eea; font-weight: 500; font-size: 1.1em;'>
            👤 Welcome, {st.session_state.username}
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        if st.button("🚪 Logout", key="navbar_logout", use_container_width=True):
            st.session_state.authenticated = False
            st.session_state.username = None
            clear_auth_session()
            st.rerun()

def show_signin_modal():
    """Display Sign In form"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div style='background: white; padding: 40px; border-radius: 20px; 
                    box-shadow: 0 10px 40px rgba(0,0,0,0.1);'>
            <h2 style='color: #667eea; text-align: center; margin-top: 0;'>🔓 Sign In</h2>
            <p style='color: #999; text-align: center; font-size: 0.9em;'>Welcome back to SegmentPro</p>
        </div>
        """, unsafe_allow_html=True)
        
        username = st.text_input("👤 Username", placeholder="Enter your username", key="signin_user")
        password = st.text_input("🔐 Password", type="password", placeholder="Enter your password", key="signin_pass")
        
        if st.button("Sign In", use_container_width=True, key="signin_btn", type="primary"):
            if username and password:
                success, message = login_user(username, password)
                if success:
                    st.session_state.authenticated = True
                    st.session_state.username = username
                    st.session_state.show_signin = False
                    save_auth_session()
                    st.success(message)
                    st.rerun()
                else:
                    st.error(message)
            else:
                st.error("Please enter both username and password")
        
        st.markdown("<hr style='margin: 20px 0;'>", unsafe_allow_html=True)
        
        if st.button("📝 Don't have an account? Create one", use_container_width=True, key="switch_to_signup_from_signin"):
            st.session_state.show_signin = False
            st.session_state.show_signup = True
            st.rerun()

def show_signup_modal():
    """Display Sign Up form"""
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div style='background: white; padding: 40px; border-radius: 20px; 
                    box-shadow: 0 10px 40px rgba(0,0,0,0.1);'>
            <h2 style='color: #667eea; text-align: center; margin-top: 0;'>📝 Create Account</h2>
            <p style='color: #999; text-align: center; font-size: 0.9em;'>Join SegmentPro today</p>
        </div>
        """, unsafe_allow_html=True)
        
        new_username = st.text_input("👤 Username", placeholder="Choose a username", key="signup_user")
        new_email = st.text_input("📧 Email", placeholder="Enter your email", key="signup_email")
        new_password = st.text_input("🔐 Password", type="password", placeholder="Create a password", key="signup_pass")
        confirm_password = st.text_input("🔐 Confirm Password", type="password", placeholder="Confirm password", key="signup_pass_confirm")
        
        col_btn1, col_btn2 = st.columns(2)
        with col_btn1:
            if st.button("Create Account", use_container_width=True, key="signup_btn", type="primary"):
                if not new_username or not new_email or not new_password:
                    st.error("Please fill in all fields")
                elif new_password != confirm_password:
                    st.error("Passwords do not match")
                elif len(new_password) < 6:
                    st.error("Password must be at least 6 characters")
                else:
                    success, message = register_user(new_username, new_email, new_password)
                    if success:
                        st.success(message)
                        st.session_state.show_signup = False
                        st.session_state.show_signin = True
                        st.rerun()
                    else:
                        st.error(message)
        
        with col_btn2:
            if st.button("Back to Sign In", use_container_width=True, key="switch_to_signin"):
                st.session_state.show_signup = False
                st.session_state.show_signin = True
                st.rerun()
        
        st.markdown("<div style='text-align: center; color: #666; font-size: 0.9em; margin-top: 20px;'>Already have an account? Click 'Back to Sign In' above</div>", unsafe_allow_html=True)

def show_landing_page():
    """Display professional landing page with navbar"""
    # Header with gradient background
    st.markdown("""
    <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                margin: -100px -100px 30px -100px; 
                padding: 20px 40px;
                display: flex;
                justify-content: space-between;
                align-items: center;
                box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);'>
        <div style='font-size: 1.8em; font-weight: 700; color: white; display: flex; align-items: center; gap: 10px;'>
            🛍️ SegmentPro
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Action buttons in header
    col1, col2, col3 = st.columns([2.5, 0.5, 0.5])
    
    with col1:
        st.markdown("")  # Empty space
    
    with col2:
        if st.button("🔓 Sign In", key="nav_signin_landing", use_container_width=True):
            st.session_state.show_signin = True
            st.rerun()
    
    with col3:
        if st.button("📝 Sign Up", key="nav_signup_landing", use_container_width=True):
            st.session_state.show_signup = True
            st.rerun()
    
    st.markdown("---")
    
    # Hero content
    landing_html = """
    <div class="landing-container">
        <div class="hero-content">
            <div class="hero-icon">🛍️</div>
            <h1 class="hero-title">SegmentPro</h1>
            <p class="hero-subtitle">Customer Intelligence Platform</p>
            <p style="color: rgba(255, 255, 255, 0.85); font-size: 1.1em; margin-bottom: 30px;">
                Unlock powerful customer insights with AI-driven segmentation
            </p>
            <p style="color: rgba(255, 255, 255, 0.8); font-size: 1em; max-width: 600px; margin: 0 auto;">
                Sign in above to analyze your customers and discover powerful market segments
            </p>
        </div>
    </div>
    """
    st.markdown(landing_html, unsafe_allow_html=True)

@st.cache_resource
def load_model():
    try:
        model_path = os.path.join(BASE_DIR, 'models', 'kmeans_model.pkl')
        info_path = os.path.join(BASE_DIR, 'models', 'model_info.json')
        
        model = joblib.load(model_path)
        with open(info_path) as f:
            info = json.load(f)
        return model, info
    except Exception as e:
        st.error(f"Failed to load model: {str(e)}")
        return None, None

@st.cache_data
def load_dataset():
    try:
        dataset_path = os.path.join(BASE_DIR, 'dataset', 'Mall_Customers.csv')
        df = pd.read_csv(dataset_path)
        return df
    except Exception as e:
        st.error(f"Failed to load dataset: {str(e)}")
        return None

# Main app logic
if not st.session_state.authenticated:
    # Show landing page if not signed in
    if not st.session_state.show_signin and not st.session_state.show_signup:
        show_landing_page()
    # Show sign in form
    elif st.session_state.show_signin:
        show_signin_modal()
    # Show sign up form
    elif st.session_state.show_signup:
        show_signup_modal()
    st.stop()

# AUTHENTICATED DASHBOARD SECTION
# Show navbar with logout button
st.markdown("""
<style>
    .dashboard-navbar {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 15px 20px;
        border-radius: 0;
        margin: -100px -100px 0 -100px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        color: white;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

col1, col2, col3 = st.columns([3, 1, 1])

with col1:
    st.markdown(f"""
    <div style='font-size: 1.8em; font-weight: 700; color: white;'>
        🛍️ SegmentPro
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div style='text-align: center; color: white; font-weight: 500; margin-top: 8px;'>
        👤 Welcome, {st.session_state.username}!
    </div>
    """, unsafe_allow_html=True)

with col3:
    if st.button("🚪 Logout", key="navbar_logout", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()

# Dashboard code (only shown if authenticated)
try:
    kmeans, model_info = load_model()
    model_loaded = kmeans is not None
    if not model_loaded:
        st.error("Error: Failed to load the KMeans model. Please check if 'models/kmeans_model.pkl' exists.")
except Exception as e:
    kmeans = None
    model_loaded = False
    st.error(f"Error: {e}")

# Load dataset for analysis
dataset = load_dataset()

# Logout button in sidebar
st.sidebar.markdown("---")
col1, col2 = st.sidebar.columns([3, 1])
with col1:
    st.sidebar.markdown(f"**👤 Welcome, {st.session_state.username}!**")
with col2:
    if st.sidebar.button("🚪 Logout", use_container_width=True):
        st.session_state.authenticated = False
        st.session_state.username = None
        st.rerun()
st.sidebar.markdown("---")

# Main Header
st.markdown("""
<div class="main-header">
    <h1>🛍️ Customer Segmentation Dashboard</h1>
    <p>Advanced K-Means Clustering Analysis</p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# Income and spending sliders - now in main content
income = st.slider(
    "💰 Annual Income (k₹)",
    min_value=10,
    max_value=150,
    value=60,
    step=5,
    help="Select your annual income in thousands of dollars"
)

# Spending slider with visualization
spending = st.slider(
    "🛍️ Spending Score (0-100)",
    min_value=1,
    max_value=100,
    value=50,
    help="Your shopping activity and frequency score"
)

st.markdown("---")

# Display current profile metrics
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f"""
    <div class="info-box">
        <strong>Annual Income</strong><br>
        <h2>₹{income}k</h2>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="info-box">
        <strong>Spending Score</strong><br>
        <h2>{spending}/100</h2>
    </div>
    """, unsafe_allow_html=True)
with col3:
    income_level = "High" if income >= 100 else "Medium" if income >= 50 else "Low"
    spending_level = "High" if spending >= 60 else "Medium" if spending >= 40 else "Low"
    st.markdown(f"""
    <div class="info-box">
        <strong>Profile Type</strong><br>
        <h2>{income_level}/{spending_level}</h2>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Beautiful Find Segment Button
col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
with col_btn2:
    predict_btn = st.button(
        "🔮 Find My Segment",
        use_container_width=True,
        key="find_segment_main"
    )

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🔮 Find Segment",
    "📈 Visualizations",
    "📊 Data Analysis",
    "💡 Recommendations",
    "ℹ️ About"
])

with tab1:
    st.header("🔮 Customer Segment Results")
    
    st.markdown("---")

    if predict_btn and model_loaded:
        input_data = np.array([[income, spending]])
        cluster = kmeans.predict(input_data)[0]

        segments = {
            0: {
                "name": "💎 Premium Customer",
                "emoji": "💎",
                "desc": "High income high spender",
                "strategy": "Send VIP and luxury offers",
                "color": "#FFD700",
                "details": "These are your most valuable customers with high purchasing power and strong engagement."
            },
            1: {
                "name": "💰 Careful Spender",
                "emoji": "💰",
                "desc": "High income low spender",
                "strategy": "Send value deals",
                "color": "#32CD32",
                "details": "Price-conscious high earners who value quality and discounts."
            },
            2: {
                "name": "🛍️ Impulsive Buyer",
                "emoji": "🛍️",
                "desc": "Low income high spender",
                "strategy": "Send flash sale alerts",
                "color": "#FF6347",
                "details": "Enthusiastic shoppers with limited income - responsive to promotions."
            },
            3: {
                "name": "💚 Budget Customer",
                "emoji": "💚",
                "desc": "Low income low spender",
                "strategy": "Send discount coupons",
                "color": "#87CEEB",
                "details": "Cost-conscious customers seeking best value for money."
            },
            4: {
                "name": "📊 Average Customer",
                "emoji": "📊",
                "desc": "Medium income medium spender",
                "strategy": "Send loyalty points offers",
                "color": "#9370DB",
                "details": "Balanced customers with moderate income and spending habits."
            }
        }

        segment = segments.get(cluster, {})

        st.markdown(f"""
        <div class="success-box">
            <h2>✅ Segment Found! {segment.get('emoji')}</h2>
        </div>
        """, unsafe_allow_html=True)
        
        # Segment details
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown(f"""
            <div class="feature-highlight">
                <strong>Segment</strong><br>
                <h3>{segment.get('name')}</h3>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="feature-highlight">
                <strong>Type</strong><br>
                <h3>{segment.get('desc')}</h3>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
            <div class="feature-highlight">
                <strong>Cluster ID</strong><br>
                <h3>Group {cluster}</h3>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Recommendation
        st.markdown("### 📢 Marketing Strategy")
        st.markdown(f"""
        <div class="feature-highlight">
            <strong>Recommended Action:</strong><br>
            {segment.get('strategy')}
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📝 Segment Description")
        st.info(segment.get('details'))
        
        # Expandable section for more details
        with st.expander("🔍 View Detailed Segment Analytics"):
            c1, c2 = st.columns(2)
            with c1:
                st.metric("Cluster Number", cluster)
            with c2:
                st.metric("Segment Size", "~40 customers")
            
            st.markdown("**Customer Characteristics:**")
            st.markdown(f"""
            - Income Level: {'High' if income >= 100 else 'Medium' if income >= 50 else 'Low'}
            - Spending Behavior: {'Frequent' if spending >= 60 else 'Moderate' if spending >= 40 else 'Minimal'}
            - Purchase Power: {income * (spending/100):.0f}k (Income × Spending Rate)
            """)

    elif not predict_btn:
        st.markdown("""
        <div class="feature-highlight">
            � <strong>Adjust the sliders above and click "Find My Segment" to get started!</strong>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("### 📌 Example Segments")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            **💎 Premium Customer**
            - Income: ₹120k+
            - Spending Score: 80+
            - Best For: Luxury products
            """)
        with col2:
            st.markdown("""
            **💰 Careful Spender**
            - Income: ₹100k+
            - Spending Score: <40
            - Best For: Value deals
            """)

with tab2:
    st.header("📈 Visualizations & Insights")
    
    images_path = os.path.join(BASE_DIR, 'images')
    clusters_img = os.path.join(images_path, 'clusters.png')
    
    if os.path.exists(clusters_img):
        st.markdown("### 🎯 Customer Clusters Visualization")
        st.image(
            clusters_img,
            caption='2D Plot: Customer Segments (Income vs Spending Score)',
            use_container_width=True
        )
        
        st.markdown("---")
        st.markdown("### 📊 Analysis Metrics")
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div class="info-box">
                <strong>Total Customers</strong><br>
                <h3>200</h3>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class="info-box">
                <strong>Clusters</strong><br>
                <h3>5</h3>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class="info-box">
                <strong>Features</strong><br>
                <h3>2</h3>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown("### 📈 Detailed Analysis")
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("#### 📉 Elbow Method")
            st.markdown("Shows optimal cluster count selection:")
            elbow_img = os.path.join(images_path, 'elbow_curve.png')
            if os.path.exists(elbow_img):
                st.image(
                    elbow_img,
                    caption='Elbow Curve - Optimal K=5',
                    use_container_width=True
                )
        with col2:
            st.markdown("#### 📊 Feature Distributions")
            st.markdown("Distribution of Income and Spending Score:")
            dist_img = os.path.join(images_path, 'distributions.png')
            if os.path.exists(dist_img):
                st.image(
                    dist_img,
                    caption='Feature Distributions',
                    use_container_width=True
                )
    else:
        st.warning("⚠️ Visualization images not found in the images/ folder!")

with tab3:
    st.header("📊 Data Analysis")
    
    if dataset is not None:
        st.markdown("### Dataset Overview")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(f"""
            <div class="info-box">
                <strong>Total Records</strong><br>
                <h3>{len(dataset)}</h3>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class="info-box">
                <strong>Columns</strong><br>
                <h3>{len(dataset.columns)}</h3>
            </div>
            """, unsafe_allow_html=True)
        with col3:
            st.markdown(f"""
            <div class="info-box">
                <strong>Avg Income</strong><br>
                <h3>₹{dataset['Annual Income (k$)'].mean():.0f}k</h3>
            </div>
            """, unsafe_allow_html=True)
        with col4:
            st.markdown(f"""
            <div class="info-box">
                <strong>Avg Spending</strong><br>
                <h3>{dataset['Spending Score (1-100)'].mean():.0f}/100</h3>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        with st.expander("📋 View Dataset Sample", expanded=False):
            st.dataframe(dataset.head(10), use_container_width=True)
        
        st.markdown("### 📈 Statistical Summary")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown("**Income Statistics (k₹)**")
            income_stats = dataset['Annual Income (k$)'].describe()
            st.write(income_stats)
        with col2:
            st.markdown("**Spending Score Statistics**")
            spending_stats = dataset['Spending Score (1-100)'].describe()
            st.write(spending_stats)
        
        st.markdown("---")
        st.markdown("### 🔍 Segment Distribution")
        if dataset is not None and 'Cluster' in dataset.columns:
            cluster_counts = dataset['Cluster'].value_counts().sort_index()
            st.bar_chart(cluster_counts)
    else:
        st.warning("Dataset not available!")

with tab4:
    st.header("💡 Personalized Recommendations")
    
    if predict_btn and model_loaded:
        input_data = np.array([[income, spending]])
        cluster = kmeans.predict(input_data)[0]
        
        recommendations = {
            0: {
                "title": "💎 Premium Customer Recommendations",
                "tips": [
                    "🎁 Exclusive Early Access: Get first access to new premium collections",
                    "✨ VIP Membership: Enjoy priority customer service and personal shoppers",
                    "💳 Loyalty Rewards: Earn premium points on every purchase",
                    "🛍️ Luxury Events: Invitations to exclusive customer appreciation events",
                    "📦 Free Shipping: Complimentary shipping on all orders"
                ],
                "target": "High-value customer retention"
            },
            1: {
                "title": "💰 Careful Spender Recommendations",
                "tips": [
                    "💰 Smart Deals: Best price alerts and comparison tools",
                    "📊 Value Analysis: Detailed product quality vs. price reports",
                    "🏷️ Bulk Discounts: Special pricing on larger purchases",
                    "📧 Newsletter: Curated selection of best value items",
                    "🎯 Seasonal Sales: Early notification of major sales events"
                ],
                "target": "Increase purchase frequency"
            },
            2: {
                "title": "🛍️ Impulsive Buyer Recommendations",
                "tips": [
                    "⚡ Flash Sales: Daily limited-time offers and deals",
                    "🎪 Limited Edition: Exclusive items with scarcity appeal",
                    "🔔 Push Notifications: Instant alerts for trending products",
                    "🎁 Bundle Deals: Attractive package offers",
                    "⭐ Trending: Curated 'Hot This Week' collections"
                ],
                "target": "Maximize sales frequency"
            },
            3: {
                "title": "💚 Budget Customer Recommendations",
                "tips": [
                    "🏷️ Daily Deals: Consistent budget-friendly options",
                    "📱 Coupon Code: Exclusive discount codes and vouchers",
                    "💵 Value Packs: Best bang-for-buck product bundles",
                    "🎯 Student/Senior: Special discounts if applicable",
                    "💳 Payment Plans: Flexible payment options"
                ],
                "target": "Build loyalty and repeat purchases"
            },
            4: {
                "title": "📊 Average Customer Recommendations",
                "tips": [
                    "🎟️ Loyalty Points: Earn and redeem points easily",
                    "🎁 Seasonal Promotions: Targeted seasonal offers",
                    "📧 Regular Updates: Personalized product recommendations",
                    "🤝 Referral Program: Rewards for referring friends",
                    "⭐ Member Benefits: Growing benefits with engagement"
                ],
                "target": "Gradual value increase"
            }
        }
        
        rec = recommendations.get(cluster, {})
        st.markdown(f"### {rec.get('title')}")
        st.markdown(f"**Goal:** {rec.get('target')}")
        st.markdown("---")
        
        st.markdown("### 📌 Action Items")
        for tip in rec.get('tips', []):
            st.markdown(f"- {tip}")
    else:
        st.info("👈 First, use the segment finder to get personalized recommendations!")

with tab5:
    st.header("ℹ️ About This Application")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""
        ### 🛍️ Customer Segmentation Analysis
        
        #### Project Overview
        This application uses **K-Means Clustering** to segment customers into distinct groups based on their 
        purchasing behavior and income levels. This enables targeted marketing strategies for each segment.
        
        #### Key Features
        - **🔮 Segment Finder:** Identify your customer segment in real-time
        - **📈 Interactive Visualizations:** View cluster distributions and patterns
        - **📊 Data Analysis:** Explore comprehensive dataset statistics
        - **💡 Smart Recommendations:** Get tailored marketing strategies
        - **🎯 Actionable Insights:** Data-driven business recommendations
        
        #### Technical Details
        - **Algorithm:** K-Means Clustering
        - **Dataset:** Mall Customers (200 records)
        - **Features Used:** 
          - Annual Income (k₹)
          - Spending Score (1-100)
        - **Clusters:** 5 distinct customer segments
        - **Framework:** Streamlit + Python
        
        """)
    
    with col1:
        st.markdown("""
        #### 5 Customer Segments
        
        1. **💎 Premium Customer** - High income, high spenders
        2. **💰 Careful Spender** - High income, low spenders
        3. **🛍️ Impulsive Buyer** - Low income, high spenders
        4. **💚 Budget Customer** - Low income, low spenders
        5. **📊 Average Customer** - Medium income and spending
        
        #### Use Cases
        - Marketing Strategy: Different promotions per segment
        - Customer Retention: Tailored loyalty programs
        - Resource Allocation: Focus on high-value segments
        - Product Development: Segment-specific product features
        """)
    
    with col2:
        st.markdown("""
        #### Project Info
        
        **Company:** SkillCraft Technology
        
        **Program:** Internship Task
        
        **Task:** #02
        
        **Last Updated:** 2026-05-22
        
        ---
        
        #### Statistics
        
        - Total Customers: 200
        - Features: 2
        - Clusters: 5
        - Model Type: K-Means
        """)
    
    st.markdown("---")
    
    with st.expander("🔧 Technical Stack"):
        st.markdown("""
        - **Language:** Python 3.x
        - **ML Library:** Scikit-learn
        - **Data Processing:** Pandas, NumPy
        - **Web Framework:** Streamlit
        - **Visualization:** Matplotlib, Seaborn
        - **Model Serialization:** Joblib
        """)
    
    with st.expander("📚 Learn More"):
        st.markdown("""
        - **K-Means Clustering:** Unsupervised learning algorithm for grouping similar data points
        - **Elbow Method:** Technique to find optimal cluster count
        - **Customer Segmentation:** Market strategy to group customers for targeted marketing
        - **Personalization:** Tailor offerings based on customer segment
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; padding: 20px; color: #666;'>
    <p>🚀 Built with ❤️ using Streamlit | SkillCraft Technology Internship</p>
    <p>© 2026 | Customer Segmentation Dashboard v2.0</p>
</div>
""", unsafe_allow_html=True)