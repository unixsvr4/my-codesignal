# Python Dictionary Example
student_scores = {'Tom': 85, 'Serena': 92, 'Alex': 78, 'Nina': 88}
print(student_scores['Tom'])  # Outputs: 85
print()

def print_dict_elements(dct):
    for key, value in dct.items():
        print(f'{key}: {value}')

# Dictionary containing information about rockets
rocket_info = {
    "Falcon 1": "First privately developed liquid-fueled rocket",
    "Atlas V": "Launch vehicle for Mars Rovers",
    "Saturn V": "Rocket that took humans to the Moon",
    "Space Shuttle": "First reusable spacecraft"
}

print_dict_elements(rocket_info)

# Expected Output:
# Falcon 1: First privately developed liquid-fueled rocket
# Atlas V: Launch vehicle for Mars Rovers
# Saturn V: Rocket that took humans to the Moon
# Space Shuttle: First reusable spacecraft

print()
def print_space_elements(space_dict):
    """Prints each planet name and its corresponding description.

    Time Complexity: O(N) where N is the number of elements in the dictionary.
    Space Complexity: O(1) as it prints directly to the console.
    """
    for planet, description in space_dict.items():
        print(f"{planet}: {description}")


# Example usage
space_data = {
    "Mercury": "The smallest planet",
    "Venus": "The hottest planet",
    "Earth": "Our home",
    "Mars": "The Red Planet",
    "Jupiter": "The largest planet",
    "Saturn": "Known for its rings",
    "Uranus": "An ice giant",
    "Neptune": "The farthest planet",
    "Pluto": "A dwarf planet",
}
print_space_elements(space_data)

