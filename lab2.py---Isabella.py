# Function 1: Calculate the height of the ball
def calculate_height(h0, t):
    g = 9.8  # acceleration due to gravity (m/s^2)
    height = h0 - 0.5 * g * (t**2)
    return round(height, 1)

# Function 2: Calculate the distance traveled by the car
def calculate_car_distance(t):
    speed = 20  # meters per second
    return speed * t

# Input and output
def my_input_output():
    # Ball height calculation
    h0 = float(input("Enter initial height: "))
    t = int(input("Enter time: "))

    height = calculate_height(h0, t)

    unit = "seconds"
    if t == 1:
        unit = "seconds"

        print(f"Height of the ball at time {t} {unit} = {height} meters")

        # Car distance calculation 
        t_car = int(input("Enter time for car (in seconds): "))
        distance = calculate_car_distance(t_car)

        unit = "seconds"
        if t_car == 1:
            unit = "seconds"

            print(f"The car will travel {distance} meters in {t_car} {unit}. ")

if __name__=="__main__":
    my_input_output()

    












    






                

        
