
from datetime import timedelta


# Find a package's status at a requested time.
def get_package_status(package, check_time, departure_time):
    delivery_time = package["Delivery Time"]

    if delivery_time is not None and check_time >= delivery_time:
        return "Delivered"

    if check_time >= departure_time:
        return "En route"

    return "At hub"



# Display complete package information at a requested time.
def display_package_status(package, check_time, departure_time):
    status = get_package_status(
        package, check_time, departure_time
    )

    # Package 9's address is corrected at 10:20 AM.
    address = package["Address"]
    zip_code = package["Zip"]

    if (package["Package ID"] == "9"
            and check_time < timedelta(hours=10, minutes=20)):
        address = "300 State St"
        zip_code = "84103"

    print("\n------------------------------")
    print("Package ID:", package["Package ID"])
    print("Address:", address)
    print("City:", package["City"])
    print("State:", package["State"])
    print("ZIP:", zip_code)
    print("Deadline:", package["Delivery Deadline"])
    print("Weight:", package["Weight"])
    print("Status:", status)

    if status == "Delivered":
        print("Delivered at:", package["Delivery Time"])
