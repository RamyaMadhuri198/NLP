string_1 ="flaw"
string_2 ="lawn"

rows= len(string_1)+1
columns = len(string_2)+1

d =[[0]*columns for i in range(rows)]

for i in range(rows):
    d[i][0] = i

for j in range(columns):
    d[0][j] = j


for i in range(1, rows):
    for j in range(1, columns):
        if string_1[i-1]== string_2[j-1]:
            cost = 0
        else:
            cost =2
        d[i][j] =min(d[i-1][j]+1, d[i][j-1]+1, d[i-1][j-1]+cost)
        
print(d)

i, j = rows - 1, columns - 1
operations = []
while i > 0 or j > 0:
    if i > 0 and d[i][j] == d[i - 1][j] + 1:
        operations.append(f"Delete '{string_1[i - 1]}' from position {i - 1}")
        i -= 1
    elif j > 0 and d[i][j] == d[i][j - 1] + 1:
        operations.append(f"Insert '{string_2[j - 1]}' at position {j - 1}")
        j -= 1
    else:
        if string_1[i - 1] != string_2[j - 1]:
            operations.append(f"Substitute '{string_1[i - 1]}' with '{string_2[j - 1]}' at position {i - 1}")
        else:
            operations.append(f"Match '{string_1[i - 1]}' at position {i - 1}")
        i -= 1
        j -= 1


print("Edit Distance =", d[-1][-1])
print("\nsteps")
for step in operations:
    print(step)
          
          
        

