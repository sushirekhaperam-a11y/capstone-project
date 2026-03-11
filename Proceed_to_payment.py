from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
class PaymentPage:
    payment = (By.XPATH,"//button[@id='proceedPaymentBtn']")
    def __init__(self,driver):
        self.driver = driver
        self.wait = WebDriverWait(driver,10)
    def click_proceed_payment(self):
        try:
            self.driver.find_element(*self.payment).click()
            print(" Proceed Payment button clicked successfully")
        except NoSuchElementException:
            print(" Proceed Payment button not found")

        except TimeoutException:
            print(" Payment button took too long to appear")



