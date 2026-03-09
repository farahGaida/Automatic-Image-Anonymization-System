from utils.geometry import is_inside

def filter_persons(person_boxes, windshield_boxes):

    filtered = []

    for person in person_boxes:

        inside = False

        for w in windshield_boxes:
            if is_inside(person, w):
                inside = True
                break

        if not inside:
            filtered.append(person)

    return filtered