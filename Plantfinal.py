# Plant Care Program
# I made this to help people remember how to take care of their plants
# each plant has different needs so I wanted to make it easy to look up
# this is the class that holds all the info for one plant
class Plant:
    def __init__(self, name, sunlight, water_frequency, soil_type):
        self.name = name
        self.sunlight = sunlight
        self.water_frequency = water_frequency
        self.soil_type = soil_type

    def display_care(self):
        print("\nPlant Name:", self.name)
        print("Sunlight Needed:", self.sunlight)
        print("Water Every:", self.water_frequency)
        print("Soil Type:", self.soil_type)

# array of all the elements of keeping a plant well
# name is name of the plant
# sunlight is the amount of sunlight each plant needs (bright, indirect, low)
# water frequency is how often you should water your plants
# soil type is moist, loose or any other based on each plant

def check_plant_health(watered):
    if watered.lower() == "yes":
        print("Good job! Your plant should be doing well.")
    else:
        print("Warning: Make sure to water it soon or it might not survive.")


# I put all the plants in a list so I can loop through them easily
# added the most common houseplants people usually have based on research
plants = [
    Plant("Snake Plant", "Low to Bright Light", "Every 2 weeks", "Well-draining soil"),
    Plant("Aloe Vera", "Bright Light", "Every 1 week", "Cactus soil"),
    Plant("Pothos", "Indirect Light", "Every 1 week", "Moist soil"),
    Plant("Spider Plant", "Indirect Light", "Every 1 week", "Loose soil"),
    Plant("Peace Lily", "Low Light", "Every few days", "Moist soil"),
    Plant("Cactus", "Bright Light", "Every 3 weeks", "Cactus soil"),
    Plant("ZZ Plant", "Low to Indirect Light", "Every 2-3 weeks", "Well-draining soil"),
]


# this function asks the user what kind of plant they need
# based on their answers it recommends one from the list
def recommend_plant():
    print("\n--- Plant Recommendation ---")
    print("Answer these questions and I'll suggest a good plant for you.\n")

    # ask about sunlight in their home
    light = input("How much sunlight does your space get? (bright / indirect / low): ").lower()

    # ask how often they can remember to water
    effort = input("How often can you water a plant? (often / sometimes / rarely): ").lower()

    best_match = None

    # go through all plants and try to find one that fits their situation
    for plant in plants:
        plant_light = plant.sunlight.lower()

        # check if the light level matches
        light_match = False
        if light == "bright" and "bright" in plant_light:
            light_match = True
        elif light == "indirect" and "indirect" in plant_light:
            light_match = True
        elif light == "low" and "low" in plant_light:
            light_match = True

        # check if their watering habit fits the plant
        water_match = False
        freq = plant.water_frequency.lower()
        if effort == "often" and ("days" in freq or "1 week" in freq):
            water_match = True
        elif effort == "sometimes" and "1 week" in freq:
            water_match = True
        elif effort == "rarely" and ("2" in freq or "3" in freq):
            water_match = True

        # if both match, this is a good recommendation
        if light_match and water_match:
            best_match = plant
            break  # stop once we find a good one

    if best_match:
        print("\nBased on your answers, I recommend:", best_match.name)
        best_match.display_care()
    else:
        # I couldnt find a perfect match so just suggest an easy one
        print("\nHmm, I couldn't find a perfect match but the Snake Plant is great for almost any situation!")


# main function - this is where the program starts
# i used a menu so the user can pick what they want to do
# this will introduce user to the options.
def main():

    print("   Welcome to Plant Care!")
    # keep showing the menu until user chooses to exit
    running = True
    while running:
        print("\nWhat would you like to do?")
        print("1. See care info for all my plants")
        print("2. Search for a specific plant")
        print("3. Get a plant recommendation")
        print("4. Exit")

        choice = input("\nEnter a number (1-4): ")

        if choice == "1":
            # loop through every plant and ask if they watered it
            print("\n--- All Plant Care Info ---")
            for plant in plants:
                plant.display_care()
                watered = input("Did you water this plant recently? (yes/no): ")
                check_plant_health(watered)
                print("----------------------")

        elif choice == "2":
            # this lets them search by name
            search = input("\nEnter the plant name you want to look up: ")
            found = False
            for plant in plants:
                if plant.name.lower() == search.lower():
                    plant.display_care()
                    found = True
            if not found:
                print("That plant isn't in the database. Try checking the spelling.")

        elif choice == "3":
            recommend_plant()

        elif choice == "4":
            print("\nGoodbye! Don't forget to water your plants :)")
            running = False

        else:
            # handle bad input
            print("That's not a valid option, try again.")


# this makes it run the main function when the program starts
main()