import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

class TestOxygenContent(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()  # или webdriver.Firefox() при необходимости
        self.driver.implicitly_wait(10)

    def tearDown(self):
        self.driver.quit()

    def test_oxygen_percentage(self):
        driver = self.driver
        driver.get("https://ru.wikipedia.org")
        search_input = driver.find_element(By.ID, "searchInput")
        search_input.send_keys("Земля")
        search_input.send_keys(Keys.RETURN)
        time.sleep(2)  # ожидание загрузки страницы

        # Переход на статью
        link = driver.find_element(By.LINK_TEXT, "Земля")
        link.click()
        time.sleep(2)

        # Поиск информации о кислороде
        content = driver.page_source
        self.assertIn("20,95", content, "Не найдено содержание кислорода 20,95% в статье.")

    def test_negative_oxygen_content(self):
        driver = self.driver
        driver.get("https://ru.wikipedia.org")
        search_input = driver.find_element(By.ID, "searchInput")
        search_input.send_keys("Земля")
        search_input.send_keys(Keys.RETURN)
        time.sleep(2)

        link = driver.find_element(By.LINK_TEXT, "Земля")
        link.click()
        time.sleep(2)

        # Проверка, что содержание кислорода не равно 21%
        content = driver.page_source
        self.assertNotIn("21%", content, "В статье неожиданно найдено содержание кислорода 21%.")

if __name__ == "__main__":
    unittest.main()
