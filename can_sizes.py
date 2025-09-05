import math

def compute_volume(radius, height):
    return math.pi * radius ** 2 * height

def compute_surface_area(radius, height):
    return 2 * math.pi * radius * (radius + height)

def compute_storage_efficiency(radius, height):
    volume = compute_volume(radius, height)
    surface_area = compute_surface_area(radius, height)
    return volume / surface_area

def compute_cost_efficiency(radius, height, cost):
    volume = compute_volume(radius, height)
    return volume / cost

def main():
    can_names = ["#1 Picnic", "#1 Tall", "#2", "#2.5", "#3 Cylinder", "#5", "#6Z", "#8Z short", "#10", "#211", "#300", "#303"]
    radii = [6.83, 7.78, 8.73, 10.32, 10.79, 13.02, 5.40, 6.83, 15.72, 6.83, 7.62, 8.10]
    heights = [10.16, 11.91, 11.59, 11.91, 17.78, 14.29, 8.89, 7.62, 17.78, 12.38, 11.27, 11.11]
    costs = [0.28, 0.43, 0.45, 0.61, 0.86, 0.83, 0.22, 0.26, 1.53, 0.34, 0.38, 0.42]

    max_storage_efficiency = 0
    best_storage_can = ""
    max_cost_efficiency = 0
    best_cost_can = ""

    for i in range(len(can_names)):
        name = can_names[i]
        radius = radii[i]
        height = heights[i]
        cost = costs[i]

        storage_eff = compute_storage_efficiency(radius, height)
        print(f"{name} {storage_eff:.2f}")

        if storage_eff > max_storage_efficiency:
            max_storage_efficiency = storage_eff
            best_storage_can = name

        cost_eff = compute_cost_efficiency(radius, height, cost)
        print(f"{name} cost efficiency {cost_eff:.2f}")

        if cost_eff > max_cost_efficiency:
            max_cost_efficiency = cost_eff
            best_cost_can = name

    print(f"\nHighest storage efficiency: {best_storage_can} with {max_storage_efficiency:.2f}")
    print(f"Highest cost efficiency: {best_cost_can} with {max_cost_efficiency:.2f}")

if __name__ == "__main__":
    main()