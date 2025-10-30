
<img width="124" height="124" alt="logo copy 2" src="https://github.com/user-attachments/assets/c4361050-008a-4620-ad03-5aa2e908560f" />


# 🧹 CSV Cleaner Automation

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![OS](https://img.shields.io/badge/OS-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)
![Status](https://img.shields.io/badge/Build-Passing-brightgreen)

---

### ✨ Overview

**CSV Cleaner Automation** is a lightweight Python utility that scans an entire folder of CSV files, cleans them, and saves the results in a separate directory — ready for analysis or import into databases.  
It’s designed for data analysts, developers, and automation enthusiasts who want fast, repeatable, and zero-manual CSV cleaning.

---

### 🚀 Features

- 🧽 **Batch Cleaning:** Automatically processes every `.csv` file in the folder  
- 🔁 **Duplicate Removal:** Detects and removes duplicate rows  
- ✂️ **Whitespace Stripping:** Cleans up unwanted spaces in both data and headers  
- 🧾 **Header Fixing:** Removes extra spaces and normalizes column names  
- 💾 **Auto Output:** Saves cleaned files into a mirrored output folder  
- ⚙️ **No Dependencies Beyond Pandas**  

---

Sceenshots:
Before

<img width="963" height="631" alt="Before CSV" src="https://github.com/user-attachments/assets/ec57e512-26ec-401b-8744-44fcfc04babc" />



After:


<img width="973" height="636" alt="after CSV" src="https://github.com/user-attachments/assets/00f78207-8898-465d-959c-73cb6f8a09ec" />





### 🧩 Folder Structure

csv-cleaner/
│
├── test_files/
│ ├── before/
│ │ ├── data1.csv
│ │ └── data2.csv
│ └── after/
│ └── (cleaned CSVs saved here)
│
├── cleaner.py
└── README.md



---

### ⚡ How to Use

#### 1️⃣ Clone the Repository
```bash
git clone https://github.com/aqsa-dev99/csv-cleaner.git
cd csv-cleaner
2️⃣ Add Your CSV Files
Place all CSVs you want to clean inside:

bash
Copy code
test_files/before/
3️⃣ Run the Script
bash
Copy code
python cleaner.py
4️⃣ View the Results
Cleaned CSVs will appear automatically in:

bash
Copy code
test_files/after/
🧠 Example Output
yaml
Copy code
Cleaning: data1.csv
Original rows: 250
Cleaned rows: 243 → Saved to: test_files/after/data1.csv

Cleaning: data2.csv
Original rows: 1000
Cleaned rows: 995 → Saved to: test_files/after/data2.csv

✅ CSV cleaning complete!
🧰 Requirements
Python 3.9+

Pandas

bash
Copy code
pip install pandas
🧑‍💻 Author
Aqsa Khan
🌐 github.com/aqsa-dev99

📜 License
This project is licensed under the MIT License.

⭐ Support
If this project saved you time, consider starring the repo 🌟 — it helps support more open-source automation tools!


