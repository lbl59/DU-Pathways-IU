from __future__ import annotations

import base64
from io import BytesIO
from pathlib import Path

import plotly.graph_objects as go
import streamlit as st
from PIL import Image

REPO_ROOT = Path(__file__).resolve().parent


@st.cache_data(show_spinner=False)
def _load_image_as_data_uri(path: Path) -> tuple[str, int, int]:
    img = Image.open(path).convert("RGB")
    width, height = img.size
    buf = BytesIO()
    img.save(buf, format="JPEG", quality=90)
    b64 = base64.b64encode(buf.getvalue()).decode("ascii")
    return f"data:image/jpeg;base64,{b64}", width, height


def _clicked_hotspot_id(event, hotspots: list[dict]) -> str | None:
    """Return the id of the hotspot marker the user clicked, if any.

    The hotspot markers are the only trace in the figure, so the clicked
    point's index maps directly onto ``hotspots``. ``customdata`` is used as a
    fallback; Streamlit may return it either as a plain string or as a
    one-element list, so both shapes are handled.
    """
    if not event:
        return None
    points = (event.get("selection") or {}).get("points") or []
    if not points:
        return None
    clicked = points[0]

    index = clicked.get("point_index", clicked.get("point_number"))
    if isinstance(index, int) and 0 <= index < len(hotspots):
        return hotspots[index]["id"]

    customdata = clicked.get("customdata")
    if isinstance(customdata, (list, tuple)):
        customdata = customdata[0] if customdata else None
    return customdata if isinstance(customdata, str) else None


def render_hotspot_explorer(
    *,
    page_heading: str,
    intro: str,
    image_relpath: str,
    hotspots: list[dict],
    about_text: str,
    state_key: str,
    marker_color: str = "#8B0000",
) -> None:
    """Render a static figure overlaid with clickable, numbered hotspots.

    This is the shared rendering engine behind every "Figure N Explorer" page
    in ``pages/``. Each page just supplies its own figure image, its own list
    of hotspot dicts (each with ``id``, ``x``, ``y``, ``panel``, ``title``,
    ``text``), and a unique ``state_key`` so that multiple explorer pages can
    coexist without clobbering each other's ``st.session_state``.

    Note: this function intentionally does *not* call
    ``st.set_page_config`` — that can only be called once per app run, and
    ``streamlit_app.py`` (the ``st.navigation`` router) already calls it once
    for the whole app. Each page's browser-tab/sidebar title instead comes
    from the ``title=`` passed to its ``st.Page(...)`` entry in
    ``streamlit_app.py``.

    Parameters
    ----------
    page_heading:
        Heading shown via ``st.title`` at the top of the page.
    intro:
        Intro paragraph shown under the heading.
    image_relpath:
        Path to the figure image, relative to the repo root
        (e.g. ``"figures/results_fig2_robustness.jpg"``).
    hotspots:
        List of dicts, each with keys ``id``, ``x``, ``y`` (pixel coordinates
        in source-image space, origin top-left), ``panel``, ``title``, and
        ``text``. The first hotspot in the list is selected by default.
    about_text:
        Text shown inside the "About this page" expander.
    state_key:
        Unique prefix for this page's ``st.session_state``/widget keys.
    marker_color:
        Hex color for the hotspot markers.
    """
    image_path = REPO_ROOT / image_relpath
    st.title(page_heading)
    st.write(intro)

    if not image_path.exists():
        st.error(f"Could not find the figure at {image_path}. Has the file moved?")
        st.stop()

    if not hotspots:
        st.error("No hotspots defined for this page.")
        st.stop()

    img_uri, img_w, img_h = _load_image_as_data_uri(image_path)

    id_to_hotspot = {h["id"]: h for h in hotspots}

    # -----------------------------------------------------------------
    # Build the interactive figure: static image + clickable hotspot markers.
    # -----------------------------------------------------------------
    fig = go.Figure()

    fig.add_layout_image(
        dict(
            source=img_uri,
            xref="x",
            yref="y",
            x=0,
            y=0,
            sizex=img_w,
            sizey=img_h,
            sizing="stretch",
            layer="below",
        )
    )

    fig.add_trace(
        go.Scatter(
            x=[h["x"] for h in hotspots],
            y=[h["y"] for h in hotspots],
            mode="markers+text",
            text=[str(i + 1) for i in range(len(hotspots))],
            textfont=dict(color="white", size=12, family="Arial Black"),
            marker=dict(
                size=26,
                color=marker_color,
                opacity=0.85,
                line=dict(color="white", width=2),
            ),
            customdata=[h["id"] for h in hotspots],
            hovertext=[f"{h['panel']}: {h['title']}" for h in hotspots],
            hoverinfo="text",
            name="callouts",
        )
    )

    # Lock both axes so the figure cannot be zoomed or panned; scrolling the
    # page just scrolls past the figure instead of resizing it.
    fig.update_xaxes(visible=False, range=[0, img_w], fixedrange=True)
    fig.update_yaxes(visible=False, range=[img_h, 0], scaleanchor="x", fixedrange=True)
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        height=760,
        plot_bgcolor="white",
        dragmode=False,
    )

    selected_key = f"{state_key}_selected_id"
    plot_key = f"{state_key}_plot"

    # The id of the hotspot whose explanation is shown. It starts on the first
    # hotspot and only changes when the user clicks a marker on the figure.
    if st.session_state.get(selected_key) not in id_to_hotspot:
        st.session_state[selected_key] = hotspots[0]["id"]

    col_fig, col_callout = st.columns([2.2, 1], gap="large")

    with col_fig:
        event = st.plotly_chart(
            fig,
            width="stretch",
            on_select="rerun",
            selection_mode=("points",),
            key=plot_key,
            config={
                "scrollZoom": False,
                "doubleClick": False,
                "displayModeBar": False,
                "showAxisDragHandles": False,
            },
        )

        # A click on a marker updates the selected callout.
        clicked_id = _clicked_hotspot_id(event, hotspots)
        if clicked_id in id_to_hotspot:
            st.session_state[selected_key] = clicked_id

    with col_callout:
        hotspot = id_to_hotspot[st.session_state[selected_key]]
        number = hotspots.index(hotspot) + 1
        st.caption(f"Callout {number} of {len(hotspots)} · {hotspot['panel']}")
        st.markdown(f"### {hotspot['title']}")
        st.write(hotspot["text"])
        st.markdown("---")
        st.caption("Click another numbered marker on the figure to see its explanation.")

    st.markdown("---")
    with st.expander("About this page"):
        st.write(about_text)
