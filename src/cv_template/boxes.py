"""Bounding-box utilities. A box is (x1, y1, x2, y2) with x1 <= x2 and y1 <= y2."""

Box = tuple[float, float, float, float]



def box_area(box: Box) -> float:
    x1, y1, x2, y2 = box
    if x2 < x1 or y2 < y1:
        raise ValueError(f"invalid box {box}: need x1 <= x2 and y1 <= y2")

    return (box[2] - box[0]) * (box[3] - box[1])


def iou(a: Box, b: Box) -> float:
    x1 = max(a[0], b[0])
    y1 = max(a[1], b[1])
    x2 = min(a[2], b[2])
    y2 = min(a[3], b[3])

    # Calculate intersection dimensions
    inter_width = max(0.0, x2 - x1)
    inter_height = max(0.0, y2 - y1)

    inter_area = inter_width * inter_height
    union_area = box_area(a) + box_area(b) - inter_area
    if union_area == 0:
        return 0
    return inter_area / union_area