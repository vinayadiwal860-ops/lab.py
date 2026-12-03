
# Ohm's Law Calculator

print("===== OHM'S LAW CALCULATOR =====")

voltage = float(input("Enter voltage (V): "))
resistance = float(input("Enter resistance (Ohms): "))

if resistance > 0:
    current = voltage / resistance

    print("\n===== RESULT =====")
    print("Voltage:", voltage, "V")
    print("Resistance:", resistance, "Ohms")
    print("Current:", round(current, 3), "A")

else:
    print("Resistance must be greater than zero!")
