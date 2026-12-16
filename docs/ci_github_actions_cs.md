# ==============================================================================
# ШПАРГАЛКА ПО GITHUB ACTIONS (.github/workflows/ci.yml)
# Главные правила YAML:
# 1. Вложенность строится ТОЛЬКО пробелами (по 2 пробела). Клавиша Tab запрещена!
# 2. Символ '#' начинает комментарий (всё после него игнорируется).
# ==============================================================================

# 1. ИМЯ ПАЙПЛАЙНА (отображается во вкладке Actions на сайте GitHub)
name: CI & CD Pipeline Template

# 2. ТРИГГЕРЫ: КОГДА ЗАПУСКАТЬ ЭТОТ ФАЙЛ
on:
  # Запуск при отправке кода (git push) в указанные ветки
  push:
    branches: [ main, master ]
  # Запуск при создании или обновлении Pull Request
  pull_request:
    branches: [ main, master ]
  # Позволяет запускать пайплайн вручную кнопкой "Run workflow" на сайте GitHub
  workflow_dispatch:

# Глобальные переменные окружения (видны во всех задачах и шагах)
env:
  MOZ_HEADLESS: "1"  # Заставляет Firefox работать в фоновом режиме без экрана

# 3. ЗАДАЧИ (JOBS)
# Задачи внутри блока jobs запускаются ПАРАЛЛЕЛЬНО на разных виртуальных машинах,
# если не указана строгая очередность через 'needs: имя_задачи'.
jobs:

  # --- ЗАДАЧА 1: PYTHON, DJANGO И SELENIUM ---
  python-tests:
    name: Python & Selenium Tests
    runs-on: ubuntu-24.04  # Выбираем свежую Ubuntu 24.04 в облаке GitHub

    # Шаги внутри одной задачи выполняются СТРОГО ПО ОЧЕРЕДИ сверху вниз
    steps:
      # Шаг с 'uses:' вызывает готовый плагин от GitHub или сообщества
      - name: 1. Скачать код репозитория
        uses: actions/checkout@v6

      - name: 2. Установить Python и включить кэширование pip
        uses: actions/setup-python@v6
        with:                  # 'with:' передает параметры в плагин
          python-version: '3.14'
          cache: 'pip'         # Кэширует скачанные библиотеки для быстрых запусков

      # Шаг с 'run:' выполняет обычные команды в терминале Linux.
      # Вертикальная черта '|' позволяет писать несколько команд с новой строки.
      - name: 3. Установить зависимости проекта
        run: |
          python --version ; pip --version
          pip install -r requirements.txt

      - name: 4. Запустить быстрые юнит-тесты
        run: python src/manage.py test lists accounts

      - name: 5. Установить Selenium и запустить все тесты (включая функциональные)
        run: |
          pip install selenium
          cd src && python manage.py test

      - name: 6. Сохранить скриншоты при падении тестов
        if: always()  # Выполнять всегда, даже если предыдущий шаг упал с ошибкой
        uses: actions/upload-artifact@v7
        with:
          name: screendumps
          path: src/functional_tests/screendumps/
          if-no-files-found: ignore  # Не ругаться, если тесты прошли и папки нет

  # --- ЗАДАЧА 2: JAVASCRIPT ТЕСТЫ (JASMINE) ---
  # Раскомментируйте этот блок, когда настроите package.json и Jasmine по книге
  # js-tests:
  #   name: JavaScript Tests
  #   runs-on: ubuntu-24.04
  #   steps:
  #     - name: Скачать код
  #       uses: actions/checkout@v6
  #
  #     - name: Установить Node.js 24 и кэшировать npm
  #       uses: actions/setup-node@v4
  #       with:
  #         node-version: '24'
  #         cache: 'npm'
  #
  #     - name: Установить JS-пакеты и запустить тесты
  #       run: |
  #         npm ci     # Ставит точные версии из package-lock.json (быстрее чем npm install)
  #         npm test   # Запускает скрипт "test" из вашего package.json

  # --- ЗАДАЧА 3: ДЕПЛОЙ НА ВАШ UBUNTU 24 SERVER ---
  # Заготовка на будущее для последних глав книги (выкатка на боевой сервер)
  # deploy:
  #   name: Deploy to Production Server
  #   runs-on: ubuntu-24.04
  #   # 'needs' заставляет ждать успешного завершения тестов перед выкаткой на сервер!
  #   needs: [ python-tests ]
  #   # Запускать деплой только при пуше в основную ветку main (не в Pull Request)
  #   if: github.ref == 'refs/heads/main' && github.event_name == 'push'
  #
  #   steps:
  #     - name: Подключиться к Ubuntu 24 Server по SSH и обновить проект
  #       uses: appleboy/ssh-action@v1.2.0
  #       with:
  #         # Секреты задаются на сайте GitHub: Settings -> Secrets and variables -> Actions
  #         host: ${{ secrets.SERVER_HOST }}      # IP-адрес вашего Ubuntu 24 Server
  #         username: ${{ secrets.SERVER_USER }}  # Имя пользователя на сервере
  #         key: ${{ secrets.SERVER_SSH_KEY }}    # Приватный SSH-ключ для входа без пароля
  #         script: |
  #           cd /home/user/your-project
  #           git pull origin main
  #           docker compose up -d --build

