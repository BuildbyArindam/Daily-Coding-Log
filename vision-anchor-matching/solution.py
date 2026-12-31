import numpy as np

def match_anchors(anchors: np.ndarray, gt_boxes: np.ndarray, pos_thresh: float, neg_thresh: float) -> np.ndarray:
    """Per-anchor assignment: gt index (>= 0), -1 for background, -2 for ignored."""
    num_anchors, num_objects = len(anchors), len(gt_boxes)
    labels = np.full(num_anchors, -1, dtype=np.int64)
    if num_anchors == 0 or num_objects == 0:
        return labels
    ax1, ay1, ax2, ay2 = np.hsplit(anchors.astype(float), 4)
    bx1, by1, bx2, by2 = gt_boxes.astype(float).T
    width = np.clip(np.minimum(ax2, bx2) - np.maximum(ax1, bx1), 0, None)
    height = np.clip(np.minimum(ay2, by2) - np.maximum(ay1, by1), 0, None)
    shared = width * height
    combined = (ax2 - ax1) * (ay2 - ay1) + (bx2 - bx1) * (by2 - by1) - shared
    overlap = np.divide(shared, combined, out=np.zeros_like(shared), where=combined > 0)
    strongest = overlap.max(axis=1)
    owner = overlap.argmax(axis=1)
    foreground = strongest >= pos_thresh
    ambiguous = ~foreground & (strongest >= neg_thresh)
    labels[ambiguous] = -2
    labels[foreground] = owner[foreground]
    for obj_id, anchor_id in enumerate(overlap.argmax(axis=0)):
        if overlap[anchor_id, obj_id] > 0:
            labels[anchor_id] = obj_id
    return labels
