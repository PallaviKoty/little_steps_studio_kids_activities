"""Little Steps Studio - Streamlit app: activity finder, favourites and parent tips."""

import html
import random

import streamlit as st

from activities import (
    ACTIVITIES,
    ALL_AGE_GROUPS,
    ANY_CATEGORY,
    CATEGORIES,
    DURATION_OPTIONS,
    LOCATION_OPTIONS,
)

st.set_page_config(page_title="Little Steps Studio", page_icon="🧸", layout="centered")

# Pill colours for each category: (background, text) - all high contrast
CATEGORY_COLOURS = {
    "Movement": ("#D9480F", "#FFFFFF"),
    "Confidence": ("#6F42C1", "#FFFFFF"),
    "Problem-solving": ("#0B7285", "#FFFFFF"),
    "Independence": ("#2B8A3E", "#FFFFFF"),
    "Creativity and connection": ("#C2255C", "#FFFFFF"),
}

CUSTOM_CSS = """
<style>
/* Keep the page a comfortable reading width on every screen */
.block-container { max-width: 720px; padding: 1.5rem 1rem 3rem; }

/* Welcome header */
.lss-header {
    background: linear-gradient(135deg, #FF6B5B 0%, #FFB347 100%);
    color: #FFFFFF; border-radius: 20px; padding: 1.4rem 1.2rem;
    text-align: center; margin-bottom: 1rem;
    box-shadow: 0 4px 14px rgba(255, 107, 91, 0.25);
}
.lss-header h1 { margin: 0; padding: 0; font-size: 1.9rem; color: #FFFFFF; }
.lss-header p { margin: 0.3rem 0 0; font-size: 1.05rem; color: #FFFFFF; }

/* Activity cards (bordered containers) */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.lss-card-marker) {
    background: #FFFFFF; border: 1px solid #F3D9B8; border-radius: 16px;
    box-shadow: 0 3px 12px rgba(45, 49, 66, 0.08); padding: 1.1rem;
}

/* Category pill badge */
.lss-pill {
    display: inline-block; padding: 0.25rem 0.8rem; border-radius: 999px;
    font-size: 0.85rem; font-weight: 700; margin-bottom: 0.4rem;
}

/* Buttons: rounded, touch-friendly, clear hover state */
div[data-testid="stButton"] button {
    border-radius: 12px; min-height: 46px; font-weight: 600;
    transition: transform 0.1s ease, box-shadow 0.15s ease, background-color 0.15s ease;
}
div[data-testid="stButton"] button:hover {
    transform: translateY(-1px); box-shadow: 0 4px 10px rgba(45, 49, 66, 0.15);
}
div[data-testid="stButton"] button[kind="primary"]:hover { background-color: #E5503F; }
div[data-testid="stButton"] button[kind="secondary"] { border: 2px solid #FF6B5B; color: #2D3142; background: #FFFFFF; }
div[data-testid="stButton"] button[kind="secondary"]:hover { background-color: #FFF4E6; border-color: #E5503F; }

/* Slightly larger tap targets for tabs on phones */
button[data-baseweb="tab"] { min-height: 46px; }

/* Free 5-Card Sample (printable) */
.no-print {
    background: #FFF4E6; border: 2px dashed #FF6B5B; border-radius: 12px;
    padding: 0.9rem 1rem; margin-bottom: 1rem; color: #2D3142;
}
.print-cover {
    background: linear-gradient(135deg, #FF6B5B 0%, #FFB347 100%); color: #FFFFFF;
    border-radius: 16px; padding: 1.4rem 1.2rem; text-align: center; margin-bottom: 1rem;
}
.print-cover h2 { margin: 0; padding: 0; font-size: 1.6rem; color: #FFFFFF; }
.print-cover .tagline { margin: 0.3rem 0 0; font-size: 1.1rem; font-weight: 600; color: #FFFFFF; }
.print-cover .note { margin: 0.5rem 0 0; font-size: 0.95rem; color: #FFFFFF; }
.print-card {
    background: #FFFFFF; border: 1px solid #F3D9B8; border-radius: 16px;
    padding: 1.1rem 1.2rem; margin-bottom: 1.2rem; color: #2D3142;
    break-inside: avoid; page-break-inside: avoid;
}
.print-card h3 { margin: 0.2rem 0 0.3rem; padding: 0; font-size: 1.3rem; color: #2D3142; }
.print-card .meta { color: #495057; font-size: 0.95rem; margin-bottom: 0.5rem; }
.print-card h4 { margin: 0.6rem 0 0.2rem; padding: 0; font-size: 1rem; color: #D9480F; }
.print-card ul, .print-card ol { margin: 0.1rem 0 0.2rem; padding-left: 1.3rem; }
.print-card .bonus { background: #E7F5FF; border-radius: 10px; padding: 0.5rem 0.7rem; margin-top: 0.6rem; }
.print-card .safety { background: #FFF3BF; border-radius: 10px; padding: 0.5rem 0.7rem; margin-top: 0.5rem; }
/* Printable Packs storefront */
.lss-store-header {
    background: linear-gradient(135deg, #FF6B5B 0%, #FFB347 100%); color: #FFFFFF;
    border-radius: 16px; padding: 1.2rem; text-align: center; margin-bottom: 1rem;
}
.lss-store-header h2 { margin: 0; padding: 0; font-size: 1.45rem; color: #FFFFFF; }
.lss-store-header p { margin: 0.5rem 0 0; font-size: 1rem; color: #FFFFFF; }
.lss-product-badge {
    display: inline-block; background: #2B8A3E; color: #FFFFFF; border-radius: 999px;
    padding: 0.15rem 0.7rem; font-size: 0.8rem; font-weight: 700;
}
.lss-product h3 { margin: 0.3rem 0; padding: 0; font-size: 1.1rem; color: #2D3142; }
.lss-product p { color: #495057; font-size: 0.92rem; margin: 0 0 0.5rem; }
.lss-price { font-size: 1.5rem; font-weight: 800; color: #D9480F; margin: 0.2rem 0 0.6rem; }
.lss-price small { font-size: 0.8rem; font-weight: 600; color: #2B8A3E; }
.lss-faq {
    background: #FFF4E6; border: 1px solid #F3D9B8; border-radius: 12px;
    padding: 0.8rem 1rem; text-align: center; color: #2D3142; margin-top: 0.5rem;
}
.lss-callout {
    background: #FFF9F0; border-left: 4px solid #FFB347; border-radius: 8px;
    padding: 0.6rem 0.9rem; margin-top: 1.2rem; color: #495057; font-size: 0.92rem;
}

.print-footer {
    text-align: center; color: #495057; font-size: 0.9rem; padding-top: 0.8rem;
    border-top: 2px solid #F3D9B8; break-inside: avoid; page-break-inside: avoid;
}

@media print {
    header, [data-testid="stHeader"], [data-testid="stToolbar"], [data-testid="stDecoration"],
    [data-testid="stSidebar"], [data-testid="stTabs"] [role="tablist"],
    div[data-baseweb="tab-list"], .no-print, .lss-header {
        display: none !important;
    }
    * { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
    .block-container { max-width: 100% !important; padding: 0 !important; }
    .print-cover { margin-bottom: 0.8cm; }
    .print-card {
        break-inside: avoid; page-break-inside: avoid;
        margin-bottom: 0.8cm; padding: 0.6cm;
    }
}
</style>
"""


