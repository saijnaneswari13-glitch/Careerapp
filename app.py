import streamlit as st
from pathlib import Path
import base64

# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------
st.set_page_config(
    page_title="Career Canvas-Intelligence Portfolio Creator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# YOUR DETAILS - CHANGE ONLY THESE
# --------------------------------------------------

TEAM_MEMBERS = [
    "Ch Jnaneswari",
    "G Anusha",
    "K lavanya",
    "P Durga Prasanna"
]

GUIDE_NAME = "Adbul Aziz"

# మీ published portfolio link ఇక్కడ పెట్టండి
PORTFOLIO_LINK = "https://resumetoportfolioapp-dgsbvgizmavuqekuawrr9h.streamlit.app/"

# Background image పేరు
BACKGROUND_IMAGE = "background.jpg"


# --------------------------------------------------
# BACKGROUND IMAGE
# --------------------------------------------------

image_path = Path(BACKGROUND_IMAGE)

if image_path.exists():
    encoded = base64.b64encode(image_path.read_bytes()).decode()
    background = f"url('data:image/jpeg;base64,{encoded}')"
else:
    background = "linear-gradient(135deg, #172d50, #304c70, #101f3b)"


# --------------------------------------------------
# TEAM MEMBERS
# --------------------------------------------------

team_html = ""

for member in TEAM_MEMBERS:
    team_html += f"<div>{member}</div>"


# --------------------------------------------------
# CSS + HTML
# --------------------------------------------------

html_code = """
<style>

* {
    box-sizing: border-box;
}

html, body {
    margin: 0;
    padding: 0;
}

[data-testid="stAppViewContainer"] {
    background: BACKGROUND;
}

[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}


/* MAIN PAGE */

.home-page {
    min-height: 100vh;
    position: relative;
    overflow: hidden;
    font-family: Arial, Helvetica, sans-serif;
    color: white;
}


/* DARK OVERLAY */

.overlay {
    position: absolute;
    inset: 0;
    background: linear-gradient(
        rgba(12, 35, 67, 0.52),
        rgba(8, 27, 55, 0.78)
    );
}


/* HOME BUTTON */

.home-area {
    position: absolute;
    top: 30px;
    left: 7%;
    z-index: 5;
}

.home-button {
    display: inline-block;
    padding: 13px 29px;
    border-radius: 35px;

    background: linear-gradient(
        90deg,
        #168cff,
        #7035ff
    );

    color: white !important;
    text-decoration: none !important;

    font-size: 18px;
    font-weight: bold;

    box-shadow: 0 8px 25px rgba(0,0,0,0.30);

    transition: 0.3s;
}

.home-button:hover {
    transform: translateY(-3px);
}


/* LOGOS */

.logo-area {
    position: absolute;
    top: 25px;
    right: 7%;
    z-index: 5;

    display: flex;
    align-items: center;
    gap: 12px;

    background: rgba(255,255,255,0.94);

    padding: 10px 18px;

    border-radius: 20px;

    box-shadow: 0 8px 30px rgba(0,0,0,0.25);
}

.logo {
    height: 50px;
    min-width: 70px;

    display: flex;
    align-items: center;
    justify-content: center;

    border-radius: 10px;

    background: #f5f7fa;

    color: #174d88;

    font-weight: bold;

    font-size: 13px;
}

.microsoft {
    font-size: 22px;
    color: #1976d2;
}

.apssdc {
    font-size: 11px;
}

.skillap {
    font-size: 11px;
}


/* HERO */

.hero {
    position: relative;
    z-index: 2;

    min-height: 100vh;

    display: flex;
    flex-direction: column;

    align-items: center;
    justify-content: center;

    text-align: center;

    padding: 100px 7% 160px;
}


/* WELCOME */

.welcome {
    font-size: 22px;

    font-weight: 800;

    letter-spacing: 8px;

    margin-bottom: 20px;
}


/* TITLE */

.title {
    margin: 0;

    font-size: clamp(48px, 6vw, 88px);

    font-weight: 900;

    line-height: 1.05;

    letter-spacing: -2px;

    text-shadow:
        0 7px 25px rgba(0,0,0,0.35);
}

.title .purple {
    color: #c9a9ff;
}


/* DESCRIPTION */

.description {
    max-width: 1050px;

    margin-top: 32px;

    font-size: 19px;

    line-height: 1.9;

    color: white;

    text-shadow:
        0 3px 12px rgba(0,0,0,0.45);
}


/* CREATE BUTTON */

.create-button {
    display: inline-block;

    margin-top: 34px;

    padding: 18px 44px;

    border-radius: 40px;

    background: linear-gradient(
        90deg,
        #168cff,
        #7433ff
    );

    color: white !important;

    text-decoration: none !important;

    font-size: 20px;

    font-weight: 800;

    box-shadow:
        0 12px 32px rgba(0,0,0,0.35);

    transition: 0.3s;
}

.create-button:hover {
    transform: translateY(-4px) scale(1.03);
}


/* PROCESS */

.process {
    margin-top: 24px;

    font-size: 16px;

    font-weight: 600;

    color: white;
}


/* BOTTOM GLASS BOXES */

.bottom-box {
    position: fixed;

    bottom: 22px;

    z-index: 10;

    padding: 13px 22px;

    background: rgba(255,255,255,0.14);

    border: 1px solid rgba(255,255,255,0.28);

    border-radius: 18px;

    backdrop-filter: blur(14px);

    box-shadow:
        0 8px 28px rgba(0,0,0,0.25);
}


/* TEAM */

.team-box {
    left: 7%;

    text-align: left;
}

.team-title {
    font-size: 12px;

    font-weight: bold;

    letter-spacing: 1px;

    margin-bottom: 5px;

    opacity: 0.85;
}

.team-names {
    font-size: 14px;

    font-weight: 600;

    line-height: 1.5;
}


/* GUIDE */

.guide-box {
    right: 7%;

    min-width: 200px;

    text-align: center;
}

.guide-title {
    font-size: 12px;

    font-weight: bold;

    letter-spacing: 1px;

    margin-bottom: 5px;

    opacity: 0.85;
}

.guide-name {
    font-size: 16px;

    font-weight: 800;
}


/* MOBILE */

@media (max-width: 800px) {

    .logo-area {
        right: 4%;
        top: 90px;
    }

    .home-area {
        left: 4%;
    }

    .hero {
        padding-top: 180px;
    }

    .description {
        font-size: 16px;
    }

    .bottom-box {
        position: relative;

        left: auto;
        right: auto;
        bottom: auto;

        width: fit-content;

        margin: 10px auto;
    }
}

</style>


<div class="home-page">

    <div class="overlay"></div>


    <!-- HOME -->

    <div class="home-area">

        <a
            href="/"
            class="home-button"
        >
            🏠 Home
        </a>

    </div>


    <!-- LOGOS -->

    <div class="logo-area">

        <div class="logo microsoft">
            ▦
        </div>

        <div class="logo apssdc">
            APSSDC
        </div>

        <div class="logo skillap">
            SKILL AP
        </div>

    </div>


    <!-- HERO -->

    <div class="hero">

        <div class="welcome">
            W E L C O M E&nbsp;&nbsp; T O
        </div>


        <h1 class="title">
            Resume
            <span class="purple">to</span>
            Portfolio
        </h1>


        <div class="description">

            <b>
                Artificial Intelligence Career for Women (AICW)
            </b>

            which is organized by the collaboration of
            <b>Microsoft</b> and <b>APSSDC</b>,
            implemented by <b>edunet Foundation</b>.

            <br>

            Transform your resume into a professional
            and personalized portfolio website.

            <br>

            Upload your resume, automatically extract your details,
            and showcase your skills, education, projects,
            certificates and achievements in one beautiful portfolio.

        </div>


        <!-- CREATE PORTFOLIO -->

        <a
            href="PORTFOLIO_LINK"
            target="_blank"
            class="create-button"
        >
            🚀&nbsp;&nbsp; Create My Portfolio →
        </a>


        <div class="process">

            Upload Resume
            &nbsp;•&nbsp;
            Extract Details
            &nbsp;•&nbsp;
            Generate Portfolio
            &nbsp;•&nbsp;
            Go Live

        </div>

    </div>


    <!-- TEAM MEMBERS -->

    <div class="bottom-box team-box">

        <div class="team-title">
            👥 TEAM MEMBERS
        </div>

        <div class="team-names">
            TEAM_MEMBERS
        </div>

    </div>


    <!-- GUIDE -->

    <div class="bottom-box guide-box">

        <div class="guide-title">
            🎓 PROJECT GUIDE
        </div>

        <div class="guide-name">
            GUIDE_NAME
        </div>

    </div>

</div>
"""


# Replace values safely
html_code = html_code.replace("BACKGROUND", background)
html_code = html_code.replace("PORTFOLIO_LINK", PORTFOLIO_LINK)
html_code = html_code.replace("TEAM_MEMBERS", team_html)
html_code = html_code.replace("GUIDE_NAME", GUIDE_NAME)


# --------------------------------------------------
# RENDER PAGE
# --------------------------------------------------

st.markdown(
    html_code,
    unsafe_allow_html=True
)