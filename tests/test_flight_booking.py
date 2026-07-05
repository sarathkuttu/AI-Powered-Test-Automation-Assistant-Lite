from pages.flight_booking_page import FlightBookingPage


BASE_URL = "https://rahulshettyacademy.com/dropdownsPractise/"


def test_happy_path_end_to_end_flight_booking(page):
    """
    Happy Path - Flight Booking
    """

    flight = FlightBookingPage(page)

    print("\n========== Flight Booking Test Started ==========\n")

    # Step 1 - Open Website
    flight.open(BASE_URL)
    print("[PASS] Step 1 : Site opened successfully.")

    # Step 2 - Select Origin
    flight.select_origin("Bengaluru (BLR)")
    print("[PASS] Step 2 : Origin selected.")

    # Step 3 - Select Destination
    flight.select_destination("Goa (GOI)")
    print("[PASS] Step 3 : Destination selected.")

    # Step 4 - Select Departure Date
    flight.select_departure_date(10)
    print("[PASS] Step 4 : Departure date selected.")

    # Step 5 - Select Passengers
    flight.select_passengers(
        adults=2,
        children=1,
        infants=1
    )
    print("[PASS] Step 5 : Passenger details selected.")

    # Step 6 - Search Flights
    flight.search_flights()
    print("[PASS] Step 6 : Search button clicked.")

    # Step 7 - Verify Search Results
    flight.verify_search_results_page()
    print("[PASS] Step 7 : Search results verified successfully.")

    print("\n========== Flight Booking Test Completed ==========\n")