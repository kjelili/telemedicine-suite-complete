"""
Secure Messaging Module - Modern Styled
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

def messaging_page():
    """Secure Messaging page with modern styling"""
    
    # Page header
    st.markdown("""
        <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                    padding: 2rem; border-radius: 16px; margin-bottom: 2rem;
                    box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);">
            <h1 style="color: white; margin: 0; font-size: 2rem; font-weight: 800;">
                💬 Secure Messaging
            </h1>
            <p style="color: rgba(255,255,255,0.9); margin: 0.5rem 0 0 0;">
                Send and receive encrypted messages with healthcare providers
            </p>
        </div>
    """, unsafe_allow_html=True)
    
    messages = load_data("messages.json")
    users = load_data("users.json")
    
    user_id = st.session_state.user_id
    user_messages = [m for m in messages if m.get("sender_id") == user_id or m.get("recipient_id") == user_id]
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        # Conversations panel
        st.markdown("""
            <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 1rem;">
                <h3 style="color: #1e293b; margin: 0; font-size: 1.1rem; font-weight: 700;">
                    📨 Conversations
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        # Get unique conversation partners
        conversation_partners = set()
        for msg in user_messages:
            if msg.get("sender_id") == user_id:
                conversation_partners.add(msg.get("recipient_id"))
            else:
                conversation_partners.add(msg.get("sender_id"))
        
        selected_recipient = st.session_state.get("selected_recipient", None)
        
        if conversation_partners:
            for partner_id in conversation_partners:
                partner = next((u for u in users if u["id"] == partner_id), None)
                if partner:
                    partner_name = partner.get("name", partner.get("username", "Unknown"))
                    partner_role = partner.get("role", "user")
                    unread_count = len([m for m in user_messages 
                                       if (m.get("recipient_id") == user_id and m.get("sender_id") == partner_id and not m.get("read", False))])
                    
                    role_emoji = "👨‍⚕️" if partner_role == "doctor" else "👤" if partner_role == "patient" else "🔧"
                    
                    # Highlight if unread
                    badge = f'<span style="background: #f5576c; color: white; padding: 0.2rem 0.5rem; border-radius: 10px; font-size: 0.75rem; margin-left: 0.5rem;">{unread_count}</span>' if unread_count > 0 else ""
                    
                    is_selected = partner_id == selected_recipient
                    bg_color = "linear-gradient(135deg, #667eea 0%, #764ba2 100%)" if is_selected else "white"
                    text_color = "white" if is_selected else "#1e293b"
                    
                    st.markdown(f"""
                        <div style="background: {bg_color}; 
                                    padding: 0.75rem 1rem; border-radius: 10px; 
                                    margin-bottom: 0.5rem; cursor: pointer;
                                    box-shadow: 0 2px 8px rgba(0,0,0,0.08);">
                            <div style="color: {text_color}; font-weight: 600;">
                                {role_emoji} {partner_name} {badge}
                            </div>
                            <div style="color: {'rgba(255,255,255,0.8)' if is_selected else '#64748b'}; font-size: 0.8rem;">
                                {partner_role.title()}
                            </div>
                        </div>
                    """, unsafe_allow_html=True)
                    
                    if st.button(f"Open chat", key=f"conv_{partner_id}", use_container_width=True):
                        st.session_state.selected_recipient = partner_id
                        st.rerun()
        else:
            st.info("📭 No conversations yet")
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # New message section
        st.markdown("""
            <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                        padding: 1rem; border-radius: 12px; margin-bottom: 1rem;">
                <h3 style="color: #1e293b; margin: 0; font-size: 1.1rem; font-weight: 700;">
                    ✉️ New Message
                </h3>
            </div>
        """, unsafe_allow_html=True)
        
        recipient_options = {u["id"]: f"{u.get('name', u['username'])} ({u['role']})" 
                            for u in users if u["id"] != user_id}
        
        if recipient_options:
            selected_new_recipient = st.selectbox("Select Recipient", 
                                                 options=list(recipient_options.keys()),
                                                 format_func=lambda x: recipient_options[x])
            
            with st.form("new_message_form"):
                message_subject = st.text_input("📋 Subject")
                message_body = st.text_area("💬 Message", height=120)
                
                if st.form_submit_button("🚀 Send Message", use_container_width=True):
                    if message_body.strip():
                        new_message = {
                            "id": f"msg_{len(messages) + 1}_{datetime.now().strftime('%H%M%S')}",
                            "sender_id": user_id,
                            "sender_name": st.session_state.user_name,
                            "recipient_id": selected_new_recipient,
                            "subject": message_subject or "No Subject",
                            "body": message_body,
                            "read": False,
                            "created_at": datetime.now().isoformat()
                        }
                        messages.append(new_message)
                        save_data("messages.json", messages)
                        st.success("✅ Message sent!")
                        st.session_state.selected_recipient = selected_new_recipient
                        st.rerun()
                    else:
                        st.error("❌ Please enter a message")
        else:
            st.info("👥 No other users available")
    
    with col2:
        if selected_recipient:
            partner = next((u for u in users if u["id"] == selected_recipient), None)
            if partner:
                partner_name = partner.get('name', partner.get('username', 'Unknown'))
                partner_role = partner.get('role', 'user')
                role_emoji = "👨‍⚕️" if partner_role == "doctor" else "👤" if partner_role == "patient" else "🔧"
                
                # Chat header
                st.markdown(f"""
                    <div style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                                padding: 1.25rem; border-radius: 12px; margin-bottom: 1rem;
                                box-shadow: 0 4px 15px rgba(102, 126, 234, 0.2);">
                        <h3 style="color: white; margin: 0; font-weight: 700;">
                            {role_emoji} {partner_name}
                        </h3>
                        <p style="color: rgba(255,255,255,0.9); margin: 0.25rem 0 0 0; font-size: 0.9rem;">
                            {partner_role.title()} • Online
                        </p>
                    </div>
                """, unsafe_allow_html=True)
                
                # Get conversation messages
                conversation_messages = [m for m in user_messages 
                                       if (m.get("sender_id") == user_id and m.get("recipient_id") == selected_recipient) or
                                          (m.get("sender_id") == selected_recipient and m.get("recipient_id") == user_id)]
                conversation_messages.sort(key=lambda x: x.get("created_at", ""))
                
                # Message display area
                st.markdown("""
                    <div style="background: #f8fafc; padding: 1rem; border-radius: 12px; 
                                min-height: 300px; max-height: 400px; overflow-y: auto;
                                margin-bottom: 1rem;">
                """, unsafe_allow_html=True)
                
                if conversation_messages:
                    for msg in conversation_messages:
                        is_sender = msg.get("sender_id") == user_id
                        align = "flex-end" if is_sender else "flex-start"
                        bg_color = "linear-gradient(135deg, #667eea 0%, #764ba2 100%)" if is_sender else "white"
                        text_color = "white" if is_sender else "#1e293b"
                        border_radius = "18px 18px 4px 18px" if is_sender else "18px 18px 18px 4px"
                        shadow = "0 4px 15px rgba(102, 126, 234, 0.3)" if is_sender else "0 4px 15px rgba(0,0,0,0.08)"
                        
                        timestamp = msg.get('created_at', '')[:16].replace('T', ' ')
                        
                        st.markdown(f"""
                            <div style="display: flex; justify-content: {align}; margin-bottom: 1rem;">
                                <div style="background: {bg_color}; color: {text_color}; 
                                            padding: 1rem; border-radius: {border_radius}; 
                                            max-width: 75%; box-shadow: {shadow};">
                                    <div style="font-weight: 600; margin-bottom: 0.5rem;">
                                        {msg.get('subject', 'No Subject')}
                                    </div>
                                    <div style="line-height: 1.5;">
                                        {msg.get('body', '')}
                                    </div>
                                    <div style="font-size: 0.75rem; opacity: 0.7; margin-top: 0.5rem; text-align: right;">
                                        {timestamp}
                                    </div>
                                </div>
                            </div>
                        """, unsafe_allow_html=True)
                        
                        # Mark as read if recipient
                        if not is_sender and not msg.get("read", False):
                            msg["read"] = True
                            save_data("messages.json", messages)
                else:
                    st.markdown("""
                        <div style="text-align: center; color: #94a3b8; padding: 2rem;">
                            <div style="font-size: 3rem; margin-bottom: 1rem;">💬</div>
                            <p>No messages yet. Start the conversation!</p>
                        </div>
                    """, unsafe_allow_html=True)
                
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Reply form
                st.markdown("""
                    <div style="background: white; padding: 1rem; border-radius: 12px; 
                                box-shadow: 0 4px 15px rgba(0,0,0,0.08);">
                """, unsafe_allow_html=True)
                
                with st.form("reply_form"):
                    last_subject = conversation_messages[-1].get('subject', '') if conversation_messages else ''
                    reply_subject = st.text_input("Subject", value=f"Re: {last_subject}" if last_subject and not last_subject.startswith("Re:") else last_subject)
                    reply_body = st.text_area("Type your message...", height=80)
                    
                    if st.form_submit_button("📤 Send Reply", use_container_width=True):
                        if reply_body.strip():
                            new_message = {
                                "id": f"msg_{len(messages) + 1}_{datetime.now().strftime('%H%M%S')}",
                                "sender_id": user_id,
                                "sender_name": st.session_state.user_name,
                                "recipient_id": selected_recipient,
                                "subject": reply_subject or "No Subject",
                                "body": reply_body,
                                "read": False,
                                "created_at": datetime.now().isoformat()
                            }
                            messages.append(new_message)
                            save_data("messages.json", messages)
                            st.success("✅ Reply sent!")
                            st.rerun()
                        else:
                            st.error("❌ Please enter a message")
                
                st.markdown("</div>", unsafe_allow_html=True)
        else:
            # No conversation selected
            st.markdown("""
                <div style="background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%); 
                            padding: 3rem; border-radius: 16px; text-align: center;
                            min-height: 400px; display: flex; flex-direction: column; 
                            justify-content: center; align-items: center;">
                    <div style="font-size: 5rem; margin-bottom: 1rem;">💬</div>
                    <h3 style="color: #1e293b; margin: 0;">Select a Conversation</h3>
                    <p style="color: #64748b; margin: 0.5rem 0 0 0;">
                        Choose a conversation from the left panel or start a new message
                    </p>
                </div>
            """, unsafe_allow_html=True)
