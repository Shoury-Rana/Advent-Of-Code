def getInput():
    with open("input.txt", 'r') as f:
        return f.read()

def solve(buttons: str):
    output = 0

    for button in buttons.split():
        button = button.replace('[', '').replace(']', '')
        if button[0] == '*':
            output = int(int(output) * int(button[1::]))

        elif button[0] == '/':
            output = int(int(output) / int(button[1::]))

        elif len(s := button.split("->")) == 2:
            output = int(str(output).replace(s[0], s[1]))

        elif button == "oct":
            output = oct(output)
            output = int(output.replace("0o", ''))

        elif button == "bksp":
            output = 0 if len(str(output)) == 1 else int(str(output)[:-1:])

        else:
            output = int(str(output) + str(button))

    return output

def solve1():
    buttons = getInput().split()
    caches = {}
    collections = set()
    res = 0

    for button1 in buttons:
        for button2 in buttons:
            key = f"{button1}{button2}"
            if key not in caches:
                caches[key] = solve(f"{button1} {button2}")
            cache = caches[key]

            for button3 in buttons:
                ans = solve(f"{cache} {button3}")
                
                if ans not in collections:
                    collections.add(ans)
                    res += ans

    return res


def solve2():
    buttons = getInput().split()
    caches = {}
    collections = {0}
    queue = [0]
    res = 0

    for current in queue:
        for button in buttons:
            key = f"{current}{button}"
            
            if key in caches:
                ans = caches[key]
            else:
                ans = solve(f"{current} {button}")
                if len(str(ans)) > 4:
                    ans = current
                caches[key] = ans

            if ans not in collections:
                collections.add(ans)
                queue.append(ans)
                res += ans

    return res

print(solve1())
print(solve2())