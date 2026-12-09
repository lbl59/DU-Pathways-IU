from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=750, y=31, panel="Overview",
        title="The big picture",
        text=(
            "This figure has the same layout as Figure 9, but for the **IU "
            "compromise**. Panels (a) to (c) show the original infrastructure "
            "pathways, panels (d) to (f) show the perturbed instance with the "
            "highest performance degradation across all utilities and "
            "objectives, and panels (g) to (i) show the size of that "
            "degradation. Unlike the Baseline compromise, the IU compromise "
            "shows **only limited changes in timing and construction "
            "frequency** for every utility when exposed to implementation "
            "uncertainty."
        ),
    ),
    dict(
        id="reading", x=355, y=72, panel="How to read the pathways",
        title="Reading an infrastructure pathway",
        text=(
            "Beige, light brown, and dark brown lines are low-, moderate-, and "
            "high-intensity infrastructure pathway clusters. A step down to a "
            "new row means that option is built in that year. Grey bars show "
            "how often each option is triggered in each year across all DU "
            "SOWs."
        ),
    ),
    dict(
        id="watertown_original", x=349, y=300, panel="(a) Watertown — original",
        title="Watertown carries much of the region's investment",
        text=(
            "In the original IU compromise, Watertown and Dryville take on the "
            "responsibility for infrastructure investment and construction for "
            "the region. Both incur higher infrastructure net present costs "
            "than under the Baseline compromise (Figure 8a and 8b). The debt "
            "burden is therefore spread in proportion to the utilities' access "
            "to resources, since both have higher capacity-to-demand ratios "
            "than Fallsland."
        ),
    ),
    dict(
        id="watertown_perturbed", x=822, y=300, panel="(d) Watertown — most degraded",
        title="Watertown builds less intensively",
        text=(
            "Watertown's low- and moderate-intensity pathways stay roughly the "
            "same. Implementation uncertainty instead *reduces* its "
            "construction intensity: only moderate and low pathways remain. "
            "Exposure to implementation uncertainty changes utilities' risk "
            "tolerance without significantly changing their construction "
            "order."
        ),
    ),
    dict(
        id="dryville_original", x=349, y=600, panel="(b) Dryville — original",
        title="Dryville's original pathways",
        text=(
            "Dryville's original pathways build the Sugar Creek Reservoir and "
            "water reuse, sharing the regional investment burden with "
            "Watertown."
        ),
    ),
    dict(
        id="dryville_perturbed", x=822, y=600, panel="(e) Dryville — most degraded",
        title="Dryville's pathways barely change",
        text=(
            "Dryville's low- and moderate-intensity pathways stay "
            "approximately the same under the most degraded perturbation."
        ),
    ),
    dict(
        id="fallsland_original", x=349, y=900, panel="(c) Fallsland — original",
        title="Fallsland's original pathways",
        text=(
            "Fallsland builds its share of the New River Reservoir and, less "
            "often, water reuse."
        ),
    ),
    dict(
        id="fallsland_perturbed", x=822, y=900, panel="(f) Fallsland — most degraded",
        title="Fallsland: a delay and a new high-intensity pathway",
        text=(
            "Fallsland is the only utility that delays its construction of the "
            "New River Reservoir under implementation uncertainty, and a "
            "high-intensity pathway appears for it. Its overall construction "
            "order is unchanged."
        ),
    ),
    dict(
        id="matchstick_watertown", x=1290, y=300, panel="(g) Watertown — degradation",
        title="Small changes in performance",
        text=(
            "The matchsticks show each objective's percentage change in the "
            "most degraded instance, relative to the original strategy "
            "(dashed line). Upward sticks are degradation; downward sticks are "
            "improvement. Watertown's changes are small."
        ),
    ),
    dict(
        id="matchstick_dryville", x=1290, y=600, panel="(h) Dryville — degradation",
        title="Dryville: essentially unchanged",
        text=(
            "Dryville's objectives stay close to their original values."
        ),
    ),
    dict(
        id="matchstick_fallsland", x=1290, y=900, panel="(i) Fallsland — degradation",
        title="Fallsland drives regional degradation, but it is capped at 25%",
        text=(
            "Fallsland drives the regional performance degradation, as in the "
            "Baseline compromise, but its magnitude is much smaller. The "
            "maximum degradation across all objectives and utilities is "
            "limited to **25%**, compared with **75%** for the Baseline "
            "compromise in Figure 9."
        ),
    ),
    dict(
        id="frequency", x=590, y=1120, panel="Key finding",
        title="Infrastructure is built only when needed",
        text=(
            "The grey frequency bars are lighter than in Figure 9 for every "
            "utility, so infrastructure is built less often across the DU "
            "SOWs. Utilities following the IU compromise build strategically, "
            "only when necessary, which limits regional vulnerability to "
            "implementation uncertainty. Overall, accounting for "
            "implementation uncertainty during the search reduces the "
            "vulnerability of the infrastructure pathways, spreads the debt "
            "burden toward utilities with more supply capacity and less "
            "demand, and keeps performance changes small."
        ),
    ),
    dict(
        id="legend", x=360, y=1240, panel="Legend",
        title="Legend",
        text=(
            "The grey-to-dark color bar gives the frequency of infrastructure "
            "construction across all DU SOWs (0–20%). Beige, light brown, and "
            "dark brown lines are low-, moderate-, and high-intensity pathway "
            "clusters. Orange circles show each objective's percentage change "
            "in the perturbed instance, and the dashed line marks the original "
            "strategy."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 10: IU Compromise Infrastructure Pathways Under Implementation Uncertainty — Interactive Explorer",
    intro=(
        "This figure compares the infrastructure pathways of the **IU "
        "compromise** strategy when it is implemented perfectly with those of "
        "its most degraded perturbed instance. Compare it with Figure 9 for the "
        "Baseline compromise. Click a numbered marker on the figure, or pick a "
        "callout from the list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig7_infra_iu.jpg",
    hotspots=HOTSPOTS,
    state_key="fig10",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig7_infra_iu.jpg`, Figure 10 in the "
        "paper). Callout text is drawn from Section 5.5 of the manuscript, "
        "including the reported 25% versus 75% maximum performance "
        "degradation. The figure was produced with "
        "`plot_results_fig6_fig7_pathways.py` and "
        "`plot_results_fig6_fig7_matchstick.py`."
    ),
)
