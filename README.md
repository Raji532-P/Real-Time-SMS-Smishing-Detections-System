# Real-Time-SMS-Smishing-Detections-System
Real-time SMS Smishing Detection System that uses a lightweight rule-based approach to identify phishing messages by analyzing content, sender details, URLs, and domain properties. Provides instant alerts and a web-based dashboard to classify messages as Safe, Suspicious, or Smishing with minimal computational overhead.
**Real-Time SMS Smishing Detection System**
**Overview**

This project is a Real-Time SMS Smishing Detection System that detects phishing (smishing) messages directly from mobile devices using a rule-based detection engine.

It reads SMS messages via ADB, analyzes message content, URLs, and sender details, and classifies them into Safe, Suspicious, or Smishing. The system also provides real-time monitoring through a web interface.

**Features**
Live SMS Reading using ADB (Android Debug Bridge)
Rule-Based Detection Engine for smishing identification
URL Extraction & Analysis
Keyword & Pattern Detection (urgency, phishing terms)
Sender Verification
Web Dashboard (Flask) for monitoring messages
Real-Time Alerts & Notifications
SQLite Database Storage
System Workflow
Connect Android device via ADB
Read incoming SMS messages
Preprocess and clean text
Extract URLs from messages
Apply rule-based detection (keywords, patterns)
Analyze sender and message behavior
Store results in database
Display results on dashboard
**Technologies Used**
Python
Flask (Web Application)
SQLite (Database)
ADB (Android Debug Bridge)
HTML, CSS, JavaScript
**Project Structure**
Real Time SMS Smishing Detections System/
│── app.py                 # Flask web app  
│── main.py                # Main execution file  
│── detection_engine.py    # Smishing detection logic  
│── sms_reader.py          # SMS reading module  
│── read_sms.py            # ADB SMS extraction  
│── database.py            # Database operations  
│── config.py              # Configuration file  
│── sms_logs.db            # SQLite database  
│── requirements.txt       # Dependencies  
│── platform-tools/        # ADB tools  
└── README.md  
**How to Run**
1. Clone the Repository
git clone https://github.com/your-username/Real Time SMS Smishing Detections System.git
cd Real Time SMS Smishing Detections System
2. Install Dependencies
pip install -r requirements.txt
3. Enable USB Debugging
Turn on Developer Options on your Android device
Enable USB Debugging
Connect device via USB
4. Run the Project
python main.py

OR run Flask app:

python app.py
5️. Open Dashboard
http://localhost:5000
Detection Categories
Safe
Suspicious
Smishing
**Results**
Detects phishing SMS effectively using rule-based logic
Works in real-time with low computational cost
Provides instant alerts and monitoring
**Future Enhancements**
Machine Learning integration
Mobile app version
Cloud deployment
Advanced URL reputation APIs
**Author**

Rajeshwari

**License**

This project is for educational and research purposes only.
