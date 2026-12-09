from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=780, y=66, panel="Overview",
        title="The big picture",
        text=(
            "This figure compares two representative compromise pathway "
            "strategies, one from each set: the **Baseline compromise** "
            "(green) and the **IU compromise** (dark brown). Each was chosen "
            "with a **Social Planner** approach that minimizes the distance to "
            "the highest attainable robustness across all three utilities. "
            "Both are highly cooperative strategies built around shared "
            "infrastructure investment. Panels (a) to (c) show each utility's "
            "WC10 performance tradeoffs; panel (d) shows robustness; panel (e) "
            "shows maximum performance degradation. All other strategies are "
            "shown in light grey for context. Everything is evaluated with the "
            "IU Optimization's worst-case 10th-percentile formulation."
        ),
    ),
    dict(
        id="panel_a_watertown", x=806, y=309, panel="(a) Watertown",
        title="Watertown: the IU compromise invests most in infrastructure",
        text=(
            "The IU compromise gives Watertown the highest infrastructure net "
            "present cost. Watertown has the highest supply-to-demand ratio in "
            "the Sedento Valley and the largest Lake Michael allocation, and it "
            "can access those resources directly through its water treatment "
            "plant. New supply infrastructure there, mainly treatment plant "
            "expansions, raises the whole region's robustness by letting more "
            "water flow to Dryville and Fallsland as treated transfers. The "
            "transfer revenue in turn helps Watertown stay reliable and "
            "financially solvent."
        ),
    ),
    dict(
        id="panel_b_dryville", x=806, y=970, panel="(b) Dryville",
        title="Dryville: lower drought mitigation cost under the IU compromise",
        text=(
            "The Baseline compromise consistently incurs higher drought "
            "mitigation costs than the IU compromise. For Dryville the IU "
            "compromise keeps restriction frequency and drought mitigation "
            "cost low while keeping high reliability."
        ),
    ),
    dict(
        id="panel_c_fallsland", x=1302, y=1477, panel="(c) Fallsland",
        title="Fallsland bears the Baseline compromise's financial risk",
        text=(
            "Under the Baseline compromise, utilities must manage short-term "
            "revenue losses while carrying a large debt burden from costly "
            "infrastructure. Fallsland feels this most strongly, with a drought "
            "mitigation cost of **25% of its annual volumetric revenue**. The "
            "IU compromise keeps Fallsland's drought mitigation cost much "
            "lower, and Fallsland incurs only minimal infrastructure costs "
            "because Watertown's investment supplies it through transfers."
        ),
    ),
    dict(
        id="axis_labels", x=806, y=1764, panel="Axes",
        title="Reading the WC10 performance axes",
        text=(
            "Each parallel axis is one objective evaluated under worst-case "
            "10th-percentile (WC10) conditions: Reliability, Restriction "
            "frequency, Infrastructure NPC, Peak financial cost, and Drought "
            "mitigation cost. Lower on each axis is better."
        ),
    ),
    dict(
        id="legend", x=794, y=1940, panel="Legend",
        title="Colors and markers",
        text=(
            "Green line and circle = the Baseline compromise. Dark brown line "
            "and circle = the IU compromise. Light grey = all other strategies. "
            "The black star in panels (d) and (e) marks the ideal point."
        ),
    ),
    dict(
        id="panel_d_title", x=2092, y=95, panel="(d)",
        title="Robustness of each utility",
        text=(
            "Each axis is one utility's robustness (the share of DU SOWs that "
            "meet all satisficing criteria); each grey point is one strategy. "
            "Points closer to the star are more robust for all three utilities "
            "at once."
        ),
    ),
    dict(
        id="panel_d_baseline", x=2041, y=428, panel="(d)",
        title="Baseline compromise: 48% regional robustness",
        text=(
            "The Baseline compromise reaches a regional robustness of "
            "**48%**: it meets all robustness satisficing criteria in 48% of "
            "DU SOWs. Its financial vulnerability is mirrored by this "
            "relatively low robustness."
        ),
    ),
    dict(
        id="panel_d_iu", x=2366, y=398, panel="(d)",
        title="IU compromise: 63% regional robustness",
        text=(
            "The IU compromise reaches a regional robustness of **63%**, "
            "significantly higher than the Baseline compromise, and it sits "
            "much closer to the ideal point. It uses cooperative "
            "infrastructure investment to minimize the potential loss of "
            "regional robustness while letting each utility individually "
            "achieve high robustness."
        ),
    ),
    dict(
        id="panel_d_ideal", x=2444, y=299, panel="(d)",
        title="The ideal point (★)",
        text=(
            "The star marks maximum robustness for all three utilities at "
            "once."
        ),
    ),
    dict(
        id="panel_e_title", x=2092, y=1086, panel="(e)",
        title="Maximum performance degradation",
        text=(
            "Each axis is one utility's maximum performance degradation across "
            "all robustness satisficing criteria under implementation "
            "uncertainty. Lower is better, so the ideal point sits at zero "
            "degradation for every utility."
        ),
    ),
    dict(
        id="panel_e_baseline", x=2071, y=1590, panel="(e)",
        title="Baseline compromise: up to 70% degradation",
        text=(
            "The Baseline compromise experiences up to **70%** degradation in "
            "performance when its actions are imperfectly implemented."
        ),
    ),
    dict(
        id="panel_e_iu", x=2296, y=1389, panel="(e)",
        title="IU compromise: at most 25% degradation",
        text=(
            "The IU compromise degrades by at most **25%** across all its "
            "robustness satisficing criteria while also being more robust. "
            "Its heavy infrastructure investment by Watertown keeps "
            "performance high and regional robustness reasonable. Including "
            "implementation uncertainty in the search therefore found a highly "
            "cooperative, infrastructure-intensive compromise that best "
            "reflects regional dynamics."
        ),
    ),
    dict(
        id="panel_e_ideal", x=2465, y=1285, panel="(e)",
        title="The ideal point, for degradation",
        text=(
            "The same concept as in panel (d), but here the star marks zero "
            "degradation for all three utilities."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 8: Baseline vs. IU Compromise Pathway Strategies — Interactive Explorer",
    intro=(
        "This figure compares two representative Social Planner compromise "
        "strategies: the **Baseline compromise** (green) and the **IU "
        "compromise** (dark brown). It shows their per-utility performance "
        "tradeoffs, robustness, and maximum performance degradation under "
        "worst-case 10th-percentile conditions. Click a numbered marker on the "
        "figure, or pick a callout from the list, to see what that part of the "
        "plot shows."
    ),
    image_relpath="figures/results_fig5_compSols.jpg",
    hotspots=HOTSPOTS,
    state_key="fig8",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig5_compSols.jpg`, Figure 8 in the paper). "
        "Callout text is drawn from Section 5.4 of the manuscript ('Comparing "
        "baseline and IU compromise pathway strategies'), including the "
        "reported 48% versus 63% regional robustness and 70% versus 25% "
        "maximum degradation. Details of the Social Planner selection are in "
        "Supporting Information Text S7, and robustness tradeoffs of the "
        "compromise strategies are in Figure S5."
    ),
)
