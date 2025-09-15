# 🚀 Quick Start Guide - Multimodal Comparator

## 🎯 **EASIEST WAY TO RUN THE APP**

### **Option 1: Windows Users (Recommended)**
```bash
# Just double-click this file:
run.bat
```

### **Option 2: Cross-Platform (Python)**
```bash
# Run this command:
python run.py
```

### **Option 3: Manual Start**
```bash
# Terminal 1 - Backend
cd backend
pip install -r requirements.txt
python app.py

# Terminal 2 - Frontend  
npm install
npm run dev
```

---

## 📋 **What You'll Get**

✅ **Complete Full-Stack Application**
- React TypeScript Frontend
- Flask Python Backend  
- SQLite Database
- File Upload System
- User Authentication
- Multimodal Data Comparison
- Beautiful UI with Tailwind CSS

✅ **Access Points**
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5000
- **API Health**: http://localhost:5000/api/health

---

## 🛠️ **System Requirements**

### **Required Software**
- **Python 3.8+** - [Download here](https://python.org)
- **Node.js 16+** - [Download here](https://nodejs.org)
- **Git** - [Download here](https://git-scm.com)

### **Check Installation**
```bash
# Check Python
python --version

# Check Node.js
node --version

# Check npm
npm --version
```

---

## 🎮 **How to Use the Application**

### **1. First Time Setup**
1. Run `run.bat` (Windows) or `python run.py`
2. Wait for dependencies to install
3. Application will open automatically in browser

### **2. Create Account**
1. Click "Sign Up" on the homepage
2. Fill in your details
3. Click "Create Account"

### **3. Upload Files**
1. Go to "Upload" page
2. Drag & drop files or click to select
3. Supported: Images, Videos, Audio, Text files

### **4. Create Comparison**
1. Go to "Compare" page
2. Select files to compare
3. Choose algorithm (Cosine, Euclidean, etc.)
4. Click "Start Comparison"

### **5. View Results**
1. Go to "Results" page
2. See all your comparisons
3. Click "View Details" for detailed analysis

---

## 🔧 **Features Available**

### **Frontend Features**
- 🏠 **Home Page** - Welcome and overview
- 📊 **Dashboard** - Analytics and statistics
- 📤 **Upload** - File upload with progress
- 🔍 **Compare** - Create new comparisons
- 📈 **Results** - View comparison results
- 👤 **Profile** - User account management
- ⚙️ **Settings** - Application preferences

### **Backend Features**
- 🔐 **Authentication** - JWT-based login system
- 📁 **File Management** - Upload, store, process files
- 🧮 **Comparison Engine** - Multiple algorithms
- 📊 **Analytics** - User statistics and metrics
- 🗄️ **Database** - SQLite with migrations
- 🔒 **Security** - Input validation, CORS protection

### **Supported File Types**
- **Images**: PNG, JPG, JPEG, GIF, BMP, WebP, TIFF
- **Videos**: MP4, AVI, MOV, WMV, FLV, WebM, MKV  
- **Audio**: MP3, WAV, FLAC, AAC, OGG, M4A, WMA
- **Text**: TXT, CSV, JSON, XML, MD, PDF, DOC, DOCX

### **Comparison Algorithms**
- **Cosine Similarity** - Angle between vectors
- **Euclidean Distance** - Straight-line distance
- **Manhattan Distance** - Sum of absolute differences
- **Pearson Correlation** - Linear correlation
- **Jaccard Similarity** - Set similarity

---

## 🐛 **Troubleshooting**

### **Common Issues**

#### **"Python not found"**
```bash
# Install Python from https://python.org
# Make sure to check "Add to PATH" during installation
```

#### **"Node.js not found"**
```bash
# Install Node.js from https://nodejs.org
# This also installs npm
```

#### **"npm install failed"**
```bash
# Clear npm cache
npm cache clean --force

# Try again
npm install
```

#### **"pip install failed"**
```bash
# Try with --user flag
pip install --user -r backend/requirements.txt

# Or upgrade pip
python -m pip install --upgrade pip
```

#### **"Port already in use"**
```bash
# Kill processes using ports 3000 or 5000
# Windows:
netstat -ano | findstr :3000
taskkill /PID <PID_NUMBER> /F

# Or restart your computer
```

#### **"Database error"**
```bash
# Delete the database file and restart
rm backend/multimodal_comparator.db
# Then run the app again
```

### **Still Having Issues?**

1. **Check the console output** for specific error messages
2. **Make sure all ports are free** (3000, 5000)
3. **Try running as administrator** (Windows)
4. **Restart your computer** and try again
5. **Check firewall settings** - allow Python and Node.js

---

## 📚 **API Documentation**

### **Authentication Endpoints**
```
POST /api/auth/register  - Create new account
POST /api/auth/login     - Login to account  
GET  /api/auth/me        - Get current user
PUT  /api/auth/profile   - Update profile
```

### **File Management**
```
GET    /api/files        - List user files
POST   /api/upload       - Upload files
DELETE /api/files/:id    - Delete file
```

### **Comparisons**
```
GET    /api/comparisons     - List comparisons
POST   /api/comparisons     - Create comparison
GET    /api/comparisons/:id - Get comparison details
DELETE /api/comparisons/:id - Delete comparison
```

### **Other Endpoints**
```
GET /api/algorithms - Available algorithms
GET /api/stats      - User statistics  
GET /api/health     - Health check
```

---

## 🎉 **You're All Set!**

The application is now running with:
- ✅ Complete frontend and backend
- ✅ Database with user management
- ✅ File upload and processing
- ✅ Multimodal comparison algorithms
- ✅ Beautiful responsive UI
- ✅ RESTful API endpoints
- ✅ Authentication system
- ✅ Real-time updates

**Happy coding! 🚀**
