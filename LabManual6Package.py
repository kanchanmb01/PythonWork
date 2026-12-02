
import conversions.Temperatures as temp
import conversions.convert_Units as conv_Units
import math

print("Enter temp for C to F:")

celsius = int(input())
print("Temp in F:",temp.convert_C_to_F(celsius))

print("Enter temp for F to C:")

fahrenheit = int(input())
print("Temp in C:",temp.convert_F_to_C(fahrenheit))

print("-------------------------------------------------------")

print("Enter a value of kms")
val_km= int(input())

print("Km to ms conversion: ",conv_Units.convert_km_to_ms(val_km))


print("Enter a value of minutes")
val_mins= int(input())

print("Mins to hour conversion:",conv_Units.convert_min_to_hrs(val_mins))

print("-------------------------------------------------------")

print(dir(math))
