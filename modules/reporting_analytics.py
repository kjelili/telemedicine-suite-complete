"""
Reporting & Analytics Module - Modern Styled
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

def render_kpi_card(icon, title, value, color, subtitle=""):
    """Render a styled KPI card"""
    st.markdown(f"""
        <div style="background: {color}; 
                    padding: 1.5rem; border-radius: 16px; 
                    color: white; text-align: center;
                    box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);">
            <div style="font-size: 2rem; margin-bottom: 0.5rem;">{icon}</div>
            <div style="font-size: 2.5rem; font-weight: 800; margin-bottom: 0.25rem;">
                {value}
            </div>
            <div style="font-size: 0.9rem; opacity: 0.9; font-weight: 500;">
                {title}
            </div>
            {f'<div style="font-size: 0.8rem; opacity: 0.7; margin-top: 0.25rem;">{subtitle}</div>' if subtitle else ''}
        </div>
    """, unsafe_allow_html=True)

def analytics_page():
    """Reporting & Analytics page with modern styling"""
    
    # Page header
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 16px; margin-bottom: 2rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
            <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 800;">
                📊 Reporting & Analytics
            </h1>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">
                Comprehensive insights and data-driven healthcare reports
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    # Check if user is admin
    if st.session_state.user_role != "admin":
        st.markdown("""
            <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); 
                        padding: 1.5rem; border-radius: 12px; border-left: 5px solid #f59e0b;">
                <h4 style="color: #92400e; margin: 0;">⚠️ Access Restricted</h4>
                <p style="color: #a16207; margin: 0.5rem 0 0 0;">
                    This section is only accessible to administrators.
                </p>
            </div>
        """, unsafe_allow_html=True)
        return
    
    tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "👤 Patient Reports", "🏥 System Reports", "📤 Export Data"])
    
    with tab1:
        st.markdown("### 📊 Analytics Dashboard")
        
        # Load all data
        patients = load_data("patients.json")
        appointments = load_data("appointments.json")
        messages = load_data("messages.json")
        vitals = load_data("vitals.json")
        users = load_data("users.json")
        
        # KPI Cards
        col1, col2, col3, col4, col5 = st.columns(5)
        
        kpis = [
            ("👥", "Total Users", len(users), "linear-gradient(135deg, #667eea 0%, #764ba2 100%)", ""),
            ("🏥", "Patients", len([u for u in users if u.get('role') == 'patient']), "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)", ""),
            ("📅", "Appointments", len([a for a in appointments if a.get('status') == 'scheduled']), "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)", "Scheduled"),
            ("💬", "Messages", len(messages), "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)", ""),
            ("❤️", "Vitals", len(vitals), "linear-gradient(135deg, #fa709a 0%, #fee140 100%)", "Records")
        ]
        
        for col, (icon, title, value, color, subtitle) in zip([col1, col2, col3, col4, col5], kpis):
            with col:
                render_kpi_card(icon, title, value, color, subtitle)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Appointment Statistics
        st.markdown("### 📅 Appointment Analytics")
        
        if appointments:
            col1, col2 = st.columns(2)
            
            with col1:
                # Status distribution
                status_counts = {}
                for apt in appointments:
                    status = apt.get("status", "unknown")
                    status_counts[status] = status_counts.get(status, 0) + 1
                
                colors = {'scheduled': '#4facfe', 'completed': '#38ef7d', 'cancelled': '#f5576c', 'unknown': '#94a3b8'}
                fig_status = px.pie(
                    values=list(status_counts.values()), 
                    names=list(status_counts.keys()),
                    title="📊 Appointment Status Distribution",
                    color=list(status_counts.keys()),
                    color_discrete_map=colors
                )
                fig_status.update_layout(
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter")
                )
                fig_status.update_traces(textposition='inside', textinfo='percent+label')
                st.plotly_chart(fig_status, use_container_width=True)
            
            with col2:
                # Type distribution
                type_counts = {}
                for apt in appointments:
                    apt_type = apt.get("appointment_type", "Unknown")
                    type_counts[apt_type] = type_counts.get(apt_type, 0) + 1
                
                fig_type = px.bar(
                    x=list(type_counts.keys()), 
                    y=list(type_counts.values()),
                    title="📋 Appointments by Type",
                    labels={"x": "Appointment Type", "y": "Count"},
                    color=list(type_counts.values()),
                    color_continuous_scale="Viridis"
                )
                fig_type.update_layout(
                    showlegend=False,
                    plot_bgcolor='rgba(0,0,0,0)',
                    paper_bgcolor='rgba(0,0,0,0)',
                    font=dict(family="Inter")
                )
                st.plotly_chart(fig_type, use_container_width=True)
            
            # Timeline
            if len(appointments) > 0:
                apt_dates = [apt.get("date", "") for apt in appointments if apt.get("date")]
                if apt_dates:
                    date_counts = pd.Series(apt_dates).value_counts().sort_index()
                    fig_timeline = px.area(
                        x=date_counts.index, 
                        y=date_counts.values,
                        title="📈 Appointments Over Time",
                        labels={"x": "Date", "y": "Number of Appointments"}
                    )
                    fig_timeline.update_traces(fill='tozeroy', line_color='#667eea')
                    fig_timeline.update_layout(
                        plot_bgcolor='rgba(0,0,0,0)',
                        paper_bgcolor='rgba(0,0,0,0)',
                        font=dict(family="Inter")
                    )
                    st.plotly_chart(fig_timeline, use_container_width=True)
        else:
            st.info("📭 No appointment data available")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Vital Signs Analytics
        st.markdown("### ❤️ Vital Signs Overview")
        
        if vitals:
            avg_systolic = sum(v.get("systolic_bp", 0) for v in vitals) / len(vitals)
            avg_diastolic = sum(v.get("diastolic_bp", 0) for v in vitals) / len(vitals)
            avg_hr = sum(v.get("heart_rate", 0) for v in vitals) / len(vitals)
            avg_temp = sum(v.get("temperature", 0) for v in vitals) / len(vitals)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #991b1b; font-size: 0.9rem; font-weight: 600;">🩺 Avg Systolic BP</div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #dc2626;">
                            {avg_systolic:.0f} <span style="font-size: 1rem;">mmHg</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col2:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #1e40af; font-size: 0.9rem; font-weight: 600;">🩺 Avg Diastolic BP</div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #2563eb;">
                            {avg_diastolic:.0f} <span style="font-size: 1rem;">mmHg</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col3:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #92400e; font-size: 0.9rem; font-weight: 600;">❤️ Avg Heart Rate</div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #d97706;">
                            {avg_hr:.0f} <span style="font-size: 1rem;">bpm</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
            with col4:
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #f3e8ff 0%, #e9d5ff 100%); 
                                padding: 1.25rem; border-radius: 12px; text-align: center;">
                        <div style="color: #6b21a8; font-size: 0.9rem; font-weight: 600;">🌡️ Avg Temperature</div>
                        <div style="font-size: 1.8rem; font-weight: 800; color: #7c3aed;">
                            {avg_temp:.1f} <span style="font-size: 1rem;">°F</span>
                        </div>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.info("📭 No vital signs data available")
    
    with tab2:
        st.markdown("### 👤 Patient Reports")
        
        users = load_data("users.json")
        patients = [u for u in users if u.get("role") == "patient"]
        
        if patients:
            selected_patient = st.selectbox(
                "Select Patient", 
                options=[p["id"] for p in patients],
                format_func=lambda x: f"👤 {next((p.get('name', p['username']) for p in patients if p['id'] == x), 'Unknown')}"
            )
            
            patient_info = next((p for p in patients if p["id"] == selected_patient), {})
            
            # Patient info card
            st.markdown(f"""
                <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                            box-shadow: 0 4px 15px rgba(0,0,0,0.08); margin-bottom: 1.5rem;
                            border-left: 5px solid #667eea;">
                    <h3 style="color: #1e293b; margin: 0 0 0.5rem 0;">
                        👤 {patient_info.get('name', patient_info.get('username', 'Unknown'))}
                    </h3>
                    <div style="color: #64748b;">
                        📧 {patient_info.get('email', 'N/A')} • 📱 {patient_info.get('phone', 'N/A')}
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Patient statistics
            patient_appointments = [a for a in load_data("appointments.json") 
                                  if a.get("patient_id") == selected_patient]
            patient_vitals = [v for v in load_data("vitals.json") 
                             if v.get("patient_id") == selected_patient]
            patient_messages = [m for m in load_data("messages.json") 
                              if m.get("sender_id") == selected_patient or m.get("recipient_id") == selected_patient]
            
            col1, col2, col3 = st.columns(3)
            with col1:
                render_kpi_card("📅", "Appointments", len(patient_appointments), 
                               "linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)")
            with col2:
                render_kpi_card("❤️", "Vital Records", len(patient_vitals), 
                               "linear-gradient(135deg, #f093fb 0%, #f5576c 100%)")
            with col3:
                render_kpi_card("💬", "Messages", len(patient_messages), 
                               "linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)")
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Generate report
            if st.button("📄 Generate Full Report", use_container_width=True):
                report = {
                    "patient_id": selected_patient,
                    "patient_name": patient_info.get('name', 'Unknown'),
                    "generated_at": datetime.now().isoformat(),
                    "appointments": len(patient_appointments),
                    "vitals": len(patient_vitals),
                    "messages": len(patient_messages),
                    "status": "completed"
                }
                
                reports = load_data("reports.json")
                reports.append(report)
                save_data("reports.json", reports)
                st.success("✅ Report generated successfully!")
                st.balloons()
        else:
            st.info("📭 No patients found in the system")
    
    with tab3:
        st.markdown("### 🏥 System Reports")
        
        st.markdown("""
            <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 1.5rem;">
                <p style="color: #475569; margin: 0;">
                    📊 Generate comprehensive system reports for the selected date range.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        # Date range selector
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("📅 Start Date", value=datetime.now().date() - timedelta(days=30))
        with col2:
            end_date = st.date_input("📅 End Date", value=datetime.now().date())
        
        # Generate system report
        if st.button("📊 Generate System Report", use_container_width=True):
            appointments = load_data("appointments.json")
            messages = load_data("messages.json")
            vitals = load_data("vitals.json")
            
            # Filter by date range
            filtered_appointments = []
            for apt in appointments:
                apt_date = apt.get("date", "")
                if apt_date:
                    try:
                        apt_dt = datetime.strptime(apt_date, "%Y-%m-%d").date()
                        if start_date <= apt_dt <= end_date:
                            filtered_appointments.append(apt)
                    except:
                        pass
            
            st.markdown(f"""
                <div style="background: white; padding: 1.5rem; border-radius: 16px; 
                            box-shadow: 0 4px 15px rgba(0,0,0,0.08); margin-top: 1.5rem;
                            border-left: 5px solid #22c55e;">
                    <h3 style="color: #1e293b; margin: 0 0 1rem 0;">📊 System Report Summary</h3>
                    <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 1rem;">
                        <div>
                            <div style="color: #64748b; font-size: 0.85rem;">Period</div>
                            <div style="font-weight: 700; color: #1e293b;">{start_date} to {end_date}</div>
                        </div>
                        <div>
                            <div style="color: #64748b; font-size: 0.85rem;">Appointments</div>
                            <div style="font-weight: 700; color: #1e293b;">{len(filtered_appointments)}</div>
                        </div>
                        <div>
                            <div style="color: #64748b; font-size: 0.85rem;">Messages</div>
                            <div style="font-weight: 700; color: #1e293b;">{len(messages)}</div>
                        </div>
                        <div>
                            <div style="color: #64748b; font-size: 0.85rem;">Vital Records</div>
                            <div style="font-weight: 700; color: #1e293b;">{len(vitals)}</div>
                        </div>
                    </div>
                </div>
            """, unsafe_allow_html=True)
            
            # Save report
            report = {
                "type": "system",
                "start_date": start_date.isoformat(),
                "end_date": end_date.isoformat(),
                "appointments": len(filtered_appointments),
                "messages": len(messages),
                "vitals": len(vitals),
                "generated_at": datetime.now().isoformat()
            }
            
            reports = load_data("reports.json")
            reports.append(report)
            save_data("reports.json", reports)
            st.success("✅ System report generated and saved!")
    
    with tab4:
        st.markdown("### 📤 Export Data")
        
        st.markdown("""
            <div style="background: linear-gradient(135deg, #dbeafe 0%, #bfdbfe 100%); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 1.5rem;
                        border-left: 5px solid #3b82f6;">
                <p style="color: #1e40af; margin: 0; font-weight: 500;">
                    💾 Select the data types you want to export and download them as JSON.
                </p>
            </div>
        """, unsafe_allow_html=True)
        
        export_options = st.multiselect(
            "Select data to export", 
            ["Users", "Appointments", "Messages", "Vital Signs", "Reports"],
            help="Choose one or more data types to include in your export"
        )
        
        if st.button("📥 Export Selected Data", use_container_width=True):
            if export_options:
                export_data = {}
                
                if "Users" in export_options:
                    export_data["users"] = load_data("users.json")
                if "Appointments" in export_options:
                    export_data["appointments"] = load_data("appointments.json")
                if "Messages" in export_options:
                    export_data["messages"] = load_data("messages.json")
                if "Vital Signs" in export_options:
                    export_data["vitals"] = load_data("vitals.json")
                if "Reports" in export_options:
                    export_data["reports"] = load_data("reports.json")
                
                json_str = json.dumps(export_data, indent=2)
                
                st.download_button(
                    label="⬇️ Download JSON File",
                    data=json_str,
                    file_name=f"telemedicine_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                    mime="application/json",
                    use_container_width=True
                )
                
                # Preview
                if "Appointments" in export_options and export_data.get("appointments"):
                    st.markdown("#### 📋 Appointments Preview")
                    df = pd.DataFrame(export_data["appointments"])
                    st.dataframe(df, use_container_width=True)
            else:
                st.warning("⚠️ Please select at least one data type to export")
