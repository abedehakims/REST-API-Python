# High-Performance RESTful API with Python 🐹

[![Go Report Card](https://goreportcard.com/badge/github.com/abedehakims/Rest-API-Golang)](https://goreportcard.com/report/github.com/abedehakims/Rest-API-Golang)
![Go Version](https://img.shields.io/badge/Go-1.20%2B-00ADD8?style=flat&logo=go)
![Architecture](https://img.shields.io/badge/Architecture-Clean%20Architecture-green)

## 📖 Introduction
This repository contains a robust and scalable RESTful API built using **Py (Python) FastAPI**. The project is designed with a focus on high performance, maintainability, and clean code principles. It serves as a backend foundation for handling complex data transactions with minimal latency.

## 🛠 Features
* **RESTful Endpoints:** Full implementation of standard HTTP methods (GET, POST, PUT, DELETE).
* **Middleware Integration:** Includes logging, recovery, and CORS handling.
* **Database Integration:** Efficient data persistence using MongoDB.
* **JSON Serialization:** High-speed request/response handling.
* **Input Validation:** Strict data validation to ensure API reliability.

## 🏗 Project Structure
This project follows a modular structure (inspired by Clean Architecture) to separate concerns:
```text
.
├── config/         # Database and environment configurations
├── models/         # Database schemas and data structures
├── routes/         # API route definitions
└── main.py         # Application entry point
```

## 🚀 Technical Stack
* Language: Python 3.14 ver
* Backend Framework: FastAPI, high-performance web framework for building robust and scalable applications in Py
* Database: MongoDB, open source relational database management system (RDBMS) that’s used to store and manage data. Its reliability, performance, scalability, and manipulate structured data
* Documentation: Medium.com and Echo framework Docs

## 📡 API Endpoints
* Method,Endpoint,Description,Auth Required
* GET,/api/v1/items,Fetch all records,No
* POST,/api/v1/items,Create a new record,Yes
* GET,/api/v1/items/:id,Get details of a specific record,No
* PUT,/api/v1/items/:id,Update an existing record,Yes
* DELETE,/api/v1/items/:id,Remove a record,Yes

## 🏁 Getting Started
  * **Prerequisites**
    1. Py installed (version 3.14 or later)
    2. A running instance of (Database Name)

  * **Installation**
  ```bash
  git clone [https://github.com/abedehakims/Rest-API-Golang.git](https://github.com/abedehakims/Rest-API-Golang.git)
  ```

  * **Install dependencies:**
  ```bash
  python -m venv venv
  venv\Scripts\activate (Windows)
  pip install fastapi uvicorn pymongo[snappy,gssapi,srv]
  ```
  Set up Environment Variables: Create a .env file and configure your database URL and server port.

  * **Run the server:**
  ```bash
  uvicorn main:app --reload
  ```

  * **🧪 Testing**
  To run the automated tests for this API With POSTMAN Import:

  ```bash
  ( Create Item) curl -X POST "http://127.0.0.1:8000/items/" -H "Content-Type: application/json" -d '{"name": "Halo Abdul", "description": "Test REST API Python", "price": 25.000}'
  ( Get An Item) curl "http://127.0.0.1:8000/items/"
  ( Get An Item By ID) curl "http://127.0.0.1:8000/items/<item_id>"
  ( Update An Item ) curl -X PUT "http://127.0.0.1:8000/items/{item_id}" -H "Content-Type: application/json" -d '{"name": "Ini Bang Abdul", "description": "Habis coba CBR250RR", "price": 300.000}'
  ( Delete An Item) curl -X DELETE "http://127.0.0.1:8000/items/<item_id>"
  ```

**Developed with ❤️ by Abede Hakims**
