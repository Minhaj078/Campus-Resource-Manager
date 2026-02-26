# 🏫 Campus Resource & Parameter Estimation Data Management System

A full-stack Django + HTML/CSS/JS enterprise web application for comprehensive campus resource management with real-time capacity and workload analytics.

---

## ⚡ Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run migrations
python manage.py makemigrations blocks classrooms courses faculty students analytics
python manage.py migrate

# 3. Seed demo data (creates 5 depts, 5 blocks, 40+ rooms, 10 faculty, 13 courses, 100 students)
python manage.py seed_demo_data

# 4. Start server
python manage.py runserver
```

Open: **http://127.0.0.1:8000** → Login: `admin` / `admin123`

---

## 🗂️ Project Structure

```
CampusRM/
├── campus_project/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── context_processors.py  # Global stats in sidebar
├── apps/
│   ├── blocks/              # Campus blocks CRUD + utilization stats
│   ├── classrooms/          # Rooms CRUD + scheduling + utilization %
│   ├── courses/             # Departments + Courses CRUD + enrollment
│   ├── faculty/             # Faculty CRUD + workload analysis
│   ├── students/            # Students CRUD + course enrollment
│   └── analytics/           # Dashboard + Capacity + Workload reports + APIs
├── templates/               # Jinja/Django HTML templates
├── static/
│   ├── css/main.css         # Complete dark enterprise design system (700+ lines)
│   └── js/main.js           # Sidebar toggle, animations
```

---

## 📊 System Capabilities

### Data Storage
| Entity | Fields |
|--------|--------|
| **Campus Block** | Name, Code, Type, Floors, Year Built, Active Status |
| **Classroom** | Block, Room No, Type, Floor, Capacity, Amenities (AC/Projector/Smart Board/Lab) |
| **Department** | Name, Code |
| **Course** | Code, Name, Type, Credits, Hours/Week, Semester, Max Students, Faculty |
| **Faculty Member** | Employee ID, Name, Dept, Designation, Qualification, Experience, Max Workload Hours |
| **Student** | Student ID, Name, Dept, Semester, Batch, CGPA, Enrolled Courses |

### System Calculations
| Metric | How It's Calculated |
|--------|---------------------|
| **Classroom Utilization %** | (Total enrolled across scheduled courses / Room Capacity) × 100 |
| **Block Utilization %** | (Rooms with schedules / Total rooms in block) × 100 |
| **Faculty Workload %** | (Current teaching hours/week / Max hours/week) × 100 |
| **Course Enrollment %** | (Enrolled students / Max students) × 100 |
| **Workload Status** | Unassigned (0%) → Underloaded (<50%) → Optimal (50–85%) → Near Max (85–100%) → Overloaded (>100%) |

### Dashboard Analytics
- Real-time KPI strip (blocks, rooms, courses, faculty, students)
- Block utilization bar chart (Chart.js)
- Faculty workload donut chart with status breakdown
- Department comparison bar chart (students/faculty/courses)
- Course enrollment fill-rate progress bars
- Top utilized classrooms table
- Faculty workload table with status badges

---

## 🔗 URL Routes

| URL | Description |
|-----|-------------|
| `/` | Main dashboard |
| `/capacity/` | Capacity utilization deep-dive |
| `/workload/` | Faculty workload analysis |
| `/blocks/` | Campus blocks list/CRUD |
| `/classrooms/` | Classrooms list/CRUD + scheduling |
| `/courses/` | Courses list/CRUD |
| `/courses/departments/` | Departments list/CRUD |
| `/faculty/` | Faculty list/CRUD |
| `/students/` | Students list/CRUD + enrollment |
| `/api/block-utilization/` | JSON: block utilization data |
| `/api/faculty-workload/` | JSON: workload data |
| `/api/enrollment-stats/` | JSON: course enrollment |
| `/api/department-stats/` | JSON: department overview |

---

## 🎨 Design

- **Dark enterprise theme** — GitHub-inspired dark palette
- **Font**: Sora (UI) + JetBrains Mono (codes/numbers)
- **Collapsible sidebar** with persistent state
- **Fully responsive** — works on mobile/tablet/desktop
- **Chart.js** for interactive data visualization
- **Animated KPIs and progress bars**

## 📸 Application Snapshots

### 🏠 Dashboard
![Dashboard](SnapShots/Dashboard.png)

---

### 📊 Faculty
![AI Analytics](SnapShots/Faculty.png)

---

### 📚 Students
![Courses Section](SnapShots/Students.png)

---

### 📝Courses
![MakeUp Classes](SnapShots/Courses.png)

---

### 🔐 Capacity Analysis
![Remedial Section](SnapShots/Capacity_Analysis.png)
