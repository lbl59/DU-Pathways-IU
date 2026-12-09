from __future__ import annotations

from hotspot_explorer import render_hotspot_explorer

HOTSPOTS = [
    dict(
        id="overview",
        x=720, y=20, panel="Overview",
        title="The big picture",
        text=(
            "This figure uses Delta Moment-Independent global sensitivity "
            "analysis to ask whose actions drive changes in whose "
            "performance when ROF triggers are implemented imperfectly. Panel "
            "(a) shows the **Baseline compromise** and panel (b) the **IU "
            "compromise** from Figure 8. In each panel, the three columns are "
            "Watertown, Dryville, and Fallsland. Each utility's five "
            "objectives run along its column's x-axis, and every perturbed "
            "decision variable (RT, TT, INF for each utility) runs down the "
            "y-axis. Bigger bubbles mean greater sensitivity. The shaded block "
            "in each column is that utility's **region of control**: the "
            "decision variables it has full agency over. More dark bubbles "
            "inside its own shaded region means a utility has more control "
            "over its own performance under implementation uncertainty."
        ),
    ),
    dict(
        id="panel_a_label", x=153, y=49, panel="(a)",
        title="Baseline compromise: dependence on partners",
        text=(
            "Under the Baseline compromise, each utility's performance depends "
            "heavily on its partners implementing their cooperative actions "
            "perfectly, especially high-consequence shared infrastructure "
            "investments. Failing to account for implementation uncertainty "
            "during optimization leaves utilities exposed to **counterparty "
            "risk**."
        ),
    ),
    dict(
        id="panel_a_region", x=512, y=545, panel="(a) Watertown",
        title="Region of control (shaded block)",
        text=(
            "Watertown's shaded block covers its own restriction and "
            "infrastructure triggers. Under the Baseline compromise, most of "
            "the dark (most-influential) bubbles in Watertown's column fall "
            "*outside* this block, so other utilities' actions drive much of "
            "Watertown's performance."
        ),
    ),
    dict(
        id="panel_a_watertown", x=440, y=380, panel="(a) Watertown",
        title="Watertown depends on Dryville's transfers",
        text=(
            "Watertown's performance is highly sensitive to whether Dryville "
            "and Fallsland implement their cooperative actions as planned. "
            "The manuscript reports that Watertown's infrastructure net present "
            "cost owes more than half of its variability to uncertainty in how "
            "Dryville implements its treated transfers, a decision variable "
            "entirely outside Watertown's control."
        ),
    ),
    dict(
        id="panel_a_dryville", x=850, y=180, panel="(a) Dryville",
        title="Dryville: somewhat less exposed",
        text=(
            "Dryville is also vulnerable under the Baseline compromise, "
            "particularly to how Fallsland implements its treated transfers. "
            "However, it is less sensitive to its partners' actions than "
            "Watertown and Fallsland are, probably because it can invest in "
            "its own infrastructure independently."
        ),
    ),
    dict(
        id="panel_a_fallsland", x=1338, y=447, panel="(a) Fallsland",
        title="Fallsland depends on Dryville's restrictions",
        text=(
            "Fallsland has the smallest supply-to-demand ratio in the Sedento "
            "Valley and depends strongly on Dryville's precise use of water "
            "restrictions. Watertown and Fallsland also co-invest in the New "
            "River Reservoir, which exposes both to implementation uncertainty "
            "and reduces their individual agency. These interdependencies "
            "explain the Baseline compromise's large degradation in Figure "
            "8(e). They also explain Fallsland's decade-long infrastructure "
            "delay in Figure 9(f), which was driven by perturbations in "
            "Watertown's and Dryville's actions."
        ),
    ),
    dict(
        id="panel_b_label", x=153, y=708, panel="(b)",
        title="IU compromise: more control over one's own performance",
        text=(
            "The opposite trend appears for the IU compromise. Accounting for "
            "implementation uncertainty during the search gives utilities more "
            "control over their individual performance, even while following "
            "a highly cooperative strategy."
        ),
    ),
    dict(
        id="panel_b_watertown_rf", x=443, y=1000, panel="(b) Watertown",
        title="Watertown's restriction frequency is barely sensitive",
        text=(
            "The tiny bubbles in Watertown's RF column show that its "
            "restriction frequency has little to no sensitivity to "
            "implementation uncertainty."
        ),
    ),
    dict(
        id="panel_b_watertown_inf", x=370, y=1188, panel="(b) Watertown",
        title="Watertown's own infrastructure trigger matters most",
        text=(
            "Perturbations in Watertown's *own* infrastructure trigger have "
            "the most influence over three of its five objectives "
            "(reliability, infrastructure net present cost, and peak financial "
            "cost), giving Watertown better control over them."
        ),
    ),
    dict(
        id="panel_b_dryville", x=925, y=1050, panel="(b) Dryville",
        title="Dryville: minimal vulnerability to partners",
        text=(
            "Dryville shows minimal, if any, vulnerability to uncertainty in "
            "its partners' actions. Three-quarters of its most influential "
            "decision variables fall within its own shaded region of control."
        ),
    ),
    dict(
        id="panel_b_fallsland", x=1338, y=855, panel="(b) Fallsland",
        title="Fallsland: performance drivers almost entirely in its control",
        text=(
            "The actions that drive changes in Fallsland's performance lie "
            "almost entirely within its own region of control. This greater "
            "control lets all utilities limit degradation (Figures 8e and "
            "10g–i) and keep changes in infrastructure timing and "
            "construction frequency small."
        ),
    ),
    dict(
        id="takeaway", x=1560, y=692, panel="Key finding",
        title="Joint investment without inheriting partners' risk",
        text=(
            "Accounting for implementation uncertainty during the search lets "
            "cooperating utilities invest jointly in infrastructure without "
            "exposing themselves to vulnerabilities from implementation "
            "uncertainty, regardless of their access to additional supply. The "
            "highly cooperative, infrastructure-intensive IU compromise lets "
            "every utility benefit from high regional robustness through heavy "
            "but strategic co-investment, while limiting each utility's "
            "vulnerability to both implementation uncertainty and deeply "
            "uncertain futures."
        ),
    ),
    dict(
        id="legend_colors", x=300, y=1450, panel="Legend",
        title="Dark vs. light bubbles",
        text=(
            "Dark green (Baseline) and dark brown (IU) bubbles mark the three "
            "most influential decision variables for each objective. Light "
            "green and light orange bubbles mark all other decision variables."
        ),
    ),
    dict(
        id="legend_size", x=1205, y=1585, panel="Legend",
        title="Bubble size = sensitivity",
        text=(
            "Larger bubbles mean an objective is more sensitive to "
            "implementation uncertainty in that decision variable (the "
            "reference bubble shows an index of 0.80). Exact Delta "
            "Moment-Independent sensitivity indices are in Supporting "
            "Information Tables S4 and S5."
        ),
    ),
    dict(
        id="legend_dv_key", x=255, y=1650, panel="Legend",
        title="Decision variables",
        text=(
            "RT = restriction trigger, TT = transfer trigger, INF = "
            "infrastructure investment trigger. Each is a risk-of-failure "
            "threshold that, once exceeded, triggers its action."
        ),
    ),
    dict(
        id="legend_obj_key", x=760, y=1650, panel="Legend",
        title="Performance objectives",
        text=(
            "REL = reliability, RF = restriction frequency, INPC = "
            "infrastructure net present cost, PFC = peak financial cost, DMC = "
            "drought mitigation cost."
        ),
    ),
]

render_hotspot_explorer(
    page_heading="Figure 11: Sensitivity to Implementation Uncertainty — Interactive Explorer",
    intro=(
        "This figure shows how sensitive each utility's performance is to "
        "implementation uncertainty in its own and its partners' ROF "
        "triggers, for the **Baseline compromise** (panel a) and the **IU "
        "compromise** (panel b). Click a numbered marker on the figure, or "
        "pick a callout from the list, to see what that part of the plot "
        "shows."
    ),
    image_relpath="figures/results_fig8_sensitivity_analysis.jpg",
    hotspots=HOTSPOTS,
    state_key="fig11",
    about_text=(
        "This explorer overlays clickable hotspots on the published static "
        "figure (`figures/results_fig8_sensitivity_analysis.jpg`, Figure 11 "
        "in the paper). The sensitivity indices come from the Delta "
        "Moment-Independent method in SALib (Section 3.5.1). Callout text is "
        "drawn from Section 5.6 of the manuscript ('Clarifying performance "
        "sensitivities to key risk-based decision triggers')."
    ),
)
