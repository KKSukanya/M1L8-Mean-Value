# 1) Store the given values
mean1 = 50
wrong_number = 20
correct_number = 30
total_number = 5

# 2) Calculate the total sum using wrong mean
sum1 = mean1 * total_number
print("Wrong total sum:", sum1)

# 3) Fix the sum
num2 = sum1 - wrong_number + correct_number
print("Corrected total sum:", num2)

# 4) Find the correct mean
mean2 = num2 / total_number
print("Correct mean:", mean2)