from graph_data import graph
from dijkstra import dijkstra
from ui import draw_graph


def display_locations():

    print("\nAvailable Locations:")

    for location in graph:
        print("-", location)


def main():

    highlighted_path = None

    # Show initial graph
    draw_graph(graph)

    while True:

        print("\n=== SMART DELIVERY ROUTE PLANNER ===")
        print("1. Find Delivery Route")
        print("2. Clear")
        print("3. Quit")

        choice = input("\nChoose option: ")

        # =========================
        # FIND ROUTE
        # =========================
        if choice == "1":

            display_locations()

            start = input(
                "\nEnter starting location: "
            ).strip()

            if start not in graph:
                print("\nInvalid starting location.")
                continue

            # Multiple destinations
            destinations = []

            while True:

                destination = input(
                    "Enter destination (or Finish): "
                ).strip()

                if destination.lower() == "finish":
                    break

                if destination not in graph:
                    print("Invalid destination.")
                    continue

                destinations.append(destination)

            if len(destinations) == 0:
                print("\nNo destinations entered.")
                continue

            current_location = start

            full_path = []

            total_distance = 0

            valid_route = True

            # Process each destination
            for destination in destinations:

                path, distance = dijkstra(
                    graph,
                    current_location,
                    destination
                )

                # No path found
                if distance == float('inf'):

                    print(
                        f"\nNo path found from "
                        f"{current_location} to {destination}"
                    )

                    valid_route = False
                    break

                # Avoid duplicate nodes
                if len(full_path) == 0:
                    full_path.extend(path)
                else:
                    full_path.extend(path[1:])

                total_distance += distance

                current_location = destination

            if not valid_route:
                continue

            highlighted_path = full_path

            # Display results
            print("\n=== DELIVERY ROUTE ===")
            print(" -> ".join(full_path))

            print(
                f"\nTotal Distance: "
                f"{total_distance} km"
            )

            # Draw highlighted route
            draw_graph(
                graph,
                highlighted_path=highlighted_path,
                start_node=start,
                destination_nodes=destinations
            )

        # =========================
        # CLEAR GRAPH
        # =========================
        elif choice == "2":

            highlighted_path = None

            print("\nGraph cleared.")

            draw_graph(graph)

        # =========================
        # QUIT PROGRAM
        # =========================
        elif choice == "3":

            print("\nProgram ended.")

            break

        # =========================
        # INVALID INPUT
        # =========================
        else:

            print("\nInvalid option.")


if __name__ == "__main__":
    main()