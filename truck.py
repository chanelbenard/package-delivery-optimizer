
# Represents a WGUPS delivery truck.
class Truck:
    def __init__(self, truck_id, departure_time):
        self.truck_id = truck_id
        self.departure_time = departure_time

        # Each truck can carry up to 16 packages.
        self.capacity = 16
        self.packages = []

        # Trucks start at the WGUPS hub.
        self.current_location = 0

        # Track total miles traveled.
        self.mileage = 0.0

        # Store the completed delivery route.
        self.route = []

    # Load a package onto the truck without exceeding capacity.
    def load_package(self, package_id):
        if len(self.packages) >= self.capacity:
            print("Truck", self.truck_id, "is full!")
            return

        if package_id in self.packages:
            print("Package", package_id, "is already loaded.")
            return

        self.packages.append(package_id)
