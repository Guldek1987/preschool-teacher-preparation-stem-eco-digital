"""Shared settings, estimators and output helpers of the analysis notebooks."""
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import Image, Markdown, display
from matplotlib import font_manager
from PIL import Image as PILImage
from scipy import stats

# ---------------------------------------------------------------- paths and settings
REPOSITORY = Path(__file__).resolve().parents[1]
DATASET = REPOSITORY / "dataset"
PROCESSED = DATASET / "processed"
ARTIFACTS = REPOSITORY / "artifacts"
FIGURES = REPOSITORY / "figures"
for folder in (PROCESSED, ARTIFACTS, FIGURES):
    folder.mkdir(parents=True, exist_ok=True)

SEED = 20261210

# ---------------------------------------------------------------- survey design and measures
SYSTEM, WEIGHT, FAY = "CNTRY", "STAFFWGT", 0.5
REPS = [f"SRWGT{i}" for i in range(1, 93)]                       # 92 BRR replicate weights
AREAS = {"environment": "Environment", "digital": "Digital tools", "content": "Content areas"}
DOMAINS = {"environment": {"training": "SS2G14E", "pd": "SS2G16F", "need": "SS2G19F"},
           "digital": {"training": "SS2G14H", "pd": "SS2G16I", "need": "SS2G19I"},
           "content": {"training": "SS2G14C", "pd": "SS2G16D", "need": "SS2G19D"}}
NUMERACY_ITEMS = [f"SS2G30{c}" for c in "ABCDF"]                 # the five items of the scale S2PRONUR
SYSTEM_NAMES = {
    "BFL": "Flemish Community (Belgium)", "CHL": "Chile", "COL": "Colombia", "DEU": "Germany",
    "DNK": "Denmark", "ESP": "Spain", "FIN": "Finland", "IRL": "Ireland", "ISR": "Israel",
    "JPN": "Japan", "MAR": "Morocco", "NOR": "Norway", "SWE": "Sweden", "TUR": "Türkiye",
}
SYSTEMS = sorted(SYSTEM_NAMES)
LOW_PARTICIPATION = ["DEU", "IRL", "NOR", "COL"]                 # participation rated as insufficient by the OECD
LEVELS = {"S2SISCED": {1: "ISCED 3 or below", 2: "ISCED 4–5", 3: "ISCED 6 or above"},
          "S2SEXPGR": {1: "3 years or less", 2: "4 years or more"},
          "S2SROLEGR": {1: "Leader or teacher", 2: "Other staff"}}

# ---------------------------------------------------------------- display
pd.set_option("display.max_rows", None)
pd.set_option("display.max_columns", None)
pd.set_option("display.width", None)
pd.set_option("display.max_colwidth", None)

_installed = {font.name for font in font_manager.fontManager.ttflist}
FONT = next((name for name in ("Times New Roman", "Liberation Serif", "Nimbus Roman") if name in _installed), "DejaVu Serif")
FONT_PT, DPI = 18, 350
OKABE_ITO = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000", "#F0E442"]
mpl.rcParams.update({
    "font.family": FONT, "font.size": 18, "axes.titlesize": 20, "axes.labelsize": 20,
    "xtick.labelsize": 18, "ytick.labelsize": 18, "legend.fontsize": 18, "legend.title_fontsize": 18,
    "figure.titlesize": 20, "figure.labelsize": 20, "mathtext.fontset": "custom", "mathtext.rm": FONT,
    "mathtext.it": f"{FONT}:italic", "mathtext.bf": f"{FONT}:bold", "axes.unicode_minus": True,
    "axes.prop_cycle": mpl.cycler(color=OKABE_ITO), "figure.dpi": DPI, "savefig.dpi": DPI,
    "savefig.bbox": "tight", "savefig.pad_inches": 0.05, "figure.constrained_layout.use": True,
})
MINUS = "\u2212"


def fmt_num(x: float, digits: int = 3) -> str:
    """Fixed-point number with a typographic minus."""
    text = f"{x:.{digits}f}"
    if float(text) == 0.0:
        text = f"{0.0:.{digits}f}"
    return text.replace("-", MINUS)


def fmt_signed(x: float, digits: int = 3) -> str:
    text = fmt_num(x, digits)
    return text if text.startswith(MINUS) or float(text) == 0.0 else "+" + text


def fmt_p(p: float) -> str:
    return "< 0.001" if p < 0.001 else "> 0.999" if p > 0.999 else f"{p:.3f}"


