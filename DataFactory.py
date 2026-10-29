from abc import abstractmethod, ABC
from zipfile import ZipFile, is_zipfile
from pathlib import Path
import pandas as pd


class DataExtract(ABC):
    @abstractmethod
    def __init__(self, file_path: str, dest_path: str) -> None: ...
    def extract(self, file_path: str, dest_path: str) -> None: ...


class Data(DataExtract):
    def __init__(self, file_path: str, dest_path: str) -> None:
        self.extractZip(file_path, dest_path)

    def extractZip(self, file_path: str, dest_path: str) -> None:
        if is_zipfile(file_path):
            raise ValueError("The given path is not a zipfile")

        with ZipFile(file_path) as zip:
            zip.extractall(path=dest_path)

    def getData(self, file_path: str, dest_path: str) -> pd.DataFrame:
        f_path = Path(file_path)
        d_path = Path(dest_path)

        match f_path.suffix:
            case ".zip":
                self.extractZip(file_path, dest_path)

            case _:
                raise ValueError(f"The file suffix {f_path.suffix} is not supported")

        for file in Path(d_path).iterdir():
            match file.suffix:
                case ".csv":
                    return pd.read_csv(file)

                case _:
                    raise ValueError(f"The file suffix {file.suffix} is not supported")

        df = pd.DataFrame()
        return df
