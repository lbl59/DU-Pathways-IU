from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=729, y=37, panel="Overview",
        title="The big picture",
        text=(
            "This figure looks inside the pathway strategies at their decision "
            "variables: the ROF trigger values that set when a utility "
            "restricts water use (RT), buys treated transfers (TT), or invests "
            "in infrastructure (INF). Each curve is a kernel density estimate "
            "across all strategies in a set: green for Baseline, orange for IU. "
            "The x-axis runs from **High** use on the left (a low trigger "
            "threshold, low risk tolerance, frequent triggering) to **Low** use "
            "on the right, so a peak near 'High' means many strategies use that "
            "action often. The headline: **IU strategies make much greater use "
            "of cooperative tools**, both short-term treated transfers and "
            "long-term shared infrastructure investments, to handle the joint "
            "effects of implementation and deep uncertainty."
        ),
    ),
    dict(
        id="watertown_no_tt", x=760, y=230, panel="Watertown — TT",
        title="Why Watertown has no transfer-trigger panel",
        text=(
            "Watertown does not purchase treated transfers. It is the *source* "
            "of the transfers sold to Dryville and Fallsland."
        ),
    ),
    dict(
        id="panel_a", x=320, y=230, panel="(a) Watertown — RT",
        title="Watertown's restriction trigger",
        text=(
            "Under the Baseline strategies, Watertown is more likely to depend "
            "on water-use restrictions (the green curve's tall peak near high "
            "use) and less likely to rely on long-term joint infrastructure "
            "investments with its partners."
        ),
    ),
    dict(
        id="panel_b", x=1210, y=230, panel="(b) Watertown — INF",
        title="Watertown's infrastructure trigger",
        text=(
            "The orange (IU) curve peaks close to high use of the "
            "infrastructure trigger, so the IU strategies are more likely to "
            "use cooperative infrastructure investments. This matches the IU "
            "Optimization's greater aversion to long-term risks from "
            "challenging SOWs and implementation uncertainty."
        ),
    ),
    dict(
        id="panel_c", x=320, y=640, panel="(c) Dryville — RT",
        title="Dryville's restriction trigger",
        text=(
            "Dryville's IU strategies are more likely to use water-use "
            "restrictions, in tandem with its cooperative treated transfers "
            "and infrastructure investments (panels d and e)."
        ),
    ),
    dict(
        id="panel_d", x=760, y=640, panel="(d) Dryville — TT",
        title="Dryville's transfer trigger",
        text=(
            "Both strategy sets make frequent use of Dryville's transfer "
            "trigger, with similar peaks. Treated transfer purchases from "
            "Watertown are Dryville's main form of regional cooperation."
        ),
    ),
    dict(
        id="panel_e", x=1210, y=640, panel="(e) Dryville — INF",
        title="Dryville's infrastructure trigger",
        text=(
            "Dryville is also more likely to invest in long-term "
            "infrastructure under the IU strategies: the orange peak sits "
            "closer to high use. Combined with panels (c) and (d), this lets "
            "Dryville stay highly adaptive during short-term drought crises "
            "while making strategic long-term investments."
        ),
    ),
    dict(
        id="panel_f", x=320, y=1040, panel="(f) Fallsland — RT",
        title="Fallsland's restriction trigger",
        text=(
            "Fallsland's IU strategies peak at higher restriction use than its "
            "Baseline strategies, so it more actively uses water-use "
            "restrictions."
        ),
    ),
    dict(
        id="panel_g", x=760, y=1040, panel="(g) Fallsland — TT",
        title="Fallsland's transfer trigger",
        text=(
            "Most Baseline strategies (green) barely use Fallsland's transfer "
            "trigger, peaking at the 'Low' end, while many IU strategies "
            "(orange) use it more often. By buying treated transfers from "
            "Watertown more actively, Fallsland can delay infrastructure "
            "investment until it becomes financially viable."
        ),
    ),
    dict(
        id="panel_h", x=1210, y=1040, panel="(h) Fallsland — INF",
        title="Fallsland's infrastructure trigger",
        text=(
            "Fallsland is also more likely to use long-term infrastructure "
            "investment under the IU strategies. Together with Figure 4(d), "
            "where the IU strategies strongly dominate on peak financial cost, "
            "this shows the IU Optimization found strategies that use "
            "infrastructure for long-term reliability while also mitigating "
            "short-term financial risk."
        ),
    ),
    dict(
        id="synthesis", x=760, y=440, panel="Synthesis",
        title="Why this produces robust, stable strategies",
        text=(
            "The IU strategies are more diverse water supply portfolios that "
            "combine joint supply-capacity investments with restrictions and "
            "treated transfers. This combined use of short- and long-term "
            "cooperative actions limits each utility's vulnerabilities. It is "
            "the mechanism behind the higher robustness in Figure 5 and the "
            "limited degradation in Figure 6, and it shows that accounting for "
            "implementation uncertainty can discover well-coordinated adaptive "
            "actions across all three utilities."
        ),
    ),
    dict(
        id="legend", x=800, y=1380, panel="Legend",
        title="Reading the KDE curves",
        text=(
            "Green = decision-variable distribution across the Baseline "
            "Optimization strategies. Orange = distribution across the IU "
            "Optimization strategies. Taller curves mean more strategies use "
            "that trigger value."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 7: Decision Variable (ROF Trigger) Distributions — Interactive Explorer",
    intro=(
        "This figure shows how the Baseline (green) and IU (orange) pathway "
        "strategies use three adaptive tools: water-use **restrictions**, "
        "treated **transfer** purchases, and **infrastructure** investment. "
        "Click a numbered marker on the figure, or pick a callout from the "
        "list, to see what that part of the plot shows."
    ),
    image_relpath="figures/results_fig4_dvs.jpg",
    hotspots=HOTSPOTS,
    state_key="fig7",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig4_dvs.jpg`, Figure 7 in the paper). "
        "Watertown has no transfer-trigger panel because it sells, rather than "
        "buys, treated transfers. Callout text is drawn from Section 5.3 of "
        "the manuscript ('Accounting for implementation uncertainty increases "
        "the use of cooperative tools')."
    ),
)
