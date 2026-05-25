import json
import math
import csv



# calc distance  two points
def calculate_distance(point1, point2):

    x1 = point1[0]
    y1 = point1[1]

    x2 = point2[0]
    y2 = point2[1]

    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    return distance


# open json file
with open("test_case_1.json", "r") as file:

    data = json.load(file)


# warehouse data
warehouse_map = data["warehouses"]


# agents data
agent_map = data["agents"]


# report dictionary
report = {}


#  value for every agent
for agent_id in agent_map:

    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0
    }


# loop  all packages
for package in data["packages"]:

    # package warehouse
    warehouse_id = package["warehouse"]

    warehouse_location = warehouse_map[warehouse_id]

    # cust destination
    destination = package["destination"]

    nearest_agent = None

    minimum_distance = 999999


    # find nearest agent
    for agent_id, agent_location in agent_map.items():

        distance_to_warehouse = calculate_distance(
            agent_location,
            warehouse_location
        )

        if distance_to_warehouse < minimum_distance:

            minimum_distance = distance_to_warehouse

            nearest_agent = agent_id


    # distance from warehouse to destination
    warehouse_to_destination = calculate_distance(
        warehouse_location,
        destination
    )


    # total distance
    total_distance = minimum_distance + warehouse_to_destination


    # update report
    report[nearest_agent]["packages_delivered"] += 1

    report[nearest_agent]["total_distance"] += round(total_distance, 2)


# cal efficiency
for agent_id in report:

    delivered_packages = report[agent_id]["packages_delivered"]

    total_distance = report[agent_id]["total_distance"]


    if delivered_packages > 0:

        efficiency = total_distance / delivered_packages

    else:

        efficiency = 0


    report[agent_id]["efficiency"] = round(efficiency, 2)


#  best agent
best_agent = None

best_efficiency = 999999


for agent_id in report:

    current_efficiency = report[agent_id]["efficiency"]


    if current_efficiency < best_efficiency and current_efficiency != 0:

        best_efficiency = current_efficiency

        best_agent = agent_id


# add best agent in report
report["best_agent"] = best_agent


# save report file
with open("report.json", "w") as file:

    json.dump(report, file, indent=4)


print("Report Generated Successfully")






# save csv report
with open("report.csv", "w", newline="") as csv_file:

    writer = csv.writer(csv_file)

    writer.writerow([
        "Agent ID",
        "Packages Delivered",
        "Total Distance",
        "Efficiency"
    ])


    for agent_id in report:

        if agent_id != "best_agent":

            writer.writerow([
                agent_id,
                report[agent_id]["packages_delivered"],
                report[agent_id]["total_distance"],
                report[agent_id]["efficiency"]
            ])


print("CSV Report Generated Successfully")