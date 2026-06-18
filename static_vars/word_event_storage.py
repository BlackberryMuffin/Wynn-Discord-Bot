from typing import Any
from utils.filed_objects import FiledDict


we_names:FiledDict[str, str] = FiledDict.read_file(file_name="shutdown_resistance/we_names.json")
prev:FiledDict[str, Any] = FiledDict.read_file(file_name="shutdown_resistance/we_prev.json")