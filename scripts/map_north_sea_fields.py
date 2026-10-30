"""Map Grane, Statfjord and Kristin from official SODIR field outlines.

Source: https://factpages.sodir.no/downloads/shape/fldArea.zip
Run from the project root with the GIS environment:
    python scripts/map_north_sea_fields.py
"""

from pathlib import Path

import cartopy.crs as ccrs
import cartopy.feature as cfeature
import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns


ROOT = Path(__file__).resolve().parents[1]
FIELDS = ROOT / "course" / "data" / "fldArea.zip"
OUTPUT = ROOT / "course" / "img" / "champs_norvegiens.png"

TEAL = "#23373b"
OCEAN = "#fafafa"
BORDER = "#c6cecc"
ORANGE = "#e87722"


def main():
    fields = gpd.read_file(FIELDS)
    names = ["GRANE", "STATFJORD", "KRISTIN"]
    fields = fields.loc[fields["fieldName"].isin(names)].to_crs("EPSG:4326")
    if set(fields["fieldName"]) != set(names):
        raise ValueError("Un ou plusieurs champs sont absents du shapefile SODIR.")

    geographic = ccrs.PlateCarree()
    projection = ccrs.LambertConformal(
        central_longitude=4, central_latitude=61, standard_parallels=(55, 67)
    )

    sns.set_context("talk")
    plt.rcParams.update({"font.family": "Roboto"})
    fig = plt.figure(figsize=(10, 8))
    fig.patch.set_facecolor(OCEAN)
    ax = fig.add_subplot(111, projection=projection)
    ax.set_extent((-10, 20, 54, 69), crs=geographic)
    ax.set_facecolor(OCEAN)

    ax.add_feature(cfeature.OCEAN.with_scale("50m"), facecolor=OCEAN, zorder=0)
    ax.add_feature(cfeature.LAND.with_scale("50m"), facecolor=TEAL, zorder=1)
    ax.add_feature(
        cfeature.BORDERS.with_scale("50m"),
        edgecolor=BORDER, linewidth=0.8, zorder=2,
    )
    ax.coastlines(resolution="50m", color=BORDER, linewidth=0.8, zorder=2)
    ax.gridlines(
        crs=geographic,
        draw_labels=False,
        xlocs=range(-10, 21, 5),
        ylocs=range(54, 70, 2),
        color=TEAL,
        linewidth=0.7,
        linestyle=":",
        alpha=0.22,
        zorder=2.5,
    )

    # The field polygons are very small at this scale, so mark them with dots.
    ax.add_geometries(
        fields.geometry, crs=geographic, facecolor=ORANGE,
        edgecolor=ORANGE, linewidth=1.2, zorder=4,
    )
    points = fields.geometry.representative_point()
    ax.scatter(
        points.x, points.y, transform=geographic,
        s=90, color=ORANGE, edgecolor=OCEAN, linewidth=1.2, zorder=5,
    )

    label_positions = {
        "GRANE": (0.8, 59.2),
        "STATFJORD": (0.3, 61.8),
        "KRISTIN": (4.9, 65.4),
    }
    for name, point in zip(fields["fieldName"], points):
        lon, lat = label_positions[name]
        ax.plot(
            [point.x, lon], [point.y, lat], transform=geographic,
            color=ORANGE, linewidth=1.1, zorder=5,
        )
        ax.text(
            lon, lat, name.title(), transform=geographic,
            color=ORANGE, fontsize=20, fontweight="medium",
            ha="right", va="center", zorder=6,
        )

    countries = {
        "Royaume-Uni": (-7.7, 59.4),
        "Norvège": (8.2, 67.0),
    }
    for name, (lon, lat) in countries.items():
        ax.text(
            lon, lat, name, transform=geographic,
            ha="center", va="center", color=TEAL,
            fontsize=18, fontweight="medium", zorder=3,
        )

    ax.spines["geo"].set_edgecolor(TEAL)
    ax.spines["geo"].set_linewidth(1)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.97, bottom=0.03)
    fig.canvas.draw()
    map_bounds = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    fig.savefig(OUTPUT, dpi=220, facecolor=OCEAN, bbox_inches=map_bounds, pad_inches=0)
    plt.close(fig)
    print(OUTPUT)


if __name__ == "__main__":
    main()
