
import csv

# Load the distance table from the CSV file.
def load_distances():
    with open("distances.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        rows = list(reader)

    distance_table = []

    for row in rows[1:]:
        distances = []

        for value in row[2:]:
            if value.strip() == "":
                distances.append(None)
            else:
                distances.append(float(value))

        distance_table.append(distances)

    return distance_table


# Return the distance between two location indexes.
def get_distance(distance_table, location_a, location_b):
    distance = distance_table[location_a][location_b]

    # The table stores only one half of the distance matrix.
    if distance is None:
        distance = distance_table[location_b][location_a]

    return distance



# Match package addresses to indexes in the distance table.
def load_address_indexes():
    with open("distances.csv", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        rows = list(reader)

    address_indexes = {}

    for index, row in enumerate(rows[1:]):
        address = row[1].split("\n")[0].strip()
        address = address.replace("South", "S")
        address_indexes[address] = index

    return address_indexes

