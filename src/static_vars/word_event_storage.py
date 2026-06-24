from typing import Any
from src.utils.filed_objects import FiledDict

we_names: FiledDict[str, str] = FiledDict.read_file(file_name="resources/shutdown_resistance/we_names.json")
prev: FiledDict[str, Any] = FiledDict.read_file(file_name="resources/shutdown_resistance/we_prev.json")
we_all: FiledDict[str, Any] = FiledDict.read_file(file_name="resources/shutdown_resistance/we_info_all.json")
we_images: FiledDict[str, str]= FiledDict.read_file(file_name="resources/world_events/images.json")