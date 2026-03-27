base = int(input('Enter the base number:' ))
power = int(input('Enter the power number: '))

result = 1

for i in range(power):
    result *= base

print(result)
