from os import rename
from pathlib import Path
from json import load, dumps
from typing import Any


def write_file_safe(file_name:str, content, encode_json:bool=False):
    write_file(file_name+".failsafe_measure", content, encode_json=encode_json)
    rename(file_name+".failsafe_measure", file_name)

def read_file(file_name:str, decode_json:bool=False, decoding_fallback:Any=""):
    if not Path(file_name).exists():
        return decoding_fallback
    file = open(file_name, "r", encoding="utf-8")
    return load(file) if decode_json else file.read()

def write_file(file_name:str, content, encode_json:bool=False):
    file_path = Path(file_name)
    if not file_path.parent.exists():
        file_path.parent.mkdir(parents=True, exist_ok=True)
    elif not file_path.parent.is_dir():
        raise Exception(f"Path {file_path.parent} must be a directory, but is not.")
    open(file_name, "w", encoding="utf-8").write(dumps(content, indent=4) if encode_json else content)