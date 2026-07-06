# College Management System

A **Django-based College Management System** that provides separate dashboards for **Admin**, **Teachers**, and **Students**. The system supports user registration with email OTP verification, attendance management, and role-based access control.

---

# Features

## Admin

* View pending teacher registrations.
* View pending student registrations.
* Approve teacher and student accounts.
* Monitor the total number of teachers and students.
* Manage user verification.

## Teacher

* Secure login.
* Mark student attendance.
* Update attendance for a selected date.
* View total verified students.
* View attendance statistics:

  * Present count
  * Absent count
  * Late count

## Student

* Secure login.
* View attendance history.
* View:

  * Total working days
  * Present days
  * Absent days
  * Late entries
* Attendance percentage calculation.

## Authentication

* Role-based login.
* Password hashing using Django hashers.
* Email OTP verification during registration.
* Pending approval system before users can access dashboards.

---

# Tech Stack

* Python
* Django
* SQLite3
* HTML
* CSS
* JavaScript
* Bootstrap
* SMTP Email Service (OTP Verification)

---

# Project Workflow

### 1. User Registration

* User enters:

  * Name
  * Email
  * Role (Teacher/Student)
  * Department or Roll Number

↓

### 2. Email OTP Verification

* System generates a 6-digit OTP.
* OTP is sent to the registered email.
* User verifies the OTP.

↓

### 3. Password Setup

* User uploads profile picture.
* User creates password.
* Password is securely hashed before storing.

↓

### 4. Pending Approval

* User account status becomes **Pending**.
* Admin reviews the registration.

↓

### 5. Admin Verification

* Admin verifies the account.
* Teacher or Student profile is automatically created.
* Account status changes to **Verified**.

↓

### 6. Login

Users can log in based on their role.

* Admin Dashboard
* Teacher Dashboard
* Student Dashboard

---

# Attendance Module

Teachers can:

* Select any attendance date.
* Mark attendance as:

  * Present
  * Absent
  * Late
* Update existing attendance records.
* View attendance summary.

Students can:

* View complete attendance history.
* Track attendance percentage.
* Monitor present, absent, and late records.

---

# Database Models

## Basic_user

Stores common user information.

Fields:

* Full Name
* Email
* Password (Hashed)
* Role
* Department/Roll Number
* Profile Picture
* Status (Pending / Verified)

---

## Teacher

Stores teacher-specific information.

Fields:

* User
* Department

---

## Student

Stores student-specific information.

Fields:

* User
* Roll Number

---

## Attendance

Stores daily attendance.

Fields:

* Student
* Teacher
* Attendance Date
* Status

---

# Security Features

* Password hashing
* Email OTP verification
* Role-based authentication
* Pending account approval
* Separate dashboards for each user role

---

# Installation

## Clone Repository

```bash
git clone https://github.com/Akash-Patnamsetty/college_management.git
```

## Move into Project

```bash
cd college_management
```

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

## Run Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

# Folder Structure

```
college_management/
│
├── college_management/
├── app/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   ├── templates/
│   ├── static/
│
├── media/
├── db.sqlite3
├── manage.py
├── requirements.txt
└── README.md
```

---

# Future Improvements

* Student result management
* Timetable management
* Assignment submission
* Fee management
* Leave management
* Notification system
* Role-based permissions using Django Authentication
* REST API integration
* Dashboard analytics and charts

---

# Author

**Akash Patnamsetty**

GitHub: https://github.com/Akash-Patnamsetty
