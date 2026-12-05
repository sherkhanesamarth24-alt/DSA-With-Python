
def assign_cookies(children, cookies):

    children.sort()
    cookies.sort()

    child = 0
    cookie = 0

    while child < len(children) and cookie < len(cookies):

        if cookies[cookie] >= children[child]:
            child += 1

        cookie += 1

    return child


children = [1, 2, 3]
cookies = [1, 1, 2]

result = assign_cookies(children, cookies)

print("Satisfied Children:", result)
