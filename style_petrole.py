# ====== STYLE GRAPHIQUE UNIFORME (palette pétrole) ======
import matplotlib.pyplot as plt
from cycler import cycler

# --- Palette ---
PETROLE   = "#1b4d4d"   # couleur principale
PETROLE_2 = "#3a7a78"   # variante claire (2e série)
AMBRE     = "#c8763c"   # accent (anomalies, points saillants)
NEUTRE    = "#4a4a4a"   # gris foncé (texte, axes secondaires)
ZONE_85   = "#1b4d4d"   # zones d'incertitude (avec alpha)
ZONE_95   = "#3a7a78"

# Cycle de couleurs par défaut (remplace le bleu Python)
CYCLE = [PETROLE, AMBRE, PETROLE_2, NEUTRE, "#8a9b6e", "#6e2331"]

plt.rcParams.update({
    # Figure
    "figure.figsize"   : (12, 4.5),
    "figure.dpi"       : 110,
    "figure.facecolor" : "white",
    "savefig.facecolor": "white",
    "savefig.dpi"      : 200,
    "savefig.bbox"     : "tight",

    # Couleurs
    "axes.prop_cycle"  : cycler(color=CYCLE),

    # Axes / cadre épuré
    "axes.facecolor"   : "white",
    "axes.edgecolor"   : NEUTRE,
    "axes.linewidth"   : 0.9,
    "axes.spines.top"  : False,
    "axes.spines.right": False,
    "axes.grid"        : True,
    "axes.axisbelow"   : True,

    # Grille discrète
    "grid.color"       : "#d9d9d9",
    "grid.linewidth"   : 0.7,
    "grid.alpha"       : 0.8,

    # Texte
    "font.family"      : "DejaVu Sans",
    "font.size"        : 11,
    "axes.titlesize"   : 14,
    "axes.titleweight" : "bold",
    "axes.titlecolor"  : PETROLE,
    "axes.titlepad"    : 12,
    "axes.labelsize"   : 12,
    "axes.labelcolor"  : NEUTRE,
    "axes.labelweight" : "normal",
    "xtick.color"      : NEUTRE,
    "ytick.color"      : NEUTRE,
    "xtick.labelsize"  : 10,
    "ytick.labelsize"  : 10,

    # Lignes
    "lines.linewidth"  : 2.0,
    "lines.markersize" : 6,

    # Légende
    "legend.frameon"   : False,
    "legend.fontsize"  : 10,
})


def finaliser_axes(ax, titre, xlabel, ylabel, legende=False):
    """Applique titre + labels (X horizontal, Y vertical) de façon uniforme."""
    ax.set_title(titre, loc="left")          # titre aligné à gauche, plus sobre
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if legende:
        ax.legend(loc="best")
    ax.margins(x=0.01)
    return ax


# ====== MODE SLIDE ======
FOND_SLIDE = "#F3F8F8"

def rc_slide(texte_petrole=True):
    """Réglages pour un graphique destiné à une slide."""
    rc = {
        "figure.facecolor" : FOND_SLIDE,
        "axes.facecolor"   : FOND_SLIDE,
        "savefig.facecolor": FOND_SLIDE,
        "legend.facecolor" : FOND_SLIDE,
    }
    if texte_petrole:  # remplace le gris par du pétrole
        rc.update({
            "text.color"       : PETROLE,
            "axes.labelcolor"  : PETROLE,
            "axes.edgecolor"   : PETROLE_2,
            "xtick.color"      : PETROLE_2,
            "ytick.color"      : PETROLE_2,
            "legend.labelcolor": PETROLE,
        })
    return rc
