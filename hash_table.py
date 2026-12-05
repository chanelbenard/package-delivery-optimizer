
#  hash table using separate chaining for collision handling
class HashTable:
    def __init__(self):
        # Create 10 empty buckets to store package records
        self.table = [[] for _ in range(10)]

    def hash_function(self, package_id):
        # Calculate the bucket index using the package ID
        return package_id % len(self.table)

    def insert(self, package_id, package_data):
        # Find the bucket where the package belongs
        index = self.hash_function(package_id)
        bucket = self.table[index]

        # Update the package if its ID already exists
        for entry in bucket:
            if entry[0] == package_id:
                entry[1] = package_data
                return

        # Otherwise, add the package to the bucket
        bucket.append([package_id, package_data])

    def lookup(self, package_id):
        # Find the bucket for the requested package ID
        index = self.hash_function(package_id)
        bucket = self.table[index]

        # Search the bucket and return the matching package
        for entry in bucket:
            if entry[0] == package_id:
                return entry[1]

        # Return None if the package ID does not exist
        return None
