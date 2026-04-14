# 🏥 Patient Management System API (FastAPI)

A fully functional **Patient Management REST API** built using **FastAPI** and **JSON file storage**.
This API allows you to **create, view, update, delete, and sort patient records** with automatic BMI calculation.

---

## 🚀 Features

* ✅ Create new patient records
* ✅ View all patients or a specific patient
* ✅ Update patient details (partial updates supported)
* ✅ Delete patient records
* ✅ Sort patients by height, weight, or BMI
* ✅ Automatic **BMI calculation** and health verdict
* ✅ Input validation using Pydantic

---

## 🛠️ Tech Stack

* **Backend:** FastAPI
* **Language:** Python
* **Data Storage:** JSON file (`patients.json`)
* **Validation:** Pydantic

---

## 📂 Project Structure

```
├── main.py
├── patients.json
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/YOUR_USERNAME/patient-api.git
cd patient-api
```

### 2. Install dependencies

```
pip install fastapi uvicorn
```

### 3. Run the server

```
uvicorn main:app --reload
```

### 4. Open in browser

* Swagger UI: http://127.0.0.1:8000/docs
* ReDoc: http://127.0.0.1:8000/redoc

---

## 📌 API Endpoints

### 🔹 1. Home

```
GET /
```

### 🔹 2. View All Patients

```
GET /view
```

### 🔹 3. View Single Patient

```
GET /patient/{patient_id}
```

### 🔹 4. Create Patient

```
POST /create
```

### 🔹 5. Update Patient

```
PUT /edit/{patient_id}
```

### 🔹 6. Delete Patient

```
DELETE /delete/{patient_id}
```

### 🔹 7. Sort Patients

```
GET /sort?sort_by=height&order=asc
```

---

## 📊 Patient Model

```json
{
  "id": "P001",
  "name": "John Doe",
  "city": "Delhi",
  "age": 25,
  "gender": "male",
  "height": 1.75,
  "weight": 70
}
```

### 🔥 Auto Computed Fields

* **BMI**
* **Health Verdict** (Underweight / Normal / Overweight / Obese)

---

## 💡 Example Response

```json
{
  "name": "John Doe",
  "city": "Delhi",
  "age": 25,
  "gender": "male",
  "height": 1.75,
  "weight": 70,
  "bmi": 22.86,
  "verdict": "Normal"
}
```

---

## ⚠️ Notes

* Data is stored in a **local JSON file**, not a database
* Ensure `patients.json` exists before running
* Avoid manually editing JSON while API is running

---

## 🔥 Future Improvements

* ✅ Add database support (SQLite / MongoDB)
* ✅ Authentication & authorization
* ✅ Frontend dashboard
* ✅ Deployment (Render / Railway)

---

## 👨‍💻 Author

**Ayush Agrawal**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share with others!

---
