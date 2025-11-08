# ✅ Coursera Website Automation Testing using Selenium

This project automates the testing of multiple key features of the **Coursera website** using **Selenium WebDriver (Python)**.  
It validates UI components, navigation, and functional elements like login, signup, course search, and enroll button.

---

## 🚀 Project Objectives
- Automate testing of Coursera website navigation
- Verify UI elements and user workflows
- Ensure stable functionality of Login & Signup pages
- Validate course search features using Selenium

---

## 🧪 Test Cases Executed

| Test No. | Description | Status |
|---------|-------------|--------|
| Test 1 | Verify Homepage | ✅ PASS |
| Test 2 | Search Python Course | ❌ FAIL |
| Test 3 | Open First Course | ❌ FAIL |
| Test 4 | Check Enroll Button Visibility | ⚠️ Warning |
| Test 5 | Navigate to Explore Menu | ❌ FAIL |
| Test 6 | Login Page Navigation | ✅ PASS |
| Test 7 | Signup Page Navigation | ✅ PASS |
| Test 8 | Footer Links Count | ✅ PASS |
| Test 9 | Pricing (Coursera Plus) Page Navigation | ✅ PASS |
| Test 10 | About Page Navigation | ✅ PASS |

> ✅ Total Passed: 6 / 10  
> ❌ Issues Found: 4 (UI element detection, dynamic loading, hidden buttons)

---

## 🛠️ Tools & Technologies Used
- **Python 3.x**
- **Selenium WebDriver**
- **ChromeDriver**
- unittest Framework

---

## ▶️ How to Run the Tests

### ✅ Install required packages
```bash
pip install selenium
```

### ✅ Download ChromeDriver
Download ChromeDriver that matches your Chrome Version:  
https://chromedriver.chromium.org/downloads

Place `chromedriver.exe` inside project folder.

---

### ✅ Run the Test Suite
```bash
python finalTest.py
```

---

## 📂 Project Structure
```bash
stqa_project/
│── finalTest.py
│── chromedriver.exe
└── README.md
```

---

## ✅ Output Interpretation
- `ok` → Test Passed
- `FAIL` → Element not found / navigation issue
- `WARNING` → UI loaded but element hidden

Future improvements:
- Add explicit waits instead of sleep()
- Improve element locators (XPath/CSS)
- Handle dynamic elements & pop-ups

---

## 👨‍💻 Developer
**Abhishek**  
Automation Testing Project – STQA Subject ✅

---

### ⭐ If you like this project, give it a star on GitHub ⭐
