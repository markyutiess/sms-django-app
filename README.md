# \# 📱 Django SMS Sender Application

# 

# \## 1. Project Description \& Objectives

# \*\*Project Title:\*\* Django Web Application for Sending SMS

# \*\*Course:\*\* IT 120 – Integrative Programming and Technologies

# \*\*Activity Type:\*\* Group Assignment

# 

# \*\*Application Purpose and Users:\*\*

# The Django SMS Sender is a web-based application designed to allow users to send Short Message Service (SMS) messages to mobile numbers through an external SMS gateway. This application is intended for individuals or small businesses who need a simple, web-based interface to dispatch text notifications, alerts, or messages without needing a dedicated hardware SMS server. 

# 

# \*\*SMS Functionality Overview:\*\*

# The system provides a secure web form where users input the recipient's phone number and compose their message. Upon submission, the Django backend validates the inputs, processes the request, and communicates with the \*\*TextBee API\*\* to deliver the SMS. The application then returns real-time feedback to the user regarding the status of their submission.

# 

# \---

# 

# \## 2. Group Members and Assigned Responsibilities

# 

# \*   \*\*Reymark Lurica\*\* – \*\*Django Project Setup, Views, URLs, and Application Logic\*\*

# &#x20;   \*   Responsible for initializing the Django project, configuring `settings.py`, routing URLs, and writing the core backend logic in `views.py` to handle API requests and error catching.

# \*   \*\*Wena Rose Contiga\*\* – \*\*User Interface, Forms, Validation, and User Feedback\*\*

# &#x20;   \*   Responsible for designing the HTML/CSS template (`send\_sms.html`), creating the `SMSForm` with strict input validation (phone number formatting), and implementing the Django messages framework for UI feedback.

# \*   \*\*Rizalde Aguillon Jr.\*\* – \*\*SMS Provider Integration, Testing, Documentation, and Demonstration\*\*

# &#x20;   \*   Responsible for configuring the TextBee SMS gateway, managing secure API credentials in the `.env` file, executing the test matrix, writing this documentation, and preparing the demonstration video.

# 

# \---

# 

# \## 3. Main Features

# \*   \*\*SMS Composition Form:\*\* Clean and user-friendly interface for entering the recipient's number and message.

# \*   \*\*Strict Input Validation:\*\* Prevents submission of empty messages and ensures phone numbers follow the standard international format (E.164 format, e.g., `+639123456789`).

# \*   \*\*Robust Error Handling:\*\* Gracefully catches network timeouts, missing API credentials, and provider rejections without crashing the application.

# \*   \*\*Django CSRF Protection:\*\* All forms are secured using Django's built-in Cross-Site Request Forgery tokens.

# \*   \*\*Secure Configuration:\*\* API keys are hidden using environment variables.

# 

# \---

# 

# \## 4. Technologies and Dependencies Used

# \*   \*\*Python 3.11\*\*

# \*   \*\*Django 5.2\*\* (Web Framework)

# \*   \*\*Requests\*\* (Python HTTP library for API integration)

# \*   \*\*python-dotenv\*\* (For secure environment variable management)

# \*   \*\*TextBee API\*\* (SMS Gateway Provider)

# \*   \*\*HTML/CSS\*\* (Frontend User Interface)

# 

# \---

# 

# \## 5. Installation and Setup Instructions

# 

# \*\*Prerequisites\*\*

# \*   Windows Operating System.

# \*   Python installed (v3.11 recommended).

# \*   Git installed.

# \*   An active TextBee account with a connected Android device.

# 

# \*\*Step-by-Step Local Setup\*\*

# 

# \*\*1. Clone the repository\*\*

# ```cmd

# git clone https://github.com/markyutiess/sms-django-app.git

# cd sms-django-app

