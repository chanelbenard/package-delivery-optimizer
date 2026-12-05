# Package Delivery Optimizer

## Overview

A Python-based package delivery simulation that uses a nearest-neighbor routing algorithm and a custom hash table to coordinate package deliveries while satisfying mileage, scheduling, and operational constraints.

## Technologies and Concepts

- Python
- Object-oriented programming
- Custom hash tables
- Greedy algorithms
- Nearest-neighbor routing
- CSV data processing
- Distance matrices
- Constraint handling

## Key Features

- Package tracking using a custom hash table
- Nearest-neighbor delivery route generation
- Delivery simulation across three trucks
- Time-sensitive delivery scheduling
- Delayed package handling
- Dynamic address correction
- Interactive command-line interface
- Delivery status lookup by package ID and time

## Performance Results

| Metric | Result |
|---|---|
| Total packages | 40 |
| Delivery trucks | 3 |
| Total mileage | 129 miles |
| Maximum permitted mileage | 140 miles |
| Mileage below limit | 11 miles |
| Time-sensitive deliveries | All delivered on time |

## Project Structure

| File | Purpose |
|---|---|
| main.py | Application entry point and interactive menu |
| hash_table.py | Custom hash table implementation |
| routing.py | Route generation and delivery simulation |
| distance.py | Distance matrix processing |
| truck.py | Truck attributes and package loading |
| status.py | Package delivery status tracking |
| packages.csv | Package dataset |
| distances.csv | Distance matrix dataset |

## Running the Application

Requires Python 3.

From the project directory, run:

`python main.py`

## Automated Testing

Implemented an automated unit test using Python's built-in unittest framework to verify collision handling in the custom hash table.

The test confirms that multiple packages assigned to the same hash bucket remain independently retrievable through separate chaining.

### Running the Test

`python -m unittest test_hash_table -v`

## Algorithm Limitations

The nearest-neighbor algorithm selects the closest eligible destination at each routing step. Although computationally practical, this greedy approach does not guarantee a globally optimal route.

## Project Background

Originally developed as part of my Bachelor of Science in Computer Science coursework at Western Governors University. This private repository documents my implementation of data structures, routing algorithms, and delivery simulation.