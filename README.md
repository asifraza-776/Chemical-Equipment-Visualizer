# Chemical Equipment Parameter Visualizer  
*(Hybrid Web + Desktop Application)*

## 📌 Project Overview
Chemical Equipment Parameter Visualizer is a hybrid application that works as both a **Web Application** and a **Desktop Application**.  
It allows users to upload a CSV file containing chemical equipment data and provides **data analysis, visualization, PDF reporting, and history management**.

The project uses a **single Django backend API** which is consumed by:
- **React.js (Web frontend)**
- **PyQt5 (Desktop application)**

---

## 🚀 Key Features
- Upload CSV file containing chemical equipment data
- Data analysis using Pandas
- Interactive charts:
  - Web: Chart.js
  - Desktop: Matplotlib
- Generate downloadable **PDF report with charts**
- Store upload summaries in **SQLite database**
- Maintain **only the last 5 uploaded datasets**
- Common backend API for Web and Desktop

---

## 🧰 Tech Stack

### Backend
- Python
- Django
- Django REST Framework
- Pandas
- Matplotlib
- ReportLab
- SQLite

### Web Frontend
- React.js
- Chart.js
- Fetch API

### Desktop Application
- Python
- PyQt5
- Matplotlib

---

## 📁 Project Structure



Chemical-Equipment-Visualizer/
├── backend/
├── web-frontend/
├── desktop-app/
├── sample_equipment_data.csv


## How to Run Backend
```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver



## How to Run fontant
cd web-frontend
npm install
npm start



## How to Run destop
cd desktop-app
pip install -r requirements.txt
python main.py



🔗 API Endpoints
Method	Endpoint	Description
POST	/api/upload/	Upload CSV & get summary
POST	/api/report/	Generate PDF report
GET	/api/history/	Fetch last 5 uploads



🗄 Database Details
Database: SQLite
File: backend/db.sqlite3
Table: equipment_uploadhistory
Stores:
Total equipment count
Average temperature
Average pressure
Average flowrate
Automatically keeps only last 5 uploads