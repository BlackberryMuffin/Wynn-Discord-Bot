from dataclasses import dataclass
from src.utils.file_stuff import write_file_safe, read_file

@dataclass(frozen=True)
class FiledDict[K, V](dict[K, V]):
    file_name: str

    def ior(self, other):
        return super().__ior__(other)

    def save_file(self) -> None:
        write_file_safe(file_name=self.file_name, content=self, encode_json=True)

    @staticmethod
    def read_file(file_name: str) -> FiledDict:
        out = FiledDict(file_name)
        out|=read_file(file_name=file_name, decode_json=True, decoding_fallback={})
        return out

@dataclass(frozen=True)
class FiledList[T](list[T]):
    file_name: str

    def iadd(self, other):
        return super().__iadd__(other)

    def save_file(self) -> None:
        write_file_safe(file_name=self.file_name, content=self, encode_json=True)

    @staticmethod
    def read_file(file_name: str) -> FiledList:
        out = FiledList(file_name)
        out += read_file(file_name=file_name, decode_json=True, decoding_fallback=[])
        return out