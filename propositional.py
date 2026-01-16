# Program 11: Propositional Logic Evaluation

# Read truth values for P and Q
P_input = input("Enter truth value for P (True/False): ").strip().lower()
Q_input = input("Enter truth value for Q (True/False): ").strip().lower()

# Convert to boolean
P = True if P_input == "true" else False
Q = True if Q_input == "true" else False

# Logical operations
and_result = P and Q
or_result = P or Q
not_p = not P

# Implication: P → Q is False only when P=True and Q=False
implication = (not P) or Q

# Biconditional: P ↔ Q is True when both are same
biconditional = (P and Q) or ((not P) and (not Q))

# Display results
print("\n--- Logical Results ---")
print("P AND Q:", and_result)
print("P OR Q:", or_result)
print("NOT P:", not_p)
print("P → Q (Implication):", implication)
print("P ↔ Q (Biconditional):", biconditional)
