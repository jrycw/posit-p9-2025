import marimo

__generated_with = "0.16.5"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import polars as pl
    from matplotlib.figure import Figure
    from plotnine import (
        aes,
        element_blank,
        element_rect,
        element_text,
        geom_segment,
        geom_text,
        ggplot,
        position_nudge,
        scale_color_identity,
        scale_size_identity,
        scale_y_discrete,
        theme,
        theme_void,
        watermark,
    )
    return (
        Figure,
        aes,
        element_blank,
        element_rect,
        element_text,
        geom_segment,
        geom_text,
        ggplot,
        mo,
        pl,
        position_nudge,
        scale_color_identity,
        scale_size_identity,
        scale_y_discrete,
        theme,
        theme_void,
        watermark,
    )


@app.cell
def _(mo):
    mo.md(r"""## Preparations""")
    return


@app.cell
def _():
    # source1: https://truthsocial.com/@realDonaldTrump/114270398531479278
    # source2:
    # "https://upload.wikimedia.org/wikipedia/commons/
    # thumb/3/36/Seal_of_the_President_of_the_United_States.svg/
    # 800px-Seal_of_the_President_of_the_United_States.svg.png"
    logo_filename = "logo_resized.png"

    data = {
        "country": [
            "China",
            "European Union",
            "Vietnam",
            "Taiwan",
            "Japan",
            "India",
            "South Korea",
            "Thailand",
            "Switzerland",
            "Indonesia",
            "Malaysia",
            "Cambodia",
            "United Kingdom",
            "South Africa",
            "Brazil",
            "Bangladesh",
            "Singapore",
            "Israel",
            "Philippines",
            "Chile",
            "Australia",
            "Pakistan",
            "Turkey",
            "Sri Lanka",
            "Colombia",
        ],
        "tariffs_charged": [
            "67%",
            "39%",
            "90%",
            "64%",
            "46%",
            "52%",
            "50%",
            "72%",
            "61%",
            "64%",
            "47%",
            "97%",
            "10%",
            "60%",
            "10%",
            "74%",
            "10%",
            "33%",
            "34%",
            "10%",
            "10%",
            "58%",
            "10%",
            "88%",
            "10%",
        ],
        "reciprocal_tariffs": [
            "34%",
            "20%",
            "46%",
            "32%",
            "24%",
            "26%",
            "25%",
            "36%",
            "31%",
            "32%",
            "24%",
            "49%",
            "10%",
            "30%",
            "10%",
            "37%",
            "10%",
            "17%",
            "17%",
            "10%",
            "10%",
            "29%",
            "10%",
            "44%",
            "10%",
        ],
    }

    country, tariffs_charged, reciprocal_tariffs = data.keys()

    dark_navy_blue = "#0B162A"  # background
    light_blue = "#B5D3E7"  # row
    white = "#FFFFFF"  # row
    yellow = "#F6D588"  # "reciprocal_tariffs" column
    gold = "#FFF8DE"  # logo

    fontname_georgia = "Georgia"  # title
    fontname_roboto = "Roboto"  # body

    # column width
    x_col1_start, x_col1_end = 5, 52.5
    x_col2_start, x_col2_end = 60, 75
    x_col3_start, x_col3_end = 82.5, 97.5

    # x-position for body text
    x_col1_text = 5
    x_col2_text = x_col2_start + (x_col2_end - x_col2_start) / 3 + 1
    x_col3_text = x_col3_start + (x_col3_end - x_col3_start) / 3 + 1
    return (
        country,
        dark_navy_blue,
        data,
        fontname_georgia,
        fontname_roboto,
        gold,
        light_blue,
        logo_filename,
        reciprocal_tariffs,
        tariffs_charged,
        white,
        x_col1_end,
        x_col1_start,
        x_col1_text,
        x_col2_end,
        x_col2_start,
        x_col2_text,
        x_col3_end,
        x_col3_start,
        x_col3_text,
        yellow,
    )


@app.cell
def _(mo):
    mo.md(r"""## Main DataFrame""")
    return


@app.cell
def _(country, data, light_blue, pl, white):
    def tweak_df() -> pl.DataFrame:
        return (
            pl.DataFrame(data)
            .with_row_index()
            .with_columns(
                pl.col(country).cast(pl.Categorical),
                pl.when(pl.col("index").mod(2).eq(0))
                .then(pl.lit(light_blue))
                .otherwise(pl.lit(white))
                .alias("color_mod"),
            )
        )

    df = tweak_df()
    df
    return (df,)


@app.cell
def _(mo):
    mo.md(r"""## Textdata DataFrame""")
    return


