# Synthetic mug edge check

This case uses a deliberately drawn 420 x 280 pixel PNG. Regenerate it with the two commands in the [README](../README.md). The design includes a partially transparent white band, a clean handle opening, and an opaque beige patch inside the opening. It is a diagnostic case for the workflow. Any background-removal export can be inspected separately using the same method.

## Review conditions

- Native view at one source pixel per displayed image pixel.
- White backdrop `#FFFFFF` and near-black backdrop `#15171A`.
- Four points in the source image, using zero-based coordinates from its top-left corner.
- For the corresponding points on the exported contact sheet, add 420 to x for the near-black panel and 840 for the alpha panel. Keep y the same.

| Area | Source coordinate (x, y) | Source RGBA by design | Expected observation |
| --- | --- | --- | --- |
| White band along the left side | (68, 138) | (255, 255, 255, 120) | Blends into white, forms a light rim on near-black, and appears mid-gray in alpha |
| Open handle | (275, 143) | (0, 0, 0, 0) | Shows the selected backdrop in both composites and appears black in alpha |
| Opaque patch in the handle | (295, 120) | (232, 224, 214, 255) | Stays beige on both backdrops and appears white in alpha |
| Solid mug body | (130, 135) | (39, 76, 98, 255) | Stays dark blue on both backdrops and appears white in alpha |

The RGBA values are defined by the drawing operations. The appearances are expectations that the generated contact sheet lets you check. This fixture provides no estimate of how often any remover produces these defects.

## Repeat with real images

1. Pick one source with a solid silhouette and one with a difficult edge, such as a handle with a busy background or hair against a similar tone. Use the same crop for each export being compared.
2. Keep both original and output dimensions. If a tool rescales the image, compare the same subject region visually before treating a pixel coordinate as equivalent.
3. Record the export path, review background, location, visible defect, intended delivery size, and decision in the [CSV worksheet](../templates/cutout-review.csv).
4. If the issue appears in the native view, check the actual layout at delivery size before retouching. Use the source to decide whether a shadow, gap, or soft edge belongs in the result.
