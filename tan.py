import math

# Get angle from user
angle = float(input("Enter angle in degrees: "))

# Convert degrees to radians
radians = math.radians(angle)

# Calculate sine, cosine, and tangent
sin_value = math.sin(radians)
cos_value = math.cos(radians)
tan_value = math.tan(radians)

# Display results
print("sin(", angle, ") =", sin_value)
print("cos(", angle, ") =", cos_value)
print("tan(", angle, ") =", tan_value)