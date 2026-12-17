# Employee Leave Request CRUD API

A simple REST API built using **FastAPI** to manage employee leave requests.

This project was created as part of a FastAPI CRUD assignment.

## Features

* Create an employee leave request
* Get all leave requests
* Get a leave request by ID
* Update a leave request
* Delete a leave request
* Pydantic validation
* Employee name validation
* Leave type validation
* Days must be an integer greater than 0
* HTTP status codes
* Swagger API documentation
* In-memory data storage
* No database used

## Technologies Used

* Python
* FastAPI
* Uvicorn
* Pydantic

## Project Structure

```text
leave-api/
│
├── main.py
├── requirements.txt
├── README.md
│
├── models/
│   └── leave_model.py
│
├── routes/
│   └── leave_routes.py
│
└── controllers/
    └── leave_controller.py
```

## Leave Request Fields

| Field | Data Type | Validation |
|---|---|---|
| request_id | Integer | Auto-generated ID |
| employee_name | String | Minimum 2 characters |
| leave_type | String | Minimum 2 characters |
| days | Integer | Must be greater than 0 |

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/leaves` | Create a leave request |
| GET | `/leaves` | Get all leave requests |
| GET | `/leaves/{request_id}` | Get leave request by ID |
| PUT | `/leaves/{request_id}` | Update a leave request |
| DELETE | `/leaves/{request_id}` | Delete a leave request |

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Go to the project folder:

```bash
cd leave-api
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Application

Start the FastAPI application using Uvicorn:

```bash
uvicorn main:app --reload
```

The application will run at:

```text
http://127.0.0.1:8000
```

## Swagger Documentation

Open the following URL in your browser:

```text
http://127.0.0.1:8000/docs
```

Swagger UI can be used to test all five CRUD APIs.

## Sample JSON Request

```json
{
    "employee_name": "Sahil",
    "leave_type": "Sick Leave",
    "days": 3
}
```

## Storage

This project uses **local in-memory storage** using a Python list.

No database such as MySQL, PostgreSQL, MongoDB, or SQLite is used.

## Status Codes

* `200 OK` — Successful GET or PUT request
* `201 Created` — Leave request successfully created
* `204 No Content` — Leave request successfully deleted
* `404 Not Found` — Leave request ID does not exist
* `422 Unprocessable Entity` — Invalid input validation