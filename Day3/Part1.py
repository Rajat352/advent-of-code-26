def read_input():
    with open("input.txt") as input_file:
        return [line.rstrip("\n") for line in input_file]

input_matrix = read_input()

ans = 0

for i in range(len(input_matrix)):
    for j in range(len(input_matrix[i])):

        if input_matrix[i][j] == "#":
            tmp1, tmp2 = i, j

            while tmp1+1 < len(input_matrix) and tmp2+1 < len(input_matrix[tmp1]):
                if input_matrix[tmp1+1][tmp2+1] == "#":
                    if input_matrix[tmp1+1][0+j] == "#" and input_matrix[0+i][tmp2+1] == "#":
                        ans += 1
                tmp1, tmp2 = tmp1+1, tmp2+1

print(ans)