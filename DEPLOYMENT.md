# Deployment Guide

## 🚀 Deployment Options

### 1. Local Development

**Windows:**
```bash
run.bat
```

**Linux/Mac:**
```bash
chmod +x run.sh
./run.sh
```

**Manual:**
```bash
pip install -r requirements.txt
streamlit run app.py
```

### 2. Streamlit Cloud (Recommended for Quick Deployment)

📖 **For comprehensive Streamlit Cloud deployment guide, see [STREAMLIT_CLOUD_DEPLOYMENT.md](STREAMLIT_CLOUD_DEPLOYMENT.md)**

Streamlit Cloud is the easiest and most recommended way to deploy this application. It's free for public repositories and provides automatic HTTPS, deployments, and analytics.

#### Prerequisites
- GitHub account
- Repository pushed to GitHub (public or private)

#### Step-by-Step Deployment

1. **Prepare your repository:**
   ```bash
   # Initialize git if not already done
   git init
   
   # Add all files
   git add .
   
   # Commit changes
   git commit -m "Initial commit - Telemedicine Suite"
   
   # Add remote (replace with your repository URL)
   git remote add origin https://github.com/yourusername/telemedicine-suite.git
   
   # Push to GitHub
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud:**
   - Go to [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account
   - Click "New app" button
   - Fill in the deployment form:
     - **Repository:** Select your repository
     - **Branch:** Select `main` (or `master`)
     - **Main file path:** `app.py`
     - **App URL:** Choose a unique name (e.g., `telemedicine-suite`)
   - Click "Deploy"

3. **Configure App Settings (Optional):**
   - **Secrets:** Go to "Settings" → "Secrets" to add environment variables
     - Copy contents from `.streamlit/secrets.toml.example`
     - Add any required secrets (database URLs, API keys, etc.)
   - **Advanced Settings:**
     - Python version: 3.9+ (default)
     - Memory: Adjust if needed
     - Timeout: Adjust if needed

4. **Access your app:**
   - Your app will be live at: `https://your-app-name.streamlit.app`
   - Deployment typically takes 1-2 minutes
   - Updates are automatic on every git push

#### Streamlit Cloud Features
- ✅ Free hosting for public repositories
- ✅ Automatic HTTPS/SSL
- ✅ Automatic deployments on git push
- ✅ Built-in analytics and monitoring
- ✅ No server management
- ✅ Secrets management
- ✅ Custom domains (paid plans)

#### Important Notes for Streamlit Cloud
- **Data Persistence:** JSON files in `data/` directory persist but reset on redeployment
- **File System:** Ephemeral - files are reset on each deployment
- **Memory:** Limited by your plan (free tier: 1GB RAM)
- **Timeout:** Free tier has execution time limits
- **Recommendation:** For production, use a database or external storage

#### Troubleshooting Streamlit Cloud
- **App won't start:** Check logs in Streamlit Cloud dashboard
- **Import errors:** Ensure all dependencies are in `requirements.txt`
- **Data not persisting:** Consider using a database or external storage
- **Slow performance:** Optimize code, use caching (`@st.cache_data`)

### 3. Docker Deployment

**Build and Run:**
```bash
docker build -t telemedicine-suite .
docker run -p 8501:8501 -v $(pwd)/data:/app/data telemedicine-suite
```

**Using Docker Compose:**
```bash
docker-compose up -d
```

### 4. Heroku Deployment

1. **Create `Procfile`:**
   ```
   web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
   ```

2. **Create `setup.sh`:**
   ```bash
   mkdir -p ~/.streamlit/
   echo "\
   [server]\n\
   port = $PORT\n\
   enableCORS = false\n\
   headless = true\n\
   \n\
   " > ~/.streamlit/config.toml
   ```

3. **Deploy:**
   ```bash
   heroku create telemedicine-suite
   git push heroku main
   ```

### 5. AWS EC2 Deployment

1. **Launch EC2 instance** (Ubuntu recommended)
2. **SSH into instance:**
   ```bash
   ssh -i your-key.pem ubuntu@your-ec2-ip
   ```

3. **Install dependencies:**
   ```bash
   sudo apt update
   sudo apt install python3-pip -y
   pip3 install -r requirements.txt
   ```

