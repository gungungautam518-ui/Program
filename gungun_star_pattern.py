rows = 5
cols = 6

letters = ["G", "U", "N", "G", "U", "N"]

for i in range(rows):
    for ch in letters:
        for j in range(cols):

            if ch == "G":
                cond = ((i == 0 ) or
                        (i == rows-1 and 0 < j < cols-1) or
                        (j == 0 and 0 < i < rows-1) or
                        (i == rows//2 and j >= cols//2) or
                        (j == cols-1 and i >= rows//2))

            elif ch == "U":
                cond = ((j == 0 and i < rows-1) or
                        (j == cols-1 and i < rows-1) or
                        (i == rows-1 and 0 < j < cols-1))

            elif ch == "N":
                cond = (j == 0 or j == cols-1 or i == j)

            print("*" if cond else " ", end=" ")

        print("  ", end="")  # space between letters
    print()