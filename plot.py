import math
import matplotlib as mpl

default_width = 5.78853  # in inches
default_ratio = (math.sqrt(5.0) - 1.0) / 2.0  # golden mean


def setup_latex_style():
    """Set all the necessary matplotlib paramters to plot figures in LaTeX style."""
    # Code comes from https://github.com/nilsvu/texfig/blob/master/texfig.py
    mpl.use('pgf')

    mpl.rcParams["text.usetex"] = True
    mpl.rcParams["pgf.texsystem"] = "xelatex"
    mpl.rcParams["pgf.rcfonts"] = False
    mpl.rcParams["font.family"] = "serif"
    mpl.rcParams["font.sans-serif"] = []
    mpl.rcParams["font.monospace"] = []
    mpl.rcParams["figure.figsize"] = [
        default_width, default_width * default_ratio]
    mpl.rcParams["pgf.preamble"] = "\n".join([
        # put LaTeX preamble declarations here
        r"\usepackage[utf8x]{inputenc}",
        r"\usepackage[T1]{fontenc}",
        # macros defined here will be available in plots, e.g.:
        r"\newcommand{\vect}[1]{#1}",
        # You can use dummy implementations, since your LaTeX document
        # will render these properly, anyway.
        r"\usepackage{siunitx}",
    ])
