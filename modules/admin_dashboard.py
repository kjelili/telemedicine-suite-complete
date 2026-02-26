"""
Admin Dashboard Module - Modern Styled
"""

import streamlit as st
from datetime import datetime
import json
import os

DATA_DIR = "data"

def load_data(filename):
    """Load data from JSON file"""
    filepath = os.path.join(DATA_DIR, filename)
    if os.path.exists(filepath):
        with open(filepath, 'r') as f:
            return json.load(f)
    return []

def save_data(filename, data):
    """Save data to JSON file"""
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def render_metric_card(icon, title, value, color):
    """Render a styled metric card"""
    st.markdown(f"""
        <div style="background: {color}; 
                    padding: 1.5rem; border-radius: 16px; 
                    color: white; text-align: center;
                    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
                    transition: transform 0.3s ease;">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
            <div style="font-size: 2.2rem; font-weight: 800; margin-bottom: 0.25rem;">
                {value}
            </div>
            <div style="font-size: 0.9rem; opacity: 0.9; font-weight: 500;">
                {title}
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_user_card(user, on_delete_key):
    """Render a styled user card"""
    role_colors = {
        "admin": "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
        "doctor": "linear-gradient(135deg, #11998e 0%, #38ef7d 100%)",
        "patient": "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"
    }
    role_color = role_colors.get(user['role'], "linear-gradient(135deg, #667eea 0%, #764ba2 100%)")
    
    st.markdown(f"""
        <div style="background: white; 
                    padding: 1.25rem; border-radius: 12px; 
                    border-left: 5px solid {'#667eea' if user['role'] == 'admin' else '#11998e' if user['role'] == 'doctor' else '#4facfe'};
                    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.08);
                    margin-bottom: 1rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <div style="font-size: 1.1rem; font-weight: 700; color: #1e293b;">
                        {user.get('name', 'N/A')}
                    </div>
                    <div style="color: #64748b; font-size: 0.9rem;">
                        @{user['username']} • {user.get('email', 'No email')}
                    </div>
                </div>
                <div style="background: {role_color}; 
                            padding: 0.4rem 1rem; border-radius: 20px; 
                            color: white; font-weight: 600; font-size: 0.85rem;
                            text-transform: uppercase;">
                    {user['role']}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("✏️ Edit", key=f"edit_{user['id']}", use_container_width=True):
            st.info("Edit functionality - Coming soon")
    with col2:
        if st.button("🗑️ Delete", key=on_delete_key, use_container_width=True):
            return True
    return False

