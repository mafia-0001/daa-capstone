"""
Phase 3 - Nearest Neighbor TSP Approximation
Builds a delivery route that visits each required location exactly once
and returns to the depot (approximation of the Travelling Salesman Problem).
"""

from typing import Dict, List, Tuple, Any
from algorithms.dijkstra import dijkstra


def build_distance_matrix(graph: Dict[str, List[Tuple[str, int]]], nodes: List[str]) -> Dict[Tuple[str, str], int]:
    """
    Pre-compute shortest-path distances between every pair of nodes
    using Dijkstra (needed when the graph is not complete).
    """
    dist_matrix = {}
    for src in nodes:
        distances, _ = dijkstra(graph, src)
        for dst in nodes:
            dist_matrix[(src, dst)] = distances.get(dst, float("inf"))
    return dist_matrix


def nearest_neighbor_tsp(
    graph: Dict[str, List[Tuple[str, int]]],
    locations: List[str],
    start: str = "Depot"
) -> Tuple[List[str], int]:
    """
    Nearest-Neighbor heuristic for TSP.

    Args:
        graph      : full road network (adjacency list)
        locations  : list of unique destinations that must be visited
        start      : starting / ending depot

    Returns:
        route      : ordered list of locations (including start at both ends)
        total_cost : total distance of the approximate tour
    """
    if not locations:
        return [start, start], 0

    # Ensure start is present
    nodes = list(set(locations + [start]))
    dist_matrix = build_distance_matrix(graph, nodes)

    unvisited = set(locations)
    route = [start]
    current = start
    total_cost = 0

    while unvisited:
        # Find nearest unvisited neighbor
        nearest = None
        min_dist = float("inf")
        for candidate in unvisited:
            d = dist_matrix.get((current, candidate), float("inf"))
            if d < min_dist:
                min_dist = d
                nearest = candidate

        if nearest is None or min_dist == float("inf"):
            break  # disconnected

        route.append(nearest)
        total_cost += min_dist
        unvisited.remove(nearest)
        current = nearest

    # Return to depot
    return_dist = dist_matrix.get((current, start), float("inf"))
    if return_dist != float("inf"):
        total_cost += return_dist
    route.append(start)

    return route, total_cost


def calculate_route_cost(route: List[str], dist_matrix: Dict[Tuple[str, str], int]) -> int:
    """Compute total distance of a closed tour using the precomputed distance matrix."""
    total = 0
    for idx in range(len(route) - 1):
        total += dist_matrix.get((route[idx], route[idx + 1]), float("inf"))
    return total


def two_opt_improve(
    route: List[str],
    dist_matrix: Dict[Tuple[str, str], int]
) -> Tuple[List[str], int]:
    """
    2-Opt Local Search improvement for TSP.
    Repeatedly reverses sub-segments of the tour whenever doing so
    strictly reduces the total tour distance, until a local optimum is reached.
    """
    best_route = list(route)
    best_cost = calculate_route_cost(best_route, dist_matrix)
    improved = True

    while improved:
        improved = False
        # Keep start and end Depot fixed (indices 0 and len-1)
        for i in range(1, len(best_route) - 2):
            for j in range(i + 1, len(best_route) - 1):
                candidate = best_route[:i] + best_route[i:j + 1][::-1] + best_route[j + 1:]
                candidate_cost = calculate_route_cost(candidate, dist_matrix)
                if candidate_cost < best_cost:
                    best_route = candidate
                    best_cost = candidate_cost
                    improved = True
                    break
            if improved:
                break

    return best_route, best_cost


def two_opt_tsp(
    graph: Dict[str, List[Tuple[str, int]]],
    locations: List[str],
    start: str = "Depot"
) -> Tuple[List[str], int]:
    """
    Hybrid TSP solver: builds an initial tour with Nearest-Neighbor,
    then refines it using 2-Opt Local Search.
    """
    initial_route, initial_cost = nearest_neighbor_tsp(graph, locations, start=start)
    if len(initial_route) <= 4:
        return initial_route, initial_cost

    nodes = list(set(locations + [start]))
    dist_matrix = build_distance_matrix(graph, nodes)
    return two_opt_improve(initial_route, dist_matrix)


def print_route(route: List[str], total_cost: int, title: str = "Final Delivery Route (Nearest-Neighbor TSP)") -> None:
    """Pretty-print the final delivery route."""
    print(f"\n=== {title} ===")
    print("Route : " + " → ".join(route))
    print(f"Total Distance : {total_cost}")
