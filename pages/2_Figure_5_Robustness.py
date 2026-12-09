from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=698, y=70, panel="Overview",
        title="The big picture",
        text=(
            "This figure stress-tests every pathway strategy from Figure 4 "
            "with **DU Re-Evaluation**: each strategy is re-simulated across a "
            "full factorial pairing of 200 DU SOWs and 200 hydrologic "
            "realizations, which is a broader and more challenging set of "
            "futures than the one used during optimization. A strategy's "
            "**robustness** is the percentage of DU SOWs in which it meets all "
            "three satisficing criteria. Each panel ranks one utility's "
            "strategies from most to least robust. The most prominent "
            "observation: **IU strategies attain higher robustness than "
            "Baseline strategies for every utility**, and that improvement is "
            "consistent across the much larger IU set."
        ),
    ),
    dict(
        id="panel_a_baseline", x=305, y=350, panel="(a) Watertown",
        title="Watertown's Baseline strategies",
        text=(
            "The green bars are all 46 Baseline strategies, ranked by "
            "Watertown's robustness. The set is short because the Baseline "
            "Optimization found only 46 strategies, and their robustness drops "
            "off steeply at the end of the ranking."
        ),
    ),
    dict(
        id="panel_a_iu", x=800, y=360, panel="(a) Watertown",
        title="Watertown's IU strategies: up to 15% more robust",
        text=(
            "Watertown's IU strategies attain up to **15%** higher robustness "
            "than similarly ranked Baseline strategies. This matters for "
            "infrastructure planning because Watertown and Fallsland "
            "cooperatively invest in the New River Reservoir. Higher "
            "robustness gives a richer decision context for that cooperation "
            "and makes co-investment safer and more feasible."
        ),
    ),
    dict(
        id="panel_b_baseline", x=310, y=720, panel="(b) Dryville",
        title="Dryville's Baseline strategies",
        text=(
            "Dryville's Baseline strategies show the same pattern: a short set "
            "of 46 strategies whose robustness falls away quickly after the "
            "top-ranked few."
        ),
    ),
    dict(
        id="panel_b_iu", x=800, y=700, panel="(b) Dryville",
        title="Dryville's IU strategies: up to 35% more robust",
        text=(
            "Dryville benefits most: its IU strategies are up to **35%** more "
            "robust than similarly ranked Baseline strategies. Dryville can "
            "build its own infrastructure and draws water directly from Autumn "
            "Lake, so its main mode of regional cooperation is purchasing "
            "treated transfers. That limits its exposure to implementation "
            "uncertainty in its partners' investment actions, letting it "
            "achieve high robustness without compromising the region's overall "
            "performance."
        ),
    ),
    dict(
        id="panel_c_baseline", x=305, y=1100, panel="(c) Fallsland",
        title="Fallsland's Baseline strategies",
        text=(
            "As in the other panels, Fallsland's 46 Baseline strategies "
            "plateau and then drop sharply in robustness at the end of the "
            "ranking."
        ),
    ),
    dict(
        id="panel_c_iu", x=800, y=1100, panel="(c) Fallsland",
        title="Fallsland's IU strategies: up to 15% more robust",
        text=(
            "Like Watertown, Fallsland's IU strategies are up to **15%** more "
            "robust than similarly ranked Baseline strategies. Because "
            "Fallsland co-invests in the New River Reservoir with Watertown, "
            "this gain lowers the shared risk of that joint infrastructure "
            "commitment."
        ),
    ),
    dict(
        id="x_axis", x=698, y=1272, panel="Axis",
        title="Reading the x-axis",
        text=(
            "Strategies are sorted independently within each panel, from the "
            "most robust on the left to the least robust on the right. The "
            "x-axis is a rank, not a strategy identity, so a given position "
            "does not correspond to the same strategy across panels."
        ),
    ),
    dict(
        id="legend_colors", x=740, y=1392, panel="Legend",
        title="Color = which optimization found the strategy",
        text=(
            "Green = Baseline pathway strategies (46 in total). Orange = IU "
            "pathway strategies (628 in total)."
        ),
    ),
    dict(
        id="legend_criteria", x=282, y=1451, panel="Legend",
        title="What counts as 'robust'",
        text=(
            "Robustness uses Starr's domain criterion: the fraction of sampled "
            "DU SOWs in which a utility simultaneously satisfies all three "
            "criteria, namely Reliability ≥ 98%, Restriction frequency ≤ 10%, "
            "and Drought mitigation cost ≤ 10% of annual volumetric revenue. "
            "Meeting all three in more SOWs gives a taller bar."
        ),
    ),
    dict(
        id="key_finding", x=1150, y=600, panel="Key finding",
        title="More strategies, and better ones",
        text=(
            "The larger, more diverse suite of IU strategies achieves higher "
            "robustness than the Baseline set for every utility. Robustness "
            "measures how well a strategy holds up in deeply uncertain, "
            "out-of-sample futures. It does not yet say how vulnerable a "
            "strategy is to its own actions being implemented imperfectly; "
            "Figure 6 examines that through performance degradation."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 5: Robustness Under Worst-Case 10th-Percentile Conditions — Interactive Explorer",
    intro=(
        "This figure compares the **robustness** of each utility under the "
        "Baseline pathway strategies (green) and the IU pathway strategies "
        "(orange) once they are stress-tested across a broader set of deeply "
        "uncertain futures. Click a numbered marker on the figure, or pick a "
        "callout from the list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig2_robustness.jpg",
    hotspots=HOTSPOTS,
    state_key="fig5",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig2_robustness.jpg`, Figure 5 in the "
        "paper). Callout text is drawn from Section 5.2 of the manuscript "
        "('Evaluating Robustness and Performance Degradation under "
        "Implementation Uncertainty'), including the reported gains of up to "
        "15% (Watertown, Fallsland) and up to 35% (Dryville) for IU strategies "
        "over similarly ranked Baseline strategies."
    ),
)
