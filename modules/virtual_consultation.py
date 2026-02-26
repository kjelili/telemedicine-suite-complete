"""
Virtual Consultation Module - Modern Styled
"""

import streamlit as st
from datetime import datetime, timedelta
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

def consultation_page():
    """Virtual Consultation page with modern styling"""
    
    # Page header
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 16px; margin-bottom: 2rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
            <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 800;">
                📹 Virtual Consultation
            </h1>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">
                Schedule appointments and join video consultations with healthcare providers
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    appointments = load_data("appointments.json")
    users = load_data("users.json")
    
    tab1, tab2, tab3 = st.tabs(["📅 Book Appointment", "📋 My Appointments", "🎥 Video Consultation"])
    
    with tab1:
        st.markdown("### 📅 Book New Appointment")
        
        doctors = [u for u in users if u.get("role") == "doctor"]
        
        if not doctors:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); 
                            padding: 1.5rem; border-radius: 12px; border-left: 5px solid #f59e0b;">
                    <h4 style="color: #92400e; margin: 0;">⚠️ No Doctors Available</h4>
                    <p style="color: #a16207; margin: 0.5rem 0 0 0;">
                        Please contact the administrator to add doctors to the system.
                    </p>
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="background: white; padding: 1.5rem; border-radius: 12px; 
                            box-shadow: 0 4px 15px rgba(0,0,0,0.08); margin-bottom: 1rem;">
            """, unsafe_allow_html=True)
            
            with st.form("book_appointment_form"):
                col1, col2 = st.columns(2)
                
                with col1:
                    doctor_options = {d["id"]: f"👨‍⚕️ Dr. {d.get('name', d['username'])}" for d in doctors}
                    selected_doctor = st.selectbox("Select Doctor", 
                                                   options=list(doctor_options.keys()),
                                                   format_func=lambda x: doctor_options[x])
                    
                    appointment_type = st.selectbox("Appointment Type", 
                                                   ["🩺 General Consultation", "🔄 Follow-up", "🚨 Emergency", "👨‍⚕️ Specialist"])
                    
                    appointment_date = st.date_input("📅 Date", 
                                                     min_value=datetime.now().date(),
                                                     value=datetime.now().date() + timedelta(days=1))
                
                with col2:
                    available_times = ["09:00 AM", "10:00 AM", "11:00 AM", "02:00 PM", "03:00 PM", "04:00 PM", "05:00 PM"]
                    appointment_time = st.selectbox("🕐 Time", available_times)
                    
                    duration = st.selectbox("⏱️ Duration", ["30 minutes", "1 hour", "1.5 hours"])
                    
                    reason = st.text_area("📝 Reason for Visit", height=100, 
                                         placeholder="Describe your symptoms or reason for the appointment...")
                
                if st.form_submit_button("✨ Book Appointment", use_container_width=True):
                    selected_doctor_name = next((d.get('name', d['username']) for d in doctors if d['id'] == selected_doctor), "Unknown")
                    
                    new_appointment = {
                        "id": f"apt_{len(appointments) + 1}_{datetime.now().strftime('%H%M%S')}",
                        "patient_id": st.session_state.user_id,
                        "patient_name": st.session_state.user_name,
                        "doctor_id": selected_doctor,
                        "doctor_name": selected_doctor_name,
                        "appointment_type": appointment_type.split(" ", 1)[1] if " " in appointment_type else appointment_type,
                        "date": appointment_date.strftime("%Y-%m-%d"),
                        "time": appointment_time,
                        "duration": duration,
                        "reason": reason,
                        "status": "scheduled",
                        "created_at": datetime.now().isoformat()
                    }
                    appointments.append(new_appointment)
                    save_data("appointments.json", appointments)
                    st.success(f"✅ Appointment booked for {appointment_date.strftime('%B %d, %Y')} at {appointment_time}!")
                    st.balloons()
                    st.rerun()
            
            st.markdown("</div>", unsafe_allow_html=True)
    
    with tab2:
        st.markdown("### 📋 My Appointments")
        
        user_id = st.session_state.user_id
        user_role = st.session_state.user_role
        
        if user_role == "patient":
            my_appointments = [a for a in appointments if a.get("patient_id") == user_id]
        elif user_role == "doctor":
            my_appointments = [a for a in appointments if a.get("doctor_id") == user_id]
        else:
            my_appointments = appointments
        
        if my_appointments:
            # Filters
            col1, col2 = st.columns(2)
            with col1:
                status_filter = st.selectbox("🔍 Filter by Status", 
                                            ["All", "scheduled", "completed", "cancelled"])
            with col2:
                sort_by = st.selectbox("📊 Sort by", ["Date (Newest)", "Date (Oldest)"])
            
            # Apply filters
            filtered_appointments = my_appointments
            if status_filter != "All":
                filtered_appointments = [a for a in filtered_appointments if a.get("status") == status_filter]
            
            reverse = sort_by == "Date (Newest)"
            filtered_appointments.sort(key=lambda x: x.get("date", ""), reverse=reverse)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display appointments
            for apt in filtered_appointments:
                status = apt.get('status', 'scheduled')
                status_config = {
                    'scheduled': {'color': '#4facfe', 'bg': 'linear-gradient(135deg, #e0f2fe 0%, #bae6fd 100%)', 'icon': '📅'},
                    'completed': {'color': '#38ef7d', 'bg': 'linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%)', 'icon': '✅'},
                    'cancelled': {'color': '#f5576c', 'bg': 'linear-gradient(135deg, #fee2e2 0%, #fecaca 100%)', 'icon': '❌'}
                }
                config = status_config.get(status, status_config['scheduled'])
                
                st.markdown(f"""
                    <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                                margin-bottom: 1rem; border-left: 5px solid {config['color']};
                                box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                        <div style="display: flex; justify-content: space-between; align-items: flex-start; flex-wrap: wrap; gap: 1rem;">
                            <div style="flex: 1;">
                                <div style="font-size: 1.2rem; font-weight: 700; color: #1e293b; margin-bottom: 0.5rem;">
                                    {config['icon']} {'Dr. ' + apt.get('doctor_name', 'Unknown') if user_role == 'patient' else apt.get('patient_name', 'Unknown')}
                                </div>
                                <div style="color: #64748b; display: flex; gap: 1.5rem; flex-wrap: wrap;">
                                    <span>🩺 {apt.get('appointment_type', 'N/A')}</span>
                                    <span>📅 {apt.get('date', 'N/A')}</span>
                                    <span>🕐 {apt.get('time', 'N/A')}</span>
                                    <span>⏱️ {apt.get('duration', 'N/A')}</span>
                                </div>
                            </div>
                            <div style="background: {config['bg']}; color: {config['color']}; 
                                        padding: 0.5rem 1.25rem; border-radius: 25px; 
                                        font-weight: 700; font-size: 0.85rem; text-transform: uppercase;">
                                {status}
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3 = st.columns([2, 1, 1])
                with col1:
                    if apt.get('reason'):
                        with st.expander("📝 View Reason"):
                            st.write(apt.get('reason'))
                with col2:
                    if st.button("📋 Details", key=f"view_{apt.get('id', '')}"):
                        st.json(apt)
                with col3:
                    if apt.get('status') == 'scheduled':
                        if st.button("❌ Cancel", key=f"cancel_{apt.get('id', '')}"):
                            apt['status'] = 'cancelled'
                            save_data("appointments.json", appointments)
                            st.success("Appointment cancelled")
                            st.rerun()
        else:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 3rem; border-radius: 16px; text-align: center;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">📅</div>
                    <h3 style="color: #1e293b; margin: 0;">No Appointments Found</h3>
                    <p style="color: #64748b; margin: 0.5rem 0 0 0;">
                        Book your first appointment in the "Book Appointment" tab
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("### 🎥 Video Consultation")
        
        user_id = st.session_state.user_id
        user_role = st.session_state.user_role
        
        if user_role == "patient":
            upcoming = [a for a in appointments 
                       if a.get("patient_id") == user_id and a.get("status") == "scheduled"]
        elif user_role == "doctor":
            upcoming = [a for a in appointments 
                       if a.get("doctor_id") == user_id and a.get("status") == "scheduled"]
        else:
            upcoming = [a for a in appointments if a.get("status") == "scheduled"]
        
        if upcoming:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%); 
                            padding: 1rem; border-radius: 12px; margin-bottom: 1.5rem;
                            border-left: 5px solid #22c55e;">
                    <h4 style="color: #166534; margin: 0;">🟢 Ready for Consultation</h4>
                    <p style="color: #15803d; margin: 0.25rem 0 0 0; font-size: 0.9rem;">
                        You have {len(upcoming)} upcoming consultation(s)
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            for apt in upcoming[:3]:
                apt_date = apt.get('date', '')
                apt_time = apt.get('time', '')
                meeting_id = apt.get('id', '').replace('apt_', '')
                
                st.markdown(f"""
                    <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                                margin-bottom: 1rem; box-shadow: 0 4px 20px rgba(0,0,0,0.1);">
                        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 1rem;">
                            <div>
                                <div style="font-size: 1.1rem; font-weight: 700; color: #1e293b;">
                                    🎥 {'Dr. ' + apt.get('doctor_name', 'Unknown') if user_role == 'patient' else apt.get('patient_name', 'Unknown')}
                                </div>
                                <div style="color: #64748b; margin-top: 0.25rem;">
                                    📅 {apt_date} at {apt_time}
                                </div>
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                if st.button(f"🚀 Join Video Call", key=f"join_{apt.get('id', '')}", use_container_width=True):
                    st.markdown(f"""
                        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                    padding: 1.5rem; border-radius: 12px; margin-top: 1rem; color: white;">
                            <h4 style="color: white; margin: 0 0 1rem 0;">📹 Join Your Consultation</h4>
                            <p style="margin: 0 0 1rem 0;">Click the link below to join the video call:</p>
                            <div style="background: rgba(255,255,255,0.2); padding: 1rem; border-radius: 8px; 
                                        font-family: monospace; word-break: break-all;">
                                https://meet.jit.si/telemedicine-{meeting_id}
                            </div>
                            <p style="margin: 1rem 0 0 0; font-size: 0.9rem; opacity: 0.9;">
                                💡 Tip: Make sure your camera and microphone are enabled
                            </p>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 3rem; border-radius: 16px; text-align: center;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">🎥</div>
                    <h3 style="color: #1e293b; margin: 0;">No Upcoming Consultations</h3>
                    <p style="color: #64748b; margin: 0.5rem 0 0 0;">
                        Book an appointment to schedule a video consultation
                    </p>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Features info
        st.markdown("""
            <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                        box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                <h4 style="color: #1e293b; margin: 0 0 1rem 0;">✨ Video Consultation Features</h4>
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;">
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">🎥</div>
                        <div style="font-weight: 600; color: #1e293b;">HD Video</div>
                    </div>
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">🎤</div>
                        <div style="font-weight: 600; color: #1e293b;">Clear Audio</div>
                    </div>
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">🖥️</div>
                        <div style="font-weight: 600; color: #1e293b;">Screen Share</div>
                    </div>
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">💬</div>
                        <div style="font-weight: 600; color: #1e293b;">Live Chat</div>
                    </div>
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">📁</div>
                        <div style="font-weight: 600; color: #1e293b;">File Sharing</div>
                    </div>
                    <div style="text-align: center; padding: 1rem;">
                        <div style="font-size: 2rem;">🔒</div>
                        <div style="font-weight: 600; color: #1e293b;">Encrypted</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
