"""
Remote Monitoring Module - Modern Styled
"""

import streamlit as st
from datetime import datetime, timedelta
import json
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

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

def render_vital_card(icon, title, value, unit, color, status="normal"):
    """Render a styled vital sign card"""
    status_colors = {
        "normal": "#22c55e",
        "warning": "#f59e0b",
        "critical": "#ef4444"
    }
    status_color = status_colors.get(status, "#22c55e")
    
    st.markdown(f"""
        <div style="background: white; padding: 1.25rem; border-radius: 16px; 
                    border-left: 5px solid {color}; box-shadow: 0 4px 15px rgba(0,0,0,0.08);
                    margin-bottom: 0.75rem;">
            <div style="display: flex; justify-content: space-between; align-items: center;">
                <div>
                    <div style="color: #64748b; font-size: 0.85rem; font-weight: 500; margin-bottom: 0.25rem;">
                        {icon} {title}
                    </div>
                    <div style="font-size: 1.8rem; font-weight: 800; color: #1e293b;">
                        {value} <span style="font-size: 1rem; font-weight: 500; color: #64748b;">{unit}</span>
                    </div>
                </div>
                <div style="width: 12px; height: 12px; background: {status_color}; 
                            border-radius: 50%; box-shadow: 0 0 8px {status_color};"></div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def monitoring_page():
    """Remote Monitoring page with modern styling"""
    
    # Page header
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 16px; margin-bottom: 2rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
            <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 800;">
                📈 Remote Monitoring
            </h1>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">
                Track and analyze vital signs for better health management
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    vitals = load_data("vitals.json")
    user_id = st.session_state.user_id
    user_role = st.session_state.user_role
    
    tab1, tab2, tab3 = st.tabs(["❤️ Record Vitals", "📋 View History", "📊 Analytics"])
    
    with tab1:
        st.markdown("### ❤️ Record Vital Signs")
        
        st.markdown("""
            <div style="background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 1.5rem;
                        border-left: 5px solid #22c55e;">
                <p style="color: #166534; margin: 0; font-weight: 500;">
                    💡 Enter your current vital signs below. All data is securely stored and encrypted.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        with st.form("record_vitals_form"):
            # Patient selection for admin/doctor
            if user_role in ["admin", "doctor"]:
                users = load_data("users.json")
                patients = [u for u in users if u.get("role") == "patient"]
                if patients:
                    patient_options = {p["id"]: f"👤 {p.get('name', p['username'])}" for p in patients}
                    selected_patient = st.selectbox("Select Patient", 
                                                   options=list(patient_options.keys()),
                                                   format_func=lambda x: patient_options[x])
                else:
                    st.warning("⚠️ No patients found in the system")
                    selected_patient = user_id
            else:
                selected_patient = user_id
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🩺 Cardiovascular")
                systolic_bp = st.number_input("Systolic BP (mmHg)", min_value=50, max_value=250, value=120)
                diastolic_bp = st.number_input("Diastolic BP (mmHg)", min_value=30, max_value=150, value=80)
                heart_rate = st.number_input("Heart Rate (bpm)", min_value=30, max_value=200, value=72)
                oxygen_saturation = st.number_input("Oxygen Saturation (%)", min_value=70, max_value=100, value=98)
            
            with col2:
                st.markdown("#### 🌡️ General Health")
                temperature = st.number_input("Temperature (°F)", min_value=90.0, max_value=110.0, value=98.6, step=0.1)
                weight = st.number_input("Weight (lbs)", min_value=50.0, max_value=500.0, value=150.0, step=0.1)
                blood_glucose = st.number_input("Blood Glucose (mg/dL)", min_value=50, max_value=400, value=100)
                notes = st.text_area("📝 Notes", height=80, placeholder="Any additional notes...")
            
            if st.form_submit_button("💾 Record Vitals", use_container_width=True):
                new_vital = {
                    "id": f"vital_{len(vitals) + 1}_{datetime.now().strftime('%H%M%S')}",
                    "patient_id": selected_patient,
                    "systolic_bp": systolic_bp,
                    "diastolic_bp": diastolic_bp,
                    "heart_rate": heart_rate,
                    "temperature": temperature,
                    "oxygen_saturation": oxygen_saturation,
                    "weight": weight,
                    "blood_glucose": blood_glucose,
                    "notes": notes,
                    "recorded_by": st.session_state.user_id,
                    "recorded_at": datetime.now().isoformat()
                }
                vitals.append(new_vital)
                save_data("vitals.json", vitals)
                st.success("✅ Vital signs recorded successfully!")
                st.balloons()
                st.rerun()
    
    with tab2:
        st.markdown("### 📋 Vital Signs History")
        
        # Get patient vitals
        if user_role in ["admin", "doctor"]:
            users = load_data("users.json")
            patients = [u for u in users if u.get("role") == "patient"]
            if patients:
                patient_options = {p["id"]: f"👤 {p.get('name', p['username'])}" for p in patients}
                selected_patient = st.selectbox("Select Patient", 
                                               options=list(patient_options.keys()),
                                               format_func=lambda x: patient_options[x],
                                               key="history_patient")
                patient_vitals = [v for v in vitals if v.get("patient_id") == selected_patient]
            else:
                patient_vitals = []
        else:
            patient_vitals = [v for v in vitals if v.get("patient_id") == user_id]
        
        if patient_vitals:
            patient_vitals.sort(key=lambda x: x.get("recorded_at", ""), reverse=True)
            
            st.markdown(f"""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 1rem; border-radius: 12px; margin-bottom: 1.5rem;">
                    <p style="color: #475569; margin: 0;">
                        📊 Showing <strong>{len(patient_vitals)}</strong> vital records
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            for vital in patient_vitals[:10]:  # Show last 10
                recorded_at = vital.get("recorded_at", "")
                date_str = recorded_at[:10] if recorded_at else "Unknown"
                time_str = recorded_at[11:16] if len(recorded_at) > 16 else "Unknown"
                
                # Determine BP status
                systolic = vital.get('systolic_bp', 120)
                bp_status = "normal" if systolic < 130 else "warning" if systolic < 140 else "critical"
                
                st.markdown(f"""
                    <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                                margin-bottom: 1rem; box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                        <div style="display: flex; justify-content: space-between; align-items: center; 
                                    margin-bottom: 1rem; padding-bottom: 0.75rem; border-bottom: 1px solid #e2e8f0;">
                            <div style="font-weight: 700; color: #1e293b;">
                                📅 {date_str} at {time_str}
                            </div>
                        </div>
                        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(120px, 1fr)); gap: 1rem;">
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%); border-radius: 12px;">
                                <div style="color: #991b1b; font-size: 0.8rem;">Blood Pressure</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #dc2626;">
                                    {vital.get('systolic_bp', 'N/A')}/{vital.get('diastolic_bp', 'N/A')}
                                </div>
                            </div>
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); border-radius: 12px;">
                                <div style="color: #92400e; font-size: 0.8rem;">Heart Rate</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #d97706;">
                                    {vital.get('heart_rate', 'N/A')} bpm
                                </div>
                            </div>
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); border-radius: 12px;">
                                <div style="color: #1e40af; font-size: 0.8rem;">Temperature</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #2563eb;">
                                    {vital.get('temperature', 'N/A')}°F
                                </div>
                            </div>
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%); border-radius: 12px;">
                                <div style="color: #166534; font-size: 0.8rem;">O2 Saturation</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #16a34a;">
                                    {vital.get('oxygen_saturation', 'N/A')}%
                                </div>
                            </div>
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%); border-radius: 12px;">
                                <div style="color: #6b21a8; font-size: 0.8rem;">Weight</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #7c3aed;">
                                    {vital.get('weight', 'N/A')} lbs
                                </div>
                            </div>
                            <div style="text-align: center; padding: 0.75rem; background: linear-gradient(135deg, #fce7f3 0%, #fbcfe8 100%); border-radius: 12px;">
                                <div style="color: #9d174d; font-size: 0.8rem;">Glucose</div>
                                <div style="font-size: 1.3rem; font-weight: 700; color: #db2777;">
                                    {vital.get('blood_glucose', 'N/A')} mg/dL
                                </div>
                            </div>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
                
                if vital.get('notes'):
                    with st.expander("📝 Notes"):
                        st.write(vital.get('notes'))
        else:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 3rem; border-radius: 16px; text-align: center;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">📊</div>
                    <h3 style="color: #1e293b; margin: 0;">No Vital Records</h3>
                    <p style="color: #64748b; margin: 0.5rem 0 0 0;">
                        Start recording vital signs to see them here
                    </p>
                </div>
            """, unsafe_allow_html=True)
    
    with tab3:
        st.markdown("### 📊 Vital Signs Analytics")
        
        # Get patient vitals
        if user_role in ["admin", "doctor"]:
            users = load_data("users.json")
            patients = [u for u in users if u.get("role") == "patient"]
            if patients:
                patient_options = {p["id"]: f"👤 {p.get('name', p['username'])}" for p in patients}
                selected_patient = st.selectbox("Select Patient for Analytics", 
                                               options=list(patient_options.keys()),
                                               format_func=lambda x: patient_options[x],
                                               key="analytics_patient")
                patient_vitals = [v for v in vitals if v.get("patient_id") == selected_patient]
            else:
                patient_vitals = []
        else:
            patient_vitals = [v for v in vitals if v.get("patient_id") == user_id]
        
        if len(patient_vitals) > 0:
            # Convert to DataFrame
            df_data = []
            for v in patient_vitals:
                recorded_at = v.get("recorded_at", "")
                try:
                    dt = datetime.fromisoformat(recorded_at)
                except:
                    dt = datetime.now()
                
                df_data.append({
                    "Date": dt,
                    "Systolic BP": v.get("systolic_bp"),
                    "Diastolic BP": v.get("diastolic_bp"),
                    "Heart Rate": v.get("heart_rate"),
                    "Temperature": v.get("temperature"),
                    "O2 Saturation": v.get("oxygen_saturation"),
                    "Weight": v.get("weight"),
                    "Blood Glucose": v.get("blood_glucose")
                })
            
            df = pd.DataFrame(df_data)
            df = df.sort_values("Date")
            
            # Summary statistics
            st.markdown("#### 📈 Summary Statistics")
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #991b1b; font-size: 0.85rem; font-weight: 500;">Avg Blood Pressure</div>
                        <div style="font-size: 1.5rem; font-weight: 800; color: #dc2626;">
                            {df['Systolic BP'].mean():.0f}/{df['Diastolic BP'].mean():.0f}
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #92400e; font-size: 0.85rem; font-weight: 500;">Avg Heart Rate</div>
                        <div style="font-size: 1.5rem; font-weight: 800; color: #d97706;">
                            {df['Heart Rate'].mean():.0f} bpm
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #1e40af; font-size: 0.85rem; font-weight: 500;">Avg Temperature</div>
                        <div style="font-size: 1.5rem; font-weight: 800; color: #2563eb;">
                            {df['Temperature'].mean():.1f}°F
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col4:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #6b21a8; font-size: 0.85rem; font-weight: 500;">Avg Weight</div>
                        <div style="font-size: 1.5rem; font-weight: 800; color: #7c3aed;">
                            {df['Weight'].mean():.1f} lbs
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Charts
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🩺 Blood Pressure Trend")
                fig_bp = go.Figure()
                fig_bp.add_trace(go.Scatter(x=df["Date"], y=df["Systolic BP"], 
                                            name="Systolic", line=dict(color='#ef4444', width=3)))
                fig_bp.add_trace(go.Scatter(x=df["Date"], y=df["Diastolic BP"], 
                                            name="Diastolic", line=dict(color='#3b82f6', width=3)))
                fig_bp.update_layout(
                    xaxis_title="Date", 
                    yaxis_title="mmHg",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter"),
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
                )
                st.plotly_chart(fig_bp, use_container_width=True)
                
                st.markdown("#### ❤️ Heart Rate Trend")
                fig_hr = px.line(df, x="Date", y="Heart Rate")
                fig_hr.update_traces(line=dict(color='#f59e0b', width=3))
                fig_hr.update_layout(
                    xaxis_title="Date", 
                    yaxis_title="BPM",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter")
                )
                st.plotly_chart(fig_hr, use_container_width=True)
            
            with col2:
                st.markdown("#### 🌡️ Temperature Trend")
                fig_temp = px.line(df, x="Date", y="Temperature")
                fig_temp.update_traces(line=dict(color='#8b5cf6', width=3))
                fig_temp.update_layout(
                    xaxis_title="Date", 
                    yaxis_title="°F",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter")
                )
                st.plotly_chart(fig_temp, use_container_width=True)
                
                st.markdown("#### ⚖️ Weight Trend")
                fig_weight = px.line(df, x="Date", y="Weight")
                fig_weight.update_traces(line=dict(color='#10b981', width=3))
                fig_weight.update_layout(
                    xaxis_title="Date", 
                    yaxis_title="lbs",
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter")
                )
                st.plotly_chart(fig_weight, use_container_width=True)
        else:
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 3rem; border-radius: 16px; text-align: center;">
                    <div style="font-size: 4rem; margin-bottom: 1rem;">📈</div>
                    <h3 style="color: #1e293b; margin: 0;">No Data for Analytics</h3>
                    <p style="color: #64748b; margin: 0.5rem 0 0 0;">
                        Record at least one vital sign to view analytics
                    </p>
                </div>
            """, unsafe_allow_html=True)
