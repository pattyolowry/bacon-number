from typing import List, Optional
from collections import deque
import csv
from graph import Graph
import time



def main() -> int:
    print("Loading...", end="", flush=True)
    graph = Graph()

    # Pull data from movie_data.csv
    # Ref: https://www.geeksforgeeks.org/python/working-csv-files-python/
    with open ("./data/movie_data.csv", "r") as file:
        csvreader = csv.reader(file)
        for row in csvreader:
            year, movie, actor = row
            graph.add_connection(actor, f"{movie} ({year})")

    clear_line()
    print_title()
    print_menu_options()
    while True:
        choice = input().strip()
        match choice:
            case "1":
                find_actor_connection(graph)
                break
            case "2":
                run_benchmark(graph)
                break
            case "3":
                print()
                print("Goodbye!")
                print()
                break
            case _:
                print("Invalid selection, please try again: ", end="")
    
    return 0

def print_title() -> None:
    print()
    print("=" * 50)
    print("            Six Degrees of Kevin Bacon")
    print("=" * 50)
    print()

def print_menu_options() -> None:
    print("[1] Find connection between 2 actors")
    print()
    print("[2] Run algorithm benchmark (BFS vs Bi-directional BFS)")
    print()
    print("[3] Exit")
    print()
    print("Choose an option: ", end="")

# Ref: https://ssojet.com/special-characters/carriage-return-r-in-python#overwriting-previous-output
def clear_line() -> None:
    print("\r" + " " * 80 + "\r", end="", flush=True)

def find_actor_connection(graph: Graph) -> None:
    print()
    print("First actor: ", end="")
    while True:
        actor1 = input().strip()
        actor1 = graph.get_actor_index(actor1)
        if actor1 is not None:
            break
        print("Actor not found, please input a different name: ", end="")
    print("Second actor: ", end="")
    while True:
        actor2 = input().strip()
        actor2 = graph.get_actor_index(actor2)
        if actor2 is not None:
            break
        print("Actor not found, please input a different name: ", end="")
    print()
    print("Searching...", end="", flush=True)
    # TODO: Call BST function here
    clear_line()
    # TODO: Print path here
    return

def run_benchmark(graph: Graph) -> None:
    print()
    print("Running benchmark...", end="", flush=True)
    # TODO: implement benchmark function
    clear_line()
    # TODO: print benchmark results
    return

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(e)