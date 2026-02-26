# Streamlit Cloud Deployment Guide

This guide provides step-by-step instructions for deploying the Telemedicine Suite on Streamlit Cloud.

## 🚀 Quick Deployment (5 Minutes)

### Step 1: Prepare Your Repository

1. **Ensure all files are committed:**
   ```bash
   git status
   git add .
   git commit -m "Ready for Streamlit Cloud deployment"
   ```

2. **Push to GitHub:**
   ```bash
   git push origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud:**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

2. **Create New App:**
   - Click "New app" button
   - Fill in the form:
     - **Repository:** Select your repository
     - **Branch:** `main` (or `master`)
     - **Main file path:** `app.py`
     - **App URL:** Choose a unique name (e.g., `telemedicine-suite`)

3. **Click "Deploy"**

4. **Wait for deployment** (usually 1-2 minutes)

5. **Access your app:**
   - Your app will be live at: `https://your-app-name.streamlit.app`

## ✅ Pre-Deployment Checklist

Before deploying, ensure:

- [x] All code is committed and pushed to GitHub
- [x] `.streamlit/config.toml` exists in repository
- [x] `requirements.txt` includes all dependencies
- [x] App runs successfully locally
- [x] No hardcoded secrets or credentials
- [x] Data directory structure is correct

## 🔧 Configuration

### Streamlit Configuration

The `.streamlit/config.toml` file is already configured with optimal settings:
- Headless mode enabled
- CORS disabled
- XSRF protection enabled
- Custom theme colors

### Secrets Management (Optional)

If you need to use secrets (API keys, database URLs, etc.):

1. **In Streamlit Cloud:**
   - Go to your app settings
   - Click "Secrets"
   - Add secrets in TOML format (see `.streamlit/secrets.toml.example`)

2. **Access secrets in code:**
   ```python
   import streamlit as st
   
   # Access secrets
   if 'secrets' in st.secrets:
       api_key = st.secrets['video']['zoom_api_key']
   ```

## 📊 Monitoring and Analytics

Streamlit Cloud provides built-in analytics:

- **View Analytics:**
  - Go to your app dashboard
  - Click "Analytics" tab
  - View user metrics, performance, and errors

- **View Logs:**
  - Click "Logs" tab
  - Monitor app performance and errors

## 🔄 Updating Your App

Updates are automatic:

1. **Make changes to your code**
2. **Commit and push to GitHub:**
   ```bash
   git add .
   git commit -m "Update feature"
   git push origin main
   ```
3. **Streamlit Cloud automatically redeploys** (usually within 1-2 minutes)

## ⚠️ Important Considerations

### Data Persistence

- **JSON files persist** between app restarts
- **Data resets** on redeployment or app restart
- **Recommendation:** Use a database (PostgreSQL, MySQL) or external storage (S3) for production

### Resource Limits

**Free Tier:**
- 1 GB RAM
- Execution time limits
- Public repositories only

**Team/Enterprise Tiers:**
- More RAM and resources
- Private repositories
- Custom domains
- Priority support

### Security

- **HTTPS is automatic** - All connections are encrypted
- **Change default credentials** before production use
- **Use secrets** for sensitive data (API keys, passwords)
- **Review HIPAA compliance** for healthcare data

## 🐛 Troubleshooting

### App Won't Start

1. **Check logs:**
   - Go to app dashboard → "Logs"
   - Look for error messages

2. **Common issues:**
   - Missing dependencies in `requirements.txt`
   - Import errors
   - Syntax errors in code
   - Port conflicts (shouldn't happen on Streamlit Cloud)

### Data Not Persisting

- **Expected behavior:** Data resets on redeployment
- **Solution:** Use a database or external storage

### Slow Performance

- **Optimize code:** Use `@st.cache_data` for expensive operations
- **Reduce data size:** Limit data loaded into memory
- **Upgrade plan:** Consider Team/Enterprise tier for more resources

### Import Errors

- **Check requirements.txt:** Ensure all dependencies are listed
- **Check Python version:** Streamlit Cloud uses Python 3.9+ by default
- **Check imports:** Ensure all modules are in the repository

## 📚 Additional Resources

- [Streamlit Cloud Documentation](https://docs.streamlit.io/streamlit-cloud)
- [Streamlit Community Forum](https://discuss.streamlit.io)
- [Streamlit Cloud Status](https://status.streamlit.io)

## 🎉 Success!

Once deployed, your Telemedicine Suite will be:
- ✅ Accessible worldwide
- ✅ Automatically updated on git push
- ✅ Secured with HTTPS
- ✅ Monitored with built-in analytics

Share your app URL with users and start managing telemedicine services!
