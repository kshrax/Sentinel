
import streamlit as st


def metric_card(
    title,
    value,
    subtitle="",
    accent="#193B78"
):
    html = f"""
    <div style="
        background: #FFFFFF;
        border: 1.5px solid #930031;
        border-radius: 15px;
        padding: 20px;
        min-height: 125px;
        box-shadow: 0 3px 10px rgba(25,59,120,0.04);
        box-sizing: border-box;
        font-family: sans-serif;
    ">
        <div style="
            font-size: 13px;
            color: #778195;
            font-weight: 600;
            margin-bottom: 13px;
        ">{title}</div>

        <div style="
            font-size: 29px;
            color: {accent};
            font-weight: 800;
            margin-bottom: 7px;
        ">{value}</div>

        <div style="
            font-size: 11px;
            color: #98A2B3;
        ">{subtitle}</div>
    </div>
    """

    st.html(html)


def section_header(title, subtitle=None):

    subtitle = subtitle or ""

    html = f"""
    <div style="
        margin: 10px 0 15px 0;
        font-family: sans-serif;
    ">
        <div style="
            color: #193B78;
            font-size: 17px;
            font-weight: 700;
        ">{title}</div>

        <div style="
            color: #8993A4;
            font-size: 12px;
            margin-top: 4px;
        ">{subtitle}</div>
    </div>
    """

    st.html(html)


def insight_card(
    title,
    description,
    color="#193B78"
):

    html = f"""
    <div style="
        background: #FFFFFF;
        border: 1.5px solid #930031;
        border-left: 4px solid {color};
        border-radius: 12px;
        padding: 16px;
        margin-bottom: 10px;
        box-shadow: 0 2px 6px rgba(25,59,120,0.025);
        font-family: sans-serif;
    ">
        <div style="
            font-size: 14px;
            font-weight: 700;
            color: #193B78;
            margin-bottom: 6px;
        ">{title}</div>

        <div style="
            font-size: 12px;
            line-height: 1.6;
            color: #667085;
        ">{description}</div>
    </div>
    """

    st.html(html)
