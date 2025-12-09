#Week 8: Data Pipeline and CRUD(SQL)
#Student Name: Rethabile Pall
#Student ID: M01026870 Course: CST1510 -CW2 - Multi-Domain Intelligence Platform

## Project Description
- A compact intelligence-platform database system built for Week 8 of the AI & Data Science program.
- The project migrates Week 7’s text-based authentication system into a clean, modular, and secure SQLite
- database, handling:

-- User authentication

-- Cyber incidents

-- Dataset metadata

-- IT support tickets

- The system demonstrates professional database structuring, secure password handling, CSV ingestion, CRUD operations, and analytical SQL.

## Features
- Secure User System

-- Registration & login with bcrypt password hashing

-- Role-based access support

-- SQL injection protection using parameterized queries

- Modular Database (SQLite)

-- Four linked tables: users, cyber_incidents, datasets_metadata, it_tickets

-- Automatic table creation

-- Clean separation into schema, CRUD, and service layers

- CSV Integration (pandas)

-- Bulk loading of domain CSVs

-- Automatic column cleaning

-- Append-safe database insertion

- CRUD Operations

-- Insert, retrieve, update, and delete operations for all major domains

-- Isolated logic per module (users.py, incidents.py, datasets.py, tickets.py)

- Analytical SQL

-- Incidents by type

-- High-severity incidents by status

-- Types exceeding a configurable threshold (HAVING COUNT > N)


## Technical Implementation
![alt text](image.png)