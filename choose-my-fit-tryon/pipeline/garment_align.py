def align_garment(person_img, garment_img):
    """
    Very simple alignment for MVP:
    - Center garment on torso area
    - Slight vertical offset
    """
    pw, ph = person_img.size
    gw, gh = garment_img.size

    scale = pw / gw * 0.9
    garment_img = garment_img.resize(
        (int(gw * scale), int(gh * scale))
    )

    return garment_img
