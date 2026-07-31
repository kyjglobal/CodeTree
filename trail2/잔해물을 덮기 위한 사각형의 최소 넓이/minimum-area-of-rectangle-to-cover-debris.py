x1, y1, x2, y2 = map(int, input().split())
a1, b1, a2, b2 = map(int, input().split())

overlap_x = max(0, (min(x2, a2) - max(x1, a1)))
overlap_y = max(0, (min(y2, b2) - max(y1, b1)))

new_x1, new_y1, new_x2, new_y2 = x1, y1, x2, y2

if overlap_x == x2 - x1:
    if b2 >= y2:
        new_y2 = b1
    elif b1 <= y1:
        new_y1 = b2
elif overlap_y == y2 - y1:
    if a2 >= x2:
        new_x2 = a1
    elif a1 <= x1:
        new_x1 = a2

width = max(0, new_x2 - new_x1)
height = max(0, new_y2 - new_y1)
print(width * height)