def apply_custom_style():
    """Inject the custom CSS once per page run."""
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def category_pill_html(category):
    """Return a coloured pill badge for a category."""
    background, text_colour = CATEGORY_COLOURS.get(category, ("#495057", "#FFFFFF"))
    return (f'<span class="lss-pill" style="background:{background};'
            f'color:{text_colour};">{category}</span>')


def minutes_from_text(duration_text):
    """Turn '15 minutes' into the number 15."""
    return int(duration_text.split()[0])


def find_matching_activities(age, location, available_time, category):
    """Return activities that match all four filters.

    - Age: the chosen age group must be one the activity supports.
    - Location: 'Either' (chosen) matches everything; otherwise the activity
      must be that location or 'Either'.
    - Time: the activity must fit within the available time.
    - Category: 'Any category' matches everything.
    """
    available_minutes = minutes_from_text(available_time)
    return [
        activity
        for activity in ACTIVITIES
        if age in activity["recommended_age"]
        and (location == "Either" or activity["location"] in (location, "Either"))
        and minutes_from_text(activity["duration"]) <= available_minutes
        and (category == ANY_CATEGORY or activity["category"] == category)
    ]


def get_favourites():
    """Return the saved activity numbers (safe even if session_state was reset)."""
    if "favourites" not in st.session_state:
        st.session_state.favourites = []
    return st.session_state.favourites


