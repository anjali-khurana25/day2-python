numbers = [i for i in range(1, 21)]
e = []
o = []
e_sum = 0
o_sum = 0
for i in range(20):
    if numbers[i] % 2 == 0:
        e.append(numbers[i])
        e_sum += numbers[i]
    else:
        o.append(numbers[i])
        o_sum += numbers[i]

print(f"Even numbers: {e}")
print(f"Total numbers of even numbers: {len(e)}")
print(f"Sum of even numbers: {e_sum}")
print(f"Odd numbers: {o}")
print(f"Total numbers of odd numbers: {len(o)}")
print(f"Sum of odd numbers: {o_sum}")
print(f"Average of even numbers: {e_sum / len(e) if e else 0}")
print(f"Average of odd numbers: {o_sum / len(o) if o else 0}")
print(f"Total sum of numbers: {e_sum + o_sum}")
print(f"Total average of numbers: {(e_sum + o_sum) / len(numbers) if numbers else 0}")
print(f"Total numbers entered: {len(numbers)}")
