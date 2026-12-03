

print("  SUGARCANE IRRIGATION PREDICTION")

moisture = float(input("Enter Soil Moisture (%): "))
temperature = float(input("Enter Temperature (C): "))
humidity = float(input("Enter Humidity (%): "))
rainfall = float(input("Enter Rainfall (mm): "))

print("\nPREDICTION REPORT")

if moisture < 30 and rainfall < 5:
    print("Prediction: Irrigation Required")
    print("Suggestion: Water the sugarcane crop.")

elif moisture < 40 and rainfall < 5:
    print("Prediction: Irrigation May Be Required")
    print("Suggestion: Monitor soil moisture.")

else:
    print("Prediction: Irrigation Not Required")
    print("Suggestion: Soil moisture is sufficient.")
