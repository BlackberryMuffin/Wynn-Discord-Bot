from src.utils.file_stuff import read_file
d = read_file(".TOKENS.json", decode_json=True)
d = d if d else read_file("../../.TOKENS.json", decode_json=True)
DISCORD = d["discord"]
WYNN = d["wynn"]
del d, read_file