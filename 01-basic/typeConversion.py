#? type conversion

#* conversion: implicit conversion
a = 2
b = 4.25

sum = a + b #2.0 + 4.25 = 6.25

print(sum)

#* type casting: it is a manual type conversion. it also known as explicit conversion.

a, b = 1 , "2"
c = int(b)

sum = a + c
print(sum)

x = 3.14
x = str(x)

print(type(x));