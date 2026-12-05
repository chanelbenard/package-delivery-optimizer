import unittest
from hash_table import HashTable


class TestHashTable(unittest.TestCase):

    def test_collision_handling(self):
        # Arrange
        table = HashTable()

        package1 = {"address": "123 Sample Street"}
        package2 = {"address": "456 Example Street"}

        # Act
        table.insert(1, package1)
        table.insert(11, package2)

        # Assert
        self.assertEqual(table.lookup(1), package1)
        self.assertEqual(table.lookup(11), package2)


if __name__ == "__main__":
    unittest.main()