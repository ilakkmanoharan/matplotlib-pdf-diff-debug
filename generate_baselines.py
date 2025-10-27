import matplotlib.pyplot as plt
import numpy as np

def gen_interp_nearest_vs_none(filename="baseline_interp_nearest_vs_none.pdf"):
    """Generate baseline PDF for the 'nearest' vs 'none' interpolation test."""
    data = np.arange(100).reshape(10, 10)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(4, 2))
    ax1.imshow(data, interpolation='nearest')
    ax1.set_title("nearest")
    ax2.imshow(data, interpolation='none')
    ax2.set_title("none")
    fig.tight_layout()
    fig.savefig(filename)
    plt.close(fig)

def gen_bbox_inches_tight_raster(filename="baseline_bbox_inches_tight_raster.pdf"):
    """Generate baseline PDF for bbox_inches='tight' rendering."""
    fig, ax = plt.subplots()
    ax.text(0.5, 0.5, "Tight Raster", ha="center", va="center", fontsize=16)
    fig.savefig(filename, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    gen_interp_nearest_vs_none()
    gen_bbox_inches_tight_raster()
    print("✅ Baseline PDFs generated.")
