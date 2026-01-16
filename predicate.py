# Program 12: Predicate Logic Fact Checking

# Predefined predicate facts stored as lists
parent = [("John", "Mary"), ("Alice", "Bob"), ("Ravi", "Kiran")]
brother = [("Sam", "Tom"), ("Arun", "Varun")]
teacher = [("Meena", "ClassA"), ("Rohan", "ClassB")]

# Read user query
query = input("Enter a query (e.g., parent(John, Mary)): ").strip()

# Parsing the query
try:
    predicate = query.split("(")[0]
    arguments = query.split("(")[1].replace(")", "")
    arg1, arg2 = [a.strip() for a in arguments.split(",")]
except:
    print("Invalid query format.")
    exit()

# Check in the corresponding list
fact_exists = False

if predicate == "parent":
    fact_exists = (arg1, arg2) in parent
elif predicate == "brother":
    fact_exists = (arg1, arg2) in brother
elif predicate == "teacher":
    fact_exists = (arg1, arg2) in teacher
else:
    print("Unknown predicate:", predicate)
    exit()

# Output result
if fact_exists:
    print("Fact exists.")
else:
    print("Fact does NOT exist.")
