# Delivery System Assignment

I am working on a project that simulates a delivery system.

Here are the key features:

* It can read data from a JSON file.

* It finds the delivery agent.

* It calculates the distance for delivery.

* It generates a delivery report.

* The output is saved in a file called report.json.

* It also exports the delivery report into report.csv format.



Here are some assumptions I made:

* One delivery agent can handle multiple packages.

* Each package is assigned to the nearest agent.

* The distance is calculated using the Euclidean distance formula.

* All agents are assumed to be available during execution.



Here's how you can run it:

1) Open your terminal.

2) Run the following command:

python main.py

or

py main.py


3) To run test cases, you need to update the file name in the main.py file.

For example:

with open("test_case_1.json", "r") as file:

You can replace test_case_1.json with any test case file such as:

- test_case_2.json
- test_case_3.json
- test_case_4.json

and so on.

The file name should match the test case file you want to run.


Output Files Generated:

* report.json

* report.csv