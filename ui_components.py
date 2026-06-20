import html

import streamlit as st

from storage import add_item, delete_item, item_exists, update_status


def _set_flash(message: str, level: str = "success") -> None:
    st.session_state["flash_message"] = message
    st.session_state["flash_level"] = level


def _rating_text(item: dict) -> str:
    rating = item.get("rating")
    if rating in (None, ""):
        return "Unrated"
    return str(rating)


def _year_text(item: dict) -> str:
    year = item.get("year")
    if year in (None, ""):
        return "N/A"
    return str(year)


def _card_html(item: dict) -> str:
    title = html.escape(item.get("title", "Unknown Title"))
    media_type = html.escape(item.get("type", "movie"))
    year = _year_text(item)
    rating = _rating_text(item)
    overview = (item.get("overview") or "").strip()
    short_overview = overview[:120].rstrip()
    if len(overview) > 120:
        short_overview += "..."

    if item.get("poster_url"):
        style = (
            "background-image: linear-gradient(180deg, rgba(5, 5, 5, 0.12) 0%, "
            f"rgba(5, 5, 5, 0.84) 100%), url('{item['poster_url']}');"
        )
        card_class = "poster-card with-image"
    else:
        style = ""
        card_class = "poster-card"

    overview_html = ""
    if short_overview:
        overview_html = f'<div class="card-overview">{html.escape(short_overview)}</div>'

    return f"""
    <div class="{card_class}" style="{style}">
        <div class="card-badges">
            <div class="card-badge">★ {rating}</div>
            <div class="card-badge type">{media_type}</div>
        </div>
        <div class="card-spacer"></div>
        <div class="card-title">{title}</div>
        <div class="card-meta">{html.escape(year)}</div>
        {overview_html}
    </div>
    """


def render_header():
    left, center, right = st.columns([1.1, 2.4, 0.6], gap="large")

    with left:
        st.markdown(
            """
            <div class="brand-stack">
                <span class="brand-line">The</span>
                <span class="brand-line">Movie</span>
                <span class="brand-line">Tracker</span>
            </div>
            """,
            unsafe_allow_html=True,
        )

    search_submitted = False
    query = st.session_state.get("search_query", "")

    with center:
        with st.form("header_search_form", clear_on_submit=False):
            search_input = st.text_input(
                "Search movies or series",
                value=st.session_state.get("search_query", ""),
                placeholder="Search a movie or a series",
                label_visibility="collapsed",
            )
            search_submitted = st.form_submit_button("Search")
            if search_submitted:
                query = search_input.strip()

    with right:
        st.markdown('<div class="header-spacer"></div>', unsafe_allow_html=True)
        go_home = st.button("Home", key="go-home-button", use_container_width=True)

    return {
        "search_submitted": search_submitted,
        "query": query,
        "go_home": go_home,
    }


def render_stats(stats: dict) -> None:
    stat_items = [
        ("Total", stats.get("total", 0)),
        ("Suggested", stats.get("suggested", 0)),
        ("Watching", stats.get("watching", 0)),
        ("Watched", stats.get("watched", 0)),
        ("Movies", stats.get("movies", 0)),
        ("Shows", stats.get("shows", 0)),
    ]

    html = ['<div class="stats-grid">']
    for label, value in stat_items:
        html.append(
            f"""
            <div class="stat-card">
                <div class="stat-label">{label}</div>
                <div class="stat-value">{value}</div>
            </div>
            """
        )
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def render_status_controls(item: dict, key_prefix: str = "") -> None:
    trakt_id = item.get("trakt_id")
    media_type = item.get("type")
    title = item.get("title", "Title")
    items = st.session_state.get("items", [])
    exists = item_exists(items, trakt_id, media_type)

    if exists:
        col1, col2, col3, col4 = st.columns(4, gap="small")
        actions = [
            ("suggested", "Suggested", col1),
            ("watching", "Watching", col2),
            ("watched", "Watched", col3),
        ]

        for status, label, column in actions:
            with column:
                if st.button(
                    label,
                    key=f"{status}-{media_type}-{trakt_id}-{key_prefix}",
                    use_container_width=True,
                ):
                    st.session_state["items"] = update_status(
                        st.session_state["items"],
                        trakt_id,
                        media_type,
                        status,
                    )
                    _set_flash(f"{title} moved to {label.lower()}.")
                    st.rerun()

        with col4:
            if st.button(
                "Delete",
                key=f"delete-{media_type}-{trakt_id}-{key_prefix}",
                use_container_width=True,
            ):
                st.session_state["items"] = delete_item(
                    st.session_state["items"],
                    trakt_id,
                    media_type,
                )
                _set_flash(f"{title} removed from your tracker.")
                st.rerun()
    else:
        col1, col2, col3 = st.columns(3, gap="small")
        actions = [
            ("suggested", "Add Suggested", col1),
            ("watching", "Add Watching", col2),
            ("watched", "Add Watched", col3),
        ]

        for status, label, column in actions:
            with column:
                if st.button(
                    label,
                    key=f"{status}-{media_type}-{trakt_id}-{key_prefix}",
                    use_container_width=True,
                ):
                    st.session_state["items"] = add_item(
                        st.session_state["items"],
                        item,
                        status=status,
                    )
                    _set_flash(f"{title} added to {status}.")
                    st.rerun()


def render_media_card(item: dict, card_key_prefix: str = "", show_actions: bool = True) -> None:
    st.markdown(_card_html(item), unsafe_allow_html=True)
    if show_actions:
        render_status_controls(item, key_prefix=card_key_prefix)


def render_empty_state(message: str) -> None:
    st.markdown(f'<div class="empty-state">{message}</div>', unsafe_allow_html=True)


def render_media_grid(items: list[dict], columns: int = 5) -> None:
    if not items:
        return

    columns = max(1, columns)

    for start in range(0, len(items), columns):
        row_items = items[start : start + columns]
        row_columns = st.columns(len(row_items), gap="large")
        for index, item in enumerate(row_items):
            with row_columns[index]:
                render_media_card(
                    item,
                    card_key_prefix=f"grid-{start}-{index}",
                )


def render_media_row(title: str, items: list[dict], empty_message: str) -> None:
    st.markdown(f'<div class="section-title">{title}</div>', unsafe_allow_html=True)

    if not items:
        render_empty_state(empty_message)
        return

    render_media_grid(items, columns=min(5, max(1, len(items))))
