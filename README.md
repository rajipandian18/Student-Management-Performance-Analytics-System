\# 🎓 Student Management \& Performance Analytics System



A Python-based web application developed using Flask, SQLite, Pandas, and Matplotlib to manage student records and analyze academic performance.



\## 📌 Project Overview



The Student Management System helps users register students, manage their information, calculate grades automatically, and analyze academic performance through an interactive dashboard.



\## 🎯 Objectives



\- Develop a web-based student management application.

\- Perform CRUD operations using SQLite.

\- Validate student information.

\- Calculate student grades automatically.

\- Analyze academic performance using Pandas.

\- Visualize student marks using Matplotlib.

\- Display department-wise performance analytics.



\## 🚀 Features



\### 1. Student Registration

\- Add new student details.

\- Validate student name, age, department, and marks.

\- Restrict marks between 0 and 100.



\### 2. Student Records Management

\- View all student records.

\- Edit student information.

\- Delete student records.

\- Store records in an SQLite database.



\### 3. Automatic Grade Calculation



| Marks | Grade |

|---|---|

| 90–100 | A |

| 80–89 | B |

| 70–79 | C |

| 60–69 | D |

| Below 60 | F |



\### 4. Performance Analytics Dashboard



Displays:

\- Total number of students.

\- Average marks.

\- Highest marks.

\- Lowest marks.

\- Class topper.



\### 5. Department-wise Analysis



Analyzes:

\- Total students in each department.

\- Department average marks.

\- Highest marks in each department.



\### 6. Data Visualization



Uses Matplotlib to generate a student performance bar chart.



\## 🛠️ Technologies Used



| Technology | Purpose |

|---|---|

| Python | Core programming |

| Flask | Web application framework |

| SQLite | Database management |

| Pandas | Data analysis |

| Matplotlib | Data visualization |

| HTML | Web page structure |

| CSS | Website styling |

| VS Code | Development environment |



\## 📂 Project Structure



```text

Python\_Capstone\_Project/

│

├── app.py

├── database.py

├── analytics.py

├── requirements.txt

├── README.md

│

├── database/

│   └── students.db

│

├── templates/

│   ├── home.html

│   ├── index.html

│   ├── add\_student.html

│   ├── students.html

│   ├── dashboard.html

│   └── edit\_student.html

│

├── static/

│   ├── css/

│   │   └── style.css

│   └── images/

│       └── performance\_chart.png

│

└── logs/

```



\## ⚙️ Installation and Setup



\### Step 1: Clone the Repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

```



\### Step 2: Open the Project Folder



```bash

cd Python\_Capstone\_Project

```



\### Step 3: Create a Virtual Environment



```bash

python -m venv venv

```



\### Step 4: Activate the Virtual Environment



Windows PowerShell:



```powershell

.\\venv\\Scripts\\Activate

```



\### Step 5: Install Dependencies



```bash

pip install -r requirements.txt

```



\### Step 6: Run the Application



```bash

python app.py

```



\### Step 7: Open in Browser



```text

http://127.0.0.1:5000/

```



\## 🌐 Application Routes



| Route | Function |

|---|---|

| `/` | Home Page |

| `/add\_student` | Register Student |

| `/students` | View Student Records |

| `/edit\_student/<id>` | Edit Student |

| `/delete\_student/<id>` | Delete Student |

| `/dashboard` | Performance Analytics |



\## 🧪 Testing



The following functionalities have been tested:



\- Student registration.

\- Student record retrieval.

\- Student information updating.

\- Student deletion.

\- Input validation.

\- Database error handling.

\- Automatic grade calculation.

\- Overall performance analytics.

\- Department-wise analytics.

\- Performance chart generation.

\- Home page navigation.



\## 📊 Sample Project Results



The dashboard calculates student performance dynamically from the database.



Example metrics from the development test:



\- Total Students: 4

\- Average Marks: 91.75

\- Highest Marks: 99

\- Lowest Marks: 80

\- Class Topper: Rajeshwari C



\*These are sample development results, not fixed application values.\*



\## 🔮 Future Enhancements



\- Student login and authentication.

\- Export student reports to PDF and Excel.

\- Advanced performance prediction using Machine Learning.

\- Search and filter student records.

\- Cloud database integration.

\- Application deployment.



\## 👩‍💻 Developer



\*\*C. Rajeshwari\*\*



B.Tech – Information Technology



St. Joseph's Institute of Technology, Chennai



\## 📜 License



This project is developed for educational and learning purposes.

