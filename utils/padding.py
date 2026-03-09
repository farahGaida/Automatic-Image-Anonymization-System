def add_padding(box, img_shape, pad):
    x1, y1, x2, y2 = box

    h, w = img_shape[:2]

    x1 = max(0, x1 - pad)
    y1 = max(0, y1 - pad)
    x2 = min(w, x2 + pad)
    y2 = min(h, y2 + pad)

    return [x1, y1, x2, y2]