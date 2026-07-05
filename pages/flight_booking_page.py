from playwright.sync_api import Page, expect

from modules.ai_agent.screenshot_manager import ScreenshotManager


class FlightBookingPage:

    def __init__(self, page: Page):

        self.page = page

        self.screenshot = ScreenshotManager()

        # ----------------------------
        # Locators
        # ----------------------------

        # Origin
        self.origin_dropdown = page.locator(
            "#ctl00_mainContent_ddl_originStation1_CTXT"
        )

        self.origin_list = page.locator(
            "#glsctl00_mainContent_ddl_originStation1_CTNR"
        )

        # Destination
        self.destination_dropdown = page.locator(
            "#ctl00_mainContent_ddl_destinationStation1_CTXT"
        )

        self.destination_list = page.locator(
            "#glsctl00_mainContent_ddl_destinationStation1_CTNR"
        )

        # Passengers
        self.passenger_dropdown = page.get_by_text(
            "1 Adult"
        )

        self.increase_adult = page.locator(
            "#hrefIncAdt"
        )

        self.increase_child = page.locator(
            "#hrefIncChd"
        )

        self.increase_infant = page.locator(
            "#hrefIncInf"
        )

        self.done_button = page.get_by_role(
            "button",
            name="Done"
        )

        # Search

        self.search_button = page.locator(
    "#ctl00_mainContent_btn_FindFlights"
)

    # ----------------------------------------------------
    # Business Methods
    # ----------------------------------------------------

    def open(self, url):

        self.page.goto(url)

        self.page.wait_for_timeout(3000)

        self.screenshot.capture(
            self.page,
            "01_Homepage"
        )

    def select_origin(self, city):

        self.origin_dropdown.click()

        self.origin_list.get_by_role(
            "link",
            name=city
        ).click()

        self.screenshot.capture(
            self.page,
            "02_Origin_Selected"
        )

    def select_destination(self, city):

        self.destination_dropdown.click()

        self.destination_list.get_by_role(
            "link",
            name=city
        ).click()

        self.screenshot.capture(
            self.page,
            "03_Destination_Selected"
        )

    def select_departure_date(self, day):

        self.page.get_by_role(
            "link",
            name=str(day)
        ).first.click()

        self.screenshot.capture(
            self.page,
            "04_Departure_Date"
        )

    def select_passengers(
        self,
        adults=1,
        children=0,
        infants=0,
    ):

        self.passenger_dropdown.click()

        for _ in range(adults - 1):

            self.increase_adult.click()

        for _ in range(children):

            self.increase_child.click()

        for _ in range(infants):

            self.increase_infant.click()

        self.done_button.click()

        self.screenshot.capture(
            self.page,
            "05_Passengers_Selected"
        )

    def search_flights(self):

     self.search_button.click()

     self.screenshot.capture(
        self.page,
        "06_Search_Clicked"
    )
    def verify_search_results_page(self):

        expect(self.page).to_have_url(
            "https://rahulshettyacademy.com/dropdownsPractise/#search.aspx?mode=search"
        )

        self.screenshot.capture(
            self.page,
            "07_Search_Results"
        )