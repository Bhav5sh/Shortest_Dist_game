import pygame
import random
import math
from city import City
from tsp import solve_tsp_greedy

# --- Constants ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
NUM_CITIES = 15
CITY_RADIUS = 8
CAR_RADIUS = 5
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)
FONT_SIZE = 24
CAR_SPEED = 100 # pixels per second

# --- Helper Functions ---
def generate_random_cities(num_cities, width, height):
    """Generates a list of random cities."""
    cities = []
    for i in range(num_cities):
        x = random.randint(CITY_RADIUS * 2, width - CITY_RADIUS * 2)
        y = random.randint(CITY_RADIUS * 2, height - CITY_RADIUS * 2)
        cities.append(City(x, y, f"City {i}"))
    return cities

# --- Main Application ---
def main():
    """Main function to run the TSP visualization."""
    pygame.init()

    # --- Screen Setup ---
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    pygame.display.set_caption("Traveling Salesperson Problem")
    font = pygame.font.Font(None, FONT_SIZE)
    clock = pygame.time.Clock()

    # --- Game Objects ---
    cities = generate_random_cities(NUM_CITIES, SCREEN_WIDTH, SCREEN_HEIGHT)
    path, total_distance = solve_tsp_greedy(cities)

    # --- Car Animation ---
    car_dist_traveled = 0

    running = True
    while running:
        dt = clock.tick(60) / 1000.0 # Delta time in seconds

        # --- Event Handling ---
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r: # Press R to reset
                    cities = generate_random_cities(NUM_CITIES, SCREEN_WIDTH, SCREEN_HEIGHT)
                    path, total_distance = solve_tsp_greedy(cities)
                    car_dist_traveled = 0


        # --- Car Logic ---
        car_dist_traveled += CAR_SPEED * dt
        if car_dist_traveled > total_distance:
            car_dist_traveled = 0 # Loop the animation

        # Find car's position
        temp_dist = 0
        car_x, car_y = 0, 0
        for i in range(len(path) - 1):
            segment_start = path[i]
            segment_end = path[i+1]
            segment_dist = segment_start.distance_to(segment_end)
            if temp_dist + segment_dist >= car_dist_traveled:
                progress = (car_dist_traveled - temp_dist) / segment_dist
                car_x = segment_start.x + (segment_end.x - segment_start.x) * progress
                car_y = segment_start.y + (segment_end.y - segment_start.y) * progress
                break
            temp_dist += segment_dist


        # --- Drawing ---
        screen.fill(BLACK)

        # Draw path
        if len(path) > 1:
            pygame.draw.lines(screen, WHITE, False, [(city.x, city.y) for city in path], 1)

        # Draw cities
        for i, city in enumerate(path):
            color = BLUE if i == 0 else GREEN
            pygame.draw.circle(screen, color, (city.x, city.y), CITY_RADIUS)

        # Draw car
        if car_x and car_y:
            pygame.draw.circle(screen, RED, (int(car_x), int(car_y)), CAR_RADIUS)

        # Draw info text
        dist_text = font.render(f"Total Distance: {total_distance:.2f}", True, WHITE)
        reset_text = font.render("Press 'R' to Reset", True, WHITE)
        screen.blit(dist_text, (10, 10))
        screen.blit(reset_text, (10, 30))

        # --- Update Display ---
        pygame.display.flip()

    pygame.quit()

if __name__ == "__main__":
    main()
