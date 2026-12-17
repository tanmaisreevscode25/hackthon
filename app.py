from datetime import datetime, timedelta

import streamlit as st

from invoiceIQ.upload import render_upload_module


st.set_page_config(
    page_title="InvoiceIQ | Finance Intelligence",
    page_icon="✳",
    layout="wide",
    initial_sidebar_state="expanded",
)


st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --canvas: #080d18;
        --panel: #0e1625;
        --panel-raised: #121c2d;
        --line: rgba(157, 177, 211, .11);
        --muted: #8290a9;
        --text: #edf3ff;
        --blue: #5798ff;
        --purple: #a78bfa;
        --green: #42d6a0;
        --amber: #ffbf69;
    }

    html, body, [class*="css"], .stApp {
        font-family: 'DM Sans', sans-serif;
        color: var(--text);
    }
    .stApp {
        background:
            radial-gradient(ellipse at 74% -16%, rgba(68, 105, 204, .15), transparent 34%),
            radial-gradient(ellipse at 10% 12%, rgba(99, 68, 178, .08), transparent 28%),
            var(--canvas);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stToolbar"] { right: 1rem; }
    [data-testid="stMain"] .block-container {
        max-width: 1540px;
        padding: 2rem 2.4rem 3rem;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d1421 0%, #0a111d 100%);
        border-right: 1px solid rgba(157,177,211,.10);
    }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1.25rem; }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
        color: #8492a9;
    }
    [data-testid="stSidebar"] .stRadio label {
        border-radius: 10px;
        border: 1px solid transparent;
        padding: .5rem .65rem;
        transition: background .2s ease, border-color .2s ease;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label > div:first-child {
        display: none;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
        background: rgba(82, 124, 201, .13);
        border-color: rgba(105, 149, 229, .18);
    }
    [data-testid="stSidebar"] .stRadio label p {
        color: #aab6c9;
        font-weight: 500;
    }
    [data-testid="stSidebar"] .stRadio [data-testid="stWidgetLabel"] {
        display: none;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] > div { gap: .25rem; }

    h1, h2, h3, h4 {
        font-family: 'Manrope', sans-serif !important;
        letter-spacing: -.035em;
        color: var(--text);
    }
    h1 { font-size: clamp(1.7rem, 2.6vw, 2.35rem) !important; }
    h2 { font-size: 1.16rem !important; }
    .eyebrow {
        color: #8392aa;
        text-transform: uppercase;
        letter-spacing: .13em;
        font-size: .68rem;
        font-weight: 700;
    }
    .brand {
        display: flex;
        align-items: center;
        gap: 11px;
        padding: 5px 5px 24px;
    }
    .brand-mark {
        width: 39px;
        height: 39px;
        border-radius: 13px;
        display: grid;
        place-items: center;
        background: linear-gradient(145deg, #64a7ff, #7868ed);
        box-shadow: 0 8px 26px rgba(79, 120, 255, .28);
        color: white;
        font: 800 20px 'Manrope', sans-serif;
    }
    .brand-name {
        color: #f3f6ff;
        font: 800 17px 'Manrope', sans-serif;
        letter-spacing: -.045em;
        line-height: 1.1;
    }
    .brand-caption { color: #7e8ba2; font-size: 10px; margin-top: 4px; }
    .sidebar-label {
        color: #62718a;
        font-size: 10px;
        font-weight: 700;
        letter-spacing: .14em;
        margin: 4px 0 10px 8px;
        text-transform: uppercase;
    }
    .sidebar-plan {
        margin-top: 26px;
        padding: 15px;
        border-radius: 15px;
        border: 1px solid rgba(129,153,190,.13);
        background: linear-gradient(145deg, rgba(42,57,84,.58), rgba(17,26,42,.65));
    }
    .sidebar-plan-title { color: #e7edfa; font-weight: 700; font-size: 12px; }
    .sidebar-plan-copy { color: #8491a8; font-size: 11px; line-height: 1.6; margin: 6px 0 12px; }
    .plan-track { height: 5px; background: #222f43; border-radius: 6px; overflow: hidden; }
    .plan-fill { height: 100%; width: 68%; border-radius: 6px; background: linear-gradient(90deg, #5798ff, #9b85fa); }
    .sidebar-user {
        display: flex;
        gap: 10px;
        align-items: center;
        border-top: 1px solid var(--line);
        margin-top: 22px;
        padding: 18px 5px 5px;
    }
    .avatar {
        width: 34px; height: 34px; border-radius: 11px;
        display: grid; place-items: center;
        color: #d7ddff; font-weight: 700; font-size: 11px;
        background: linear-gradient(145deg, #3e507b, #5e4d91);
    }
    .user-name { font-size: 12px; font-weight: 700; color: #e2e8f4; }
    .user-role { font-size: 10px; color: #7f8ba2; margin-top: 3px; }

    .welcome-row {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        gap: 18px;
        margin-bottom: 24px;
    }
    .welcome-title { margin: 0; color: #f0f4ff; font: 800 clamp(1.5rem, 2.5vw, 2.2rem) 'Manrope', sans-serif; letter-spacing: -.05em; }
    .welcome-subtitle { color: #8d9ab0; font-size: .9rem; margin-top: 8px; }
    .header-meta { display: flex; align-items: center; gap: 10px; padding-top: 4px; }
    .period-chip, .live-chip {
        border: 1px solid var(--line);
        background: rgba(18,28,45,.76);
        border-radius: 10px;
        padding: 9px 12px;
        color: #acb8cb;
        font-size: 11px;
        white-space: nowrap;
    }
    .live-chip { color: #89e0bd; display: flex; gap: 7px; align-items: center; }
    .live-dot { height: 6px; width: 6px; border-radius: 50%; background: #47d6a0; box-shadow: 0 0 10px #47d6a0; }
    .section-heading {
        display: flex; justify-content: space-between; align-items: center;
        gap: 12px; margin: 27px 0 13px;
    }
    .section-title { color: #e9effb; font: 700 15px 'Manrope', sans-serif; letter-spacing: -.025em; }
    .section-note { color: #7e8ba2; font-size: 11px; }
    .card {
        border: 1px solid var(--line);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(17,27,43,.96), rgba(12,20,33,.98));
        box-shadow: 0 12px 35px rgba(0,0,0,.13), inset 0 1px rgba(255,255,255,.018);
        padding: 18px;
        height: 100%;
    }
    [data-testid="stVerticalBlockBorderWrapper"] {
        border: 1px solid var(--line);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(17,27,43,.96), rgba(12,20,33,.98));
        box-shadow: 0 12px 35px rgba(0,0,0,.13), inset 0 1px rgba(255,255,255,.018);
        padding: 18px;
        height: 100%;
    }
    [data-testid="stVerticalBlockBorderWrapper"] > div { border: 0 !important; }
    .stat-card {
        min-height: 137px;
        position: relative;
        overflow: hidden;
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 17px 17px 15px;
        background: linear-gradient(145deg, rgba(18,29,47,.96), rgba(12,20,34,.97));
        transition: transform .2s ease, border-color .2s ease;
    }
    .stat-card:hover { transform: translateY(-3px); border-color: rgba(105,149,229,.32); }
    .stat-card:after {
        content: ''; position: absolute; top: -50px; right: -40px; width: 105px; height: 105px;
        border-radius: 50%; background: var(--glow); filter: blur(40px); opacity: .14;
    }
    .stat-top { display: flex; justify-content: space-between; align-items: center; }
    .stat-label { color: #8d9bb2; font-size: 11px; font-weight: 600; }
    .stat-icon {
        width: 29px; height: 29px; display: grid; place-items: center;
        border-radius: 9px; color: var(--accent); background: color-mix(in srgb, var(--accent) 12%, transparent);
        font-size: 14px;
    }
    .stat-value { color: #f0f4fc; font: 800 25px 'Manrope', sans-serif; letter-spacing: -.055em; margin-top: 13px; }
    .stat-foot { display: flex; align-items: center; gap: 6px; margin-top: 5px; color: #8390a5; font-size: 10px; }
    .stat-change { color: #52d2a0; font-weight: 700; }
    .stat-change.warn { color: #ffbf69; }

    .chart-controls { display: flex; gap: 10px; align-items: center; justify-content: flex-end; }
    .chart-wrap { margin-top: 10px; }
    .chart-legend { display: flex; gap: 18px; color: #8d9ab0; font-size: 10px; margin-top: 6px; }
    .legend-item { display: flex; gap: 7px; align-items: center; }
    .legend-mark { width: 7px; height: 7px; border-radius: 50%; }
    .insight-card {
        border-radius: 13px; padding: 14px; margin-top: 11px;
        background: rgba(19,31,49,.86); border: 1px solid rgba(146,164,193,.1);
        transition: border-color .2s ease, transform .2s ease;
    }
    .insight-card:hover { border-color: rgba(120,145,213,.34); transform: translateY(-2px); }
    .insight-head { display: flex; align-items: center; gap: 9px; }
    .insight-icon { width: 28px; height: 28px; display: grid; place-items: center; border-radius: 9px; background: rgba(167,139,250,.13); color: #b7a3ff; font-size: 13px; }
    .insight-type { font-size: 9px; color: #a99af2; text-transform: uppercase; letter-spacing: .1em; font-weight: 700; }
    .insight-body { color: #c4cede; font-size: 11px; line-height: 1.6; margin: 10px 0; }
    .insight-link { color: #79aaff; font-size: 10px; font-weight: 700; }
    .risk-row { display: flex; align-items: center; gap: 11px; padding: 12px 0; border-bottom: 1px solid rgba(147,165,194,.08); }
    .risk-row:last-child { border-bottom: 0; padding-bottom: 2px; }
    .vendor-avatar { width: 34px; height: 34px; flex: 0 0 34px; border-radius: 11px; display: grid; place-items: center; font-size: 11px; font-weight: 800; }
    .vendor-name { color: #e1e8f4; font-size: 11px; font-weight: 700; }
    .vendor-meta { color: #77869e; font-size: 9px; margin-top: 4px; }
    .risk-meter { width: 60px; height: 4px; background: #263248; border-radius: 5px; overflow: hidden; margin-top: 6px; }
    .risk-fill { height: 100%; border-radius: 5px; }
    .risk-score { margin-left: auto; text-align: right; font: 700 12px 'Manrope', sans-serif; }
    .risk-label { font: 500 9px 'DM Sans', sans-serif; margin-top: 3px; }
    .memory-stat { display: flex; justify-content: space-between; color: #8997ae; font-size: 10px; padding-top: 13px; border-top: 1px solid rgba(147,165,194,.08); }
    .memory-number { color: #f0f4fc; font: 700 13px 'Manrope', sans-serif; }
    .memory-quote { border-left: 2px solid #8e7af1; padding-left: 12px; margin: 14px 0; color: #c6cfe0; font-size: 11px; line-height: 1.65; }
    .memory-source { color: #7e8ca4; font-size: 9px; margin-top: 8px; }
    .activity-table { width: 100%; border-collapse: collapse; margin-top: 12px; }
    .activity-table th {
        text-align: left; color: #75839b; font-size: 9px; font-weight: 700;
        text-transform: uppercase; letter-spacing: .1em; padding: 0 10px 11px;
    }
    .activity-table td { border-top: 1px solid rgba(147,165,194,.08); padding: 11px 10px; color: #bfc9d9; font-size: 10px; }
    .activity-table .invoice-id { color: #86b0ff; font-weight: 700; }
    .activity-table .vendor-cell { color: #e3eaf5; font-weight: 600; }
    .status-pill { display: inline-flex; align-items: center; gap: 5px; padding: 4px 8px; border-radius: 20px; font-size: 9px; font-weight: 700; white-space: nowrap; }
    .status-green { color: #6de0b4; background: rgba(66,214,160,.1); }
    .status-blue { color: #8ab8ff; background: rgba(87,152,255,.11); }
    .status-amber { color: #ffc878; background: rgba(255,191,105,.1); }
    .status-red { color: #ff8e9a; background: rgba(255,110,130,.1); }
    .action-card {
        min-height: 125px; border: 1px solid var(--line); border-radius: 15px;
        padding: 16px; background: linear-gradient(145deg, rgba(18,29,47,.96), rgba(12,20,34,.97));
    }
    .action-icon {
        width: 31px; height: 31px; display: grid; place-items: center; border-radius: 10px;
        font-size: 14px; margin-bottom: 12px;
    }
    .action-title { color: #e7edf8; font-size: 11px; font-weight: 700; }
    .action-copy { color: #7f8da4; font-size: 9px; line-height: 1.5; margin-top: 5px; }
    .footer-note { text-align: center; color: #59677d; font-size: 9px; padding: 28px 0 4px; }
    .stButton > button {
        border: 1px solid rgba(110,151,226,.24);
        background: linear-gradient(135deg, rgba(59,109,203,.22), rgba(92,75,170,.22));
        color: #dce8ff;
        border-radius: 10px;
        font-size: 11px;
        font-weight: 700;
        padding: .55rem .85rem;
        transition: all .2s ease;
    }
    .stButton > button:hover { border-color: rgba(119,163,247,.6); color: white; transform: translateY(-1px); }
    [data-testid="stSelectbox"] label, [data-testid="stFileUploader"] label { color: #8d9bb2 !important; font-size: 10px !important; }
    [data-testid="stSelectbox"] > div > div { background: #121d2e; border-color: rgba(157,177,211,.14); border-radius: 9px; min-height: 36px; }
    [data-testid="stFileUploader"] section { background: rgba(19,31,49,.8); border: 1px dashed rgba(125,155,204,.35); border-radius: 12px; }
    .stAlert { background: rgba(20,34,54,.9); border-color: rgba(90,139,220,.25); }
    @media (max-width: 900px) {
        [data-testid="stMain"] .block-container { padding: 1.4rem 1rem 2.2rem; }
        .welcome-row { flex-direction: column; }
        .header-meta { padding-top: 0; }
    }
    @media (max-width: 600px) {
        .activity-table th:nth-child(4), .activity-table td:nth-child(4),
        .activity-table th:nth-child(5), .activity-table td:nth-child(5) { display: none; }
        .period-chip { display: none; }
    }
    @media (max-width: 700px) {
        [data-testid="stHorizontalBlock"]:has(.stat-card) {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def section_heading(title, note=""):
    st.markdown(
        f'<div class="section-heading"><div class="section-title">{title}</div>'
        f'<div class="section-note">{note}</div></div>',
        unsafe_allow_html=True,
    )


def make_chart(period, metric):
    month_sets = {
        "6 months": ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
        "12 months": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    }
    invoice_volume = [790, 930, 870, 1140, 1020, 1285, 1190, 1450, 1300, 1580, 1490, 1810]
    processed_volume = [680, 795, 760, 980, 910, 1120, 1065, 1270, 1195, 1435, 1370, 1665]
    selected_months = month_sets[period]
    offset = 12 - len(selected_months)
    all_values = invoice_volume[offset:]
    all_processed = processed_volume[offset:]
    if metric == "Processed value":
        values = [round(value * 1.74) for value in all_values]
        secondary = [round(value * 1.74) for value in all_processed]
        unit = "$"
    else:
        values = all_values
        secondary = all_processed
        unit = ""
    color = "#65a5ff"

    width, height = 720, 230
    left, right, top, bottom = 42, 12, 16, 32
    plot_width = width - left - right
    plot_height = height - top - bottom
    maximum = max(values) * 1.16

    def point_list(series):
        points = []
        for index, value in enumerate(series):
            x = left + (plot_width * index / max(len(series) - 1, 1))
            y = top + plot_height - (value / maximum) * plot_height
            points.append((x, y))
        return points

    first_points = point_list(values)
    second_points = point_list(secondary)
    first_line = " ".join(f"{x:.1f},{y:.1f}" for x, y in first_points)
    second_line = " ".join(f"{x:.1f},{y:.1f}" for x, y in second_points)
    area = f"{first_line} {right + plot_width:.1f},{top + plot_height:.1f} {left:.1f},{top + plot_height:.1f}"
    grid = []
    for level in range(4):
        y = top + plot_height * level / 3
        grid.append(f'<line x1="{left}" y1="{y:.1f}" x2="{width-right}" y2="{y:.1f}" stroke="#243148" stroke-width="1" stroke-dasharray="3 5"/>')
        label = f"{round(maximum * (1 - level / 3) / 1000, 1):g}k" if maximum >= 1000 else str(round(maximum * (1 - level / 3)))
        grid.append(f'<text x="0" y="{y + 3:.1f}" fill="#68768e" font-size="9" font-family="DM Sans">{label}</text>')
    month_labels = []
    for index, month in enumerate(selected_months):
        x = left + (plot_width * index / max(len(selected_months) - 1, 1))
        month_labels.append(f'<text x="{x:.1f}" y="{height-7}" text-anchor="middle" fill="#75839b" font-size="9" font-family="DM Sans">{month}</text>')
    dots = []
    for index, (x, y) in enumerate(first_points):
        formatted = f"${values[index]:,}" if unit else f"{values[index]:,}"
        dots.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.3" fill="{color}" stroke="#101928" stroke-width="2">'
            f'<title>{selected_months[index]}: {formatted}</title></circle>'
        )
    return (
        f'<svg viewBox="0 0 {width} {height}" role="img" aria-label="{metric} by month" '
        f'style="width:100%;height:auto;overflow:visible">'
        '<defs><linearGradient id="chartFill" x1="0" x2="0" y1="0" y2="1">'
        f'<stop offset="0%" stop-color="{color}" stop-opacity=".2"/><stop offset="100%" stop-color="{color}" stop-opacity="0"/>'
        '</linearGradient></defs>'
        + "".join(grid)
        + f'<polygon points="{area}" fill="url(#chartFill)"/>'
        + f'<polyline points="{second_line}" fill="none" stroke="#a78bfa" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".8"/>'
        + f'<polyline points="{first_line}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
        + "".join(dots)
        + "".join(month_labels)
        + "</svg>"
    )


def stat_card(label, value, icon, accent, change, note, warning=False):
    change_class = "stat-change warn" if warning else "stat-change"
    return (
        f'<div class="stat-card" style="--accent:{accent};--glow:{accent}">'
        f'<div class="stat-top"><div class="stat-label">{label}</div><div class="stat-icon">{icon}</div></div>'
        f'<div class="stat-value">{value}</div>'
        f'<div class="stat-foot"><span class="{change_class}">{change}</span><span>{note}</span></div>'
        "</div>"
    )


def render_stats():
    cards = [
        ("Total invoices", "12,846", "▤", "#69a8ff", "↑ 12.8%", "vs. last month", False),
        ("Processed", "11,204", "✓", "#48d6a2", "↑ 8.4%", "auto-cleared", False),
        ("Pending review", "1,428", "◷", "#ffbf69", "↓ 3.2%", "awaiting review", False),
        ("Exceptions", "186", "⚑", "#ff8194", "↓ 18.6%", "vs. last month", False),
        ("Duplicates", "28", "⧉", "#b497ff", "↑ 4 flagged", "this month", True),
    ]
    columns = st.columns(5, gap="small")
    for column, item in zip(columns, cards):
        with column:
            st.markdown(stat_card(*item), unsafe_allow_html=True)


def render_analytics():
    with st.container():
        section_heading("Monthly invoice analytics", "Invoice flow at a glance")
        chart_col, insight_col = st.columns([1.9, 1], gap="medium")
        with chart_col:
            with st.container(border=True):
                control_a, control_b = st.columns([1, 1], gap="small")
                with control_a:
                    st.markdown('<div class="eyebrow" style="padding-top:10px">Throughput overview</div>', unsafe_allow_html=True)
                with control_b:
                    filter_a, filter_b = st.columns(2, gap="small")
                    with filter_a:
                        period = st.selectbox("Period", ["6 months", "12 months"], label_visibility="collapsed", key="chart_period")
                    with filter_b:
                        metric = st.selectbox("Metric", ["Invoice volume", "Processed value"], label_visibility="collapsed", key="chart_metric")
                st.markdown(f'<div class="chart-wrap">{make_chart(period, metric)}</div>', unsafe_allow_html=True)
                st.markdown(
                    '<div class="chart-legend"><span class="legend-item"><i class="legend-mark" style="background:#65a5ff"></i>Total invoices</span>'
                    '<span class="legend-item"><i class="legend-mark" style="background:#a78bfa"></i>Processed</span>'
                    '<span style="margin-left:auto;color:#68768e">Hover points for details</span></div>',
                    unsafe_allow_html=True,
                )
        with insight_col:
            with st.container(border=True):
                st.markdown(
                    '<div style="display:flex;justify-content:space-between;align-items:center">'
                    '<div class="section-title">AI insights</div><span class="status-pill status-blue">✦ 3 new</span></div>'
                    '<div class="insight-card"><div class="insight-head"><div class="insight-icon">⌁</div><div class="insight-type">Unusual billing pattern</div></div>'
                    '<div class="insight-body"><b>Northstar Logistics</b> invoiced 34% above its 90-day average. Three invoices share the same weekend surcharge pattern.</div>'
                    '<div class="insight-link">Review pattern&nbsp; ↗</div></div>'
                    '<div class="insight-card"><div class="insight-head"><div class="insight-icon" style="color:#76dfb8;background:rgba(66,214,160,.11)">↗</div><div class="insight-type" style="color:#73d8b2">Spend anomaly detected</div></div>'
                    '<div class="insight-body">Cloud infrastructure spend rose <b>22% month-over-month</b>, concentrated in two recently expanded service tiers.</div>'
                    '<div class="insight-link" style="color:#72dbb3">Explore spend drivers&nbsp; ↗</div></div>'
                    '<div class="insight-card"><div class="insight-head"><div class="insight-icon" style="color:#ffcb78;background:rgba(255,191,105,.12)">◎</div><div class="insight-type" style="color:#ffc674">Early payment opportunity</div></div>'
                    '<div class="insight-body"><b>14 invoices</b> qualify for early-payment discounts, with estimated savings of <b>$8,420</b>.</div>'
                    '<div class="insight-link" style="color:#ffca7b">View opportunities&nbsp; ↗</div></div>',
                    unsafe_allow_html=True,
                )


def render_vendor_and_memory():
    vendor_col, memory_col = st.columns([1.15, 1], gap="medium")
    with vendor_col:
        section_heading("Vendor intelligence", "Risk signals across your vendor base")
        with st.container(border=True):
            vendors = [
                ("NS", "Northstar Logistics", "42 invoices · $84,290", 82, "#ffbd68", "Elevated"),
                ("AC", "Apex Cloud Systems", "28 invoices · $62,840", 94, "#52d7a3", "Low risk"),
                ("VM", "Vertex Manufacturing", "19 invoices · $47,110", 67, "#ffbd68", "Watch"),
                ("PL", "Pinnacle Office Group", "36 invoices · $31,780", 97, "#52d7a3", "Low risk"),
            ]
            for initials, name, meta, score, color, label in vendors:
                st.markdown(
                    f'<div class="risk-row"><div class="vendor-avatar" style="color:{color};background:{color}18">{initials}</div>'
                    f'<div style="flex:1;min-width:0"><div class="vendor-name">{name}</div><div class="vendor-meta">{meta}</div>'
                    f'<div class="risk-meter"><div class="risk-fill" style="width:{score}%;background:{color}"></div></div></div>'
                    f'<div class="risk-score" style="color:{color}">{score}<div class="risk-label">{label}</div></div></div>',
                    unsafe_allow_html=True,
                )
            st.markdown(
                '<div style="padding-top:10px;color:#7caaff;font-size:10px;font-weight:700">Explore vendor portfolio&nbsp; ↗</div>',
                unsafe_allow_html=True,
            )
    with memory_col:
        section_heading("Hindsight memory", "Resolution knowledge that compounds")
        st.markdown(
            '<div class="card"><div style="display:flex;justify-content:space-between;align-items:center">'
            '<div><div class="eyebrow">Learned from your team</div><div style="font:800 25px Manrope;color:#f0f4fc;margin-top:8px">2,481 <span style="font:500 11px \'DM Sans\';color:#8997ae">resolutions remembered</span></div></div>'
            '<div class="stat-icon" style="--accent:#b497ff;color:#b497ff;background:rgba(167,139,250,.12);width:38px;height:38px">✧</div></div>'
            '<div class="memory-quote">“Freight surcharges from Northstar Logistics are valid when a delivery spans multiple regional hubs. Verify the route manifest before flagging.”'
            '<div class="memory-source">LEARNED FROM RESOLUTION&nbsp; <b style="color:#a99af2">#RES-2048</b>&nbsp; ·&nbsp; 2 days ago</div></div>'
            '<div class="memory-stat"><span>Similar cases auto-resolved</span><span class="memory-number">87%</span></div>'
            '<div class="memory-stat"><span>Team review time saved</span><span class="memory-number">142 hrs</span></div>'
            '<div class="memory-stat"><span>Memory confidence</span><span class="memory-number" style="color:#65d9ad">94.2%</span></div></div>',
            unsafe_allow_html=True,
        )


def render_activity():
    section_heading("Recent invoice activity", "Latest changes across your workspace")
    today = datetime.now()
    rows = [
        (f"INV-{today.year}-0842", "Apex Cloud Systems", today.strftime("%b %d, %Y"), "$12,840.00", "Auto-approved", "green"),
        (f"INV-{today.year}-0841", "Northstar Logistics", (today - timedelta(days=1)).strftime("%b %d, %Y"), "$8,420.50", "Needs review", "amber"),
        (f"INV-{today.year}-0840", "Vertex Manufacturing", (today - timedelta(days=1)).strftime("%b %d, %Y"), "$24,180.00", "Exception", "red"),
        (f"INV-{today.year}-0839", "Pinnacle Office Group", (today - timedelta(days=2)).strftime("%b %d, %Y"), "$2,340.00", "Processed", "blue"),
        (f"INV-{today.year}-0838", "Apex Cloud Systems", (today - timedelta(days=2)).strftime("%b %d, %Y"), "$6,750.00", "Duplicate flagged", "amber"),
    ]
    body = []
    for invoice_id, vendor, date, amount, status, status_color in rows:
        body.append(
            f'<tr><td class="invoice-id">{invoice_id}</td><td class="vendor-cell">{vendor}</td><td>{date}</td>'
            f'<td>{amount}</td><td><span class="status-pill status-{status_color}">{status}</span></td><td style="color:#78869e">•••</td></tr>'
        )
    st.markdown(
        '<div class="card" style="padding:17px 14px"><table class="activity-table"><thead><tr>'
        '<th>Invoice ID</th><th>Vendor</th><th>Date</th><th>Amount</th><th>Status</th><th></th>'
        '</tr></thead><tbody>' + "".join(body) + '</tbody></table></div>',
        unsafe_allow_html=True,
    )


def render_quick_actions():
    section_heading("Quick actions", "Move work forward in a few clicks")
    action_cols = st.columns(3, gap="small")
    actions = [
        ("Upload invoice", "Add a PDF, scan, or image to your queue.", "↑", "#70aaff", "upload"),
        ("Analyze invoice", "Run AI extraction and exception checks.", "✦", "#b49aff", "analyze"),
        ("View exceptions", "Review invoices that need your attention.", "⚑", "#ffbd68", "exceptions"),
    ]
    for column, (title, copy, icon, color, action) in zip(action_cols, actions):
        with column:
            st.markdown(
                f'<div class="action-card"><div class="action-icon" style="color:{color};background:{color}1b">{icon}</div>'
                f'<div class="action-title">{title}</div><div class="action-copy">{copy}</div></div>',
                unsafe_allow_html=True,
            )
            if action == "upload":
                if st.button("Choose a file  ↗", key="upload_invoice", width="stretch"):
                    st.session_state["show_uploader"] = not st.session_state.get("show_uploader", False)
            elif action == "analyze":
                if st.button("Start analysis  ↗", key="analyze_invoice", width="stretch"):
                    st.session_state["show_uploader"] = True
            else:
                if st.button("Open exception queue  ↗", key="view_exceptions", width="stretch"):
                    st.session_state["pending_navigation"] = "Invoice Queue"
                    st.rerun()
    if st.session_state.get("show_uploader", False):
        render_upload_module()


st.sidebar.markdown(
    '<div class="brand"><div class="brand-mark">i</div><div><div class="brand-name">InvoiceIQ</div>'
    '<div class="brand-caption">FINANCE INTELLIGENCE</div></div></div>',
    unsafe_allow_html=True,
)
st.sidebar.markdown('<div class="sidebar-label">Workspace</div>', unsafe_allow_html=True)
pages = ["Overview", "Invoice Queue", "Vendors", "AI Insights", "Hindsight Memory", "Settings"]
if st.session_state.pop("pending_navigation", None) == "Invoice Queue":
    st.session_state["navigation"] = "Invoice Queue"
active_page = st.sidebar.radio("Navigation", pages, key="navigation", label_visibility="collapsed")
st.sidebar.markdown(
    '<div class="sidebar-plan"><div class="sidebar-plan-title">✦&nbsp; AI processing</div>'
    '<div class="sidebar-plan-copy">Your workspace has processed 68% of its monthly invoice volume.</div>'
    '<div class="plan-track"><div class="plan-fill"></div></div>'
    '<div style="display:flex;justify-content:space-between;color:#72819a;font-size:9px;margin-top:8px"><span>8,420 of 12,400</span><span>68%</span></div></div>'
    '<div class="sidebar-user"><div class="avatar">SC</div><div><div class="user-name">Sarah Chen</div>'
    '<div class="user-role">Finance Administrator</div></div><div style="margin-left:auto;color:#79879e">⌄</div></div>',
    unsafe_allow_html=True,
)

today = datetime.now()
page_titles = {
    "Overview": "Welcome to InvoiceIQ – Smart Finance Intelligence.",
    "Invoice Queue": "Invoice Queue",
    "Vendors": "Vendor Intelligence",
    "AI Insights": "AI Insights",
    "Hindsight Memory": "Hindsight Memory",
    "Settings": "Workspace Settings",
}
st.markdown(
    f'<div class="welcome-row"><div><div class="eyebrow" style="margin-bottom:8px">{today.strftime("%A, %B %d, %Y").upper()}&nbsp; ·&nbsp; FINANCE OVERVIEW</div>'
    f'<h1 class="welcome-title">{page_titles[active_page]}</h1>'
    '<div class="welcome-subtitle">Your accounts payable command center — intelligence behind every invoice.</div></div>'
    '<div class="header-meta"><div class="live-chip"><span class="live-dot"></span> Systems operational</div>'
    f'<div class="period-chip">⌑&nbsp; {today.strftime("%b 1")} – {today.strftime("%b %d, %Y")}</div></div></div>',
    unsafe_allow_html=True,
)

if active_page == "Settings":
    st.markdown(
        '<div class="card"><div class="section-title">Workspace settings</div>'
        '<div class="section-note" style="margin-top:8px">Your InvoiceIQ workspace is ready. Connect your accounting platform and invoice sources to get started.</div></div>',
        unsafe_allow_html=True,
    )
else:
    render_stats()
    if active_page == "Overview":
        render_analytics()
        render_vendor_and_memory()
        render_activity()
        render_quick_actions()
    elif active_page == "Invoice Queue":
        render_activity()
        section_heading("Exception triage", "Invoices prioritized by confidence and impact")
        st.info("186 exceptions are ready for review. Choose an invoice above to inspect its evidence and suggested resolution.")
        render_quick_actions()
    elif active_page == "Vendors":
        render_vendor_and_memory()
        render_activity()
    elif active_page == "AI Insights":
        render_analytics()
        render_activity()
    elif active_page == "Hindsight Memory":
        render_vendor_and_memory()
        render_activity()

st.markdown(
    '<div class="footer-note">InvoiceIQ&nbsp; ·&nbsp; AI-powered accounts payable exception agent&nbsp; ·&nbsp; Demo workspace</div>',
    unsafe_allow_html=True,
)
