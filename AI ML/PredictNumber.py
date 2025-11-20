# print("Sample Problem for predictiing a number")

# listX = [1,2,3,4,5]
# listY = [2,4,6,8,10]

# # I have find the relarion between them so i use y = mx + b

# print("I have find the relarion between them so i use y = mx + b")


# # m = (sum(X * y) - sum(X) * sum(y) / n) / (sum(X^2) - (sum(X))^2 / n)


# x = sum(listX)
# y = sum(listY)

# m = (sum((x*y) - (x*y)/listX.count))/(sum(listX**2)- (sum(listX)**2)/ listX.count)/listX.count



# b = ( sum(listY) - m * sum(listX) ) / listX.count


# predict = m * 6 + b

# print(predict)


print("Sample Problem for predicting a number")

listX = [1, 2, 3, 4, 5]
listY = [2, 4, 6, 8, 10]

print("I have found the relation between them so I use y = mx + b")

# Number of data points
n = len(listX)

# Calculate m = (sum(X * Y) - sum(X) * sum(Y) / n) / (sum(X^2) - (sum(X))^2 / n)
# Step 1: Sum of X * Y
sum_xy = sum(x * y for x, y in zip(listX, listY))  # Multiplies each pair (1*2, 2*4, etc.) and sums
# Step 2: Sum of X and Y
sum_x = sum(listX)
sum_y = sum(listY)
# Step 3: Sum of X^2
sum_x_squared = sum(x * x for x in listX)  # Squares each X (1^2, 2^2, etc.) and sums

# Now compute m
m = (sum_xy - (sum_x * sum_y) / n) / (sum_x_squared - (sum_x ** 2) / n)

# Calculate b = (sum(Y) - m * sum(X)) / n
b = (sum_y - m * sum_x) / n

# Predict for X = 6
predict = m * 10 + b

print(f"Predicted value for X = 10: {predict}")