def toggle_favourite(activity_number):
    """Add the activity to favourites, or remove it if already saved."""
    favourites = get_favourites()
    if activity_number in favourites:
        favourites.remove(activity_number)
    else:
        favourites.append(activity_number)


def find_activity_by_number(activity_number):
    """Look up an activity by its number; returns None if not found."""
    return next((a for a in ACTIVITIES if a["number"] == activity_number), None)


def show_activity_card(activity, key_prefix):
    """Display one activity inside a bordered card with a favourite button."""
    with st.container(border=True):
        # Hidden marker lets the CSS target activity cards only
        st.markdown('<span class="lss-card-marker"></span>', unsafe_allow_html=True)
        st.markdown(category_pill_html(activity["category"]), unsafe_allow_html=True)
        st.subheader(f"#{activity['number']} {activity['title']}")
        st.caption(
            f"👧 {', '.join(activity['recommended_age'])} · "
            f"⏱ {activity['duration']} · "
            f"📍 {activity['location']}"
        )
        st.markdown("**Materials**")
        st.markdown("\n".join(f"- {item}" for item in activity["materials"]))
        st.markdown("**Steps**")
        st.markdown("\n".join(f"{i}. {s}" for i, s in enumerate(activity["instructions"], 1)))
        st.markdown("**Skills developed:** " + ", ".join(activity["skills_developed"]))
        st.info(f"⭐ Bonus challenge: {activity['bonus_challenge']}")
        if activity["safety_note"]:
            st.warning(f"🛟 Safety: {activity['safety_note']}")
        is_saved = activity["number"] in get_favourites()
        st.button(
            "💛 Saved in Favourites (Remove)" if is_saved else "🤍 Save to Favourites",
            key=f"{key_prefix}_fav_{activity['number']}",
            on_click=toggle_favourite,
            args=(activity["number"],),
        )


def show_finder_tab():
    st.header("What shall we play today?")

    # Radio buttons keep the choices clean (no typing needed)
    # A dropdown keeps six age bands tidy on small phone screens
    age = st.selectbox("Child's age", ALL_AGE_GROUPS, index=None, placeholder="Choose an age")
    location = st.radio("Location", LOCATION_OPTIONS, index=None, horizontal=True)
    minutes = st.radio("Available time", DURATION_OPTIONS, index=None, horizontal=True)
    category = st.selectbox("Category", [ANY_CATEGORY] + CATEGORIES)

    if st.button("Find an Activity", type="primary", use_container_width=True):
        if None in (age, location, minutes):
            st.session_state["current_number"] = None
            st.session_state["missing_filters"] = True
        else:
            st.session_state["missing_filters"] = False
            matches = find_matching_activities(age, location, minutes, category)
            # Store only numbers so the data stays simple and safe
            st.session_state["match_numbers"] = [a["number"] for a in matches]
            st.session_state["current_number"] = random.choice(matches)["number"] if matches else None
            st.session_state["searched"] = True

    if st.session_state.get("missing_filters"):
        st.info("👋 Pick an age, location and time above, then press the button!")
        return

    if not st.session_state.get("searched"):
        st.info("🌈 Choose your options above and we'll find a fun activity for you.")
        return

    match_numbers = st.session_state.get("match_numbers", [])
    current = find_activity_by_number(st.session_state.get("current_number"))
    if not match_numbers or current is None:
        st.warning(
            "😕 We couldn't find an activity for all those choices.\n\n"
            "Try relaxing one filter: set **Location** to \"Either\", "
            "set **Category** to \"Any category\", or choose a longer time."
        )
        return

    show_activity_card(current, key_prefix="finder")

    if len(match_numbers) > 1:
        if st.button("🔁 Find another activity"):
            others = [n for n in match_numbers if n != current["number"]]
            st.session_state["current_number"] = random.choice(others)
            st.rerun()
    else:
        st.caption("✨ This is the only exact match for these choices. "
                   "Try a different filter to see more ideas!")

    st.markdown(
        '<div class="lss-callout">🖨️ Want all 175 activities as ready-to-print A4 play cards '
        'for offline playtime? Open the <b>Printable Packs</b> tab above.</div>',
        unsafe_allow_html=True,
    )


