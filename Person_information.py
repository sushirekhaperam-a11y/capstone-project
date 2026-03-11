
import time
from logging import exception

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DetailsPage:

    guest_details = (By.XPATH,"//h3[normalize-space()='Guest Details']")
    title = (By.XPATH,"//select[@x-model='primary_guest.title']")
    first_name = (By.XPATH,"//input[@placeholder='Enter First Name']")
    last_name = (By.XPATH,"//input[@placeholder='Enter Last Name']")
    email = (By.XPATH,"//input[@x-model='primary_guest.email']")
    country_code = (By.XPATH,"//select[@x-model='primary_guest.country_code']")
    phone_number = (By.XPATH,"//input[@placeholder='Enter Phone Number']")
    nationality = (By.XPATH,"//div[@class='mb-4']//select[@class='select']")
    day =(By.XPATH,"(//select[@class='select'])[5]")
    month = (By.XPATH,"(//select[@class='select'])[6]")
    year = (By.XPATH,"(//select[@class='select'])[7]")
    passport_number = (By.XPATH,"//input[@placeholder='6 - 15 Numbers']")
    title1 = (By.XPATH,"//div[@class='space-y-4']//div[@class='grid grid-cols-1 md:grid-cols-3 gap-4']//div//select[@class='select']")
    firstname = (By.XPATH,"//input[@placeholder='First Name']")
    lastname = (By.XPATH,"//input[@placeholder='Last Name']")
    nationality1 = (By.XPATH,"(//select[@class='select'])[9]")
    date = (By.XPATH,"(//select[@class='select'])[10]")
    month1= (By.XPATH,"(//select[@class='select'])[11]")
    year1 = (By.XPATH,"(//select[@class='select'])[12]")
    passportnumber = (By.XPATH,"//div[@class='grid grid-cols-1 md:grid-cols-5 gap-3']//input[@placeholder='6 - 15 Numbers']")
    payment_method = (By.XPATH,"//div[normalize-space()='Digital Wallet']")
    terms_and_conditions = (By.XPATH, "//div[@class='checkbox-item']//div[@class='checkbox-custom']")
    confirm_booking = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def click_on_guest(self):
        self.driver.find_element(*self.guest_details).click()

    def enter_title(self, title):
        try:
            element = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(self.title)
            )
            select = Select(element)
            select.select_by_visible_text(title)
            time.sleep(2)
        except Exception as e :
            print("Error while entering title:",e)
    def enter_first_name(self,first_name):
        try:
            self.driver.find_element(*self.first_name).send_keys(first_name)
            time.sleep(2)
        except Exception as e:
            print("Error while entering first_name:",e)
    def enter_last_name(self,last_name):
       try:
           self.driver.find_element(*self.last_name).send_keys(last_name)
           time.sleep(2)
       except Exception as e:
           print("Error while entering last _name:",e)
    def enter_email(self,email):
       try:
           self.driver.find_element(*self.email).send_keys(email)
           time.sleep(2)
       except Exception as e:
           print("Error while entering email:",e)
    def enter_country_code(self,country_code):
        try:
            Select(self.driver.find_element(*self.country_code)).select_by_visible_text(country_code)
            time.sleep(2)
        except Exception as e:
            print("Error while entering country code:",e)
    def enter_phone_number(self,phone_number):
        try:
            self.driver.find_element(*self.phone_number).send_keys(phone_number)
            time.sleep(2)
        except Exception as e:
            print("Error while entering phone number:",e)
    def enter_nationality(self,nationality):
       try:
           Select(self.driver.find_element(*self.nationality)).select_by_visible_text(nationality)
           time.sleep(2)
       except Exception as e:
           print("Error while entering nationality:",e)
    def enter_day(self,day):
        try:
            day = str(day).zfill(2)
            Select(self.driver.find_element(*self.day)).select_by_visible_text(str(day))
            time.sleep(2)
        except Exception as e:
            print("Error While entering day:",e)
    def enter_month(self,month):
        try:
            if hasattr(month, "strftime"):
                month = month.strftime("%d %b")
            Select(self.driver.find_element(*self.month)).select_by_visible_text(month)
            time.sleep(2)
        except Exception as e:
            print("Error while entering month:",e)
    def enter_year(self,year):
       try:
           Select(self.driver.find_element(*self.year)).select_by_visible_text(str(year))
           time.sleep(2)
       except Exception as e:
           print("Error while entering year:",e)
    def enter_passport_number(self,passport_number):
        try:
            self.driver.find_element(*self.passport_number).send_keys(passport_number)
            time.sleep(2)
        except Exception as e:
            print("Error while entering passport number:",e)
    def enter_title1(self,title1):
        try:
            self.driver.find_element(*self.title1).send_keys(title1)
            time.sleep(2)
        except Exception as e:
            print("Error while entering title1:",e)
    def enter_firstname(self,firstname):
        try:
            self.driver.find_element(*self.firstname).send_keys(firstname)
            time.sleep(2)
        except Exception as e:
            print("Error while entering firstname:",e)
    def enter_lastname(self,lastname):
       try:
           self.driver.find_element(*self.lastname).send_keys(lastname)
           time.sleep(2)
       except Exception as e:
           print("Error while entering lastname:", e)
    def enter_nationality1(self,nationality1):
       try:
           Select(self.driver.find_element(*self.nationality1)).select_by_visible_text(nationality1)
           time.sleep(2)
       except Exception as e:
           print("Error while entering nationality1:", e)
    def enter_date(self,date):
       try:
           date = str(date).zfill(2)
           Select(self.driver.find_element(*self.date)).select_by_visible_text(str(date))
           time.sleep(2)
       except Exception as e:
           print("Error while entering date:", e)
    def enter_month1(self,month1):
        try:
            if hasattr(month1, "strftime"):
                month1 = month1.strftime("%d %b")
            Select(self.driver.find_element(*self.month1)).select_by_visible_text(month1)
            time.sleep(2)
        except Exception as e:
            print("Error while entering month1:", e)
    def enter_year1(self,year1):
        try:
            Select(self.driver.find_element(*self.year1)).select_by_visible_text(str(year1))
            time.sleep(2)
        except Exception as e:
            print("Error while entering year1:", e)
    def enter_passportnumber(self,passportnumber):
        try:
            self.driver.find_element(*self.passportnumber).send_keys(passportnumber)
            time.sleep(2)
        except Exception as e:
            print("Error while entering passportnumber:", e)

    def click_on_payment(self):
        try:
            payment = self.wait.until(
                EC.presence_of_element_located(self.payment_method)
            )
            self.driver.execute_script("arguments[0].scrollIntoView();", payment)
            self.wait.until(
                EC.element_to_be_clickable(self.payment_method)
            ).click()
            time.sleep(2)
        except Exception as e:
            print("Error while clicking payment option", e)

    def click_on_terms(self):
        try:
            terms = self.wait.until(
                EC.presence_of_element_located(self.terms_and_conditions)
            )
            self.driver.execute_script("arguments[0].scrollIntoView();", terms)
            self.wait.until(
                EC.element_to_be_clickable(self.terms_and_conditions)
            ).click()
            time.sleep(2)
        except Exception as e:
            print("Error while clicking on terms and conditions:",e)

    def click_on_confirm(self):
       try:
           confirm = self.wait.until(
               EC.presence_of_element_located(self.confirm_booking)
           )
           self.driver.execute_script("arguments[0].scrollIntoView();", confirm)
           self.wait.until(
               EC.element_to_be_clickable(self.confirm_booking)
           ).click()
           time.sleep(2)
       except Exception as e:
           print("Error while clicking on confirm option:",e)

