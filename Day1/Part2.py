input_string = {}
print("Enter the input string")

while True:
    val = input()

    if val == "":
        break

    val = int(val)

    input_string[val] = input_string.get(val, 0) + 1


freq = [float("inf"), float("inf"), float("inf")]
val = [-1, -1, -1]

for k, v in input_string.items():
    curr_k, curr_v = k, v

    i = 0
    while i < 3:
        if curr_v < freq[i]:
            tmp1, tmp2 = val[i], freq[i]
            val[i], freq[i] = curr_k, curr_v
            curr_k, curr_v = tmp1, tmp2
        i = i + 1

ans = 1

for x in val:
    ans *= x

print(ans)
