from os import rename, path, remove
from pathlib import Path
import json
from typing import Any


def _help_write_file(file_name: str, open_type: str, content: str, encode_json: bool) -> None:
    open(file_name, open_type, encoding="utf-8").\
        write(json.dumps(content, indent=4) if encode_json else content)

def write_file(file_name: str, content, encode_json: bool) -> None:
    exists = path.exists(file_name)
    if not exists and not path.exists(path.dirname(file_name)):
        Path(path.dirname(file_name)).mkdir(parents=True, exist_ok=True)
    _help_write_file(file_name, "w" if exists else "x", content, encode_json)

def write_file_safe(file_name: str, content, encode_json: bool) -> None:
    write_file(file_name+".failsafe_measure", content, encode_json=encode_json)
    if path.exists(file_name): remove(file_name)
    rename(file_name+".failsafe_measure", file_name)

def read_file(file_name: str, decode_json: bool, *, decoding_fallback: Any=None) -> Any:
    content = path.exists(file_name) and open(file_name, "r", encoding="utf-8").read()
    if not content:
        return "" if ((not decode_json) or (decoding_fallback is None)) else decoding_fallback
    return json.loads(content) if decode_json else content