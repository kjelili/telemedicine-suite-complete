# Quick Start Guide

## 🚀 Getting Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

### Step 3: Login
- **Username:** `admin`
- **Password:** `admin123`

The application will automatically open in your browser at `http://localhost:8501`

## 📋 What You Can Do

### As Administrator:
1. **Manage Users** - Add new patients, doctors, or admins
2. **View System Statistics** - See overview of all system activity
3. **Generate Reports** - Create comprehensive system and patient reports
4. **Export Data** - Export all data in JSON format

### As Patient:
1. **Book Appointments** - Schedule consultations with doctors
2. **Record Vitals** - Track your health metrics
3. **View History** - See your appointment and vital signs history
4. **Send Messages** - Communicate securely with healthcare providers

### As Doctor:
1. **View Appointments** - See all scheduled consultations
2. **Monitor Patients** - View patient vital signs and records
3. **Communicate** - Send messages to patients
4. **Conduct Consultations** - Join video consultations

## 🐳 Docker Quick Start

### Using Docker Compose:
```bash
docker-compose up -d
```

### Using Docker directly:
```bash
docker build -t telemedicine-suite .
docker run -p 8501:8501 telemedicine-suite
```

## 🔧 Troubleshooting

### Port Already in Use
```bash
streamlit run app.py --server.port 8502
```

### Module Not Found
Make sure you're in the project root directory and all dependencies are installed:
```bash
pip install -r requirements.txt
```

### Data Not Saving
Ensure the `data/` directory exists and has write permissions:
```bash
mkdir -p data
```

## 📱 Testing the Application

1. **Login as Admin** - Use default credentials
2. **Create Test Users** - Add a patient and doctor
3. **Book Appointment** - Login as patient and book an appointment
4. **Record Vitals** - Add some vital signs data
5. **Send Messages** - Test secure messaging
6. **View Reports** - Generate analytics reports

## 🌐 Deployment Options

### Streamlit Cloud (Easiest)
1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Connect repository and deploy

### Other Platforms
- **Heroku** - Use Streamlit buildpack
- **AWS EC2** - Run as systemd service
- **Google Cloud Run** - Container deployment
- **Azure App Service** - Web app deployment

## 📚 Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Customize the application for your needs
- Integrate with video conferencing services
- Add database support for production use
- Implement proper authentication and security
