for i in range(1,51):
    if i%5 == 0:
        continue
    if i == 35:
        break
    if i > 20:
        print(f"employee id: {i}")
