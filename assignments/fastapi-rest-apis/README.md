# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Learn to build scalable, production-ready REST APIs using the FastAPI framework. You'll create API endpoints that handle HTTP requests, work with request/response data models, and implement common API patterns like filtering, validation, and error handling.

## 📝 Tasks

### 🛠️ Create a Basic API with FastAPI

#### Description
Set up a FastAPI application with basic route handlers and learn how to structure an API server. You'll create endpoints that handle different HTTP methods and return JSON responses.

#### Requirements
Completed program should:

- Create a FastAPI application instance
- Implement GET endpoints that return JSON data
- Implement POST endpoints that accept JSON request bodies
- Use meaningful HTTP status codes in responses
- Include proper route documentation with docstrings


### 🛠️ Build Data Models with Pydantic

#### Description
Use Pydantic models to define the structure of your API request and response data. This ensures type safety, automatic validation, and automatic API documentation.

#### Requirements
Completed program should:

- Define Pydantic models for your data structures
- Use type annotations in model fields
- Implement request body validation using models
- Use models for response serialization
- Handle validation errors gracefully with appropriate HTTP 400 responses


### 🛠️ Implement CRUD Operations

#### Description
Create a complete set of Create, Read, Update, and Delete operations for a resource. This is the core pattern of REST APIs.

#### Requirements
Completed program should:

- Implement POST to create new resources
- Implement GET to retrieve a single resource or list of resources
- Implement PUT/PATCH to update existing resources
- Implement DELETE to remove resources
- Return appropriate HTTP status codes for each operation (201 for created, 204 for deleted, etc.)
- Include an in-memory data store (list or dictionary) to persist data during runtime
