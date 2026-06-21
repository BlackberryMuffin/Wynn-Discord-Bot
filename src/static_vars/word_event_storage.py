from typing import Any
from src.utils.filed_objects import FiledDict, FiledList

we_names: FiledDict[str, str] = FiledDict.read_file(file_name="shutdown_resistance/we_names.json")
prev: FiledDict[str, Any] = FiledDict.read_file(file_name="shutdown_resistance/we_prev.json")
we_all: FiledList[Any] = FiledList.read_file(file_name="shutdown_resistance/we_info_all.json")

# TODO create/update we_info_all.json every x minutes