import random 

def get_values(): 
    samples = [] 
    for i in range(100):
        samples.append(random.randint(1, 100000))

    print("initial samples: ")
    for value in samples:
        print(value, end=" ")
    print()

    for value in samples:
        print(f"Random value: {value}")

    average = sum(samples) / len(samples)
    print(f"Average of samples: {average}")
    return average 

print ("LDR Test")
average = get_values()