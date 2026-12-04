# Contributing to YouPay

Thank you for your interest in contributing to **YouPay**!

## Local Environment Setup

1. **Create Virtual Environment & Install Dependencies**
   ```bash
   python -m venv .venv
   .venv/bin/pip install -r requirements.txt   # On Windows: .venv\Scripts\pip install -r requirements.txt
   ```

2. **Run Tests**
   ```bash
   .venv/bin/pytest                            # On Windows: .venv\Scripts\pytest
   ```

3. **Run the Application Locally**
   ```bash
   .venv/bin/python run.py                     # On Windows: .venv\Scripts\python run.py
   ```
   The application GUI will be accessible at `http://localhost:8080`.
