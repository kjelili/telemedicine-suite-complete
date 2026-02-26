# Localhost Testing Guide

This guide will help you test the Telemedicine Suite on your local machine.

## 🚀 Quick Start (Windows)

### Method 1: Using the Run Script (Easiest)

1. **Double-click `run.bat`** in the project folder
   - This will automatically install dependencies and start the app

2. **Wait for the browser to open automatically**
   - The app will open at `http://localhost:8501`

### Method 2: Manual Setup

1. **Open Command Prompt or PowerShell** in the project folder

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   streamlit run app.py
   ```

4. **Open your browser** and go to:
   ```
   http://localhost:8501
   ```

## 🔐 Login Credentials

**Default Admin Account:**
- **Username:** `admin`
- **Password:** `admin123`

## 📋 Testing Checklist

### 1. Initial Setup Test
- [ ] App starts without errors
- [ ] Login page displays correctly
- [ ] Can login with admin credentials
- [ ] Dashboard loads after login

### 2. Admin Features Test
- [ ] Admin Dashboard is accessible
- [ ] Can add new users (patient, doctor, admin)
- [ ] Can view system statistics
- [ ] Can view all appointments
- [ ] Can access system settings

### 3. Patient Features Test
- [ ] Create a test patient account
- [ ] Login as patient
- [ ] Book an appointment
- [ ] Record vital signs
- [ ] View appointment history
- [ ] Send a message

### 4. Doctor Features Test
- [ ] Create a test doctor account
- [ ] Login as doctor
- [ ] View scheduled appointments
- [ ] View patient vital signs
- [ ] Send messages to patients

### 5. All Modules Test
- [ ] **Virtual Consultation:** Book and view appointments
- [ ] **Remote Monitoring:** Record and view vital signs
- [ ] **Secure Messaging:** Send and receive messages
- [ ] **Reporting & Analytics:** Generate reports and view analytics

## 🔧 Troubleshooting

### Port 8501 Already in Use

**Solution 1: Use a different port**
```bash
streamlit run app.py --server.port 8502
```
Then access at: `http://localhost:8502`

**Solution 2: Stop the existing process (Windows)**
```bash
# Find the process using port 8501
netstat -ano | findstr :8501

# Kill the process (replace <PID> with the actual process ID)
taskkill /F /PID <PID>
```

Or use the provided script:
```bash
stop_streamlit.bat
```

### Module Not Found Error

**Solution:**
```bash
# Make sure you're in the project root directory
cd "C:\Users\DeLL\Desktop\Ready to deploy\telemedicine_suite_complete"

# Install dependencies
pip install -r requirements.txt
```

### Data Directory Issues

**Solution:**
```bash
# The data directory should be created automatically
# If not, create it manually:
mkdir data
```

### App Not Opening in Browser

**Solution:**
- Manually open your browser
- Navigate to: `http://localhost:8501`
- Or check the terminal for the exact URL

## 🧪 Testing Scenarios

### Scenario 1: Complete User Journey (Patient)

1. **Login as Admin**
   - Username: `admin`, Password: `admin123`

2. **Create a Patient**
   - Go to Admin Dashboard → User Management
   - Add new user: Role = "patient"
   - Note the username and password

3. **Logout and Login as Patient**
   - Use the patient credentials you just created

4. **Book an Appointment**
   - Go to Virtual Consultation
   - Schedule an appointment with a doctor

5. **Record Vital Signs**
   - Go to Remote Monitoring
   - Add vital signs (BP, heart rate, temperature, etc.)

6. **Send a Message**
   - Go to Secure Messaging
   - Send a message to a doctor

7. **View Reports**
   - Go to Reporting & Analytics
   - View your health data

### Scenario 2: Complete User Journey (Doctor)

1. **Login as Admin**
   - Create a doctor account

2. **Login as Doctor**
   - View scheduled appointments
   - View patient vital signs
   - Respond to patient messages

3. **Conduct Consultation**
   - Go to Virtual Consultation
   - View appointment details
   - Access patient records

## 📊 Verifying Data Persistence

After testing, verify that data is being saved:

1. **Check the `data/` folder:**
   - `users.json` - Should contain all users
   - `appointments.json` - Should contain appointments
   - `messages.json` - Should contain messages
   - `vitals.json` - Should contain vital signs
   - `reports.json` - Should contain reports

2. **Restart the app:**
   - Stop the app (Ctrl+C in terminal)
   - Start it again: `streamlit run app.py`
   - Login and verify your data is still there

## 🎯 Performance Testing

### Test with Multiple Users

1. Create multiple patient accounts
2. Create multiple doctor accounts
3. Add multiple appointments
4. Add multiple vital records
5. Send multiple messages
6. Verify the app handles the data load

### Test Caching

The app uses `@st.cache_data` for performance:
- Data should load faster on subsequent page loads
- Check the terminal for cache hits/misses

## 🐛 Common Issues and Solutions

### Issue: "No module named 'streamlit'"
**Solution:** Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: "Permission denied" when saving data
**Solution:** Check folder permissions
- Make sure the `data/` folder is writable
- Run as administrator if needed

### Issue: App crashes on startup
**Solution:** Check for errors in terminal
- Look for Python errors
- Verify all modules are imported correctly
- Check that all files exist

### Issue: Can't login with default credentials
**Solution:** Reset data
- Delete `data/users.json`
- Restart the app (it will recreate default admin)

## 📝 Testing Notes

- **Data Location:** All data is stored in the `data/` folder as JSON files
- **Session State:** User sessions are maintained in Streamlit's session state
- **Cache:** Data is cached for 60 seconds to improve performance
- **Port:** Default port is 8501, but can be changed

## ✅ Success Criteria

Your localhost testing is successful if:
- ✅ App starts without errors
- ✅ Can login with admin credentials
- ✅ All modules are accessible
- ✅ Can create users (patient, doctor)
- ✅ Can book appointments
- ✅ Can record vital signs
- ✅ Can send messages
- ✅ Data persists after restart
- ✅ No console errors

## 🚀 Next Steps After Testing

Once localhost testing is complete:
1. Fix any bugs found
2. Test all features thoroughly
3. Prepare for deployment
4. Follow `STREAMLIT_CLOUD_DEPLOYMENT.md` for cloud deployment

---

**Happy Testing!** 🎉
