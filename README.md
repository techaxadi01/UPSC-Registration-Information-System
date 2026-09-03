# UPSC Registration System

A CLI application built in Python for managing candidate registrations, user credentials, and session logs using MongoDB.

## Features
- **Admin Module**: Manage user accounts, reset passwords, and view system logs.
- **User Module**: Add, view, update, and remove registration records.
- MongoDB Atlas database integration.

## Requirements
- Python 3.8+
- MongoDB instance (or MongoDB Atlas connection string)

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the root directory:
   ```env
   MONGODB_URI=your_mongodb_connection_string
   DB_NAME=UPSC_DB
   ```

3. (Optional) Run seed data script:
   ```bash
   python seed_data.py
   ```

4. Run the main application:
   ```bash
   python Main_Project.py
   ```

## Project Structure
- `Main_Project.py` - Main CLI menu
- `Admin.py` - Admin dashboard functions
- `User.py` - Candidate registration CRUD operations
- `db_connection.py` - MongoDB connection handler
- `Login.py` - Authentication logic
- `Log_Creator.py` - Activity logging handler
- `Original (Py + MySQL)/` - Legacy MySQL codebase
