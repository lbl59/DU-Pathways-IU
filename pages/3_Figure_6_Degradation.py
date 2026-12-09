from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=612, y=30, panel="Overview",
        title="The big picture",
        text=(
            "Figure 5 asked how robust each strategy is. This figure asks how "
            "much worse a strategy gets when its actions are **implemented "
            "imperfectly**, which is its **performance degradation**. Using "
            "IU Re-Evaluation, each strategy's ROF triggers are perturbed "
            "within ±4% of their nominal values to create 500 perturbed "
            "instances, and each instance is re-simulated across 200 DU SOWs. "
            "Degradation is the largest percentage worsening, relative to the "
            "unperturbed strategy, across the three satisficing objectives "
            "(reliability, restriction frequency, drought mitigation cost). "
            "The left column, (a) to (d), shows the Baseline strategies and the "
            "right column, (e) to (h), shows the IU strategies. Rows are "
            "Watertown, Dryville, Fallsland, and the region."
        ),
    ),
    dict(
        id="read_panels", x=360, y=320, panel="How to read a panel",
        title="Histogram plus heatmap",
        text=(
            "Each histogram shows the *percentage* of a strategy set that "
            "experiences a given level of degradation (a taller bar means a "
            "larger share). Because the Baseline set (46) and IU set (628) "
            "differ so much in size, the heatmap strip under each histogram "
            "shows the *number* of strategies at each degradation level "
            "(darker means more). The Baseline and IU heatmaps use different "
            "color scales."
        ),
    ),
    dict(
        id="watertown_baseline", x=360, y=180, panel="(a) Watertown — Baseline",
        title="Watertown, Baseline strategies",
        text=(
            "Watertown's Baseline strategies are spread across almost the "
            "entire 0–100% degradation range, including a group that degrades "
            "by 80–90%. Few strategies exist at any one level, as the pale "
            "heatmap shows."
        ),
    ),
    dict(
        id="watertown_iu", x=950, y=180, panel="(e) Watertown — IU",
        title="Watertown, IU strategies",
        text=(
            "Watertown's IU histogram has a similar spread in percentage "
            "terms, but the heatmap shows that far more strategies sit in the "
            "low-to-moderate (0–40%) degradation range, giving Watertown many "
            "more options with limited vulnerability."
        ),
    ),
    dict(
        id="dryville_baseline", x=360, y=545, panel="(b) Dryville — Baseline",
        title="Dryville, Baseline strategies",
        text=(
            "Dryville's Baseline strategies cluster at 10–30% degradation but "
            "have a long tail, including strategies that degrade by 90–100%."
        ),
    ),
    dict(
        id="dryville_iu", x=950, y=545, panel="(f) Dryville — IU",
        title="Dryville, IU strategies",
        text=(
            "Dryville's IU strategies are tightly concentrated at 20–40% "
            "degradation, and the dark heatmap cells show that a very large "
            "number of strategies sit in this moderate range."
        ),
    ),
    dict(
        id="fallsland_baseline", x=360, y=905, panel="(c) Fallsland — Baseline",
        title="Fallsland, Baseline strategies",
        text=(
            "Fallsland's Baseline strategies are concentrated at low "
            "degradation (0–20%) but also spread thinly all the way to 100%."
        ),
    ),
    dict(
        id="fallsland_iu", x=950, y=905, panel="(g) Fallsland — IU",
        title="Fallsland, IU strategies",
        text=(
            "Almost all of Fallsland's IU strategies degrade by less than "
            "45%, with very few outliers beyond that."
        ),
    ),
    dict(
        id="regional_baseline", x=360, y=1290, panel="(d) Regional — Baseline",
        title="Key finding: Baseline degradation is more uncertain and severe",
        text=(
            "Across the region, the Baseline strategies experience more "
            "uncertain and more severe performance degradation: the "
            "distribution is spread across the full range, with noticeable "
            "mass beyond 40%. The Baseline formulation yields **fewer than 15** "
            "strategies that limit worst-case degradation to the 20–30% range."
        ),
    ),
    dict(
        id="regional_iu", x=950, y=1290, panel="(h) Regional — IU",
        title="Key finding: IU strategies limit degradation",
        text=(
            "The IU formulation yields a much larger set of **up to 250** "
            "strategies that limit worst-case degradation to between **20% "
            "and 30%** of the performance they would achieve with perfect "
            "implementation. Combined with Figure 5, this means utilities can "
            "reach a large set of strategies that are both regionally robust "
            "and only moderately vulnerable to implementation uncertainty."
        ),
    ),
    dict(
        id="consistency", x=950, y=760, panel="(e)–(h)",
        title="Degradation is shared more evenly across utilities",
        text=(
            "The IU strategies also limit strong differences in degradation "
            "between utilities: panels (e) to (g) look much more alike than "
            "panels (a) to (c). This limits inter-utility conflict, because "
            "keeping degradation low for one utility is less likely to come at "
            "the cost of more severe degradation for its partners."
        ),
    ),
    dict(
        id="colorbar_baseline", x=380, y=1590, panel="Legend",
        title="Baseline heatmap color scale",
        text=(
            "Darker green means more Baseline strategies at that degradation "
            "level, on a scale of 0 to 25 strategies."
        ),
    ),
    dict(
        id="colorbar_iu", x=975, y=1590, panel="Legend",
        title="IU heatmap color scale",
        text=(
            "Darker orange/brown means more IU strategies at that degradation "
            "level, on a scale of 0 to 250 strategies, ten times the Baseline "
            "scale because the IU set is so much larger."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 6: Performance Degradation Under Implementation Uncertainty — Interactive Explorer",
    intro=(
        "This figure shows how vulnerable each utility, and the region, is to "
        "**implementation uncertainty**: how much performance degrades when "
        "restriction, transfer, and infrastructure triggers are not "
        "implemented exactly as planned. Panels (a) to (d) show the Baseline "
        "pathway strategies; panels (e) to (h) show the IU pathway strategies. "
        "Click a numbered marker on the figure, or pick a callout from the "
        "list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig3_degradation.jpg",
    hotspots=HOTSPOTS,
    state_key="fig6",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig3_degradation.jpg`, Figure 6 in the "
        "paper). Callout text is drawn from Section 5.2 of the manuscript and "
        "its definition of performance degradation (Section 3.4.2), including "
        "the reported 'up to 250' IU versus 'fewer than 15' Baseline strategies "
        "with 20–30% worst-case degradation. Per-utility descriptions of the "
        "distribution shapes are read directly from the figure."
    ),
)
