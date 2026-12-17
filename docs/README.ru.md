# 🧪 Superlists — Практика TDD на Python (по Гарри Персивалю, 3-е издание)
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


[English](../README.md)
[Русский](README.ru.md)

Учебный проект, созданный в процессе изучения методологии **TDD (Test-Driven Development)** по книге Гарри Персиваля **«Test-Driven Development with Python: Obey the Testing Goat!» (3rd Edition)**.

Основная концепция проекта — разработка веб-приложения "от теста к коду" (подчинение Тестирующему Козлу 🐐), соблюдая строгий баланс между функциональным и модульным тестированием.

## 🎯 Ключевые концепции и подходы
В ходе проекта реализованы следующие практики:
* **Двойной цикл TDD:** Написание макро-тестов (функциональных) для пользовательских историй и микро-тестов (модульных) для внутренней логики приложения.
* **Red-Green-Refactor:** Строгое следование циклу разработки — сначала пишется провальный тест, затем минимальный рабочий код, после чего проводится рефакторинг.
* **Непрерывная интеграция (CI/CD Pipeline):** Настройка автоматического прогона `unit`- и E2E-тестов в **GitHub Actions** (`.github/workflows/ci.yml`) при каждом `push` и `pull_request` с запуском браузера в режиме `headless` (`MOZ_HEADLESS=1`) и сбором скриншотов/HTML-дампов при падении тестов (`upload-artifact`).
* **Автоматизация развертывания и Infrastructure as Code (Ansible):** Декларативная настройка production-сервера (Ubuntu Server), установка Docker, управление переменными окружения, секретами и автоматический деплой контейнеров с помощью плейбуков Ansible.
* **Контейнеризация и изоляция окружений (Docker):** Упаковка приложения в production-образ (`Dockerfile`) с запуском от непривилегированного пользователя (`nonroot`), а также использование отдельного CI-образа (`infra/Dockerfile.ci`) для отладки окружения непрерывной интеграции.
* **Тестирование базы данных и аутентификации:** Изолированные тесты моделей Django, проверка миграций, валидации форм и беспарольного входа (Magic Links).
* **Тестирование клиентского JavaScript:** Написание модульных тестов для фронтенда на базе **Jasmine** с запуском в браузере.



## 🛠 Технологический стек
* **Язык программирования:** Python 3.14.x
* **Веб-фреймворк:** Django 5.2.18
* **Тестирование (Браузерное/E2E):** Selenium WebDriver + Firefox ( `geckodriver`, headless-режим )
* **Тестирование (Backend):** Python `unittest`
* **Тестирование (Frontend):** JavaScript + Jasmine (`jasmine-browser-runner`)
* **DevOps и автоматизация:** Docker, Ansible, GitHub Actions (Ubuntu 24.04)



## 📁 Структура проекта
```text
goat-book/
├── .github/workflows/   # CI/CD пайплайны GitHub Actions
├── infra/               # Инфраструктура: Dockerfile.ci и плейбуки Ansible для деплоя
├── src/
│   ├── accounts/        # Приложение аутентификации пользователей
│   ├── functional_tests/# E2E-тесты на Selenium (с автосохранением screendumps)
│   ├── lists/           # Основное приложение списков задач и его модульные тесты
│   └── superlists/      # Настройки проекта Django
├── Dockerfile           # Production-образ приложения
└── requirements.txt     # Зависимости Python
```

## 🚀 Инструкция по запуску тестов локально

### 1. **Клонирование и настройка окружения:**
   ```bash
   git clone https://github.com/OIITuMuCT/goat-book.git
   cd goat-book
   
   python3 -m venv venv
   source .venv/bin/activate
   
   pip install -r requirements.txt
   ```

### 2. **Запуск  тестов (Python / Django):**
   ```bash
   # Модульные тесты (юнит-тесты)
   python src/manage.py test
   python src/manage.py test lists accounts
   python src/manage.py test functional_tests
  
   # Запуск на тестовом сервере (Должен быть запущен Docker-контейнер)
   TEST_SERVER=localhost:8888 python src/manage.py test lists
   
   TEST_SERVER=localhost:8888 python src/manage.py test functional_tests 
   ```
### 3. Запуск фронтенд-тестов (JavaScript / Jasmine)
```bash
npm install
npm test

npx jasmine-browser-runner runSpecs --config=tests/jasmine-browser-runner.config.mjs
```


### 4. **Работа с Docker**:

  ```bash
    # Создать Docker-контейнер
    docker build -t superlists .

    # Запустить Docker-контейнер. Флаг --rm удаляет контейнер после остановки.

    docker run --rm -p 8888:8888 \
      --mount type=bind,source="$PWD/src/db.sqlite3",target=/home/nonroot/db.sqlite3 \
      -e DJANGO_SECRET_KEY=sekrit \
      -e DJANGO_ALLOWED_HOST=localhost \
      -e DJANGO_DB_PATH=/home/nonroot/db.sqlite3 \
      -it superlists
    
    # Необходимо запускать каждый раз после удаления контейнера
    # Выполнение миграций внутри запущенного контейнера (в соседнем терминале)
    docker exec $(docker ps --filter=ancestor=superlists -q) python manage.py migrate
  ```
### 5. Ручной деплой и настройка сервера с локального ПК (Ansible)
Используется для первичной подготовки чистого Ubuntu Server и ручного развертывания контейнеров по SSH:

```bash
# Запускается локально. Флаг -K запрашивает пароль sudo для административных задач на сервере
ansible-playbook --user=<USER> -i <SERVER_IP>, infra/deploy-playbook.yaml -K
```

### 6. Автоматический деплой через GitHub Actions (CD)
Вынесен в отдельный этап автоматизации, который срабатывает только после успешного прохождения всех тестов в CI:
* Подключается к серверу по SSH с использованием секретов репозитория (`SERVER_HOST`, `SERVER_USER`, `SERVER_SSH_KEY`).
* Запускает плейбук в неинтерактивном режиме (без флага `-K`, с настроенным `NOPASSWD` для деплой-пользователя на сервере).


#### Отладка CI-окружения через `infra/Dockerfile.ci`
  ```bash
  docker build -f infra/Dockerfile.ci -t debug-ci --platform=linux/amd64 . && \
  docker run --rm -e MOZ_HEADLESS=1 --platform=linux/amd64 -it debug-ci
  ```
