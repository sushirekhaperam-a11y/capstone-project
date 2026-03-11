import os

import pytest

from Pages.Booking_page import BookingPage
from Pages.Invoice_Page import InvoicePage
from Pages.Person_information import DetailsPage
from Pages.Proceed_to_payment import PaymentPage
from Pages.flights_page import FlightsPage
import time

from utilities.excel_util import get_excel_data1
from utilities.logger import get_logger

logger = get_logger()
testdata = get_excel_data1("C://Users//Sushi//PycharmProjects//Selenium_Python_Capstone//testdata//New XLSX Worksheet.xlsx","Sheet1")
class TestWebsite:
    @pytest.mark.parametrize("title,first_name,last_name,email,country_code,phone_number,nationality,day,month,year,passport_number,title1,firstname,lastname,nationality1,date,month1,year1,passportnumber",testdata)
    def test_flight_search(self,driver,title,first_name,last_name,email,country_code,phone_number,nationality,day,month,year,passport_number,title1,firstname,lastname,nationality1,date,month1,year1,passportnumber):
        logger.info("Enter the flight details")
        flights = FlightsPage(driver)
        flights.enter_departure_city()
        flights.enter_arrival_city()
        flights.select_departure_date()
        flights.select_round_trip()
        flights.add_one_more_adult()
        flights.select_return_date()
        flights.click_search()
        assert "flight" in driver.current_url.lower(),"Flight results page not loaded"
        # Book now the ticket
        logger.info("Booking the ticket")
        bp = BookingPage(driver)
        logger.info("Apply the filters")
        bp.apply_stop_filters()
        bp.apply_departure_time_filters()
        logger.info("Sort the duration of the flight")
        bp.sort_by_duration()
        bp.click_on_booking()
        assert "booking" in driver.current_url.lower(), "Booking page did not open"
        # enter the details
        logger.info("enter the first or lead passenger  details")
        pd = DetailsPage(driver)
        pd.enter_title(title)
        pd.enter_first_name(first_name)
        pd.enter_last_name(last_name)
        pd.enter_email(email)
        pd.enter_country_code(country_code)
        pd.enter_phone_number(phone_number)
        pd.enter_nationality(nationality)
        pd.enter_day(day)
        pd.enter_month(month)
        pd.enter_year(year)
        pd.enter_passport_number(passport_number)
        logger.info("enter the second passenger details")
        pd.enter_title1(title1)
        pd.enter_firstname(firstname)
        pd.enter_lastname(lastname)
        pd.enter_nationality1(nationality1)
        pd.enter_date(date)
        pd.enter_month1(month1)
        pd.enter_year1(year1)
        pd.enter_passportnumber(passportnumber)
        logger.info("Click on the payment type")
        pd.click_on_payment()
        pd.click_on_terms()
        pd.click_on_confirm()
        # download the file
        logger.info("Download the reciept of the flight")
        ip = InvoicePage(driver)
        ip.click_download_file()
        assert ip.verify_file_downloaded(), "Invoice file was not downloaded"
        logger.info("Click on the payment button")
        ip.click_make_payment()
        time.sleep(3)
        driver.close()
