# Workwise – AI-Based Posture Monitoring & Break Reminder System

> Real-time posture tracking and intelligent break enforcement using computer vision

---

## 📌 Overview
Workwise is a Python-based desktop application designed to improve workplace health by monitoring user posture, detecting inactivity, and enforcing break schedules.

The system uses **real-time pose estimation (MediaPipe)** and **computer vision (OpenCV)** to track upper-body movement and calculate joint angles, enabling detection of poor posture and lack of movement.

It combines **behavioral nudging (alerts)** with **enforced interventions (screen freeze)** to promote healthier work habits.

---

## 🚀 Key Features

### 🧠 Real-Time Posture Detection
- Uses webcam feed via OpenCV  
- Extracts body landmarks using MediaPipe Pose  
- Calculates shoulder angles to monitor movement  

### 🔁 Activity & Movement Tracking
- Counts repetitions of shoulder movement  
- Detects inactivity over time  
- Triggers alerts if insufficient movement is detected  

### ⏱️ Intelligent Break System
- Customizable break intervals (hours/minutes/seconds)  
- Tracks total active usage time  
- Automatically triggers break events  

### 🔒 Screen Freeze Mechanism
- Locks screen temporarily if break is ignored  
- Fullscreen enforced interruption  
- Ensures user compliance  

### 🖥️ Interactive GUI
- Built using Tkinter + PySimpleGUI  
- Dropdown-based time configuration  
- Integrated scheduler for managing routines  

### 📂 Schedule Management
- Load and view schedule files (.txt)  
- File explorer integration for custom routines  

---

## 🧠 System Workflow

```
Webcam Input → Pose Detection → Angle Calculation → Movement Tracking
        ↓
Inactivity Detection → Alert Trigger → Break Timer
        ↓
Screen Freeze (if ignored)
```

---

## 🛠️ Tech Stack

- **Language:** Python  
- **Computer Vision:** OpenCV  
- **Pose Estimation:** MediaPipe  
- **GUI:** Tkinter, PySimpleGUI  
- **Libraries:** NumPy, PIL  

---

## 📂 Project Structure

```
Workwise/
│── final_edi_integrated.py   # Main application (core logic + GUI + CV pipeline)
│── shouldergui.py            # Shoulder tracking module
│── take_a_break.py           # Break logic
│── edigui.py                 # GUI components
│── dropdown.py               # UI utilities
│── Blankscreen.py            # Screen freeze logic
```

---

## ⚙️ Installation

```bash
git clone https://github.com/Geek-0808/Workwise.git
cd Workwise
pip install opencv-python mediapipe numpy pillow PySimpleGUI
```

---

## ▶️ Usage

```bash
python final_edi_integrated.py
```

### Steps:
1. Launch the application  
2. Set break interval (time before break)  
3. Set break duration  
4. Click **Start Monitoring**  
5. System begins posture tracking via webcam  
6. Alerts or screen freeze triggered based on activity  

---

## 🔍 Core Logic (Technical Insight)

- Shoulder angle is calculated using:
  - Ear → Shoulder → Elbow coordinates  
- Angle threshold:
  - >160° → resting position  
  - <100° → movement detected  
- Movement counter increments based on angle transitions  
- If movement count < threshold within time window → alert triggered  

👉 This logic is implemented in the real-time frame update loop :contentReference[oaicite:0]{index=0}

---

## 🔥 Use Cases

- Office professionals with long screen time  
- Students and developers  
- Remote workers  
- Ergonomic monitoring systems  

---

## ⚠️ Limitations

- Requires webcam access  
- Sensitive to lighting conditions  
- Only upper-body tracking implemented  
- GUI and logic tightly coupled (monolithic design)  

---

## 🚧 Future Improvements

- Modular architecture (separate CV, GUI, logic)  
- Full-body posture tracking  
- ML-based posture classification  
- Analytics dashboard (movement insights)  
- Cross-platform deployment  

## 🙌 Acknowledgement
Developed as part of an academic project at Vishwakarma Institute of Technology, Pune.
