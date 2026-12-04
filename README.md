# YouPay – Secure Payment Validation System

**YouPay** is a lightweight, containerized payment validation web application built with **Python (FastAPI + Uvicorn)** and a modern glassmorphic single-page checkout UI. It validates cardholder requests, enforces payload constraints via Pydantic, and includes production-ready **Docker**, **Jenkins**, and **GitHub Actions** CI/CD pipelines for automated testing and deployment to AWS EC2.

---

## Features

- **Interactive Checkout GUI**: Clean dark glassmorphic one-page checkout experience served directly at `/` (`http://localhost:8080`).
- **RESTful Payment Validation API**: `POST /api/payment` validates cardholder name, card number, and payment amount (`>= $1.00`), approving Visa-prefix cards (`4...`) and rejecting unsupported cards.
- **Strict Input Validation**: Both client-side form feedback and server-side Pydantic validation (`422 Unprocessable Entity` on invalid payloads).
- **Automated Test Suite**: Unit and integration tests with `pytest` and FastAPI `TestClient`.
- **Containerized Deployment**: Multi-container `docker-compose.yml` for the YouPay app and a custom Jenkins server with Docker CLI and Python 3 pre-installed.
- **CI/CD Pipelines**: Automated test, Docker image build, and AWS EC2 deployment workflows via **GitHub Actions** and **Jenkins**.

---

## Technology Stack

| Layer | Technology |
| :--- | :--- |
| **Backend** | Python 3.13, FastAPI, Uvicorn, Pydantic |
| **Frontend** | HTML5, CSS3, Vanilla JavaScript |
| **Testing** | Pytest, HTTPX (`TestClient`) |
| **Containerization** | Docker, Docker Compose |
| **CI/CD** | GitHub Actions, Jenkins |
| **Tunneling (Optional)** | ngrok |

---

## Project Structure

```text
youpay/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── good_first_issue.md
│   ├── workflows/
│   │   └── deploy.yml          # GitHub Actions CI/CD to AWS EC2
│   └── pull_request_template.md
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, static GUI route, /api/payment
│   ├── models.py               # Pydantic PaymentRequest schema & validators
│   └── service.py              # PaymentService validation logic
├── static/
│   └── index.html              # YouPay one-page checkout GUI
├── tests/
│   ├── __init__.py
│   └── test_payment.py         # Pytest unit & API integration tests
├── .gitignore
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── Dockerfile                  # Production Python image for YouPay
├── Dockerfile.jenkins          # Custom Jenkins image with Docker CLI & Python
├── docker-compose.yml          # App + Jenkins orchestration
├── docker-entrypoint.sh        # Docker socket permission setup for Jenkins
├── Jenkinsfile                 # Declarative Jenkins CI/CD pipeline
├── LICENSE
├── ngrok.yml                   # Local ngrok tunnel configuration
├── README.md
├── requirements.txt            # Python dependencies
├── run.py                      # Local launcher (starts server & opens GUI)
├── SECURITY.md
└── start-ngrok.sh              # Helper script to start ngrok tunnel
```

---

## Prerequisites

- **Python 3.10+** (tested on Python 3.13)
- **pip** & **venv**
- **Git**
- **Docker** & **Docker Compose** *(optional, for containerized execution and CI/CD)*

---

## Installation & Running Locally

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd youpay
```

### 2. Create a Virtual Environment & Install Dependencies
**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
```

**Linux / macOS:**
```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

### 3. Run the Application & Open GUI
**Windows (PowerShell):**
```powershell
.venv\Scripts\python run.py
```

**Linux / macOS:**
```bash
.venv/bin/python run.py
```
This starts the Uvicorn server at `http://localhost:8080` and automatically opens the **YouPay** checkout GUI in your browser. Use `--no-browser` if you only want to run the server headlessly.

### 4. Run Tests
```powershell
# Windows
.venv\Scripts\pytest -v

# Linux / macOS
.venv/bin/pytest -v
```

---

## API Usage

### `POST /api/payment`

**Request:**
```bash
curl -X POST http://localhost:8080/api/payment \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Jane Doe",
       "cardNumber": "4111222233334444",
       "amount": 150.0
     }'
```

**Responses:**
- `200 OK` -> `true` if `cardNumber` starts with `'4'` (Visa)
- `200 OK` -> `false` for other card numbers
- `422 Unprocessable Entity` if `name`/`cardNumber` is blank or `amount < 1.0`

---

## Docker & CI/CD

### Run with Docker
```bash
docker build -t youpay .
docker run -d --name youpay -p 8080:8080 youpay
```

### Run with Docker Compose (App + Jenkins)
```bash
docker compose up -d --build
```
- **YouPay GUI**: `http://localhost:8080`
- **Jenkins**: `http://localhost:8082`

### Pipeline Configuration
- **GitHub Actions** ([.github/workflows/deploy.yml](.github/workflows/deploy.yml)): Configure repository secrets `EC2_HOST`, `EC2_USERNAME`, and `EC2_SSH_KEY`.
- **Jenkins** ([Jenkinsfile](Jenkinsfile)): Configure credentials `dockerhub-creds` and `aws-ec2-key`, and update `DOCKER_IMAGE` / `EC2_HOST`.
- **ngrok** ([ngrok.yml](ngrok.yml)): Replace `YOUR_NGROK_AUTHTOKEN_HERE` locally (do not commit real tokens).

---

## Contributing & Security
- See [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines.
- See [SECURITY.md](SECURITY.md) for vulnerability reporting.
- Licensed under the [MIT License](LICENSE).
