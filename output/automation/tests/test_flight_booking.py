from operator import ge

import pytest
from playwright.sync_api import Page, expect
from pytest_playwright.pytest_playwright import page

# --- Configuration ---
BASE_URL = "https://rahulshettyacademy.com/dropdownsPractise/"


# --- Test Cases ---
def test_happy_path_end_to_end_flight_booking(page: Page):
    """
    Tests the happy-path end-to-end flight booking flow.
    """

    # 1. Open MakeMyTrip
    page.goto(BASE_URL)
    
    page.wait_for_timeout(5000)

    print("Step 1: Site opened successfully.")

    # Step 2: Search Flight

    # Origin
    page.locator("#ctl00_mainContent_ddl_originStation1_CTXT").click()
    page.locator("#glsctl00_mainContent_ddl_originStation1_CTNR").get_by_role(
    "link",
    name="Bengaluru (BLR)"
    ).click()

    # Open Destination dropdown
    page.locator("#ctl00_mainContent_ddl_destinationStation1_CTXT").click()

     # Destination
    page.locator("#glsctl00_mainContent_ddl_destinationStation1_CTNR").get_by_role(
    "link",
    name="Goa (GOI)"
     ).click()

    page.get_by_role("link", name="10").first.click()

    print("Step 2: Flight search details entered.")

    # Step 3: Select Passengers

    page.get_by_text("1 Adult").click()

    page.locator("#hrefIncAdt").click()

    page.locator("#hrefIncChd").click()

    page.locator("#hrefIncInf").click()

    page.get_by_role("button", name="Done").click()

    print("Step 3: Passenger details selected.")

    # Step 4: Search Flights

    page.get_by_role("button", name="Search").click()

    print("Step 4: Search button clicked.")

    # Assertion for search results displayed
    # Verify search was successful
    expect(page).to_have_url(
    "https://rahulshettyacademy.com/dropdownsPractise/#search.aspx?mode=search"
     )

    print("Step 5: Search results page displayed successfully.")
    print("End-to-end flight booking completed successfully!")