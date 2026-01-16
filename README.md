# 🧮 iOS Style Calculator using Python (CustomTkinter)

## 📌 Project Overview
This project is an **iOS-inspired Calculator GUI application** built using **Python** and **CustomTkinter**.  
It provides a clean and modern calculator interface similar to the iPhone calculator with basic arithmetic operations.

✅ iOS-style UI design  
✅ Smooth button layout (including wide **0** button)  
✅ Supports +, -, ×, ÷, %, ± operations  
✅ Handles integer and float outputs  
✅ DPI scaling adjusted for Windows (125%–150%)

---

## 🛠️ Technologies Used
- **Python 3**
- **CustomTkinter**
- **Tkinter** (messagebox)

---

## ✨ Features
- **AC** button to clear the display
- **±** to toggle positive/negative values
- **%** for percentage conversion
- Supports:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (×)
  - Division (÷)
- Displays results clearly in the output panel

---

## 📂 Project Files

✅ Installation


Step 1: Install Python


Make sure Python 3 is installed:


python --version


Step 2: Install Dependency


pip install customtkinter


(or)


pip install -r requirements.txt


▶️ Run the Program


python ios_calculator_final.py


⚙️ DPI Scaling (Windows)


This project includes scaling adjustments to avoid UI clipping on Windows:


ctk.set_widget_scaling(0.80)


ctk.set_window_scaling(0.85)


You can increase/decrease these values depending on your screen scaling.
