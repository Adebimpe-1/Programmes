# Constants outside functions for easy maintenance and clarity  
EARTH_ACCELERATION_OF_GRAVITY = 9.80665      # in m/s^2  
WATER_DENSITY = 998.2                        # in kg/m^3  
WATER_DYNAMIC_VISCOSITY = 0.0010016          # in Pascal seconds  

def water_column_height(tower_height, tank_height):  
    """Calculate the total water column height."""  
    return tower_height + (3 * tank_height) / 4  

def pressure_gain_from_water_height(height):  
    """Calculate pressure in kilopascals from water height."""  
    return (WATER_DENSITY * EARTH_ACCELERATION_OF_GRAVITY * height) / 1000  

def pressure_loss_from_pipe(pipe_diameter, pipe_length, friction_factor, fluid_velocity):  
    """Calculate pressure loss in kilopascals in a pipe."""  
    return -(friction_factor * pipe_length * WATER_DENSITY * fluid_velocity ** 2) / (2000 * pipe_diameter)  

def pressure_loss_from_fittings(flow_velocity, quantity_fittings):  
    """Calculate pressure loss due to fittings."""  
    # Using the formula P = -0.04 * rho * v^2 * n / 2000  
    return -0.04 * WATER_DENSITY * flow_velocity ** 2 * quantity_fittings / 2000  

def reynolds_number(hydraulic_diameter, fluid_velocity):  
    """Calculate and return Reynolds number."""  
    return (WATER_DENSITY * hydraulic_diameter * fluid_velocity) / WATER_DYNAMIC_VISCOSITY  

def pressure_loss_from_pipe_reduction(larger_diameter, fluid_velocity, reynolds_number_value, smaller_diameter):  
    """Calculate pressure loss from pipe diameter reduction."""  
    D = larger_diameter  
    d = smaller_diameter  
    R = reynolds_number_value  
    # Calculating k  
    k = 0.1 + 50 * R * (D / d) ** 4 - 1  
    return -(k * WATER_DENSITY * fluid_velocity ** 2) / 2000  

def kpa_to_psi(kpa):  
    """Convert kilopascals to pounds per square inch."""  
    return kpa * 0.145038  

def main():  
    # Collecting user input  
    tower_height = float(input("Height of water tower (meters): "))  
    tank_height = float(input("Height of water tank walls (meters): "))  
    length1 = float(input("Length of supply pipe from tank to lot (meters): "))  
    quantity_angles = int(input("Number of 90° angles in supply pipe: "))  
    length2 = float(input("Length of pipe from supply to house (meters): "))  
    # Using constants for pipe diameters and friction factors  
    PVC_SCHED80_DIAMETER = 0.28687  
    PVC_SCHED80_FRICTION_FACTOR = 0.013  
    SUPPLY_VELOCITY = 1.65  
    HDPE_DIOR_DOOR = 0.048692  
    HDPE_FRICTION_FACTOR = 0.018  
    HOUSEHOLD_VELOCITY = 1.75  

    # Calculate water column height  
    water_height = water_column_height(tower_height, tank_height)  
    pressure = pressure_gain_from_water_height(water_height)  
    
    # First pipe (supply pipe)  
    velocity = SUPPLY_VELOCITY  
    loss_pipe = pressure_loss_from_pipe(PVC_SCHED80_DIAMETER, length1, PVC_SCHED80_FRICTION_FACTOR, velocity)  
    pressure += loss_pipe  
    
    # Fittings loss  
    fittings_loss = pressure_loss_from_fittings(velocity, quantity_angles)  
    pressure += fittings_loss  
    
    # Reynolds number for pipe reduction  
    reynolds = reynolds_number(HDPE_DIOR_DOOR, velocity)  
    # Pressure loss from pipe reduction  
    reduction_loss = pressure_loss_from_pipe_reduction(HDPE_DIOR_DOOR, velocity, reynolds, HDPE_DIOR_DOOR)  
    pressure += reduction_loss  
    
    # Second pipe (to house)  
    velocity = HOUSEHOLD_VELOCITY  
    loss_pipe2 = pressure_loss_from_pipe(HDPE_DIOR_DOOR, length2, HDPE_FRICTION_FACTOR, velocity)  
    pressure += loss_pipe2  

    # Convert final pressure to psi  
    pressure_psi = kpa_to_psi(pressure)  

    print(f"Water pressure at house: {pressure:.2f} kPa")  
    print(f"Water pressure at house: {pressure_psi:.2f} psi")  