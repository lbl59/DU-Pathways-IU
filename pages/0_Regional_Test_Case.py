from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=400, y=55, panel="(a)",
        title="Sedento Valley test case: overview",
        text=(
            "The Sedento Valley is a three-utility urban water supply "
            "benchmark for designing cooperative water supply management and "
            "investment pathway strategies under deep uncertainty. "
            "**Watertown**, **Dryville**, and **Fallsland** face growing "
            "demands that shrink their capacity-to-demand ratios, deeply "
            "uncertain drought extremes, and the financial risks of supply "
            "expansion (stranded assets, sunk costs, uncertain interest rates, "
            "and unpredictable permitting and construction times). They "
            "experience these drought-driven risks unequally because of "
            "differences in their watersheds, their disproportionate supply "
            "allocations from Lake Michael, and their very different demands "
            "and growth rates."
        ),
    ),
    dict(
        id="watertown",
        x=500, y=645, panel="(a)",
        title="Watertown (peach)",
        text=(
            "Watertown serves the smallest population but has the highest "
            "supply-to-demand ratio in the region. It draws from Lake Michael, "
            "where it has the largest allocation, and from College Rock "
            "Reservoir. It **sells treated transfers** to Dryville and "
            "Fallsland (dashed arrows) rather than buying them. It can restrict "
            "water use, invest in infrastructure, and add water reuse. Because "
            "new supply at Watertown can flow to its partners as transfers, its "
            "infrastructure investments can raise the robustness of the whole "
            "region (see Figure 8)."
        ),
    ),
    dict(
        id="dryville",
        x=385, y=400, panel="(a)",
        title="Dryville (grey)",
        text=(
            "Dryville serves a moderate population. It has direct access to "
            "Autumn Lake and can build its own infrastructure independently, "
            "including the potential Sugar Creek Reservoir and water reuse. Its "
            "main form of regional cooperation is buying treated transfers from "
            "Watertown, alongside water restrictions. This limits its exposure "
            "to its partners' investment actions and is why Dryville gains the "
            "most robustness (up to 35%) under the IU strategies (see Figure "
            "5)."
        ),
    ),
    dict(
        id="fallsland",
        x=650, y=280, panel="(a)",
        title="Fallsland (green)",
        text=(
            "Fallsland serves the largest population and has the highest, "
            "fastest-growing demand, but the smallest supply-to-demand ratio in "
            "the region. It draws from Autumn Lake, can restrict water use, "
            "buy treated transfers from Watertown, add water reuse, and must "
            "co-invest with Watertown in the New River Reservoir. This makes "
            "Fallsland the utility most exposed to counterparty risk when "
            "cooperative actions are not implemented as planned (see Figures 9 "
            "and 11)."
        ),
    ),
    dict(
        id="autumn_lake",
        x=480, y=110, panel="(a)",
        title="Autumn Lake",
        text=(
            "Autumn Lake is an existing reservoir that supplies Dryville and "
            "Fallsland through existing water treatment plant (WTP) connections "
            "(grey arrows)."
        ),
    ),
    dict(
        id="sugar_creek",
        x=165, y=250, panel="(a)",
        title="Sugar Creek Reservoir (potential, Dryville)",
        text=(
            "Sugar Creek Reservoir is a potential new reservoir (dashed "
            "triangle) that could supply Dryville. It is Dryville's main "
            "infrastructure investment option."
        ),
    ),
    dict(
        id="college_rock",
        x=110, y=575, panel="(a)",
        title="College Rock Reservoir (Watertown)",
        text=(
            "College Rock Reservoir is an existing reservoir connected to "
            "Watertown's water treatment plant. Watertown can invest in a low "
            "or a high expansion of it (the dashed triangles labelled 'High and "
            "low expansions'). Both appear as infrastructure options in "
            "Watertown's pathways in Figures 9 and 10."
        ),
    ),
    dict(
        id="lake_michael",
        x=285, y=670, panel="(a)",
        title="Lake Michael",
        text=(
            "Lake Michael is an existing shared reservoir. Each utility "
            "requests a share of it, and the maximum Lake Michael allocation "
            "(LMA) a utility can request is one of its decision variables. "
            "Watertown has the largest allocation and draws on it directly "
            "through its water treatment plant."
        ),
    ),
    dict(
        id="new_river",
        x=733, y=537, panel="(a)",
        title="New River Reservoir (joint: Watertown and Fallsland)",
        text=(
            "New River Reservoir is the key **cooperative infrastructure** "
            "investment: a potential reservoir jointly financed by Watertown "
            "and Fallsland. If either partner deviates from its planned "
            "investment timing, the other may carry a heavier debt burden than "
            "planned while getting less of the supply it needs. This is a core "
            "source of the counterparty risk that the DU Pathways IU framework "
            "addresses."
        ),
    ),
    dict(
        id="cooperative_transfers",
        x=440, y=500, panel="(a)",
        title="Treated transfers",
        text=(
            "The dashed arrows show Watertown selling treated water to Dryville "
            "and Fallsland. The utilities have historically managed their "
            "differences through cooperative short-term water use restrictions "
            "and treated transfer purchases (the black icons beside each "
            "utility)."
        ),
    ),
    dict(
        id="legend",
        x=175, y=920, panel="(a) Legend",
        title="Reading the legend",
        text=(
            "Solid triangles are existing reservoirs and dashed triangles are "
            "potential new reservoirs. Dashed grey arrows show treated water "
            "sales, solid blue arrows show supply, grey arrows with dots show "
            "existing WTP connections, and dotted blue arrows show potential "
            "future supply. The icons beside each utility show the actions it "
            "can take: water restrictions, treated transfers, infrastructure "
            "investment, and potential water reuse. The full list of "
            "infrastructure options is in Supporting Information Tables S1 to "
            "S3."
        ),
    ),
    dict(
        id="panel_b_title",
        x=1155, y=85, panel="(b)",
        title="Population serviced by utility",
        text=(
            "Fallsland serves the largest population (roughly 480,000), "
            "Dryville a moderate one (roughly 340,000), and Watertown the "
            "smallest (roughly 180,000)."
        ),
    ),
    dict(
        id="panel_b_fallsland",
        x=1270, y=148, panel="(b)",
        title="Fallsland: largest population",
        text=(
            "Fallsland's large customer base drives its high demand and, "
            "combined with its small supply-to-demand ratio, puts it under "
            "strong pressure to secure additional supply through transfers and "
            "the shared New River Reservoir."
        ),
    ),
    dict(
        id="panel_c_title",
        x=1155, y=510, panel="(c)",
        title="Demand growth projections",
        text=(
            "Panel (c) shows each utility's annual demand over 60 years. The "
            "first 15 years come from the utilities' historical records, and "
            "the remaining 45 years are projected demand growth, which is the "
            "planning horizon. Demand growth is a deeply uncertain factor: "
            "during the experiments a demand growth multiplier between 0.25 "
            "and 2.25 is sampled across the states of the world."
        ),
    ),
    dict(
        id="panel_c_fallsland",
        x=1445, y=650, panel="(c)",
        title="Fallsland: highest and fastest-growing demand",
        text=(
            "Fallsland's demand (teal) starts near 60 MGD and roughly doubles "
            "to about 120 MGD by the end of the simulation."
        ),
    ),
    dict(
        id="panel_c_dryville_watertown",
        x=1445, y=830, panel="(c)",
        title="Dryville and Watertown: similar demand trajectories",
        text=(
            "Dryville (dark grey) and Watertown (dashed peach) start at roughly "
            "25–30 MGD and grow to about 45 MGD. Despite similar demands, "
            "Watertown has far more supply relative to its demand, which is why "
            "it can sell treated transfers to its partners."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 1: Sedento Valley Regional Test Case — Interactive Explorer",
    intro=(
        "This figure introduces the **Sedento Valley** regional test case. "
        "Panel (a) shows the three cooperating utilities (Watertown, Dryville, "
        "Fallsland), their existing and potential water sources, and the "
        "actions available to each. Panel (b) shows the population each "
        "utility serves, and panel (c) shows their demand projections. Click "
        "a numbered marker on the figure, or pick a callout from the list, to "
        "learn about each element."
    ),
    image_relpath="figures/regional_test_case.jpg",
    hotspots=HOTSPOTS,
    state_key="rtc",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/regional_test_case.jpg`, Figure 1 in the paper). "
        "Callout text is drawn from Section 2 ('Regional Test Case') of the "
        "manuscript, its Figure 1 caption, and the utility characteristics "
        "discussed in Sections 5.2 and 5.4. Population values are read from "
        "panel (b)."
    ),
)
