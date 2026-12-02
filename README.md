# Awesome PNG Cutout QA Tools

A curated guide to background removal, PNG alpha inspection, and edge cleanup for product listings, thumbnails, and image-to-video opening frames. Includes a synthetic mug case, a reusable review worksheet, and a local Python CLI that builds a three-panel contact sheet.

## Selection criteria

- Each tool covers a specific step in the cutout workflow and has public documentation.
- The directory identifies local processing and hosted upload so that readers can choose based on their files and setup.
- Generation and cleanup tools produce a reusable layer or PNG. Inspection tools expose the alpha channel or render the same cutout against controlled backgrounds.
- The companion case uses identical source pixels across all preview panels. Tool entries describe documented capabilities and output formats.

## Run it

Use a Python 3 environment with Pillow. From the repository directory, run these commands to create and inspect the synthetic example.

```sh
python -m pip install Pillow
python inspect_alpha.py demo demo-cutout.png
python inspect_alpha.py inspect demo-cutout.png demo-check.png
```

To inspect a real cutout, replace `demo-cutout.png` and choose an unused output filename. The CLI reads a single-frame PNG up to eight million pixels and writes a new PNG. The panels preserve source pixels at 1:1 scale. Open the resulting contact sheet at 100% and pan as needed.

If you need a transparent PNG for your own photo, export one from your image editor or use the [VidFomo background remover](https://vidfomo.com/image/remove-background). This project is maintained by the VidFomo team. VidFomo's background removal is hosted. This checker takes an already exported PNG and does its work locally.

## Method and review worksheet

- [Synthetic mug case](benchmarks/png-cutout-edge-diagnostic.md) gives the fixture conditions, exact coordinates, expected RGBA values, and a repeatable method for reviewing real exports.
- [CSV review worksheet](templates/cutout-review.csv) records the source, output dimensions, region, backdrop, and whether the asset passed at delivery size.

## Read the contact sheet

| View | What to examine |
| --- | --- |
| Left, white | Dark fringes, shadow edges, missing parts of a dark silhouette |
| Center, near-black | Pale fringes, light specks, leftover patches in gaps |
| Right, alpha | Black pixels are transparent, white pixels are opaque, and gray pixels are partially transparent |

The terminal also prints counts for fully transparent, partial, and opaque pixels. An all-opaque file will cover the whole background regardless of whether its PNG encoding includes an alpha channel. Mixed alpha counts show that transparency exists somewhere. They cannot locate a bad edge or tell you whether a subject was segmented correctly. The visual check uses the decoded pixel values. Use your color-managed editor for final color judgments.

## Try the fixture

The synthetic PNG contains a dark mug with a partially transparent white band around its body and a small opaque light patch inside the handle. Look at the dark panel for the pale band and the alpha panel for the patch inside the otherwise open handle. Those defects are built into the fixture. The image is drawn by the script and contains no output from any background removal service.

## Review checklist

| Case | Check at 100% | Check at delivery size |
| --- | --- | --- |
| Solid product | Inspect the cap and base for a consistent contour and color fringe | Place it on the listing or banner background |
| Handle, strap, or chair back | Compare interior holes and thin parts with the source photo | Confirm that small gaps still read clearly |
| Hair or soft shadow | Check for abrupt clipping and residual background color | Judge the silhouette against the actual design color |
| Transparent or reflective object | Decide which reflections and translucent areas belong to the subject | Check whether the new background shows through as intended |

For repeatable comparisons, record the source filename, original dimensions, intended background, delivery size, crop coordinates, and a short observation for each material edge issue. Use the same source and inspection settings across editors. Keep both the cutout and the flattened delivery export.

## Choose the right tool for each step

These resources cover different steps in the same cutout workflow. The directory groups them by what a reader needs to do, what happens to the input, and what the next step can use.

| Tool | Use it for | Where work happens | Output |
| --- | --- | --- | --- |
| [VidFomo Background Remover](https://vidfomo.com/image/remove-background) | Generate a cutout from a photo | Hosted upload | Transparent PNG |
| [rembg](https://github.com/danielgatis/rembg) | Automate background removal or process a local batch | Local inference with model files | Image output with the background removed |
| [GIMP layer masks](https://docs.gimp.org/3.0/en/gimp-layer-mask-add.html) | Refine a specific hole, strand, or outline by hand | Desktop editor | Editable mask and PNG export |
| Cutout Alpha Checks | Compare the same cutout over light and dark and inspect channel coverage side by side | Local Python | Contact sheet and alpha counts |
| [ImageMagick alpha tools](https://imagemagick.org/command-line-options/#alpha) | Build similar checks into a shell pipeline | Local CLI | For example, a grayscale mask from `magick cutout.png -alpha extract alpha.png` |

[Pillow image API](https://pillow.readthedocs.io/en/stable/reference/Image.html) and the [PNG specification](https://www.w3.org/TR/png/)
