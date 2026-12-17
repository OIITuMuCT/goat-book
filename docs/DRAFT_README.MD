# 🧪 Superlists — Практика TDD на Python (по Гарри Персивалю, 3-е издание)

Учебный проект, созданный в процессе изучения методологии **TDD (Test-Driven Development)** по книге Гарри Персиваля **«Test-Driven Development with Python: Obey the Testing Goat!» (3rd Edition)**.

Основная концепция проекта — разработка веб-приложения "от теста к коду" (подчинение Тестирующему Козлу 🐐), соблюдая строгий баланс между функциональным и модульным тестированием.

## 🎯 Ключевые концепции и подходы
В ходе проекта реализованы следующие практики:
* **Двойной цикл TDD:** Написание макро-тестов (функциональных) для пользовательских историй и микро-тестов (модульных) для внутренней логики приложения.
* **Red-Green-Refactor:** Строгое следование циклу разработки — сначала пишется провальный тест, затем минимальный рабочий код, после чего проводится рефакторинг.
* **Тестирование базы данных:** Изолированные тесты моделей Django, проверка миграций и валидации полей.
* **CI/CD мышление:** Настройка структуры проекта для легкой автоматизации прогона тестов.


## 🛠 Технологический стек
* **Язык программирования:** ![Django](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white) Python 3.14.x
* **Веб-фреймворк:** Django
* **Тестирование (Браузерное/E2E):** Selenium WebDriver
* **Тестирование (Модульное):** Python unittest / pytest

## 📁 Структура тестов в проекте
* `functional_tests/` — функциональные (интеграционные) тесты, симулирующие реальное поведение пользователя в браузере с помощью Selenium.
* `[lists]/tests/` — модульные тесты для проверки Django views, моделей и форм.

## 🚀 Инструкция по запуску тестов локально

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/OIITuMuCT/goat-book.git
   cd goat-book
   ```

2. **Создайте и активируйте виртуальное окружение:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Установите зависимости:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Запуск модульных тестов Django:**
   ```bash
   python manage.py test
   python manage.py test lists
 
   TEST_SERVER=localhost:8888 python src/manage.py test lists 
   ```

5. **Запуск функциональных тестов (требуется установленный браузер и драйвер, например, Geckodriver/Firefox):**
   ```bash
   python manage.py test functional_tests
   TEST_SERVER=localhost:8888 python src/manage.py test functional_tests 
   ```
6. **Команды для работы с Docker**:
    ```bash
    # Создать Docker-контейнер
    docker build -t superlists .
   
    # Миграции внутри контейнера
    docker exec $(docker ps --filter=ancestor=superlists -q) python manage.py migrate
   
    # Запустить Docker-контейнер. Флаг --rm удаляет контейнер после остановки.
    # После каждой остановки необходимо запустить миграции внутри контейнера
    docker run --rm -p 8888:8888 --mount type=bind,source="$PWD/src/db.sqlite3",target=/src/db.sqlite3 \
    -e DJANGO_SECRET_KEY=sekrit \
    -e DJANGO_ALLOWED_HOST=localhost \
    -e DJANGO_DB_PATH=/home/nonroot/db.sqlite3 \
    -it superlists
    ```
   > Запуск Dockerfile.ci
   ```bash
   docker build -f infra/Dockerfile.ci -t debug-ci --platform=linux/amd64 . && \
   docker run --platform=linux/amd64 -it debug-ci firefox
   # >>> Error: no DISPLAY environment variable specified
   
   # Enabling Headless Mode for Firefox
   docker build -f infra/Dockerfile.ci -t debug-ci --platform=linux/amd64 . && \ 
   docker run -e MOZ_HEADLESS=1 --platform=linux/amd64 -it debug-ci
   
  
   # >>> 1797433514143   geckodriver::browser    DEBUG   Set MINIDUMP_SAVE_PATH to store crash minidumps.
    # 1797433514149   webdriver::server       DEBUG   <- 200 OK {"value":null}
    # 1797433514160   webdriver::server       INFO    Shutting down
    # 1797433514160   webdriver::server       DEBUG   Quit signal received, tearing down session
    # 1797433514160   webdriver::server       DEBUG   Teardown session
   ```