def format_for_display(df: pd.DataFrame, digits: int = 3, signed: tuple[str, ...] = (), pvalues: tuple[str, ...] = (),
                       counts: tuple[str, ...] = (), digits_by_col: dict[str, int] | None = None) -> pd.DataFrame:
    """Rounded copy of a numeric table for display."""
    digits_by_col, out = digits_by_col or {}, df.copy()
    for col in out.columns:
        d = digits_by_col.get(col, digits)
        if col in counts:
            out[col] = out[col].map(lambda v: f"{int(v):d}")
        elif col in pvalues:
            out[col] = out[col].map(fmt_p)
        elif col in signed:
            out[col] = out[col].map(lambda v, d=d: fmt_signed(v, d))
        elif pd.api.types.is_float_dtype(out[col]):
            out[col] = out[col].map(lambda v, d=d: fmt_num(v, d))
    return out


def show_table(df: pd.DataFrame, label: str, caption: str) -> None:
    display(Markdown(f"**{label}.** {caption}"))
    display(df.reset_index(drop=True))


def save_table(df: pd.DataFrame, name: str) -> None:
    """Write an unrounded result table to artifacts/."""
    df.to_csv(ARTIFACTS / f"{name}.csv", index=False)


def label_panels(axes) -> None:
    """Put (a), (b), (c), ... below each panel."""
    for i, ax in enumerate(np.ravel(axes)):
        letter, current = f"({chr(ord('a') + i)})", ax.get_xlabel()
        ax.set_xlabel(f"{current}\n{letter}" if current else letter)


def annotate_matrix(ax, values: np.ndarray, image, digits: int = 2) -> None:
    """Write cell values; the text colour follows the background."""
    for (i, j), v in np.ndenumerate(values):
        r, g, b, _ = image.cmap(image.norm(v))
        ax.text(j, i, fmt_num(v, digits), ha="center", va="center", fontsize=FONT_PT,
                color="black" if 0.2126 * r + 0.7152 * g + 0.0722 * b > 0.5 else "white")


def save_and_show(fig, name: str, label: str, caption: str) -> None:
    """Save the figure to figures/ at 350 dpi and show it."""
    path = FIGURES / f"{name}.png"
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    with PILImage.open(path) as image:
        width = image.width
    display(Image(filename=str(path), width=round(width / DPI * 96)))
    display(Markdown(f"**{label}.** {caption}"))


# ---------------------------------------------------------------- design-based estimators
def brr(frame: pd.DataFrame, statistic) -> tuple[np.ndarray, np.ndarray]:
    """Estimate with the final weight and its BRR-Fay standard error.

    statistic(frame, weights) returns a scalar or an array; the replicate weights give the variance.
    """
    t0 = np.atleast_1d(np.asarray(statistic(frame, frame[WEIGHT].to_numpy(float)), dtype=float))
    reps = np.array([np.atleast_1d(statistic(frame, frame[r].to_numpy(float))) for r in REPS], dtype=float)
    return t0, np.sqrt(((reps - t0) ** 2).sum(axis=0) / (len(REPS) * (1 - FAY) ** 2))


def system_average(estimates, ses) -> tuple[float, float]:
    """Unweighted mean of independent system estimates and its standard error."""
    return float(np.mean(estimates)), float(np.sqrt(np.sum(np.square(ses))) / len(ses))


def senate_weights(frame: pd.DataFrame) -> np.ndarray:
    """Final and replicate weights rescaled to sum to 1 within each system (equal contribution)."""
    weights = frame[[WEIGHT] + REPS].to_numpy(float)
    codes = pd.Categorical(frame[SYSTEM]).codes
    sums = np.zeros((codes.max() + 1, weights.shape[1]))
    np.add.at(sums, codes, weights)
    return weights / sums[codes]


def wls(y: np.ndarray, x: np.ndarray, w: np.ndarray) -> np.ndarray:
    root = np.sqrt(w)
    return np.linalg.lstsq(x * root[:, None], y * root, rcond=None)[0]


def design_matrix(frame: pd.DataFrame, numeric: list[str], categorical: tuple[str, ...] = ()) -> pd.DataFrame:
    """Intercept, numeric predictors, dummies of categorical predictors and system fixed effects."""
    parts = [pd.Series(1.0, index=frame.index, name="Intercept"), frame[list(numeric)].astype(float)]
    for var in categorical:
        parts.append(pd.get_dummies(frame[var].astype(int), prefix=var, drop_first=True, dtype=float))
    parts.append(pd.get_dummies(frame[SYSTEM], prefix="system", drop_first=True, dtype=float))
    return pd.concat(parts, axis=1)


