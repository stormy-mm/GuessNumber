import os
import time

from django.contrib.staticfiles.testing import StaticLiveServerTestCase

from selenium import webdriver
from selenium.common import WebDriverException
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

MAX_WAIT = 5


class FunctionalTest(StaticLiveServerTestCase):
    """Функциональный тест"""

    def setUp(self):
        """Установка"""
        self.browser = webdriver.Chrome()
        staging_server = os.environ.get("STAGING_SERVER")
        if staging_server:
            self.live_server_url = "http://" + staging_server

    def tearDown(self):
        """Демонтаж"""
        try:
            self.browser.quit()
        except:
            pass

    def enter_number(self, number):
        """Ввести число"""
        input_box = self.browser.find_element(By.ID, "id_user_number")
        input_box.clear()
        input_box.send_keys(str(number))
        input_box.send_keys(Keys.ENTER)

    def get_result_text(self, tag):
        """Получить текст результата"""
        return self.browser.find_element(By.TAG_NAME, tag).text