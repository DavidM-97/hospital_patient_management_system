🏥 Hospital Patient Management System

Console-based application developed as part of the Osnove računarstva course project.

This project simulates a hospital patient management system with file-based data persistence and basic signal processing over EKG datasets.

📌 Project Overview

The application allows authenticated doctors to manage patient records and associated EKG signals.
All data is stored in structured .txt files, without using a database, focusing on core programming logic and data manipulation.

The system demonstrates:

Authentication with login attempt limitation

File parsing and structured data handling

Sorting and dynamic filtering (case-insensitive & partial search)

Numerical dataset processing (EKG signal manipulation)

Input validation and error handling

Modular procedural design

⚙️ Features
🔐 Authentication

Login system using username and password

Maximum of three failed login attempts before program termination

👤 Patient Management

Display all patients

Sort patients by:

Name

Diagnosis

Search patients using:

Partial match

Case-insensitive filtering

Add new patients with duplicate name validation

Assign or replace EKG signals

📈 EKG Signal Processing

Each EKG signal is stored in a separate file as a list of floating-point values.

Supported operations:

Signal visualization

Partial signal display (time interval selection)

Statistical analysis:

Minimum value

Maximum value

Mean value

Signal scaling (multiplying dataset values)

Signal clipping (threshold limiting)

Signal filtering (noise reduction)

Save changes:

Overwrite existing file

Discard changes

Save to new file
