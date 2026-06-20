import html

import streamlit as st

from storage import get_items_by_status, get_stats, load_items
from styles import load_css
from trakt_service import (
    configure_trakt,
    get_popular_movies,
    get_popular_shows,
    get_trending_movies,
    get_trending_shows,
    search_media,
)
from ui_components import (
    render_empty_state,
    render_header,
    render_media_grid,
    render_media_row,
    render_stats,
)


st.set_page_config(
    page_title="The Movie Tracker",
    page_icon="🎬",
    layout="wide",
)


def init_session_state() -> None:
    defaults = {
        "page": "home",
        "search_query": "",
        "items": load_items(),
        "search_results": [],
        "trending_movies": [],
        "trending_shows": [],
        "api_error": "",
        "flash_message": "",
        "flash_level": "success",
    }

    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def show_flash_message() -> None:
    message = st.session_state.get("flash_message", "")
    if not message:
        return

    level = st.session_state.get("flash_level", "success")
    if level == "error":
        st.error(message)
    elif level == "warning":
        st.warning(message)
    else:
        st.success(message)

    st.session_state["flash_message"] = ""


def run_search(query: str) -> None:
    cleaned_query = query.strip()
    if not cleaned_query:
        st.session_state["flash_message"] = "Please enter a search query first."
        st.session_state["flash_level"] = "warning"
        st.session_state["page"] = "home"
        return

    try:
        st.session_state["search_results"] = search_media(cleaned_query)
        st.session_state["search_query"] = cleaned_query
        st.session_state["page"] = "search"
        st.session_state["api_error"] = ""
    except Exception as error:  # pragma: no cover - depends on network/api
        st.session_state["search_results"] = []
        st.session_state["search_query"] = cleaned_query
        st.session_state["page"] = "search"
        st.session_state["api_error"] = str(error)


def load_discovery_sections() -> None:
    if st.session_state.get("api_error"):
        return

    try:
        configure_trakt()
        if not st.session_state["trending_movies"]:
            st.session_state["trending_movies"] = get_trending_movies(limit=5)
        if not st.session_state["trending_shows"]:
            st.session_state["trending_shows"] = get_trending_shows(limit=5)
    except Exception as error:  # pragma: no cover - depends on network/api
        st.session_state["api_error"] = str(error)

    if not st.session_state["trending_movies"]:
        try:
            st.session_state["trending_movies"] = get_popular_movies(limit=5)
        except Exception:
            pass

    if not st.session_state["trending_shows"]:
        try:
            st.session_state["trending_shows"] = get_popular_shows(limit=5)
        except Exception:
            pass


def render_home_page() -> None:
    items = st.session_state["items"]
    stats = get_stats(items)
    watching_items = get_items_by_status(items, "watching")
    suggested_items = get_items_by_status(items, "suggested")
    watched_items = get_items_by_status(items, "watched")

    render_stats(stats)
    render_media_row(
        "Currently Watching",
        watching_items,
        "You have not marked anything as currently watching yet.",
    )
    render_media_row(
        "Suggested To Watch",
        suggested_items,
        "Search for a movie or show, or pick something from the discovery rows below.",
    )
    render_media_row(
        "Previously Watched",
        watched_items,
        "Your watched list is empty right now.",
    )

    if not suggested_items:
        load_discovery_sections()
        render_media_row(
            "Trending Movies",
            st.session_state.get("trending_movies", []),
            "Trending movies could not be loaded right now.",
        )
        render_media_row(
            "Trending Shows",
            st.session_state.get("trending_shows", []),
            "Trending shows could not be loaded right now.",
        )


def render_search_page() -> None:
    query = st.session_state.get("search_query", "")
    st.markdown(
        f'<div class="section-title">Search Results</div>'
        f'<div class="result-caption">Showing search results for: <strong>{html.escape(query)}</strong></div>',
        unsafe_allow_html=True,
    )

    if st.session_state.get("api_error"):
        st.error(st.session_state["api_error"])
        return

    results = st.session_state.get("search_results", [])
    if not results:
        render_empty_state("No results found. Try another movie or series title.")
        return

    render_media_grid(results, columns=4)
    # TODO: Add a detail page for richer movie/show information later.


def main() -> None:
    init_session_state()
    load_css()

    header_state = render_header()
    if header_state["go_home"]:
        st.session_state["page"] = "home"
        st.session_state["api_error"] = ""

    if header_state["search_submitted"]:
        run_search(header_state["query"])

    show_flash_message()

    if st.session_state.get("api_error") and st.session_state["page"] == "home":
        st.error(st.session_state["api_error"])

    if st.session_state["page"] == "search":
        render_search_page()
    else:
        render_home_page()


main()