4. **Run with systemd:**
   Create `/etc/systemd/system/telemedicine.service`:
   ```ini
   [Unit]
   Description=Telemedicine Suite
   After=network.target

   [Service]
   Type=simple
   User=ubuntu
   WorkingDirectory=/home/ubuntu/telemedicine_suite_complete
   ExecStart=/usr/bin/streamlit run app.py --server.port=8501 --server.address=0.0.0.0
   Restart=always

   [Install]
   WantedBy=multi-user.target
   ```

5. **Start service:**
   ```bash
   sudo systemctl start telemedicine
   sudo systemctl enable telemedicine
   ```

6. **Configure security group** to allow port 8501

### 6. Google Cloud Run

1. **Build container:**
   ```bash
   gcloud builds submit --tag gcr.io/PROJECT-ID/telemedicine-suite
   ```

2. **Deploy:**
   ```bash
   gcloud run deploy telemedicine-suite \
     --image gcr.io/PROJECT-ID/telemedicine-suite \
     --platform managed \
     --region us-central1 \
     --allow-unauthenticated
   ```

### 7. Azure App Service

1. **Create App Service:**
   ```bash
   az webapp create --resource-group myResourceGroup \
     --plan myAppServicePlan --name telemedicine-suite \
     --runtime "PYTHON:3.9"
   ```

2. **Deploy:**
   ```bash
   az webapp up --name telemedicine-suite \
     --resource-group myResourceGroup
   ```

## 🔒 Security Considerations

### For Production:

1. **Change default admin password** immediately
2. **Use environment variables** for sensitive data
3. **Enable HTTPS** (required for healthcare data)
4. **Implement proper authentication** (OAuth2, JWT)
5. **Use a production database** (PostgreSQL, MySQL)
6. **Enable audit logging**
7. **Regular security updates**
8. **HIPAA compliance** for healthcare data

### Environment Variables

Create `.env` file:
```
ADMIN_USERNAME=your_admin
ADMIN_PASSWORD=secure_password
DATABASE_URL=postgresql://user:pass@host/db
SECRET_KEY=your_secret_key
```

## 📊 Database Migration

For production, migrate from JSON to database:

1. **Install database driver:**
   ```bash
   pip install psycopg2-binary  # PostgreSQL
   # or
   pip install mysql-connector-python  # MySQL
   ```

2. **Update data loading functions** to use database queries
3. **Run migration script** to transfer existing data

## 🔄 Updates and Maintenance

### Updating the Application:
```bash
git pull origin main
pip install -r requirements.txt
# Restart service
```

### Backup Data:
```bash
# Backup JSON files
tar -czf backup-$(date +%Y%m%d).tar.gz data/
```

### Monitoring:
- Use Streamlit's built-in monitoring
- Set up application performance monitoring (APM)
- Configure alerts for errors

## 📝 Pre-Deployment Checklist

### General Checklist
- [ ] Change default admin credentials
- [ ] Review and update security settings
- [ ] Test all modules thoroughly
- [ ] Set up database (if migrating from JSON)
- [ ] Configure HTTPS/SSL certificates
- [ ] Set up backup strategy
- [ ] Configure monitoring and logging
- [ ] Review HIPAA compliance requirements
- [ ] Test deployment in staging environment
- [ ] Document deployment process
- [ ] Set up CI/CD pipeline (optional)

### Streamlit Cloud Specific Checklist
- [ ] Repository is pushed to GitHub
- [ ] `.streamlit/config.toml` is included in repository
- [ ] `requirements.txt` includes all dependencies
- [ ] All modules import correctly
- [ ] Test app runs locally without errors
- [ ] Secrets configured (if needed) in Streamlit Cloud settings
- [ ] App URL is set and accessible
- [ ] Verify data persistence strategy (consider database)
- [ ] Test all user roles (admin, patient, doctor)
- [ ] Verify all features work in deployed environment

## 🆘 Troubleshooting

### App won't start:
- Check Python version (3.8+)
- Verify all dependencies installed
- Check port availability

### Data not persisting:
- Verify data directory permissions
- Check disk space
- Review file system access

### Performance issues:
- Consider database migration
- Implement caching
- Scale horizontally with load balancer
