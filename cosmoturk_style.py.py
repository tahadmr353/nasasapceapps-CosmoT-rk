# CosmoTürk plotting style helper
# Kullanım örneği:
#   import matplotlib.pyplot as plt
#   from cosmoturk_style import apply_cosmoturk_style
#   apply_cosmoturk_style()
#   plt.scatter(...); plt.show()

def apply_cosmoturk_style():
    try:
        import matplotlib as mpl
    except Exception:
        return
    space_navy = "#0B1023"
    moon_gray  = "#CBD5E1"
    white      = "#F9FAFB"
    mpl.rcParams.update({
        "figure.facecolor": space_navy,
        "axes.facecolor":   space_navy,
        "axes.edgecolor":   moon_gray,
        "axes.labelcolor":  white,
        "xtick.color":      moon_gray,
        "ytick.color":      moon_gray,
        "grid.color":       "#243047",
        "grid.alpha":       0.6,
        "font.size":        11,
        "axes.grid":        True,
        "axes.spines.top":  False,
        "axes.spines.right":False,
        "legend.frameon":   False,
        "savefig.facecolor":space_navy,
        "savefig.edgecolor":space_navy,
    })
