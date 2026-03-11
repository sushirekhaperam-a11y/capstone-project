from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class FlightsPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)
        # wait for page loader to disappear
        self.wait.until(
            EC.invisibility_of_element_located((By.ID, "page-loader"))
        )

    # ---------- LOCATORS ----------

    departure_input = (By.XPATH, "//input[@placeholder='Departure City or Airport']")
    arrival_input = (By.XPATH, "//input[@id='arrival_airport_input']")

    hyd_option = (By.XPATH, "//div[normalize-space()='Hyderabad, Telangana, India']")
    blr_option = (By.XPATH, "//span[contains(text(),'BLR')]")

    dep_date = (By.XPATH, "//td/div[text()='11']")
    ret_date = (By.XPATH, "(//div[contains(text(),'16')])[2]")

    flight_type = (By.XPATH, "/html/body/section/div[2]/div/div/form/div[3]/div[1]/div/div/div/span[2]")
    round_trip = (By.XPATH, "//span[@x-text='type.name'][normalize-space()='Round Trip']")

    passenger = (By.XPATH, "/html/body/section/div[2]/div/div/form/div[3]/div[2]/div[1]/div[1]")
    add_adult = (By.XPATH, "//body[1]/section[1]/div[2]/div[1]/div[1]/form[1]/div[3]/div[2]/div[1]/div[2]/div[1]/div[2]/button[2]/span[1]")

    return_input = (By.XPATH, "//input[@placeholder='Return Date']")

    search_button = (By.XPATH, "//button[contains(.,'Search Flights')]")
    # Flight results locator
    flights_loaded = (By.XPATH, "//button[contains(.,'Book Now')]")
    # ---------- METHODS ----------

    def enter_departure_city(self):
        try:
            field = self.wait.until(EC.element_to_be_clickable(self.departure_input))
            field.click()
            field.send_keys("Hyd")

            option = self.wait.until(EC.element_to_be_clickable(self.hyd_option))
            option.click()
        except Exception as e:
            print("error while entering departure city:",e)

    def enter_arrival_city(self):

        try:
            field = self.wait.until(EC.element_to_be_clickable(self.arrival_input))
            field.click()
            field.send_keys("Blr")

            option = self.wait.until(EC.element_to_be_clickable(self.blr_option))
            option.click()
        except Exception as e:
            print("error while entering arrival city:",e)


    def select_departure_date(self):

        try:
            date = self.wait.until(EC.element_to_be_clickable(self.dep_date))

            self.driver.execute_script(
                "arguments[0].scrollIntoView(true);", date
            )

            self.driver.execute_script(
                "arguments[0].click();", date
            )

            # close calendar
            self.driver.find_element(By.TAG_NAME, "body").click()
        except Exception as e:
            print("error while entering departure date:",e)


    def select_round_trip(self):

        try:
            dropdown = self.wait.until(
                EC.element_to_be_clickable(self.flight_type)
            )

            dropdown.click()

            option = self.wait.until(
                EC.visibility_of_element_located(self.round_trip)
            )

            self.driver.execute_script(
                "arguments[0].click();", option
            )
        except Exception as e:
            print("error while selecting round trip:",e)


    def add_one_more_adult(self):
        try:
            passenger = self.wait.until(
                EC.element_to_be_clickable(self.passenger)
            )

            passenger.click()

            add_btn = self.wait.until(
                EC.visibility_of_element_located(self.add_adult)
            )

            self.driver.execute_script(
                "arguments[0].click();", add_btn
            )

            # close passenger popup
            self.driver.find_element(By.TAG_NAME, "body").click()
        except Exception as e:
            print("error while selecting passengers:",e)


    def select_return_date(self):
        # open return date picker
        try:
            field = self.wait.until(
                EC.element_to_be_clickable(self.return_input)
            )
            field.click()

            # wait for return date 16
            date = self.wait.until(
                EC.element_to_be_clickable(self.ret_date)
            )

            # scroll to element
            self.driver.execute_script(
                "arguments[0].scrollIntoView(true);", date
            )

            # click using JS to avoid overlay issues
            self.driver.execute_script(
                "arguments[0].click();", date
            )
        except Exception as e:
            print("error while selecting return date:",e)

    def click_search(self):

       try:
           button = self.wait.until(
               EC.element_to_be_clickable(self.search_button)
           )

           button.click()
           # WAIT UNTIL FLIGHTS LOAD
           self.wait.until(
               EC.presence_of_all_elements_located(self.flights_loaded)
           )
       except Exception as e:
           print("error while clicking search:",e)