from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=1125, y=60, panel="Overview",
        title="The big picture",
        text=(
            "Every line or marker in this figure is one candidate *pathway "
            "strategy*: a set of risk-of-failure (ROF) triggers that tells each "
            "utility when to restrict water use, buy treated transfers, or "
            "invest in new infrastructure. The left column comes from the "
            "**Baseline Optimization**, which scores strategies on their "
            "*expected* (mean) performance and assumes every action is "
            "implemented perfectly. The right column comes from the **IU "
            "Optimization**, which perturbs each strategy's ROF triggers by up "
            "to ±4% during the search (implementation uncertainty) and scores "
            "it on its *worst-case 10th-percentile* (WC10) performance. The "
            "headline: accounting for implementation uncertainty yields a far "
            "larger and more diverse set of strategies — **628 IU strategies "
            "versus 46 Baseline strategies** — that hold up much better under "
            "challenging conditions."
        ),
    ),
    dict(
        id="panel_a_title", x=553, y=112, panel="(a)",
        title="Baseline Optimization tradeoffs (expected conditions)",
        text=(
            "Panel (a) shows the regional performance tradeoffs of the 46 "
            "Baseline pathway strategies. Each objective is the *expected* "
            "value across the sampled deeply uncertain states of the world "
            "(DU SOWs), and the regional value is the performance of the "
            "worst-off utility (a regional minimax). This is the conventional "
            "DU Pathways formulation used in prior studies."
        ),
    ),
    dict(
        id="panel_a_lines", x=306, y=428, panel="(a)",
        title="Reading the parallel-axis plot",
        text=(
            "Each green line is one Baseline strategy traced across five "
            "objectives: Reliability, Restriction frequency, Infrastructure "
            "net present cost (NPC), Peak financial cost, and Drought "
            "mitigation cost. Axes are oriented so that 'down' is always "
            "better (the **Direction of preference** arrow). A strategy that "
            "stays low across every axis performs well on all five objectives "
            "at once; a line that rises sharply on one axis is sacrificing "
            "that objective."
        ),
    ),
    dict(
        id="panel_c_title", x=1693, y=112, panel="(c)",
        title="IU Optimization tradeoffs (worst 10th-percentile conditions)",
        text=(
            "Panel (c) shows the 628 IU pathway strategies, scored on their "
            "WC10 performance. Unlike the expected value, which acts like a "
            "low-pass filter that averages away intermittent failures, the "
            "WC10 formulation stays sensitive to low-probability, "
            "high-consequence deviations caused by imperfectly implemented "
            "actions. That is why the axis ranges here (e.g. up to $300 mil "
            "Infrastructure NPC and 75% Restriction frequency) are much wider "
            "than in panel (a)."
        ),
    ),
    dict(
        id="panel_c_lines", x=1591, y=388, panel="(c)",
        title="A larger, more diverse set of strategies",
        text=(
            "The IU Optimization discovered 628 Pareto-approximate strategies, "
            "compared with 46 from the Baseline Optimization. This mirrors "
            "earlier findings that broadening the search to account for more "
            "uncertainty greatly expands the number of strategies found. In "
            "practice it gives cooperating utilities a much richer menu of "
            "management and planning alternatives to choose from."
        ),
    ),
    dict(
        id="panel_b_title", x=523, y=740, panel="(b)",
        title="Both sets, evaluated under expected conditions",
        text=(
            "Panel (b) re-evaluates both the Baseline (teal) and IU (orange) "
            "strategies in the Baseline formulation's objective space. The "
            "three axes show expected Reliability, Infrastructure NPC, and "
            "Drought mitigation cost. Marker size shows Peak financial cost "
            "(smaller is better) and color intensity shows Restriction "
            "frequency (lighter means fewer restrictions)."
        ),
    ),
    dict(
        id="panel_b_ideal", x=120, y=977, panel="(b)",
        title="The ideal point (★)",
        text=(
            "The black star marks the ideal point: the best possible value of "
            "every objective at once. No strategy reaches it, because the "
            "objectives conflict, but a shorter distance to the star means "
            "better overall performance."
        ),
    ),
    dict(
        id="panel_b_teal", x=184, y=1071, panel="(b)",
        title="Baseline strategies dominate in their own objective space",
        text=(
            "As expected, the Baseline strategies sit closest to the ideal "
            "point here, because this is the formulation they were optimized "
            "for."
        ),
    ),
    dict(
        id="panel_b_orange", x=357, y=979, panel="(b)",
        title="IU strategies are nearly as good 'out of sample'",
        text=(
            "Interestingly, the IU strategies achieve nearly comparable supply "
            "reliability and financial performance to the Baseline strategies "
            "under this less challenging formulation. Even though they were "
            "trained under the harsher, risk-averse WC10 conditions, they adapt "
            "well to less challenging 'out of sample' futures. That limits the "
            "performance losses and regrets of their more risk-averse "
            "formulation."
        ),
    ),
    dict(
        id="panel_d_title", x=1685, y=740, panel="(d)",
        title="Both sets, evaluated under worst 10th-percentile conditions",
        text=(
            "Panel (d) plots the same strategies in the IU formulation's WC10 "
            "objective space. This is the stress test: it shows which "
            "strategies stay effective when conditions are challenging and "
            "actions are imperfectly implemented."
        ),
    ),
    dict(
        id="panel_d_ideal", x=1275, y=974, panel="(d)",
        title="The ideal point, under stress",
        text=(
            "The same ideal-point concept as in panel (b), now measured "
            "against the harsher WC10 objectives. Compare how far each color "
            "of marker sits from the star in panel (d) versus panel (b)."
        ),
    ),
    dict(
        id="panel_d_teal", x=1591, y=1275, panel="(d)",
        title="Key finding: Baseline strategies struggle to generalize",
        text=(
            "The teal Baseline strategies move much further from the ideal "
            "point under WC10 conditions. Their worst reliability drops from "
            "**97.5% to 88%**, their restriction frequency rises from a "
            "maximum of **30% to 70%**, and their drought mitigation cost "
            "degrades from a maximum of **15% to 85%** of annual volumetric "
            "revenue. This is an early sign that the Baseline strategies will "
            "struggle to stay robust across a broader sampling of challenging "
            "futures."
        ),
    ),
    dict(
        id="panel_d_orange", x=1479, y=1020, panel="(d)",
        title="Key finding: IU strategies strongly dominate",
        text=(
            "The IU strategies strongly outperform the Baseline strategies "
            "here. A large and diverse set of them maintains supply "
            "reliability above **97%** while keeping drought mitigation costs "
            "and restriction frequency to about **20%**. The challenging "
            "training conditions of the IU Optimization produce strategies "
            "that adapt to a broader, more challenging set of DU SOWs. This "
            "raises the question explored in Figure 5: are they also more "
            "robust?"
        ),
    ),
    dict(
        id="colorbar", x=979, y=1122, panel="(b) Color scale",
        title="Color intensity = Restriction frequency",
        text=(
            "The paired colorbars (teal for Baseline, orange for IU) encode "
            "restriction frequency. Lighter markers rely less on water-use "
            "restrictions. Note the scale runs to about 15% in panel (b) but "
            "to 80% in panel (d)."
        ),
    ),
    dict(
        id="legend_color", x=436, y=1596, panel="Legend",
        title="Color = which optimization found the strategy",
        text=(
            "Teal markers and green lines are strategies found by the Baseline "
            "Optimization. Orange markers and lines are strategies found by "
            "the IU Optimization. This color convention is used throughout "
            "Figures 4 to 7."
        ),
    ),
    dict(
        id="legend_size", x=1408, y=1599, panel="Legend",
        title="Marker size = Peak financial cost",
        text=(
            "In panels (b) and (d), smaller markers indicate a lower (better) "
            "peak financial cost, as shown by the large-to-small 'Improving "
            "Peak Financial Cost' legend entry."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 4: Regional Performance Tradeoffs — Interactive Explorer",
    intro=(
        "This figure compares the pathway strategies found by two eMORL "
        "searches: the **Baseline Optimization** (expected performance, "
        "perfect implementation assumed) and the **IU Optimization** (worst "
        "10th-percentile performance, with implementation uncertainty in the "
        "ROF triggers). Click a numbered marker on the figure, or pick a "
        "callout from the list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig1_objs.jpg",
    hotspots=HOTSPOTS,
    state_key="fig4",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig1_objs.jpg`, Figure 4 in the paper). "
        "Callout text is drawn from Section 5.1 of the manuscript ('Accounting "
        "for implementation uncertainty yields diverse and highly adaptive "
        "pathway strategies'). The plotting drivers are "
        "`plot_results_fig1_objs_parallel.py` and "
        "`plot_results_fig1_objs_scatter.py` in `scripts/6-Figure Plotting/`."
    ),
)
