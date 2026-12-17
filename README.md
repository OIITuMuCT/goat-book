# 🧪 Superlists — TDD Practice in Python (Harry Percival, 3rd Edition)

[![TDD Python CI](https://github.com/OIITuMuCT/goat-book/actions/workflows/ci.yml/badge.svg)](https://github.com/OIITuMuCT/goat-book/actions/workflows/ci.yml)

![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2_LTS-092E20?logo=django&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4.52.0-43B02A?logo=selenium&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?logo=javascript&logoColor=black)
![Docker](https://img.shields.io/badge/Docker-2496ED?logo=docker&logoColor=white)
![Ansible](https://img.shields.io/badge/Ansible-1A1918?logo=ansible&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?logo=github&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?logo=githubactions&logoColor=white)
![uv](https://img.shields.io/badge/uv-0.13.14-DE5FE9?logo=astral&logoColor=white)

[English](README.md)
[Русский](docs/README.ru.md)

A study project created while learning the **TDD (Test-Driven Development)** methodology from Harry Percival's book **"Test-Driven Development with Python: Obey the Testing Goat!" (3rd Edition)**.

The core concept of the project is developing a web application "from test to code" (obeying the Testing Goat 🐐) while maintaining a strict balance between functional and unit testing.

## 🎯 Key Concepts & Practices

The following practices were implemented during the project:

* **Double-Loop TDD:** Writing macro-tests (functional) for user stories and micro-tests (unit) for internal application logic.
* **Red-Green-Refactor:** Strictly following the development cycle — writing a failing test first, writing the minimal working code to pass it, and then refactoring.
* **Continuous Integration (CI/CD Pipeline):** Automated execution of `unit` and E2E tests in **GitHub Actions** (`.github/workflows/ci.yml`) on every `push` and `pull_request`, running the browser in `headless` mode (`MOZ_HEADLESS=1`) and capturing screenshots/HTML dumps on test failure (`upload-artifact`).
* **Deployment Automation & Infrastructure as Code (Ansible):** Declarative setup of a production server (Ubuntu Server), Docker installation, environment variable and secret management, and automated container deployment using Ansible playbooks.
* **Containerization & Environment Isolation (Docker):** Packaging the application into a production image (`Dockerfile`) running as a non-privileged user (`nonroot`), along with a separate CI image (`infra/Dockerfile.ci`) for debugging the continuous integration environment.
* **Database & Authentication Testing:** Isolated tests for Django models, migration checks, form validation, and passwordless authentication (Magic Links).
* **Client-Side JavaScript Testing:** Writing frontend unit tests powered by **Jasmine** and executed in the browser.

## 🛠 Tech Stack

* **Programming Language:** Python 3.14.x
* **Web Framework:** Django 5.2.18
* **Testing (Browser / E2E):** Selenium WebDriver + Firefox (`geckodriver`, headless mode)
* **Testing (Backend):** Python `unittest`
* **Testing (Frontend):** JavaScript + Jasmine (`jasmine-browser-runner`)
* **DevOps & Automation:** Docker, Ansible, GitHub Actions (Ubuntu 24.04)

## 📁 Project Structure

```text
goat-book/
├── .github/workflows/   # GitHub Actions CI/CD pipelines
├── infra/               # Infrastructure: Dockerfile.ci and Ansible deployment playbooks
├── src/
│   ├── accounts/        # User authentication app
│   ├── functional_tests/# Selenium E2E tests (with automatic screendumps on failure)
│   ├── lists/           # Main to-do list app and its unit tests
│   └── superlists/      # Django project settings
├── Dockerfile           # Production application image
└── requirements.txt     # Python dependencies
```

## 🚀 Running Tests Locally

### 1. Clone and Set Up the Environment
```bash
git clone https://github.com/OIITuMuCT/goat-book.git
cd goat-book

python3 -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Run Backend Tests (Python / Django)
```bash
# Run unit and functional tests locally
python src/manage.py test
python src/manage.py test lists accounts
python src/manage.py test functional_tests

# Run against a staging/test server (Docker container must be running)
TEST_SERVER=localhost:8888 python src/manage.py test lists
TEST_SERVER=localhost:8888 python src/manage.py test functional_tests
```

### 3. Run Frontend Tests (JavaScript / Jasmine)
```bash
npm install
npm test

npx jasmine-browser-runner runSpecs --config=tests/jasmine-browser-runner.config.mjs
```

### 4. Working with Docker
```bash
# Build the Docker image
docker build -t superlists .

# Run the Docker container (the --rm flag removes the container when stopped)
docker run --rm -p 8888:8888 \
  --mount type=bind,source="\$PWD/src/db.sqlite3",target=/home/nonroot/db.sqlite3 \
  -e DJANGO_SECRET_KEY=sekrit \
  -e DJANGO_ALLOWED_HOST=localhost \
  -e DJANGO_DB_PATH=/home/nonroot/db.sqlite3 \
  -it superlists

# Run database migrations inside the running container (in a separate terminal)
# Required each time a fresh container is started without an initialized database
docker exec \$(docker ps --filter=ancestor=superlists -q) python manage.py migrate
```

### 5. Manual Server Setup & Deployment from Local Machine (Ansible)
Used for initial provisioning of a clean Ubuntu Server and manual container deployment over SSH:

```bash
# Run locally. The -K flag prompts for the sudo password for administrative tasks on the server
ansible-playbook --user=<USER> -i <SERVER_IP>, infra/deploy-playbook.yaml -K
```

### 6. Automated Deployment via GitHub Actions (CD)
Configured as a separate automation stage that triggers only after all CI tests pass:
* Connects to the server via SSH using repository secrets (`SERVER_HOST`, `SERVER_USER`, `SERVER_SSH_KEY`).
* Executes the playbook non-interactively (without the `-K` flag, relying on `NOPASSWD` configured for the deployment user on the server).

#### Debugging the CI Environment via `infra/Dockerfile.ci`
```bash
docker build -f infra/Dockerfile.ci -t debug-ci --platform=linux/amd64 . && \
docker run --rm -e MOZ_HEADLESS=1 --platform=linux/amd64 -it debug-ci
```
