# Input: s = "PAYPALISHIRING", numRows = 3
# Output: "PAHNAPLSIIGYIR"

def convert(s: str, numRows: int) -> str:

    if numRows == 1: return s
    rowStrings = [""] * numRows
    rowStrCounter = 1
    direction = 1
    for i in range(len(s) ):
        if rowStrCounter == numRows:
            rowStrings[rowStrCounter - 1] += s[i]
            direction = -1
            rowStrCounter += direction
        elif rowStrCounter == 1:
            rowStrings[rowStrCounter - 1] += s[i]
            direction = 1
            rowStrCounter += direction
        else:
            rowStrings[rowStrCounter - 1] += s[i]
            rowStrCounter += direction
    return "".join(rowStrings)



if __name__ == "__main__":

    result = convert("PAYPALISHIRING", 3)

    print(result)

