# 🚀 LuminaFlow
LuminaFlow is an automated file organization system with a built-in hardware monitor. It watches your directories and sorts files while providing real-time visual feedback of your system's CPU load through glowing desktop edge bars.
This tool recognizes and organizes files **within seconds**.

---
## 📌 Table of Contents
* [✨ Features](#-features)
* [⚙️ Setup & Installation](#️-setup--installation)
* [📂 Organization Logic](#-organization-logic)
* [🖥️ Usage](#-usage)
* [🚦 Visual CPU Indicators](#-visual-cpu-indicators)
* [📝 Author](#-author)

---

## ✨ Features
* **Smart Sorting:** Automatically categorizes Documents, Spreadsheets, Presentations, Images, Code, and Compressed files.
* **Screenshot Detection:** Specialized high-priority logic to identify screenshots by filename and move them to a dedicated `Screenshots` folder.
* **CPU Visualizer:** Glowing screen borders change color based on system performance (Aqua → Yellow → Red).
* **Dry Run Mode:** Preview organization rules in the terminal without moving a single file.
* **System Awareness:** Automatically ignores hidden system junk like `desktop.ini`, `thumbs.db`, and `.DS_Store`. 

---

## ⚙️ Setup & Installation

1. Clone the repository:
`git clone https://github.com/Abhicode1612/lumina-flow.git`

2. Navigate to the project folder:
`cd lumina`

3. Create a virtual environment:
`python3 -m venv venv`

4. Activate the virtual environment:
macOS / Linux :
`source venv/bin/activate`
Windows :
`venv\Scripts\activate`

5. Install dependencies:
`pip install -r requirements.txt`

6. Configure .env file:
`WATCH_PATH=~/Desktop/Test`
`DRY_RUN=True`

### 📂 Organization Logic 
| Folder         | Extensions / Criteria                                      |
|----------------|-----------------------------------------------------------|
| Screenshots    | Any filename containing the word "screenshot" (case-insensitive) |
| Documents      | .pdf, .docx, .txt                                        |
| Spreadsheets   | .xlsx, .csv, .xls                                        |
| Presentations  | .pptx, .ppt                                              |
| Images         | .jpg, .png, .heic, .jpeg                                 |
| Code           | .py, .js, .json, .html                                   |
| Compressed     | .zip, .rar                                               |


### 🖥️ Usage
Run the application:
`python lumina_ultra.py`

- Organizes files automatically according to the rules above
- **Dry-run mode (DRY_RUN=True) allows you to preview file movements**

### 🚦 Visual CPU Indicators
- **Green / Aqua Border** – CPU usage is low (< 30%)
- **Yellow Border** – CPU usage is moderate (30% – 70%)
- **Glowing Red Border** – CPU usage is high (> 70%)


## 📝 Author
**Abhishek Gupta** – Software Engineer  
Made this tool to help automate file organization and monitor system performance.

