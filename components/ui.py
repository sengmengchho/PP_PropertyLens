import html

import streamlit as st

from components.icons import icon_svg


# =========================================================
# SECTION HEADER
# =========================================================

def section_header(
    title,
    subtitle=None,
    icon=None,
):
    icon_html = icon_svg(icon, 22) if icon else ""
    st.markdown(
        f'<div class="pp-section-header">'
        f"<h2>{icon_html}<span>{title}</span></h2>"
        f"</div>",
        unsafe_allow_html=True,
    )
    if subtitle:
        st.caption(subtitle)


# =========================================================
# HERO BANNER
# =========================================================

def hero_banner(title, description, caption=None):
    caption_html = ""
    if caption:
        caption_html = f"<p>{caption}</p>"

    st.markdown(
        f'<div class="pp-hero">'
        f"<h1>{title}</h1>"
        f"<p>{description}</p>"
        f"{caption_html}"
        f"</div>",
        unsafe_allow_html=True,
    )


# =========================================================
# HEADING WITH ICON
# =========================================================

def heading_with_icon(title, icon, level=3):
    """Render a heading with a Lucide icon beside it."""
    size = 22 if level <= 2 else 20 if level == 3 else 18
    st.markdown(
        f'<h{level} class="pp-heading-with-icon">'
        f"{icon_svg(icon, size)}"
        f"<span>{title}</span>"
        f"</h{level}>",
        unsafe_allow_html=True,
    )


# =========================================================
# METRIC CARDS ROW
# =========================================================

def metric_cards(
    items,
    columns=None,
):
    """Render a row of metric cards.

    items: list of dicts with keys:
        - label: str
        - value: str
        - icon: str (optional, Lucide icon name)
    """
    n = len(items)
    cols = columns or st.columns(n, gap="medium")

    for col, item in zip(cols, items):
        icon_html = ""
        if item.get("icon"):
            icon_html = (
                f'<span class="pp-metric-icon">'
                f"{icon_svg(item['icon'], 24)}"
                f"</span>"
            )

        with col:
            st.markdown(
                f'<div class="pp-metric-card">'
                f"{icon_html}"
                f'<div class="pp-metric-label">'
                f"{item['label']}"
                f"</div>"
                f'<div class="pp-metric-value">'
                f"{item['value']}"
                f"</div>"
                f"</div>",
                unsafe_allow_html=True,
            )


# =========================================================
# LARGE METRIC CARDS (2-3 columns)
# =========================================================

def metric_cards_large(items, gap="large"):
    n = len(items)
    cols = st.columns(n, gap=gap)

    for col, item in zip(cols, items):
        icon_html = ""
        if item.get("icon"):
            icon_html = (
                f'<span class="pp-metric-icon">'
                f"{icon_svg(item['icon'], 26)}"
                f"</span>"
            )

        with col:
            st.markdown(
                f'<div class="pp-metric-card">'
                f"{icon_html}"
                f'<div class="pp-metric-label">'
                f"{item['label']}"
                f"</div>"
                f'<div class="pp-metric-value pp-metric-value-lg">'
                f"{item['value']}"
                f"</div>"
                f"</div>",
                unsafe_allow_html=True,
            )


# =========================================================
# PRICE DISPLAY (centered main price)
# =========================================================

def price_display(
    price,
    label="ESTIMATED ASKING PRICE",
    subtitle=None,
):
    subtitle_html = ""
    if subtitle:
        subtitle_html = (
            f'<div class="pp-price-sub">{subtitle}</div>'
        )

    st.markdown(
        f'<div class="pp-price-main">'
        f'<div class="pp-price-label">{label}</div>'
        f'<div class="pp-price-value">'
        f"${price:,.0f}"
        f"</div>"
        f"{subtitle_html}"
        f"</div>",
        unsafe_allow_html=True,
    )


# =========================================================
# PRICE RANGE DISPLAY
# =========================================================

def price_range_display(lower, upper):
    st.markdown(
        f'<div class="pp-range-wrapper">'
        f'<div class="pp-range-title">Estimated Price Range</div>'
        f'<div class="pp-range-row">'
        f'<div class="pp-range-box">'
        f'<div class="pp-range-label">Lower</div>'
        f'<div class="pp-range-value">${lower:,.0f}</div>'
        f'</div>'
        f'<div class="pp-range-arrow">'
        f"{icon_svg('arrow-right', 24)}"
        f"</div>"
        f'<div class="pp-range-box">'
        f'<div class="pp-range-label">Upper</div>'
        f'<div class="pp-range-value">${upper:,.0f}</div>'
        f'</div>'
        f'</div>'
        f'</div>',
        unsafe_allow_html=True,
    )


