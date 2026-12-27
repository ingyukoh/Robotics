"""Minimal dependency-free semantic segmentation IoU example."""

def iou(truth, prediction, label):
    if len(truth) != len(prediction):
        raise ValueError('Mask lengths must match')
    intersection = sum(a == label and b == label for a, b in zip(truth, prediction))
    union = sum(a == label or b == label for a, b in zip(truth, prediction))
    return intersection / union if union else None

if __name__ == '__main__':
    truth = [0, 1, 1, 0]
    prediction = [0, 1, 0, 1]
    result = iou(truth, prediction, 1)
    assert result == 1 / 3
    print('Foreground IoU:', result)
