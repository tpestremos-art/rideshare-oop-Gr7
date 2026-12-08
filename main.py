from base_ride import Ride
from driver import DriverAccount
from passenger import PassengerAccount
from standard_ride import StandardRide
from premium_ride import PremiumRide
from dispatcher import RideDispatcher

print("\n=== PRACTICAL 1 TEST ===\n")

driver = DriverAccount("Braunt Venice", "ABC-1234")
passenger = PassengerAccount("Mairo")

try:
    driver.add_rating(10)
except ValueError as e:
    print(f"PASS - Driver rejected 10-star rating: {e}")

try:
    passenger.top_up_wallet(-30.0)
except ValueError as e:
    print(f"PASS - Passenger blocked negative top-up: {e}")

try:
    passenger.pay_for_ride(150.0)
except ValueError as e:
    print(f"PASS - Passenger blocked payment without funds: {e}")

print("\n=== PRACTICAL 2 TEST ===\n")

friday_night_queue = [
    StandardRide(3.5),
    PremiumRide(5.0, "Chocolate bar"),
    StandardRide(10.0),
    PremiumRide(12.0, "Bottled water"),
]

dispatcher = RideDispatcher()
dispatcher.process_ride_queue(friday_night_queue)