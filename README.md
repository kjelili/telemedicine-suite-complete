# Comprehensive Telemedicine and Remote Monitoring Suite

A complete web-based telemedicine platform built with Streamlit, providing comprehensive healthcare management capabilities.

## Features

### 🏥 Core Modules

1. **Admin Dashboard**
   - User management (add, edit, delete users)
   - System overview and statistics
   - Appointment management
   - System settings

2. **Patient Portal**
   - Book appointments
   - View appointment history
   - Access medical records
   - Manage profile

3. **Virtual Consultation**
   - Schedule appointments with doctors
   - Video consultation integration (ready for Zoom/Twilio/Jitsi)
   - Appointment management
   - Consultation history

4. **Remote Monitoring**
   - Record vital signs (BP, heart rate, temperature, O2 saturation, weight, glucose)
   - View vital signs history
   - Analytics and trends
   - Visual charts and analytics

5. **Secure Messaging**
   - Encrypted messaging between patients and providers
   - Conversation management
   - Message history
   - Read/unread status

6. **Reporting & Analytics**
   - Comprehensive dashboards
   - Patient reports
   - System reports
   - Data export functionality
   - Visual analytics with charts

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Git (for cloning the repository)

### Local Setup

1. **Clone or download this repository:**
```bash
git clone <repository-url>
cd telemedicine_suite_complete
```

2. **Create a virtual environment (recommended):**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run the application:**
```bash
# Windows
run.bat

# Linux/Mac
chmod +x run.sh
./run.sh

# Or manually
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

### Quick Start Scripts

- **Windows:** Double-click `run.bat` or run it from command prompt
- **Linux/Mac:** Run `./run.sh` from terminal

## Default Login Credentials

- **Username:** `admin`
- **Password:** `admin123`
- **Role:** Administrator

## Usage

### For Administrators

1. Login with admin credentials
2. Access Admin Dashboard to manage users
3. View system-wide statistics and reports
4. Manage appointments and system settings

### For Patients

1. Login with patient credentials (created by admin)
2. Book appointments with available doctors
3. Record and view vital signs
4. Send secure messages to healthcare providers
5. View appointment history and medical records

### For Doctors

1. Login with doctor credentials (created by admin)
2. View scheduled appointments
3. Access patient vital signs and records
4. Communicate with patients via secure messaging
5. Conduct virtual consultations

## Project Structure

```
telemedicine_suite_complete/
├── app.py                          # Main Streamlit application
├── modules/
│   ├── __init__.py
│   ├── admin_dashboard.py          # Admin dashboard module
│   ├── secure_messaging.py         # Messaging module
│   ├── virtual_consultation.py     # Consultation module
│   ├── remote_monitoring.py        # Monitoring module
│   └── reporting_analytics.py      # Analytics module
├── .streamlit/
│   ├── config.toml                 # Streamlit configuration
│   └── secrets.toml.example        # Secrets template
├── data/                           # Data storage (JSON files)
│   ├── users.json
│   ├── appointments.json
│   ├── messages.json
│   ├── vitals.json
│   └── reports.json
├── requirements.txt                # Python dependencies
├── Dockerfile                      # Docker configuration
├── docker-compose.yml              # Docker Compose configuration
├── .gitignore                      # Git ignore rules
├── README.md                       # This file
├── QUICKSTART.md                   # Quick start guide
└── DEPLOYMENT.md                   # Detailed deployment guide
```

## Data Storage

The application uses JSON files for data storage (located in the `data/` directory). For production use, consider migrating to a proper database like PostgreSQL or MySQL.

**Important Notes:**
- On Streamlit Cloud, data files persist between sessions but are reset on redeployment
- For production, use a database or external storage (S3, etc.)
- Consider implementing data backup strategies

## Deployment

### Local Deployment

Simply run:
```bash
streamlit run app.py
```

### Streamlit Cloud Deployment (Recommended)

Streamlit Cloud is the easiest way to deploy your telemedicine suite. 

📖 **For detailed instructions, see [STREAMLIT_CLOUD_DEPLOYMENT.md](STREAMLIT_CLOUD_DEPLOYMENT.md)**

Quick steps:

1. **Prepare your repository:**
   - Ensure all files are committed to Git
   - Push to GitHub (public or private repository)
   - Make sure `.streamlit/config.toml` is included in your repository

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository and branch (usually `main` or `master`)
   - Set the main file path to `app.py`
   - Click "Deploy"

3. **Configure secrets (optional):**
   - In your app settings on Streamlit Cloud, go to "Secrets"
   - Add any required secrets (see `.streamlit/secrets.toml.example`)
   - Secrets are automatically available as `st.secrets` in your app

4. **Your app will be live at:**
   - `https://your-app-name.streamlit.app`

**Note:** Streamlit Cloud provides:
- Free hosting for public repositories
- Automatic HTTPS
- Automatic deployments on git push
- Built-in analytics
- No server management required

### Docker Deployment

Create a `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

HEALTHCHECK CMD curl --fail http://localhost:8501/_stcore/health

ENTRYPOINT ["streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t telemedicine-suite .
docker run -p 8501:8501 telemedicine-suite
```

### Other Cloud Platforms

The application can be deployed on:
- **Heroku**: Use the Streamlit buildpack
- **AWS EC2**: Run as a service with systemd
- **Google Cloud Run**: Containerize and deploy
- **Azure App Service**: Deploy as a web app

## Security Considerations

⚠️ **Important:** This is a demo application. For production use:

1. **Implement proper authentication:**
   - Use OAuth2 or JWT tokens
   - Implement password hashing with bcrypt
   - Add session management

2. **Database Security:**
   - Use parameterized queries
   - Implement proper access controls
   - Regular backups

3. **Data Encryption:**
   - Encrypt sensitive data at rest
   - Use HTTPS for all communications
   - Implement end-to-end encryption for messages

4. **Compliance:**
   - Ensure HIPAA compliance for healthcare data
   - Implement audit logging
   - Regular security audits

## Video Consultation Integration

The virtual consultation module is ready for integration with:
- **Zoom API**: For enterprise video calls
- **Twilio Video**: For custom video solutions
- **Jitsi Meet**: Open-source video conferencing
- **WebRTC**: For peer-to-peer video

Example integration code is provided in the consultation module.

## Customization

### Adding New Features

1. Create a new module in the `modules/` directory
2. Import and add it to the main navigation in `app.py`
3. Update the sidebar navigation

### Styling

Modify the CSS in `app.py` or create a separate CSS file and load it using:
```python
with open('style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)
```

## Troubleshooting

### Port Already in Use
If port 8501 is already in use, you have two options:

**Option 1: Use a different port**
```bash
streamlit run app.py --server.port 8502
```

**Option 2: Stop the existing process (Windows)**
```bash
# Run the helper script
stop_streamlit.bat

# Or manually find and kill the process
netstat -ano | findstr :8501
taskkill /F /PID <PID_NUMBER>
```

### Module Import Errors
Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Data Not Persisting
Check that the `data/` directory exists and has write permissions.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source and available for educational and commercial use.

## Support

For issues and questions, please open an issue on the repository.

## Future Enhancements

- [ ] Database integration (PostgreSQL/MySQL)
- [ ] Real-time video consultation
- [ ] Mobile app integration
- [ ] AI-powered health insights
- [ ] Integration with medical devices
- [ ] Electronic Health Records (EHR) system
- [ ] Prescription management
- [ ] Billing and payment integration
- [ ] Multi-language support
- [ ] Advanced analytics and ML predictions
