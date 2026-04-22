# ========== Set Activities ==========
print("=" * 50)
print("Set Activities")
print("=" * 50)

# Activity 1: Remove Duplicates
print("\n Activity 1: Remove Duplicates")
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print(unique_numbers)

# Activity 2: Add and Remove
print("\n Activity 2: Add and Remove")
fruits = {"apple", "banana"}
fruits.add("orange")
fruits.remove("banana")
print(fruits)

# Activity 3: Set Operations
print("\n Activity 3: Set Operations")
A = {1, 2, 3}
B = {3, 4, 5}
print("Union:", A | B)          
print("Intersection:", A & B) 

# Activity 4: Common Students
print("\n Activity 4: Common Students")
classA = {"John", "Ana", "Mark"}
classB = {"Ana", "Mark", "Liza"}
print("Both classes:", classA & classB)
print("All students:", classA | classB)
