def parse_input(puzzle1_handler, puzzle2_handler, puzzle=1, test=False, style="line", delimiter=","):
    filename = ""
    if test:
        filename = "TestInput.txt"
    else:
        filename = "Input.txt"
    
    with open(filename)as f:
        match style:
            case "line":
                input = [line.strip() for line in f]
            case "grid":
                input = [[char for char in line.strip()] for line in f]
            case "list":
                input = f.read().strip().split(delimiter)
            case "none":
                input = f.read().strip()
            case _:
                print(f"Unknown parse style {style}")
                return
    
    match puzzle:
        case 1:
            value = puzzle1_handler(input)
        case 2:
            value = puzzle2_handler(input)
        case _:
            print(f"Invalid puzzle {puzzle}")
            return
    print(value)