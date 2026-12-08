"""Bounding-box utilities. A box is (x1, y1, x2, y2) with x1 <= x2 and y1 <= y2."""

Box = tuple[float, float, float, float]


def box_area(box: Box) -> float:
    raise NotImplementedError


def iou(a: Box, b: Box) -> float:
    raise NotImplementedError