# =========================================================
# IMPACT BADGE
# =========================================================

_IMPACT_STYLES = {
    "strong": ("pp-badge-blue", "High impact"),
    "moderate": ("pp-badge-violet", "Medium impact"),
    "small": ("pp-badge-slate", "Low impact"),
    "very small": ("pp-badge-slate", "Minimal impact"),
}


def impact_label(level):
    """Return the user-facing label for an impact strength."""
    key = str(level).strip().lower()
    return _IMPACT_STYLES.get(key, ("pp-badge-slate", str(level)))[1]


def impact_badge(level):
    """Return a neutral impact badge.

    Impact strength is not inherently good or bad, so it should not use
    red/green semantics. Direction is shown separately with the dollar effect.
    """
    key = str(level).strip().lower()
    cls, label = _IMPACT_STYLES.get(
        key, ("pp-badge-slate", str(level))
    )
    return f'<span class="pp-badge {cls}">{label}</span>'


def badge_with_icon(label, icon, color="blue"):
    """Render a centered badge with a Lucide icon."""
    return (
        f'<div class="pp-badge-wrap">'
        f'<span class="pp-badge pp-badge-{color}">'
        f"{icon_svg(icon, 14)}"
        f"<span>{label}</span>"
        f"</span>"
        f"</div>"
    )


# =========================================================
# FACTOR CARD (estimate explanation)
# =========================================================

def factor_card(icon, name, value, direction, impact_level):
    """Render one explanation card with direction and impact strength."""
    return (
        f'<div class="pp-factor-card">'
        f'<div class="pp-factor-icon">{icon_svg(icon, 26)}</div>'
        f'<div class="pp-factor-name">{html.escape(str(name))}</div>'
        f'<div class="pp-factor-value">{html.escape(str(value))}</div>'
        f'<div class="pp-factor-direction">{html.escape(str(direction))}</div>'
        f'<div class="pp-factor-impact">'
        f"{impact_badge(impact_level)}"
        f"</div>"
        f"</div>"
    )


# =========================================================
# PROPERTY DETAIL ITEM
# =========================================================

def detail_item(icon, label, value):
    return (
        f'<div class="pp-detail-item">'
        f'<span class="pp-detail-icon">'
        f"{icon_svg(icon, 18)}"
        f"</span>"
        f"<div>"
        f'<div class="pp-detail-label">{label}</div>'
        f'<div class="pp-detail-value">{value}</div>'
        f"</div>"
        f"</div>"
    )


# =========================================================
# DISCLAIMER
# =========================================================

def disclaimer(text):
    st.markdown(
        f'<div class="pp-disclaimer">'
        f"{icon_svg('info', 14)}"
        f"<span>{text}</span>"
        f"</div>",
        unsafe_allow_html=True,
    )


# =========================================================
# STEP CARD (for methodology)
# =========================================================

def step_card(number, title, description):
    return (
        f'<div class="pp-step-card">'
        f'<div class="pp-step-number">{number}</div>'
        f'<div class="pp-step-title">{title}</div>'
        f'<div class="pp-step-desc">{description}</div>'
        f"</div>"
    )


# =========================================================
# RECOMMENDATION CARD
# =========================================================

_REC_ACCENT_COLORS = {
    "pp-rec-blue": "#2563EB",
    "pp-rec-green": "#16A34A",
    "pp-rec-violet": "#7C3AED",
    "pp-rec-amber": "#D97706",
}


def recommendation_card(
    accent_class,
    title,
    district,
    metrics,
    icon=None,
):
    """Build a recommendation card HTML string.

    accent_class: one of pp-rec-blue, pp-rec-green, pp-rec-violet, pp-rec-amber
    metrics: list of (label, value) tuples
    """
    metrics_html = "".join(
        f'<div style="margin-top:0.3rem;">'
        f'<span style="font-size:0.75rem;color:#64748B;">'
        f"{label}: "
        f"</span>"
        f'<span style="font-size:0.9rem;font-weight:600;color:#1E293B;">'
        f"{value}"
        f"</span>"
        f"</div>"
        for label, value in metrics
    )

    icon_html = ""
    if icon:
        icon_color = _REC_ACCENT_COLORS.get(accent_class, "#2563EB")
        icon_html = icon_svg(icon, 15, color=icon_color)

    return (
        f'<div class="pp-rec-card {accent_class}">'
        f'<div class="pp-rec-title">{icon_html}<span>{title}</span></div>'
        f'<div style="font-size:1.2rem;font-weight:700;'
        f"color:#0F172A;margin-bottom:0.5rem;\">"
        f"{district}"
        f"</div>"
        f"{metrics_html}"
        f"</div>"
    )
