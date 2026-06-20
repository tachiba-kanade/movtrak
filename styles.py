import streamlit as st


def load_css() -> None:
    st.markdown(
        """
        <style>
        :root {
            --page-bg: #ffffff;
            --shell-bg: #f1f1f1;
            --text-main: #111111;
            --text-muted: #666666;
            --search-bg: #d9d9d9;
            --chip-bg: rgba(255, 255, 255, 0.16);
            --chip-border: rgba(255, 255, 255, 0.16);
            --badge-dark: rgba(15, 15, 15, 0.74);
            --badge-light: rgba(255, 255, 255, 0.16);
            --card-gradient: linear-gradient(180deg, #23262f 0%, #15171d 52%, #090a0d 100%);
            --card-shadow: 0 20px 40px rgba(18, 18, 18, 0.12);
            --card-radius: 26px;
        }

        .stApp {
            background: radial-gradient(circle at top left, rgba(241, 241, 241, 0.72), transparent 24%), var(--page-bg);
            color: var(--text-main);
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        }

        .block-container {
            max-width: 96rem;
            padding-top: 1.4rem;
            padding-bottom: 2rem;
            padding-left: 1.4rem;
            padding-right: 1.4rem;
            background: var(--shell-bg);
            border-radius: 36px;
            padding: 2rem 2rem 2.4rem;
            min-height: calc(100vh - 3rem);
        }

        .brand-stack {
            line-height: 0.92;
            padding-top: 0.35rem;
        }

        .brand-line {
            display: block;
            font-size: clamp(2.2rem, 4vw, 4.25rem);
            font-weight: 900;
            letter-spacing: -0.06em;
        }

        .header-spacer {
            height: 0.4rem;
        }

        .section-title {
            font-size: 1.55rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            margin: 0.5rem 0 1rem;
        }

        .result-caption {
            font-size: 1rem;
            color: var(--text-muted);
            margin: 0.25rem 0 1.2rem;
        }

        .result-caption strong {
            color: var(--text-main);
        }

        .poster-card {
            position: relative;
            min-height: 260px;
            padding: 1rem;
            border-radius: var(--card-radius);
            background: var(--card-gradient);
            box-shadow: var(--card-shadow);
            color: #ffffff;
            overflow: hidden;
        }

        .poster-card::after {
            content: "";
            position: absolute;
            inset: auto -8% -18% auto;
            width: 180px;
            height: 180px;
            background: radial-gradient(circle, rgba(255, 184, 77, 0.28), transparent 58%);
            pointer-events: none;
        }

        .poster-card.with-image {
            background-size: cover;
            background-position: center;
        }

        .poster-card.with-image::before {
            content: "";
            position: absolute;
            inset: 0;
            background: linear-gradient(180deg, rgba(5, 5, 5, 0.15) 0%, rgba(5, 5, 5, 0.86) 100%);
        }

        .poster-card > * {
            position: relative;
            z-index: 1;
        }

        .card-badges {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 0.6rem;
            margin-bottom: 1rem;
        }

        .card-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.35rem;
            padding: 0.28rem 0.62rem;
            border-radius: 999px;
            background: var(--badge-dark);
            border: 1px solid rgba(255, 255, 255, 0.08);
            font-size: 0.84rem;
            font-weight: 700;
        }

        .card-badge.type {
            background: var(--badge-light);
            border-color: var(--chip-border);
            text-transform: capitalize;
        }

        .card-spacer {
            min-height: 108px;
        }

        .card-title {
            font-size: 1.28rem;
            font-weight: 800;
            line-height: 1.08;
            letter-spacing: -0.03em;
            margin-bottom: 0.45rem;
        }

        .card-meta {
            font-size: 0.95rem;
            color: rgba(255, 255, 255, 0.82);
        }

        .card-overview {
            margin-top: 0.75rem;
            font-size: 0.88rem;
            line-height: 1.45;
            color: rgba(255, 255, 255, 0.82);
        }

        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
            gap: 0.85rem;
            margin: 0.4rem 0 1.6rem;
        }

        .stat-card {
            background: rgba(255, 255, 255, 0.52);
            border-radius: 22px;
            padding: 0.9rem 1rem;
        }

        .stat-label {
            color: var(--text-muted);
            font-size: 0.84rem;
            margin-bottom: 0.3rem;
        }

        .stat-value {
            font-size: 1.55rem;
            font-weight: 800;
            letter-spacing: -0.03em;
        }

        .empty-state {
            background: rgba(255, 255, 255, 0.45);
            border: 1px dashed rgba(17, 17, 17, 0.12);
            border-radius: 20px;
            color: var(--text-muted);
            padding: 1rem 1.1rem;
            margin-bottom: 1.4rem;
        }

        .stTextInput {
            position: relative;
        }

        .stTextInput::before {
            content: "⌕";
            position: absolute;
            left: 1.15rem;
            top: 0.95rem;
            font-size: 1.4rem;
            color: #424242;
            z-index: 10;
        }

        .stTextInput input {
            height: 3.85rem;
            border: 0;
            border-radius: 999px;
            background: var(--search-bg);
            color: var(--text-main);
            font-size: 1.15rem;
            padding-left: 3rem;
            box-shadow: none;
        }

        .stTextInput input::placeholder {
            color: #333333;
            opacity: 1;
        }

        div[data-testid="stForm"] {
            background: transparent;
            border: 0;
            padding: 0;
        }

        .stButton > button,
        .stFormSubmitButton > button {
            border-radius: 999px;
            border: 0;
            background: #d0d0d0;
            color: #111111;
            font-weight: 700;
            min-height: 2.5rem;
            padding: 0 1rem;
            box-shadow: none;
        }

        .stButton > button:hover,
        .stFormSubmitButton > button:hover {
            background: #c4c4c4;
            color: #111111;
        }

        .action-strip {
            margin-top: 0.7rem;
            margin-bottom: 1.2rem;
        }

        @media (max-width: 900px) {
            .block-container {
                padding-top: 1rem;
                padding-bottom: 1.5rem;
                padding-left: 0.75rem;
                padding-right: 0.75rem;
                border-radius: 24px;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
