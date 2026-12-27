# Evaluating robot perception

A practical research tutorial for semantic segmentation in robotics.

## Research question
Can a perception model maintain accuracy and real-time throughput when lighting, camera position, or scene geometry changes?

## Experimental protocol
1. Split data by recording session, not individual frames, to reduce leakage.
2. Establish a baseline with fixed preprocessing and model weights.
3. Measure per-class intersection over union (IoU), mean IoU, and end-to-end latency.
4. Evaluate separately on held-out environments and report the distribution shift.
5. Change one architectural or training variable at a time and repeat the evaluation.

IoU = TP / (TP + FP + FN). Report absent classes explicitly rather than silently treating them as perfect predictions.

For edge deployment, report hardware, precision, input resolution, warm-up, batch size, median and p95 latency, and whether preprocessing and postprocessing are included.

This is a methodological tutorial, not a claim of measured performance or a reproduction of a confidential project.
