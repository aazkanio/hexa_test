from fastapi import APIRouter, UploadFile, File
from app.utils.converter import geojson_to_gdf, gdf_to_geojson

router = APIRouter(prefix="/geo", tags=["Geoprocessing"])

@router.post("/buffer")
async def process_buffer(file: UploadFile = File(...), distance: float = 0.01):
    raw = await file.read()
    gdf = geojson_to_gdf(raw)

    gdf["buffer"] = gdf.buffer(distance)

    return {
        "original_rows": len(gdf),
        "output": gdf_to_geojson(gdf[["buffer"]])
    }
