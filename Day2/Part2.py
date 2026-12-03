input_string = ""
print("Enter the input string:")

while True:
    val = input()

    if val == "":
        break

    input_string = val

path = ["r", "o", "y", "g", "b", "v"]

freq = {}
ans, prev = 0, 0

for char in input_string:
    freq[char] = freq.get(char, 0) + 1

if path[0] in freq:
    ans+= freq[path[0]] * 6

for i in range(len(path) -1, 0, -1):
    if path[i] in freq:
        ans += (freq[path[i]] - 1) * 6
        diff = i - prev

        if diff < 0:
            ans += 6 - abs(diff)
        else:
            ans += i
        prev = i

print(ans)
