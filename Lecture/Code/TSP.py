import random
import matplotlib.pyplot as plt
import math
import numpy as np

def plot_cities(cities):
    # Plot the cities on a 2D plane
    plt.figure(figsize=(8, 8))
    x, y = zip(*cities)

    # Use a colormap to assign different colors to each city
    colors = ['blue', 'orange', 'green', 'red', 'purple', 'brown', 'gray', 'yellow', 'cyan', 'magenta']
    plt.scatter(x, y, marker='o', c=colors[:len(cities)])
    for i, (x_coord, y_coord) in enumerate(cities):
        plt.text(x_coord + 1, y_coord + 1, str(i), fontsize=16)

    # Add labels and title
    plt.title('Cities')
    plt.xlabel('X Coordinate')
    plt.ylabel('Y Coordinate')
    plt.grid()
    plt.savefig('cities.png')

def distance(a, b):
    x = a[0] - b[0]
    y = a[1] - b[1]
    return math.sqrt(x**2 + y**2)

def plot_distance_matrix(dist_matrix):
    plt.figure(figsize=(8, 8))
    plt.imshow(dist_matrix)
    for (i, row) in enumerate(dist_matrix):
        for (j, val) in enumerate(row):
            plt.text(j, i, f'{val:.2f}', ha='center', va='center', color='white' if val > np.max(dist_matrix)/2 else 'black')
    plt.colorbar(label='Distance')
    plt.title('Distance Matrix')
    plt.xlabel('City Index')
    plt.ylabel('City Index')
    plt.savefig('distance_matrix.png')

N_CITIES = 10
random.seed(42)
cities = [(random.uniform(0,100), random.uniform(0,100)) for _ in range(N_CITIES)]
plot_cities(cities)


dist_matrix = []
for i in range(N_CITIES):
    row = []
    for j in range(N_CITIES):
        if i == j:
            row.append(0)
        else:
            row.append(distance(cities[i], cities[j]))
    dist_matrix.append(row)

dist_matrix = np.array(dist_matrix)
for i in dist_matrix:
    i[i==0] = np.inf  # Set the diagonal to infinity to avoid self-loops

plot_distance_matrix(dist_matrix)

results = [0]
while len(results) < N_CITIES:
    next_city = np.argmin(dist_matrix[results[-1]])
    dist_matrix[:, results[-1]] = np.inf  # Avoid returning to the last city
    dist_matrix[results[-1], :] = np.inf  # Avoid returning to the last city
    results.append(next_city)
print(results)

def genetic_algorithm_tsp(pop_size=100, generations=200):
    population = [create_individual(cities) for _ in range(pop_size)]

    for _ in range(generations):
        fitnesses = [evaluate(ind) for ind in population]
        selected = select(population, fitnesses)
        population = crossover(selected)
        population = mutate(population)

def create_individual(cities):
    route = list(range(len(cities)))
    random.shuffle(route)
    return route

def evaluate(individual):
    total_distance = sum(distance(cities[individual[i]], cities[individual[i + 1]]) for i in range(len(individual) - 1))
    total_distance += distance(cities[individual[-1]], cities[individual[0]])  # Return to the starting city
    return total_distance

def select(population, fitnesses):
    sorte