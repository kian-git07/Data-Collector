from pathlib import Path
from zipfile import ZipFile, is_zipfile
from kagglehub import KaggleDatasetAdapter
import pandas as pd
import kagglehub
from abc import ABC, abstractmethod


class readAble(ABC):
    def __init__(self, path: str | Path):
        self._path = path

    @abstractmethod
    def read_file(self, read_path: str) -> pd.DataFrame: ...


class csvFile(readAble):
    def read_file(self) -> pd.DataFrame:
        return pd.read_csv(self._path)


class excelFile(readAble):
    def read_file(self) -> pd.DataFrame:
        return pd.read_excel(self._path)


class DataExtract:
    """
    Class for extracting data from different file packages
    For the program to work, ensure that this script is in the
    same folder as the directories meant to be extracted.

    As in:
    |
    |___ DataFactor.py
    |____/Data/
    |_______zip1.zip
    |_______zip2.zip
    |____/Process/
    """

    # ----------------------- Public ------------------------------#

    def getCWD(self) -> str:
        """Returns the current working directory"""
        return Path.cwd()

    def extract(self, directory_path: str, destination_path: str) -> None:
        for item in Path(directory_path).iterdir():
            if item.is_dir():
                self.extract(item, destination_path)
            elif is_zipfile(item):
                self.__unzip(item, destination_path)

    # ---------------------- Private -------------------------------#

    def __unzip(self, zip_path: str, destination_path: str) -> None:
        if is_zipfile(zip_path):
            with ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(path=destination_path)
        else:
            raise ValueError(f"{zip_path} is not a valid zipfile")


class DataReader:
    # ----------------------- Public ------------------------------#

    def read(self, read_path, d: dict[str, pd.DataFrame]) -> None:
        for item in Path(read_path).iterdir():
            if item.is_dir():
                self.read(item, d)
            else:
                reader = self.__getReader(item)
                d[Path(read_path).name] = reader.read_file()
        return d

    # ----------------------- Private ------------------------------#

    def __getReader(self, read_path: str) -> readAble:
        match Path(read_path).suffix.lower():
            case ".csv":
                return csvFile(read_path)
            case ".xlsx" | ".xls":
                return excelFile(read_path)
            case _:
                raise ValueError(f"Unsupported file format : {read_path}")


class DataSave:
    # ----------------------- Public ------------------------------#
    def __init__(self, format: str, dir_path: str, d: pd.DataFrame):
        self.__format = format
        self.__dir_path = dir_path
        self.__d = d
        self.convert()

    # ----------------------- Private ------------------------------#

    def convert(self) -> None:
        if self.__format == "csv":
            self.__d.to_csv(self.__dir_path, index=False)
        elif self.__format == "excel":
            self.__d.to_excel(self.__dir_path, index=False)
        elif self.__format == "json":
            self.__d.to_json(self.__dir_path, index=False)


class DataDownloader:
    # ----------------------- Public ------------------------------#
    def download(
        self,
        paths_file: str = Path(__file__).parent / "Download.txt",
        type: str = "Kaggle",
    ) -> pd.DataFrame:
        match type.lower():
            case "kaggle":
                return self.__kaggle_down(paths_file)

    # ----------------------- Private ------------------------------#

    def __kaggle_down(self, paths_file: str) -> pd.DataFrame:
        with open(paths_file) as f:
            for path in f:
                df = kagglehub.dataset_load(
                    KaggleDatasetAdapter.PANDAS,
                    path.strip("\n"),  # removes unwanted newlines
                )
        return df


"""
                Sample main
def main():
    '''Main function for the script'''

    script_dir = Path(__file__).resolve().parent
    from_folder = script_dir / sys.argv[1]
    dest_folder = script_dir / sys.argv[2]
    # store_folder = script_dir / sys.arv[3]

    if not Path(from_folder).exists():
        DataExtract.extract_format()
        raise ValueError("Provided from folder DNE")

    factory = DataExtract()
    factory.extract(from_folder, dest_folder)
"""
