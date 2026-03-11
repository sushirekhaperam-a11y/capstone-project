import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BookingPage:

    Book_now = (By.XPATH, "//div[@class='grid grid-cols-12 gap-4']//div[1]//div[1]//div[1]//div[2]//div[1]//div[4]//button[1]//span[2]")
    # Outbound Stops
    outbound_direct = (By.XPATH, "(//span[normalize-space()='Direct'])[1]")
    outbound_one_stop = (By.XPATH, "(//span[normalize-space()='1 Stop'])[1]")

    # Return Stops
    return_direct = (By.XPATH, "(//span[normalize-space()='Direct'])[2]")
    return_one_stop = (By.XPATH, "(//span[normalize-space()='1 Stop'])[2]")
    # Outbound Departure
    outbound_afternoon = (By.XPATH, "(//div[@class='text-xs text-gray-500'][contains(text(),'12:00 – 18:00')])[1]")
    outbound_evening = (By.XPATH, "(//div[@class='text-xs text-gray-500'][contains(text(),'18:00 – 24:00')])[1]")

    # Return Departure
    return_early_morning = (By.XPATH, "(//div[@class='text-xs text-gray-500'][contains(text(),'00:00 – 06:00')])[2]")
    return_morning = (By.XPATH, "(//div[@class='text-xs text-gray-500'][contains(text(),'06:00 – 12:00')])[2]")
    return_afternoon = (By.XPATH,
                        "(//div[@class='text-xs font-semibold text-gray-900 dark:text-gray-100'][normalize-space()='Afternoon'])[2]")
    sort_dropdown = (By.XPATH, "//select[@x-model='sortBy']")
    flights_loaded = (By.XPATH, "//button[contains(.,'Book Now')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def apply_stop_filters(self):
        # wait until flights are loaded
       try:
           self.wait.until(
               EC.presence_of_all_elements_located(self.flights_loaded)
           )

           # OUTBOUND DIRECT
           outbound_direct = self.driver.find_element(*self.outbound_direct)
           outbound_direct.click()

           # OUTBOUND 1 STOP
           outbound_one = self.driver.find_element(*self.outbound_one_stop)
           outbound_one.click()

           # RETURN DIRECT
           return_direct = self.driver.find_element(*self.return_direct)
           return_direct.click()

           # RETURN 1 STOP
           return_one = self.driver.find_element(*self.return_one_stop)
           return_one.click()

           # wait for flights to reload
           self.wait.until(
               EC.presence_of_all_elements_located(self.flights_loaded)
           )

           # -------- SCROLL DOWN --------
           self.driver.execute_script("window.scrollBy(0,600)")
           time.sleep(2)
       except Exception as e:
           print("Error while applying stop filter:",e)

    def apply_departure_time_filters(self):
        # wait until filters load
        try:
            self.wait.until(
                EC.presence_of_element_located(self.outbound_afternoon)
            )

            # Outbound Afternoon
            outbound_afternoon = self.driver.find_element(*self.outbound_afternoon)
            outbound_afternoon.click()

            # Outbound Evening
            outbound_evening = self.driver.find_element(*self.outbound_evening)
            outbound_evening.click()

            # Return Early Morning
            return_early = self.driver.find_element(*self.return_early_morning)
            return_early.click()

            # Return Morning
            return_morning = self.driver.find_element(*self.return_morning)
            return_morning.click()

            # Return Afternoon
            return_afternoon = self.driver.find_element(*self.return_afternoon)
            return_afternoon.click()

            # wait for flights to reload
            self.wait.until(
                EC.presence_of_all_elements_located(self.flights_loaded)
            )
            time.sleep(2)
        except Exception as e:
            print("Error while applying departure time filters")

    def sort_by_duration(self):
        # scroll up to view Sort By dropdown
        try:
            self.driver.execute_script("window.scrollTo(0,0);")

            dropdown = self.wait.until(
                EC.element_to_be_clickable(self.sort_dropdown)
            )
            time.sleep(2)
        except Exception as e:
            print("Error while applying sort by duration filter",e)
    def click_on_booking(self):
        try:
            book_button = self.wait.until(
                EC.element_to_be_clickable(self.Book_now)
            )
            book_button.click()
            time.sleep(2)
        except Exception as e:
            print("Error while applying booking filter",e)