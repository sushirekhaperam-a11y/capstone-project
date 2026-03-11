import os
import time

from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


DOWNLOAD_DIR = "C:\\Users\\Sushi\\Downloads"


class InvoicePage:

    download_button = (By.XPATH, "//span[normalize-space()='download']")
    make_payment = (By.XPATH,"//button[@id='makePaymentBtn']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30)

    def click_download_file(self):
        try:
            # Wait until download button is clickable
            download_btn = self.wait.until(
                EC.element_to_be_clickable(self.download_button)
            )

            # Scroll to element
            self.driver.execute_script("arguments[0].scrollIntoView(true);", download_btn)
            time.sleep(1)

            # Click using JavaScript (avoids click intercepted error)
            self.driver.execute_script("arguments[0].click();", download_btn)

            print("Download button clicked")

        except TimeoutException:
            print(" Download button not clickable")
    def verify_file_downloaded(self, filename="flight_invoice", timeout=30):

        for i in range(timeout):

            files = os.listdir(DOWNLOAD_DIR)

            if any(filename in file for file in files):
                print("File downloaded successfully")
                return True

            time.sleep(3)

        raise AssertionError("Invoice file was not downloaded")
    def click_make_payment(self):
        try:
            payment_btn = self.wait.until(
                EC.element_to_be_clickable(self.make_payment)
            )

            # scroll to button
            self.driver.execute_script("arguments[0].scrollIntoView(true);", payment_btn)
            time.sleep(1)
        except Exception as e:
            print("Error clicking Make Payment button:", e)





