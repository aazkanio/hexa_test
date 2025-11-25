import geopandas as gpd
import json

def geojson_to_gdf(raw_content: bytes):
    data = json.loads(raw_content.decode("utf-8"))
    gdf = gpd.GeoDataFrame.from_features(data["features"])

    if not gdf.crs or gdf.crs.to_string() != "EPSG:4326":
        gdf = gdf.to_crs(epsg=4326)

    return gdf

def gdf_to_geojson(gdf):
    return json.loads(gdf.to_json())
