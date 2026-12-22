# Q2. Key-Value Pairs
# Create a dictionary of five countries and their capitals. Use items() and a loop to print each pair as The capital of India is New Delhi.

a={"chhatisgarh":"raipur","bihar":"patna","gujarat":"gandhinagar","uttar pradesh":"lucknow","jharkhand":"ranchi"}

for i,j in a.items():
    print(f"the capital of {i} is {j}")