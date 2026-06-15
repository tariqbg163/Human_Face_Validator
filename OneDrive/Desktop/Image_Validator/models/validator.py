from models.face_detector import detect_faces

from models.person_detector import is_person

from models.quality_checker import (
    check_lighting,
    check_blur,
    check_plain_background
)

def validate_photo(image):

    result = {}

    faces = detect_faces(image)

    result["single_face"] = (
        len(faces) == 1
    )

    result["human"] = (
        is_person(image)
    )

    result["lighting"] = (
        check_lighting(image)
    )

    # result["sharp"] = (
    #     check_blur(image)
    # )

    result["plain_background"] = (
        check_plain_background(image)
    )

    result["accepted"] = all(
        result.values()
    )

    return result