def show_favourites_tab():
    st.header("My Favourites")
    saved = [a for a in map(find_activity_by_number, get_favourites()) if a]
    if not saved:
        st.info("💛 Nothing saved yet. Tap \"Save to Favourites\" on an activity "
                "you love and it will appear here.")
        return
    for activity in saved:
        with st.expander(f"#{activity['number']} {activity['title']}"):
            show_activity_card(activity, key_prefix="favourites")


def show_about_tab():
    st.header("About Little Steps Studio")
    st.write(
        "Little Steps Studio helps parents of children aged 0–6 find simple, "
        "screen-free, low-prep play ideas using everyday household items. "
        "No special equipment, no long preparation — just time together."
    )
    st.subheader("Quick tips for busy parents")
    st.markdown(
        "- 🧒 **Follow your child's lead.** If they want to change the game, go with it.\n"
        "- ⏱ **Keep it short.** Ten happy minutes beat twenty tired ones.\n"
        "- 🌟 **Celebrate effort, not perfection.** Say \"I love how hard you tried!\"\n"
        "- 👀 **Stay close.** Supervise play, especially with balloons, small items or active games.\n"
        "- 🧹 **Check the space.** Clear tripping hazards and keep small objects away from mouths."
    )


SAMPLE_ACTIVITY_NUMBERS = [3, 9, 14, 20, 25]

PRINTABLE_PACKS = [
    {
        "title": "Baby & Toddler Play Deck (Ages 0–3)",
        "description": "75 gentle, safety-checked sensory, bonding, and movement cards for babies and toddlers.",
        "price": "SGD 7.90",
        "saving": "",
        "button": "Get the 0–3 Deck (SGD 7.90)",
        "url": "https://payhip.com/b/p8BRj",
    },
    {
        "title": "Preschool Play Deck (Ages 3–6)",
        "description": "100 screen-free, low-prep activity cards covering movement, confidence, "
                       "problem-solving, independence, and creativity.",
        "price": "SGD 7.90",
        "saving": "",
        "button": "Get the 3–6 Deck (SGD 7.90)",
        "url": "https://payhip.com/b/2AXzS",
    },
    {
        "title": "Complete Early Years Bundle (Ages 0–6)",
        "description": "All 175 printable activity cards (0–3 + 3–6 decks together) — "
                       "best value for growing families and siblings.",
        "price": "SGD 12.90",
        "saving": "Save SGD 2.90",
        "button": "Get the Complete Bundle (SGD 12.90)",
        "url": "https://payhip.com/b/2KzoX",
    },
]


