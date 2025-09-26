# Flask REST API - User Management

## Objective

Create a REST API using Flask to manage user data with basic CRUD operations.

---

## Features

* **GET /users** : List all users
* **GET /users/<id>** : Retrieve a user by ID
* **POST /users** : Create a new user (JSON body: `name`, optional `email`)
* **PUT /users/<id>** : Update an existing user (`name` and/or `email`)
* **DELETE /users/<id>** : Delete a user by ID
* **GET /health** : Health check endpoint

---

## Technologies Used

    - Python 3
    - Flask
    - cURL / Postman for testing


## Setup Instructions

    1. Clone or download the repository

    2. Install dependencies

        ```bash
           pip install flask
        ```

    3. Run the Flask app

        ```bash
           python Rest_api.py
        ```

    4. Test the API

       You can use **cURL**.

### Create a user

    ```bash
       curl -X POST http://localhost:5000/users -H "Content-Type: application/json" -d '{"name":"Alice","email":"alice@example.com"}'
    ```

#### List all users

     ```bash
        curl http://localhost:5000/users
     ```

#### Get user by ID

     ```bash
        curl http://localhost:5000/users/1
     ```

#### Update user

     ```bash
        curl -X PUT http://localhost:5000/users/1 -H "Content-Type: application/json" -d '{"email":"new@example.com"}'
     ```

#### Delete user

     ```bash
        curl -X DELETE http://localhost:5000/users/1
     ```