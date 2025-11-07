# Fractional Knapsack Problem (Greedy Method)

def fractional_knapsack():
    # Step 1: Take input
    n = int(input("Enter number of items: "))
    items = []

    print("\nEnter weight and value (profit) for each item separated by space:")
    for i in range(n):
        w, v = map(float, input(f"Item {i+1}: ").split())
        ratio = v / w
        items.append((w, v, ratio))   # store (weight, value, value/weight)

    W = float(input("\nEnter maximum capacity of knapsack: "))

    # Step 2: Sort items by value/weight ratio (descending)
    items.sort(key=lambda x: x[2], reverse=True)

    total_value = 0.0
    remaining_capacity = W

    # Step 3: Pick items greedily
    for w, v, ratio in items:
        if remaining_capacity == 0:
            break

        if w <= remaining_capacity:
            # Take whole item
            total_value += v
            remaining_capacity -= w
        else:
            # Take fraction of the item
            fraction = remaining_capacity / w
            total_value += v * fraction
            remaining_capacity = 0  # bag full

    # Step 4: Print result
    print("\nMaximum value that can be obtained:", total_value)


# Run the program
if __name__ == "__main__":
    fractional_knapsack()
