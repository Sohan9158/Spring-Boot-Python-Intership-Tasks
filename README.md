# Spring Boot & Python Internship Tasks

A collection of practical projects developed as part of my internship tasks, focusing on Python programming, Java, Spring Boot, REST API development, and database integration.

This repository contains two projects demonstrating practical programming concepts and application development.

---

## Projects

### 1. Python Key Expiry Checker

**Technology:** Python, JSON

**Description:**

A Python-based application that checks the expiry status of authentication keys using their creation dates stored in a JSON file.

The application calculates the number of days elapsed since each key was created and determines whether the key is expired, valid, or has an invalid future date.

**Features:**
- Reads authentication key details from a JSON file.
- Extracts key creation dates.
- Calculates elapsed days automatically.
- Identifies expired keys (25 days or more).
- Detects invalid future dates.
- Displays the expiry status of each key.

**Project Structure:**

```text
python_key_expire_checker/
│
├── input.json
└── key_expiry.py
```

**How to Run:**

1. Install Python 3.
2. Open the project directory.
3. Run the following command:

```bash
cd python_key_expire_checker
python key_expiry.py
```

**Input Date Format:**

```text
DD-MM-YYYY
```

**Expiry Logic:**

| Condition | Result |
|---|---|
| 25 days or more | EXPIRED |
| Less than 25 days | NOT EXPIRED |
| Future creation date | INVALID future date |

---

### 2. Student Management System

**Technology:** Java 17, Spring Boot, Spring Data JPA, MySQL, Maven

**Description:**

A Student Management application developed using Java and Spring Boot. It follows a layered architecture to organize application logic and database operations.

The application uses Spring Data JPA for database interaction and MySQL for data storage.

**Features and Components:**
- Student Entity for representing student data.
- Student Controller for handling HTTP requests.
- Student Service for application business logic.
- Student Repository for database operations.
- MySQL database integration.
- Spring Data JPA for persistence.
- Maven for dependency management.

**Project Structure:**

```text
student-management/
│
├── src/
│   ├── main/
│   │   ├── java/
│   │   │   └── student_management/
│   │   │       ├── controller/
│   │   │       │   └── StudentController.java
│   │   │       │
│   │   │       ├── entity/
│   │   │       │   └── Student.java
│   │   │       │
│   │   │       ├── repository/
│   │   │       │   └── StudentRepository.java
│   │   │       │
│   │   │       ├── service/
│   │   │       │   └── StudentService.java
│   │   │       │
│   │   │       └── StudentManagementApplication.java
│   │   │
│   │   └── resources/
│   │       └── application.properties
│   │
│   └── test/
│       └── java/
│
├── pom.xml
└── HELP.md
```

**How to Run:**

1. Install Java 17 or later.
2. Install MySQL.
3. Create a database named `student_db`.
4. Configure database environment variables.
5. Open the project directory and execute:

```bash
cd student-management
mvn spring-boot:run
```

**Database Configuration:**

The application uses environment variables to protect database credentials.

Required environment variables:

```text
DB_URL=jdbc:mysql://localhost:3306/student_db
DB_USERNAME=root
DB_PASSWORD=your_password
```

---

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Key Expiry Checker |
| JSON | Input data storage |
| Java 17 | Backend development |
| Spring Boot | Application development |
| Spring Data JPA | Database operations |
| MySQL | Relational database |
| Maven | Dependency management |
| Git & GitHub | Version control |

---

## Repository Structure

```text
Spring-Boot-Python-Intership-Tasks/
│
├── python_key_expire_checker/
│   ├── input.json
│   └── key_expiry.py
│
├── student-management/
│   ├── src/
│   ├── pom.xml
│   └── HELP.md
│
└── README.md
```

---

## Learning Outcomes

Through these projects, I gained practical experience in:

- Python programming and JSON handling.
- Date and time calculations.
- Java application development.
- Spring Boot application architecture.
- REST API development.
- Spring Data JPA and MySQL integration.
- Maven dependency management.
- Git and GitHub version control.

---

## Author

**Sohan Shete**

GitHub: [Sohan9158](https://github.com/Sohan9158)

**Repository:** [Spring-Boot-Python-Intership-Tasks](https://github.com/Sohan9158/Spring-Boot-Python-Intership-Tasks)

---

*Developed as part of my internship tasks and continuous learning in software development.*