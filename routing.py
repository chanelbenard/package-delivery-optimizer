
from distance import get_distance
from datetime import timedelta

# Calculate a delivery route 
def nearest_neighbor(truck, package_table, distance_table, address_indexes):


    # Hold package 9 until its corrected address is available.
    remaining_packages = [
        package_id for package_id in truck.packages
        if package_id != 9
    ]

    # Every truck starts at the hub, location index 0.
    current_location = 0
    route = []
    total_miles = 0.0

    # Continue until all assigned packages have been selected.
    while remaining_packages:
        closest_package = None
        shortest_distance = float("inf")
        closest_location = None

        # Check the distance to every remaining package.
        for package_id in remaining_packages:
            package = package_table.lookup(package_id)
            address = package["Address"].replace("South", "S")
            location_index = address_indexes[address]

            miles = get_distance(
                distance_table,
                current_location,
                location_index
            )

            # Keep the package with the shortest distance.
            if miles < shortest_distance:
                shortest_distance = miles
                closest_package = package_id
                closest_location = location_index

        # Add the closest package to the route.
        route.append(closest_package)
        total_miles += shortest_distance

        # Move the truck's simulated location.
        current_location = closest_location

        # Remove the selected package from the remaining list.
        remaining_packages.remove(closest_package)


    # Schedule package 9 after the other deliveries.
    # Its actual destination will be resolved at 10:20 AM.
    if 9 in truck.packages:
        route.append(9)

    return route, total_miles

# Simulate deliveries and calculate actual delivery times.
def simulate_deliveries(truck, route, package_table,
                        distance_table, address_indexes):

    current_time = truck.departure_time
    current_location = 0
    total_miles = 0.0

    # Visit packages in the calculated delivery order.
    for package_id in route:
        package = package_table.lookup(package_id)

        # WGUPS receives package 9's correct address at 10:20 AM.
        if package_id == 9:
            correction_time = timedelta(hours=10, minutes=20)

            if current_time < correction_time:
                current_time = correction_time

            package["Address"] = "410 S State St"
            package["Zip"] = "84111"

        address = package["Address"].replace("South", "S")
        next_location = address_indexes[address]

        # Calculate travel distance and time at 18 mph.
        miles = get_distance(
            distance_table,
            current_location,
            next_location
        )

        travel_time = timedelta(hours=miles / 18)
        current_time += travel_time
        total_miles += miles

        # Record the package's completed delivery time.
        package["Delivery Time"] = current_time
        package["Status"] = "Delivered"

        current_location = next_location

    # Include the truck's return trip to the hub.
    return_miles = get_distance(
        distance_table,
        current_location,
        0
    )

    total_miles += return_miles
    current_time += timedelta(hours=return_miles / 18)

    # Save the completed route information.
    truck.route = route
    truck.mileage = total_miles
    truck.return_time = current_time

    return total_miles
