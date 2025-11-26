import win32console


"""
This script scanns terminal output buffer for a given string and returns its location in relative terminal coordinates
 -> (row, col). Works on Windows only!
"""


def string_find(target, chars):
    if target in chars["chars"]:
        print("Found 'Game Over'!")


def buffer_reader():
    # Get handle to the current console screen buffer
    console = win32console.GetStdHandle(win32console.STD_OUTPUT_HANDLE)

    # Get console size
    info = console.GetConsoleScreenBufferInfo()
    width = info['Size'].X
    height = info['Size'].Y

    # Read all characters from the visible region
    chars = console.ReadConsoleOutputCharacter(Length=width * height,
                                               ReadCoord=win32console.PyCOORDType(0, 0))
    return {"chars": chars, "width": width, "height": height}


def coord_find(target, chars):
    chars, width = chars["chars"], chars["width"]
    idx = chars.find(target)
    if idx != -1:
        x = idx % width
        y = idx // width
        return f"{target} found at ({x}, {y})"
    return "target not found."


output = "".join([f"{y:>2} this is a test line in test output\n" for y in range(25)])

print(output)
print(coord_find("output", buffer_reader()))

