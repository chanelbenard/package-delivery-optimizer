
import csv
from hash_table import HashTable
from distance import load_distances, get_distance, load_address_indexes
from truck import Truck
from datetime import timedelta
from routing import nearest_neighbor, simulate_deliveries
from datetime import datetime
from status import display_package_status


# Create hash table for WGUPS packages
package_table = HashTable()

# Read package records from the CSV file
with open("packages.csv", newline="", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    # Insert each package into the hash table using its unique ID
    for row in reader:
        package_id = int(row["Package ID"])

        #  package status before delivery
        row["Status"] = "At hub"
        row["Delivery Time"] = None

        package_table.insert(package_id, row)

# Test that packages can be retrieved by their IDs
print("Package 1:", package_table.lookup(1))
print("Package 40:", package_table.lookup(40))


# Load the distance matrix and test both travel directions.
distance_table = load_distances()

print("Hub to Peace Gardens:",
      get_distance(distance_table, 0, 1))

print("Peace Gardens to Hub:",
      get_distance(distance_table, 1, 0))


# Connect package addresses to distance table locations.
address_indexes = load_address_indexes()

package = package_table.lookup(1)
address = package["Address"].replace("South", "S")

location_index = address_indexes[address]

print("Package 1 address:", package["Address"])
print("Package 1 location index:", location_index)

# Calculates distance from the hub to package 1.
miles = get_distance(distance_table, 0, location_index)
print("Hub to Package 1:", miles, "miles")


# Creates 3 WGUPS trucks with planned departure times.
truck1 = Truck(1, timedelta(hours=8))
truck2 = Truck(2, timedelta(hours=9, minutes=5))
# Truck 3 departs after Truck 1 returns to the hub.
truck3 = Truck(3, timedelta(hours=9, minutes=55))

# Verify that the trucks were created.
for truck in [truck1, truck2, truck3]:
    print("Truck:", truck.truck_id)
    print("Departure:", truck.departure_time)
    print("Capacity:", truck.capacity)
    print("Mileage:", truck.mileage)
    print()





#  truck assignments
# These will be tested against deadlines and mileage.

truck1_ids = [
    1, 4, 13, 14, 15, 16, 19,
    20, 21, 24, 31, 34, 39, 40
]

truck2_ids = [
    2, 3, 6, 7, 10, 11, 12, 17,
    18, 23, 25, 26, 28, 32, 36, 38
]

truck3_ids = [
    5, 8, 9, 22, 27,
    29, 30, 33, 35, 37
]

# Load the assigned packages onto each truck.
for package_id in truck1_ids:
    truck1.load_package(package_id)

for package_id in truck2_ids:
    truck2.load_package(package_id)

for package_id in truck3_ids:
    truck3.load_package(package_id)

# Verify capacity and package assignments.
all_loaded = (
    truck1.packages +
    truck2.packages +
    truck3.packages
)

for truck in [truck1, truck2, truck3]:
    print(f"Truck {truck.truck_id}: {len(truck.packages)} packages")

print("Total loaded:", len(all_loaded))
print("Unique package IDs:", len(set(all_loaded)))
print("All 40 accounted for:",
      set(all_loaded) == set(range(1, 41)))


# Test nearest-neighbor routing for truck 1.
route, miles = nearest_neighbor(
    truck1,
    package_table,
    distance_table,
    address_indexes
)

print("Truck 1 delivery order:", route)
print("Truck 1 route mileage:", round(miles, 2))


# Simulate Truck 1's deliveries and return to the hub.
total_miles = simulate_deliveries(
    truck1,
    route,
    package_table,
    distance_table,
    address_indexes
)

# Display delivery times for all packages on Truck 1.
for package_id in truck1.route:
    package = package_table.lookup(package_id)

    print(
        f"Package {package_id}: "
        f"Delivered at {package['Delivery Time']}"
    )

print("Truck 1 total mileage:", round(total_miles, 2))
print("Truck 1 return time:", truck1.return_time)


# Simulate deliveries for Trucks 2 and 3.
for truck in [truck2, truck3]:
    route, miles = nearest_neighbor(
        truck,
        package_table,
        distance_table,
        address_indexes
    )

    total_miles = simulate_deliveries(
        truck,
        route,
        package_table,
        distance_table,
        address_indexes
    )

    print(f"\nTruck {truck.truck_id} results:")
    print("Delivery order:", truck.route)
    print("Total mileage:", round(total_miles, 2))
    print("Return time:", truck.return_time)

# Calculate total mileage across all three trucks.
combined_mileage = (
    truck1.mileage +
    truck2.mileage +
    truck3.mileage
)

print("\nCombined WGUPS mileage:", round(combined_mileage, 2))
print("Under 140 miles:", combined_mileage < 140)


# Check whether each package meets its delivery deadline.
print("\n--- DELIVERY DEADLINE CHECK ---")

late_packages = []

for package_id in range(1, 41):
    package = package_table.lookup(package_id)

    deadline = package["Delivery Deadline"]
    delivered_at = package["Delivery Time"]

    # EOD packages do not have a specific morning deadline.
    if deadline == "EOD":
        continue

    # Convert the deadline into a time duration.
    deadline_time = datetime.strptime(
        deadline, "%I:%M %p"
    )

    deadline_minutes = (
        deadline_time.hour * 60
        + deadline_time.minute
    )

    delivered_minutes = delivered_at.total_seconds() / 60

    if delivered_minutes > deadline_minutes:
        late_packages.append(package_id)
        print(
            f"Package {package_id} is LATE! "
            f"Deadline: {deadline}, "
            f"Delivered: {delivered_at}"
        )

if not late_packages:
    print("All time-sensitive packages delivered on time!")
else:
    print("Late package IDs:", late_packages)


# Check the simulated delivery time for package 9.
package9 = package_table.lookup(9)

print("\n--- PACKAGE 9 CHECK ---")
print("Address:", package9["Address"])
print("Delivery time:", package9["Delivery Time"])


# Find the departure time of the truck carrying a package.
def find_departure_time(package_id):
    for truck in [truck1, truck2, truck3]:
        if package_id in truck.packages:
            return truck.departure_time

    return None


# Convert user input such as 9:30 AM into a timedelta.
def parse_time(time_text):
    parsed = datetime.strptime(time_text, "%I:%M %p")

    return timedelta(
        hours=parsed.hour,
        minutes=parsed.minute
    )


# Validate important WGUPS package loading restrictions.
def validate_truck_assignments():
    print("\n--- PACKAGE RESTRICTION CHECK ---")

    trucks = [truck1, truck2, truck3]

    # Packages required to be on Truck 2.
    truck2_only = [3, 18, 36, 38]

    for package_id in truck2_only:
        if package_id not in truck2.packages:
            print(f"ERROR: Package {package_id} must be on Truck 2")

    # Packages that must travel together.
    grouped_packages = [13, 14, 15, 16, 19, 20]

    for truck in trucks:
        assigned = [
            package_id for package_id in grouped_packages
            if package_id in truck.packages
        ]

        if assigned and len(assigned) != len(grouped_packages):
            print("ERROR: Grouped packages are split across trucks")

    # Packages delayed until 9:05 AM.
    delayed_packages = [6, 25, 28, 32]

    for truck in trucks:
        for package_id in delayed_packages:
            if package_id in truck.packages:
                if truck.departure_time < timedelta(hours=9, minutes=5):
                    print(
                        f"ERROR: Package {package_id} "
                        f"departed before 9:05 AM"
                    )

    print("Restriction check finished.")


validate_truck_assignments()

# Interactive menu for checking package delivery info.
def main_menu():
    while True:
        print("\n===== WGUPS DELIVERY SYSTEM =====")
        print("1. Check one package")
        print("2. Check all packages")
        print("3. View total mileage")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            try:
                package_id = int(input("Enter package ID (1-40): "))
                check_time = parse_time(
                    input("Enter time (example 9:30 AM): ").strip()
                )

                package = package_table.lookup(package_id)

                if package is None:
                    print("Package not found.")
                else:
                    departure = find_departure_time(package_id)
                    display_package_status(
                        package, check_time, departure
                    )

            except ValueError:
                print("Invalid package ID or time format.")

        elif choice == "2":
            try:
                check_time = parse_time(
                    input("Enter time (example 10:00 AM): ").strip()
                )
                print(f"\n--- ALL PACKAGE STATUSES AT {check_time} ---")

                for package_id in range(1, 41):
                    package = package_table.lookup(package_id)
                    departure = find_departure_time(package_id)

                    display_package_status(
                        package, check_time, departure
                    )

            except ValueError:
                print("Invalid time. Example: 9:30 AM")

        elif choice == "3":
            total = truck1.mileage + truck2.mileage + truck3.mileage
            print(f"\nTotal WGUPS mileage: {total:.1f} miles")

        elif choice == "4":
            print("Exiting WGUPS Delivery System.")
            break

        else:
            print("Invalid choice. Please enter 1, 2, 3, or 4.")


# Start the menu after all delivery calculations are complete.
main_menu()
