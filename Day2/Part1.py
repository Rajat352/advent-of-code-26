input_string = ""
print("Enter the input string:")

while True:
    val = input()

    if val == "":
        break

    input_string = val

path = {
    "r": 0,
    "o": 1,
    "y": 2, 
    "g": 3,
    "b": 4,
    "v": 5
}

first_char = input_string[0]
ans = 0

if first_char == "r":
    ans += 6
else:
    ans = path[input_string[0]] - path["r"]

for x in range(len(input_string) - 1):
    diff = path[input_string[x+1]] - path[input_string[x]]

    if diff == 0:
        ans += 6
    elif diff > 0:
        ans += diff
    else:
        ans += 6 - abs(diff)

print(ans)