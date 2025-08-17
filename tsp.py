from city import City

def solve_tsp_greedy(cities):
    """
    Solves the TSP using a greedy algorithm.
    Starts at the first city and repeatedly visits the nearest unvisited city.
    """
    if not cities:
        return [], 0

    start_city = cities[0]
    unvisited = cities[1:]
    path = [start_city]
    total_distance = 0

    current_city = start_city
    while unvisited:
        nearest_city = min(unvisited, key=current_city.distance_to)
        total_distance += current_city.distance_to(nearest_city)
        current_city = nearest_city
        path.append(current_city)
        unvisited.remove(current_city)

    # Return to the starting city
    total_distance += current_city.distance_to(start_city)
    path.append(start_city)

    return path, total_distance