@app.cell
def _(fontname_georgia, gold, pl, white):
    def get_textdata_df(x_ref: float = 0.0, y_ref: float = 0.0) -> pl.DataFrame:
        title_fontsize = 16
        title_fontweight = "bold"
        heading_fontsize = 8
        heading_fontweight = "bold"
        subheading_fontsize = 6
        subheading_fontweight = "normal"

        return pl.DataFrame(
            {
                "label": [
                    "Reciprocal Tariffs",  # title
                    "Country",  # col1
                    "Tariffs Charged",  # col2
                    "to the U.S.A.",
                    "Including",
                    "Currency Manipulation",
                    "and Trade Barriers",
                    "U.S.A. Discounted",  # col3
                    "Reciprocal Tariffs",
                ],
                "x": [
                    x_ref + 34.0,
                    x_ref + 29.5,
                    x_ref + 67.5,
                    x_ref + 67.5,
                    x_ref + 67.5,
                    x_ref + 67.5,
                    x_ref + 67.5,
                    x_ref + 89.5,
                    x_ref + 89.5,
                ],
                "y": [
                    y_ref + 27,
                    y_ref + 25.5,
                    y_ref + 26.8,
                    y_ref + 26.4,
                    y_ref + 26.1,
                    y_ref + 25.8,
                    y_ref + 25.5,
                    y_ref + 26.0,
                    y_ref + 25.6,
                ],
                "color": [
                    gold,
                    white,
                    white,
                    white,
                    white,
                    white,
                    white,
                    white,
                    white,
                ],
                "fontsize": [
                    title_fontsize,
                    heading_fontsize,
                    heading_fontsize,
                    heading_fontsize,
                    subheading_fontsize,
                    subheading_fontsize,
                    subheading_fontsize,
                    heading_fontsize,
                    heading_fontsize,
                ],
                "fontweight": [
                    title_fontweight,
                    heading_fontweight,
                    heading_fontweight,
                    heading_fontweight,
                    subheading_fontweight,
                    subheading_fontweight,
                    subheading_fontweight,
                    heading_fontweight,
                    heading_fontweight,
                ],
                "fontname": [
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                    fontname_georgia,
                ],
            }
        )

    textdata_df = get_textdata_df()
    textdata_df
    return (textdata_df,)


@app.cell
def _(mo):
    mo.md(r"""## Plot function""")
    return


@app.cell
def _(
    aes,
    country,
    df,
    geom_segment,
    geom_text,
    ggplot,
    logo_filename,
    position_nudge,
    reciprocal_tariffs,
    scale_color_identity,
    scale_size_identity,
    scale_y_discrete,
    tariffs_charged,
    textdata_df,
    watermark,
    x_col1_end,
    x_col1_start,
    x_col1_text,
    x_col2_end,
    x_col2_start,
    x_col2_text,
    x_col3_end,
    x_col3_start,
    x_col3_text,
    yellow,
):
    def plot_g() -> ggplot:
        geom_segment_props = {"size": 8, "lineend": "round"}

        geom_text_props = {
            "ha": "left",
            "va": "center",
            "position": position_nudge(y=-0.08),
            "size": 10,
            "fontweight": "bold",
        }

        return (
            ggplot(data=df, mapping=aes(y=country, yend=country))
            # col1 segment
            + geom_segment(
                mapping=aes(x=x_col1_start, xend=x_col1_end, color="color_mod"),
                **geom_segment_props,
            )
            # col2 segment
            + geom_segment(
                mapping=aes(x=x_col2_start, xend=x_col2_end, color="color_mod"),
                **geom_segment_props,
            )
            # col3 segment
            + geom_segment(
                mapping=aes(x=x_col3_start, xend=x_col3_end),
                color=yellow,
                **geom_segment_props,
            )
            # col1 text
            + geom_text(aes(x=x_col1_text, label=country), **geom_text_props)
            # col2 text
            + geom_text(aes(x=x_col2_text, label=tariffs_charged), **geom_text_props)
            # col3 text
            + geom_text(aes(x=x_col3_text, label=reciprocal_tariffs), **geom_text_props)
            # using "color_mod" column directly
            + scale_color_identity()
            # expand extra space
            + scale_y_discrete(
                limits=df.select(country).reverse().to_series().to_list(),
                expand=(0.02, 0, 0, 1.5),
            )
            # title and headers
            + geom_text(
                data=textdata_df,
                mapping=aes(
                    x="x",
                    y="y",
                    label="label",
                    color="color",
                    size="fontsize",
                    fontweight="fontweight",
                    fontname="fontname",
                ),
                va="bottom",
                ha="center",
            )
            # using "fontsize" column directly
            + scale_size_identity()
            # logo
            + watermark(logo_filename, 100, 2235)
        )
    return (plot_g,)


@app.cell
def _(mo):
    mo.md(r"""## Theme""")
    return


@app.cell
def _(
    Figure,
    dark_navy_blue,
    element_blank,
    element_rect,
    element_text,
    fontname_roboto,
    ggplot,
    theme,
    theme_void,
):
    def themify(p: ggplot) -> Figure:
        return (
            p
            + theme_void()
            + theme(
                legend_position="none",  # turns off the legend
                axis_text_x=element_blank(),
                axis_text_y=element_blank(),
                axis_title_x=element_blank(),
                axis_title_y=element_blank(),
                panel_background=element_rect(fill=dark_navy_blue),
                plot_background=element_rect(fill=dark_navy_blue),
                text=element_text(family=fontname_roboto),
                dpi=300,
                figure_size=(6, 8),
            )
        ).draw(show=False)
    return (themify,)


@app.cell
def _(mo):
    mo.md(r"""## Draw""")
    return


@app.cell
def _(plot_g, themify):
    p = plot_g()
    fig = themify(p)
    fig
    return


if __name__ == "__main__":
    app.run()
