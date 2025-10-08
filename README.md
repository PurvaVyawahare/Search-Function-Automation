# 🔍 Search Function Automation using Selenium

This project demonstrates **automated testing of search functionality** on a website using **Selenium WebDriver with Python**.  
It validates whether search results are displayed correctly for valid, invalid, and edge-case queries.

---

## 🚀 Project Overview

The automation script interacts with Wikipedia's search feature: [https://www.wikipedia.org/](https://www.wikipedia.org/).  
It simulates user interactions such as entering search queries, submitting empty or invalid input, and testing search behavior with special cases.

---

## ✅ Test Cases Covered

| No. | Test Case | Description | Expected Result |
|-----|------------|-------------|-----------------|
| 1️⃣ | Valid Search | Search for "Python programming language" | Should show the correct article |
| 2️⃣ | Empty Search | Click search without entering text | Should not return results |
| 3️⃣ | Invalid Search | Search gibberish text like "asldkjfhgqweoiruty" | Should show no relevant results |
| 4️⃣ | Case Sensitivity | Search using mixed case letters | Should return correct article (case-insensitive) |
| 5️⃣ | Language Selection | Change language before search | Should show results in selected language (e.g., German) |

---

## ⚙️ Tech Stack

- **Language:** Python 🐍  
- **Automation Tool:** Selenium WebDriver  
- **Browser:** Google Chrome 🌐  
- **Libraries Used:** selenium, time

---

## Screenshots

### Page Screen
![Interface](screenshots/Interface.png)

### Test Case 
![Passed Case](screenshots/Next_Page.png)

###  All Test Cases Result  
![All Test Cases](screenshots/Output.png)

---

## 🧩 How to Run

1. Clone the repository:
```bash
git clone https://github.com/<your-username>/search-function-automation.git
cd search-function-automation
```
2. Install dependencies:
```bash
pip install selenium
```
3. Update the path to `chromedriver.exe` in the script.  
4. Run the script:
```bash
python search_automation_test.py
```
5. Observe the terminal for **Pass/Fail** results of each test case.

---

## 📘 Project Goal

The goal of this project is to **demonstrate functional and validation testing** of search features in web applications using Selenium automation.

---

## 👩‍💻 Author

**Purva Vyawahare**  
MCA Student | Aspiring Automation & Flutter Developer  
🔗 [GitHub Profile](https://github.com/purvavyawahare)

---

### 💬 Feedback

If you like this project, give it a ⭐ on GitHub!  
Feel free to fork and enhance it further!
