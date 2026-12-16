import os
import time

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException
from .container_commands import reset_database

MAX_WAIT = 5


def wait(fn):
    def modified_fn(*args, **kwargs):
        start_time = time.time()
        while True:
            try:
                return fn(*args, **kwargs)
            except (AssertionError, WebDriverException) as e:
                if time.time() - start_time > MAX_WAIT:
                    raise e
                time.sleep(0.5)

    return modified_fn


class FunctionalTest(StaticLiveServerTestCase):
    def setUp(self):
        if os.environ.get("CI"):
            options = webdriver.ChromeOptions()
            options.add_argument("--headless=new")
            options.add_argument("--no-sandbox")
            options.add_argument("--diable-dev-shm-usage")
            self.browser = webdriver.Chrome(options=options)
        else:
            self.browser = webdriver.Firefox()
        self.browser.set_window_size(1366, 768)
        self.test_server = os.environ.get("TEST_SERVER")
        if self.test_server:
            self.live_server_url = "http://" + self.test_server
            reset_database(self.test_server)

    def tearDown(self):
        self.browser.quit()

    @wait
    def wait_for_row_in_list_table(self, row_text):
        start_time = time.time()
        while True:
            try:
                table = self.browser.find_element(By.ID, "id_list_table")
                rows = table.find_elements(By.TAG_NAME, "tr")
                self.assertIn(row_text, [row.text for row in rows])
                return
            except AttributeError, WebDriverException, AssertionError:
                if time.time() - start_time > MAX_WAIT:
                    raise
                time.sleep(0.5)

    @wait
    def wait_for(self, fn):
        """Повторяет вызов переданной функции до её успешного выполнения или истечения таймаута.

        Используется для ожидания асинхронных изменений в браузере (появления
        элементов в DOM или обновления текста на странице) в функциональных тестах.

        Args:
                fn (Callable[[], T]): Функция или lambda-выражение без аргументов,
                    содержащее проверку (assert) или поиск элемента.

        Returns:
                T: Результат, который вернула функция `fn` при успешном выполнении.

        Raises:
                AssertionError: Если проверка внутри `fn` не прошла за время `MAX_WAIT`.
                WebDriverException: Если элемент так и не стал доступен в DOM за время `MAX_WAIT`.
        """

        return fn()

    def get_item_input_box(self):
        return self.browser.find_element(By.ID, "id_text")

    @wait
    def wait_to_be_logged_in(self, email):
        """
        Метод ждет, пока на странице появится подтверждение того,
        что пользователь с указанным `email` успешно вошел в систему.
        """
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "#id_logout"),
        )
        navbar = self.browser.find_element(By.CSS_SELECTOR, ".navbar")
        self.assertIn(email, navbar.text)

    @wait
    def wait_to_be_logged_out(self, email):
        """
        Метод ждет, пока пользователь с указанным `email` полностью выйдет
        из системы и интерфейс страницы обновится.
        """
        self.wait_for(
            lambda: self.browser.find_element(By.CSS_SELECTOR, "input[name=email]")
        )
        navbar = self.browser.find_element(By.CSS_SELECTOR, ".navbar")
        self.assertNotIn(email, navbar.text)

    def add_list_item(self, item_text):
        num_rows = len(self.browser.find_elements(By.CSS_SELECTOR, "#id_list_table tr"))
        self.get_item_input_box().send_keys(item_text)
        self.get_item_input_box().send_keys(Keys.ENTER)
        item_number = num_rows + 1
        self.wait_for_row_in_list_table(f"{item_number}: {item_text}")
