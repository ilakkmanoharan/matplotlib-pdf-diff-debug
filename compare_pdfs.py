import numpy as np
from PIL import Image, ImageChops
from matplotlib.testing.compare import calculate_rms

def pdf_to_image(pdf_path):
    """Render PDF to RGB image using Pillow's built-in PDF renderer."""
    with Image.open(pdf_path) as im:
        im.load()
        return im.convert("RGB")

def compare_pdfs(pdf1, pdf2, name):
    """Compare two PDFs visually and print RMS diff."""
    img1 = pdf_to_image(pdf1)
    img2 = pdf_to_image(pdf2)
    diff = ImageChops.difference(img1, img2)
    diff.save(f"diff_{name}.png")
    rms = calculate_rms(np.asarray(img1), np.asarray(img2))
    print(f"📄 {name}: RMS={rms:.3f} → diff saved to diff_{name}.png")

if __name__ == "__main__":
    # Example self-comparison (baseline vs itself)
    compare_pdfs("baseline_interp_nearest_vs_none.pdf", "baseline_interp_nearest_vs_none.pdf", "interp_nearest_vs_none")
    compare_pdfs("baseline_bbox_inches_tight_raster.pdf", "baseline_bbox_inches_tight_raster.pdf", "bbox_inches_tight_raster")