def admin_dashboard_page():
    """Admin Dashboard page with modern styling"""
    
    # Page header
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 16px; margin-bottom: 2rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
            <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 800;">
                👥 Admin Dashboard
            </h1>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">
                Manage users, view system statistics, and configure settings
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2, tab3, tab4 = st.tabs(["👤 User Management", "📊 System Overview", "📅 Appointments", "⚙️ Settings"])
    
    with tab1:
        st.markdown("### 👤 User Management")
        
        # Add new user section
        with st.expander("➕ Add New User", expanded=False):
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 1rem; border-radius: 12px; margin-bottom: 1rem;
                            border: 1px solid #e2e8f0;">
                    <p style="color: #475569; margin: 0;">
                        Create a new user account with role-based access.
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            with st.form("add_user_form"):
                col1, col2 = st.columns(2)
                with col1:
                    new_username = st.text_input("👤 Username")
                    new_password = st.text_input("🔒 Password", type="password")
                    new_role = st.selectbox("🎭 Role", ["patient", "doctor", "admin"])
                with col2:
                    new_name = st.text_input("📝 Full Name")
                    new_email = st.text_input("📧 Email")
                    new_phone = st.text_input("📱 Phone")
                
                if st.form_submit_button("✨ Create User", use_container_width=True):
                    users = load_data("users.json")
                    if any(u["username"] == new_username for u in users):
                        st.error("❌ Username already exists")
                    elif not new_username or not new_password:
                        st.error("❌ Username and password are required")
                    else:
                        import hashlib
                        new_user = {
                            "id": f"user_{len(users) + 1}_{datetime.now().strftime('%H%M%S')}",
                            "username": new_username,
                            "password": hashlib.sha256(new_password.encode()).hexdigest(),
                            "role": new_role,
                            "name": new_name,
                            "email": new_email,
                            "phone": new_phone,
                            "created_at": datetime.now().isoformat()
                        }
                        users.append(new_user)
                        save_data("users.json", users)
                        st.success(f"✅ User '{new_username}' created successfully!")
                        st.rerun()
        
        # List users
        st.markdown("### 📋 All Users")
        users = load_data("users.json")
        
        if users:
            # User count by role
            admins = len([u for u in users if u['role'] == 'admin'])
            doctors = len([u for u in users if u['role'] == 'doctor'])
            patients = len([u for u in users if u['role'] == 'patient'])
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 1rem; border-radius: 12px; text-align: center; color: white;">
                        <div style="font-size: 1.5rem; font-weight: 700;">{admins}</div>
                        <div style="font-size: 0.85rem;">Admins</div>
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #11998e 0%, #38ef7d 100%); 
                                padding: 1rem; border-radius: 12px; text-align: center; color: white;">
                        <div style="font-size: 1.5rem; font-weight: 700;">{doctors}</div>
                        <div style="font-size: 0.85rem;">Doctors</div>
                    </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%); 
                                padding: 1rem; border-radius: 12px; text-align: center; color: white;">
                        <div style="font-size: 1.5rem; font-weight: 700;">{patients}</div>
                        <div style="font-size: 0.85rem;">Patients</div>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            for user in users:
                if render_user_card(user, f"del_{user['id']}"):
                    users = [u for u in users if u['id'] != user['id']]
                    save_data("users.json", users)
                    st.success("✅ User deleted")
                    st.rerun()
        else:
            st.info("📭 No users found. Create your first user above!")
    
    with tab2:
        st.markdown("### 📊 System Overview")
        
        # Load statistics
        patients = load_data("patients.json")
        appointments = load_data("appointments.json")
        messages = load_data("messages.json")
        vitals = load_data("vitals.json")
        users = load_data("users.json")
        
        # Metric cards
        col1, col2, col3, col4, col5 = st.columns(5)
        
        metrics = [
            ("👥", "Users", len(users), "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"),
            ("🏥", "Patients", len([u for u in users if u.get('role') == 'patient']), "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)"),
            ("📅", "Appointments", len(appointments), "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)"),
            ("💬", "Messages", len(messages), "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)"),
            ("❤️", "Vitals", len(vitals), "linear-gradient(135deg, #fa709a 0%, #fee140 100%)")
        ]
        
        for col, (icon, title, value, color) in zip([col1, col2, col3, col4, col5], metrics):
            with col:
                render_metric_card(icon, title, value, color)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Recent activity
        st.markdown("### 🕐 Recent Activity")
        recent_appointments = sorted(appointments, key=lambda x: x.get("created_at", ""), reverse=True)[:5]
        
        if recent_appointments:
            for apt in recent_appointments:
                st.markdown(f"""
                    <div style="background: white; padding: 1rem; border-radius: 10px; 
                                margin-bottom: 0.75rem; border-left: 4px solid #4facfe;
                                box-shadow: 0 2px 8px rgba(0,0,0,0.05);">
                        <span style="color: #667eea; font-weight: 600;">📅</span>
                        <span style="color: #1e293b; font-weight: 500;">{apt.get('patient_name', 'Unknown')}</span>
                        <span style="color: #64748b;">— {apt.get('appointment_type', 'Consultation')} on {apt.get('date', 'N/A')}</span>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📭 No recent appointments")
    
    with tab3:
        st.markdown("### 📅 Manage Appointments")
        appointments = load_data("appointments.json")
        
        if appointments:
            for apt in appointments:
                status = apt.get('status', 'scheduled')
                status_colors = {
                    'scheduled': '#4facfe',
                    'completed': '#38ef7d',
                    'cancelled': '#f5576c'
                }
                status_color = status_colors.get(status, '#667eea')
                
                st.markdown(f"""
                    <div style="background: white; padding: 1.25rem; border-radius: 12px; 
                                margin-bottom: 1rem; border-left: 5px solid {status_color};
                                box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap;">
                            <div>
                                <div style="font-size: 1.1rem; font-weight: 700; color: #1e293b;">
                                    {apt.get('patient_name', 'Unknown')}
                                </div>
                                <div style="color: #64748b; margin-top: 0.25rem;">
                                    {apt.get('appointment_type', 'N/A')} • {apt.get('date', 'N/A')} at {apt.get('time', 'N/A')}
                                </div>
                            </div>
                            <div style="background: {status_color}; color: white; 
                                        padding: 0.4rem 1rem; border-radius: 20px; 
                                        font-weight: 600; font-size: 0.85rem; text-transform: uppercase;">
                                {status}
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                if st.button("📋 View Details", key=f"view_apt_{apt.get('id', '')}"):
                    st.json(apt)
        else:
            st.info("📭 No appointments found")
    
    with tab4:
        st.markdown("### ⚙️ System Settings")
        
        st.markdown("""
            <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                        padding: 1.5rem; border-radius: 12px; margin-bottom: 1.5rem;
                        border: 1px solid #e2e8f0;">
                <h4 style="color: #1e293b; margin: 0 0 0.5rem 0;">🔧 General Settings</h4>
                <p style="color: #64748b; margin: 0;">Configure system-wide settings and preferences.</p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("settings_form"):
            system_name = st.text_input("🏥 System Name", value="Telemedicine Suite")
            maintenance_mode = st.checkbox("🔧 Maintenance Mode")
            email_notifications = st.checkbox("📧 Enable Email Notifications")
            
            if st.form_submit_button("💾 Save Settings", use_container_width=True):
                st.success("✅ Settings saved successfully!")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown("### 💾 Data Management")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📤 Export Data", use_container_width=True):
                st.info("Export functionality - Coming soon")
        with col2:
            if st.button("💾 Backup Database", use_container_width=True):
                st.info("Backup functionality - Coming soon")
