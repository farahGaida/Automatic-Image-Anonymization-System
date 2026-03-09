def is_inside(boxA, boxB):
    x1, y1, x2, y2 = boxA
    X1, Y1, X2, Y2 = boxB

    if x1 >= X1 and y1 >= Y1 and x2 <= X2 and y2 <= Y2:
        return True
    return False