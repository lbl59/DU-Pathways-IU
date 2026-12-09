from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=753, y=31, panel="Overview",
        title="The big picture",
        text=(
            "This figure shows how implementation uncertainty changes the "
            "order, intensity, and frequency of each utility's infrastructure "
            "investments under the **Baseline compromise** from Figure 8. The "
            "left column, (a) to (c), shows the infrastructure pathways of the "
            "original, perfectly implemented strategy. The middle column, (d) "
            "to (f), shows the perturbed instance that suffers the worst "
            "performance degradation across all utilities. The right column, "
            "(g) to (i), shows how much each objective changed in that "
            "perturbed instance. Rows are Watertown, Dryville, and Fallsland. "
            "The key message: failing to account for implementation "
            "uncertainty produces **poorly timed infrastructure pathways** that "
            "conceal vulnerabilities, especially for shared investments."
        ),
    ),
    dict(
        id="reading", x=355, y=72, panel="How to read the pathways",
        title="Reading an infrastructure pathway",
        text=(
            "Each step line is a cluster of infrastructure pathways of low "
            "(pale), moderate (medium), or high (dark green) construction "
            "intensity across the DU SOWs. A line stepping down to a new row "
            "means that option is built in that year of the 45-year "
            "simulation. Fewer lines mean lower overall construction "
            "intensity. The grey bars behind the lines show how often each "
            "option is triggered in each year across all DU SOWs (darker means "
            "more often)."
        ),
    ),
    dict(
        id="watertown_original", x=349, y=300, panel="(a) Watertown — original",
        title="Watertown's original pathways",
        text=(
            "Under perfect implementation, Watertown's pathways sequence its "
            "options (New River Reservoir, College Rock expansions, and two "
            "water reuse facilities) across the planning horizon. The "
            "cooperative New River Reservoir, shared with Fallsland, is built "
            "in more than 20% of all DU SOWs and is a key option in every "
            "pathway cluster."
        ),
    ),
    dict(
        id="watertown_perturbed", x=822, y=300, panel="(d) Watertown — most degraded",
        title="Poorly timed investments under implementation uncertainty",
        text=(
            "In the most degraded instance, Watertown builds its low College "
            "Rock Reservoir expansion and its second water reuse facility "
            "simultaneously in its moderate-intensity pathway. That causes a "
            "sharp jump in debt burden in **Year 43** and exposes Watertown to "
            "financial risk. Implementation uncertainty also **reverses the "
            "construction order** of the New River Reservoir and the second "
            "water reuse facility, which has serious consequences for "
            "Fallsland."
        ),
    ),
    dict(
        id="dryville_original", x=349, y=600, panel="(b) Dryville — original",
        title="Dryville's original pathways",
        text=(
            "Dryville's original pathways build the Sugar Creek Reservoir late "
            "in the simulation, followed by water reuse."
        ),
    ),
    dict(
        id="dryville_perturbed", x=822, y=600, panel="(e) Dryville — most degraded",
        title="Dryville is less affected",
        text=(
            "Dryville's higher capacity-to-demand ratio limits its "
            "vulnerability. Its most degraded instance shows only a new "
            "high-intensity (dark green) pathway and a slight overall delay in "
            "building the Sugar Creek Reservoir."
        ),
    ),
    dict(
        id="fallsland_original", x=349, y=900, panel="(c) Fallsland — original",
        title="Fallsland's original pathways",
        text=(
            "Fallsland's original pathways rely on its required co-investment "
            "in the New River Reservoir with Watertown, followed by water "
            "reuse."
        ),
    ),
    dict(
        id="fallsland_perturbed", x=822, y=900, panel="(f) Fallsland — most degraded",
        title="A decade-long delay in the shared reservoir",
        text=(
            "Because Watertown reverses its construction order, Fallsland "
            "delays its own co-investment in the New River Reservoir by about "
            "**a decade** compared with the original instance in panel (c). "
            "The cost of the shared reservoir also falls disproportionately on "
            "Fallsland (see Figure 8c), leaving it with unsustainable long-term "
            "debt and heightened supply and financial risk."
        ),
    ),
    dict(
        id="matchstick_watertown", x=1300, y=300, panel="(g) Watertown — degradation",
        title="Reading the matchstick plots",
        text=(
            "Each matchstick shows the percentage change in one objective (REL, "
            "RF, INPC, PFC, DMC) for the most degraded perturbed instance, "
            "relative to the original strategy (dashed line). Taller upward "
            "sticks mean more severe degradation. Watertown's objectives change "
            "only modestly here."
        ),
    ),
    dict(
        id="matchstick_dryville", x=1300, y=600, panel="(h) Dryville — degradation",
        title="Dryville: an 18% reliability reduction",
        text=(
            "Dryville's exposure to implementation uncertainty corresponds to "
            "an **18% reduction in reliability**, likely because its storage "
            "falls as it tries to meet demand without enough capacity."
        ),
    ),
    dict(
        id="matchstick_fallsland", x=1300, y=900, panel="(i) Fallsland — degradation",
        title="Fallsland: drought mitigation cost up 75%",
        text=(
            "The delayed reservoir corresponds to a **75% increase** in "
            "Fallsland's drought mitigation cost and a **20% reduction** in "
            "its reliability. Fallsland temporarily relies on treated transfer "
            "purchases and overdraws its supply to meet demand, and it drives "
            "the region's performance degradation."
        ),
    ),
    dict(
        id="takeaway", x=590, y=1120, panel="Key finding",
        title="Perfect implementation hides shared-investment risk",
        text=(
            "Only Watertown and Fallsland, who share the New River Reservoir, "
            "see significant changes in their infrastructure pathways. "
            "Assuming perfect implementation, especially for a strategy that "
            "relies on cooperative infrastructure investment, can conceal "
            "vulnerabilities and expose utilities with smaller "
            "capacity-to-demand ratios to disproportionately higher supply and "
            "financial risk. Compare with the IU compromise in Figure 10."
        ),
    ),
    dict(
        id="legend", x=360, y=1240, panel="Legend",
        title="Legend",
        text=(
            "The grey-to-dark color bar gives the frequency of infrastructure "
            "construction across all DU SOWs (0–20%). Pale, medium, and dark "
            "green lines are low-, moderate-, and high-intensity pathway "
            "clusters. Green circles show each objective's percentage change "
            "in the perturbed instance, and the dashed line marks the original "
            "strategy."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 9: Baseline Compromise Infrastructure Pathways Under Implementation Uncertainty — Interactive Explorer",
    intro=(
        "This figure compares the infrastructure pathways of the **Baseline "
        "compromise** strategy when it is implemented perfectly with those of "
        "its perturbed instance that suffers the worst performance "
        "degradation. Click a numbered marker on the figure, or pick a callout "
        "from the list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig6_infra_baseline.jpg",
    hotspots=HOTSPOTS,
    state_key="fig9",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig6_infra_baseline.jpg`, Figure 9 in the "
        "paper). Callout text is drawn from Section 5.5 of the manuscript "
        "('Differences in compromise strategies' investment pathways under "
        "implementation uncertainty'). The figure was produced with "
        "`plot_results_fig6_fig7_pathways.py` and "
        "`plot_results_fig6_fig7_matchstick.py`."
    ),
)