def pooled_regression(frame: pd.DataFrame, outcome: str, numeric: list[str],
                      categorical: tuple[str, ...] = (), standardise: bool = True,
                      weights=None, full: bool = False):
    """Weighted least squares with system fixed effects and BRR-Fay standard errors.

    By default every system contributes equally (weights rescaled within system); the outcome is
    standardised with the weighted mean and SD of the model sample when standardise is True.
    With full=True the replicate coefficients are returned as well (for contrasts and products).
    """
    sub = frame.dropna(subset=[outcome, *numeric, *categorical])
    w = senate_weights(sub) if weights is None else weights(sub)
    y = sub[outcome].to_numpy(float)
    if standardise:
        mean = np.average(y, weights=w[:, 0])
        y = (y - mean) / np.sqrt(np.average((y - mean) ** 2, weights=w[:, 0]))
    x = design_matrix(sub, numeric, categorical)
    xm = x.to_numpy(float)
    b0 = wls(y, xm, w[:, 0])
    reps = np.array([wls(y, xm, w[:, r]) for r in range(1, w.shape[1])])
    se = np.sqrt(((reps - b0) ** 2).sum(axis=0) / (len(REPS) * (1 - FAY) ** 2))
    out = pd.DataFrame({"term": x.columns, "beta": b0, "se": se})
    out["ci_low"], out["ci_high"] = out["beta"] - 1.96 * out["se"], out["beta"] + 1.96 * out["se"]
    out["p"] = 2 * stats.norm.sf(np.abs(out["beta"] / out["se"]))
    out["n"] = len(sub)
    centred = y - np.average(y, weights=w[:, 0])
    out["r2"] = 1 - np.average((y - xm @ b0) ** 2, weights=w[:, 0]) / np.average(centred ** 2, weights=w[:, 0])
    if full:
        return out, pd.DataFrame(reps, columns=x.columns)
    return out


def brr_se(estimate: float, replicates) -> float:
    """BRR-Fay standard error of a derived quantity from its replicate estimates."""
    return float(np.sqrt(((np.asarray(replicates, dtype=float) - estimate) ** 2).sum() / (len(REPS) * (1 - FAY) ** 2)))


def pooled_share(frame: pd.DataFrame, flag: np.ndarray) -> tuple[float, float]:
    """Equal-contribution pooled percentage of flagged respondents with BRR-Fay standard error."""
    w = senate_weights(frame)
    est = 100 * (w * flag[:, None]).sum(axis=0) / w.sum(axis=0)
    return float(est[0]), float(np.sqrt(((est[1:] - est[0]) ** 2).sum() / (len(REPS) * (1 - FAY) ** 2)))


def wlogit(y: np.ndarray, x: np.ndarray, w: np.ndarray, start: np.ndarray | None = None) -> np.ndarray:
    """Weighted logistic regression by Newton-Raphson."""
    b = np.zeros(x.shape[1]) if start is None else start.copy()
    for _ in range(50):
        p = 1 / (1 + np.exp(-(x @ b)))
        step = np.linalg.solve((x * (w * p * (1 - p))[:, None]).T @ x, x.T @ (w * (y - p)))
        b += step
        if np.max(np.abs(step)) < 1e-9:
            break
    return b


def pooled_logit(frame: pd.DataFrame, outcome: str, numeric: list[str],
                 categorical: tuple[str, ...] = ()) -> pd.DataFrame:
    """Weighted logistic regression with system fixed effects, equal system contribution and BRR-Fay SEs."""
    sub = frame.dropna(subset=[outcome, *numeric, *categorical])
    w = senate_weights(sub)
    y = sub[outcome].to_numpy(float)
    x = design_matrix(sub, numeric, categorical)
    xm = x.to_numpy(float)
    b0 = wlogit(y, xm, w[:, 0])
    reps = np.array([wlogit(y, xm, w[:, r], start=b0) for r in range(1, w.shape[1])])
    se = np.sqrt(((reps - b0) ** 2).sum(axis=0) / (len(REPS) * (1 - FAY) ** 2))
    out = pd.DataFrame({"term": x.columns, "beta": b0, "se": se})
    out["odds_ratio"] = np.exp(out["beta"])
    out["ci_low"], out["ci_high"] = np.exp(out["beta"] - 1.96 * out["se"]), np.exp(out["beta"] + 1.96 * out["se"])
    out["p"] = 2 * stats.norm.sf(np.abs(out["beta"] / out["se"]))
    out["n"] = len(sub)
    return out


def holm(pvalues) -> np.ndarray:
    """Holm step-down adjusted p-values."""
    p = np.asarray(pvalues, dtype=float)
    adjusted, running = np.empty(len(p)), 0.0
    for rank, idx in enumerate(np.argsort(p)):
        running = max(running, (len(p) - rank) * p[idx])
        adjusted[idx] = min(1.0, running)
    return adjusted