def show_packs_tab():
    st.markdown(
        '<div class="lss-store-header"><h2>Take Little Steps Studio Offline — '
        'Printable Play Card Decks</h2>'
        '<p>Print these A4 card decks at home, cut them out, and keep them in a kitchen drawer '
        'or diaper bag for instant screen-free play.</p></div>',
        unsafe_allow_html=True,
    )
    columns = st.columns(len(PRINTABLE_PACKS))
    for column, pack in zip(columns, PRINTABLE_PACKS):
        with column:
            with st.container(border=True):
                st.markdown('<span class="lss-card-marker"></span>', unsafe_allow_html=True)
                badge = f'<span class="lss-product-badge">{html.escape(pack["saving"])}</span>' if pack["saving"] else ""
                st.markdown(
                    f'<div class="lss-product">{badge}<h3>{html.escape(pack["title"])}</h3>'
                    f'<p>{html.escape(pack["description"])}</p>'
                    f'<div class="lss-price">{html.escape(pack["price"])}</div></div>',
                    unsafe_allow_html=True,
                )
                st.link_button(pack["button"], pack["url"], use_container_width=True)
    st.markdown(
        '<div class="lss-faq">✅ Instant digital PDF download &nbsp;•&nbsp; '
        '🖨️ Print at home on standard A4 paper &nbsp;•&nbsp; '
        '🏠 Uses everyday household items</div>',
        unsafe_allow_html=True,
    )


def printable_card_html(activity):
    """Return a self-contained HTML card for one activity (print-friendly)."""
    esc = html.escape
    materials = "".join(f"<li>{esc(m)}</li>" for m in activity["materials"])
    steps = "".join(f"<li>{esc(s)}</li>" for s in activity["instructions"])
    safety = (f'<div class="safety"><strong>🛟 Safety note:</strong> '
              f'{esc(activity["safety_note"])}</div>') if activity["safety_note"] else ""
    return (
        '<div class="print-card">'
        f'{category_pill_html(esc(activity["category"]))}'
        f'<h3>#{activity["number"]} {esc(activity["title"])}</h3>'
        f'<div class="meta">👧 <strong>Age:</strong> {esc(", ".join(activity["recommended_age"]))} · '
        f'⏱ <strong>Duration:</strong> {esc(activity["duration"])} · '
        f'📍 <strong>Location:</strong> {esc(activity["location"])}</div>'
        f'<h4>Materials</h4><ul>{materials}</ul>'
        f'<h4>Steps</h4><ol>{steps}</ol>'
        f'<h4>Skills developed</h4><div>{esc(", ".join(activity["skills_developed"]))}</div>'
        f'<div class="bonus"><strong>⭐ Bonus challenge:</strong> {esc(activity["bonus_challenge"])}</div>'
        f'{safety}'
        '</div>'
    )


def show_sample_tab():
    st.markdown(
        '<div class="no-print">🖨️ To export this 5-card sample as a PDF, press '
        '<strong>Ctrl + P</strong> (or <strong>Cmd + P</strong> on Mac) and choose '
        '\'Save as PDF\' as the destination. Tip: Disable \'Headers and footers\' in '
        'browser print settings for the cleanest look.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="print-cover"><h2>Little Steps Studio — Free 5-Card Play Sample</h2>'
        '<p class="tagline">Play, learn and grow together.</p>'
        '<p class="note">5 simple, screen-free activities for children aged 0–6 '
        'using everyday household items.</p></div>',
        unsafe_allow_html=True,
    )
    cards = [a for a in map(find_activity_by_number, SAMPLE_ACTIVITY_NUMBERS) if a]
    for activity in cards:
        st.markdown(printable_card_html(activity), unsafe_allow_html=True)
    st.markdown(
        '<div class="print-footer">Little Steps Studio • Play, learn and grow together. • '
        'Always supervise young children during play.</div>',
        unsafe_allow_html=True,
    )


def main():
    apply_custom_style()
    st.markdown(
        '<div class="lss-header"><h1>🧸 Little Steps Studio</h1>'
        '<p>Play, learn and grow together.</p></div>',
        unsafe_allow_html=True,
    )
    favourite_count = len(get_favourites())
    favourites_label = f"My Favourites ({favourite_count})" if favourite_count else "My Favourites"
    finder_tab, favourites_tab, about_tab, sample_tab, packs_tab = st.tabs(
        ["Activity Finder", favourites_label, "About & Parent Tips", "Free 5-Card Sample", "Printable Packs"]
    )
    with finder_tab:
        show_finder_tab()
    with favourites_tab:
        show_favourites_tab()
    with about_tab:
        show_about_tab()
    with sample_tab:
        show_sample_tab()
    with packs_tab:
        show_packs_tab()


main()
