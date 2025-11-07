def knapsaco():
    n = int(input("Enter number of items: "))
    weights = []
    values = []
    print("\nEnter weight and value (profit) for each item separated by space:")    
    for i in range(n):
        w,v = map(int,input(f"Enter the weight and values {i+1}").split())
        weights.append(w)
        values.append(v)

    Capacity = int(input("\nEnter maximum capacity of knapsack: "))
    dp = [0] * (Capacity+1)
    for i in range(n):
        w = weights[i]
        v = values[i]

        for cap in range(Capacity,w-1,-1):
            dp[cap] = max(dp[cap],v+dp[cap - w])
    print("\n Maximum profit that can be obtained:", dp[Capacity])

knapsaco()
