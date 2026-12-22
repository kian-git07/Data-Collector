from pathlib import Path
from zipfile import ZipFile, is_zipfile
import pandas as pd
import sys
import kagglehub
from kagglehub import KaggleDatasetAdapter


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

    def extract(
        self, directory_path: str, destination_path: str
    ) -> dict[str, pd.DataFrame]:
        """
        Extracts the given directory into to the given destination path.
        Note, the data must be in the same folder as the provided script
        """
        d = {}
        for folder in Path(directory_path).iterdir():
            self.__unzip(folder, destination_path)

        for file in Path(destination_path).iterdir():
            d[file] = self.__extract_file(file)
        return d

    @staticmethod
    def extract_format() -> str:
        return "python DataFactory.py 'from_folder' 'to_fodler'"

    # ----------------------- Private ------------------------------#

    def __unzip(self, zip_path: str, destination_path: str):
        if is_zipfile(zip_path):
            with ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(path=destination_path)
        else:
            raise ValueError(f"{zip_path} is not a valid zipfile")

    def __extract_file(self, file_path: str) -> dict[str, pd.DataFrame]:
        d = {}
        file = Path(file_path)

        match Path(file).suffix:
            case ".csv":
                d[file] = self.__csv_to_frame(file)
            case ".exl":
                d[file] = self.__excel_to_frame(file)
        return d

    def __csv_to_frame(self, file_path: str) -> pd.DataFrame:
        df = pd.read_csv(file_path)
        return df

    def __excel_to_frame(self, file_path: str) -> pd.DataFrame:
        df = pd.read_excel(file_path)
        return df


class DataCleaner:
    # ----------------------- Public ------------------------------#

    @staticmethod
    def convert(format: str, dir_path: str) -> None: ...

    # ----------------------- Private ------------------------------#
    def convert_to_json() -> None: ...
    def convert_to_excel() -> None: ...


class DataDownloader:
    # ----------------------- Public ------------------------------#

    @staticmethod
    def download(path: str) -> pd.DataFrame:
        df = kagglehub.dataset_load(
            KaggleDatasetAdapter.PANDAS,
            path,
        )
        return df

    # ----------------------- Private ------------------------------#


def main():
    """Main function for the script"""

    script_dir = Path(__file__).resolve().parent
    from_folder = script_dir / sys.argv[1]
    dest_folder = script_dir / sys.argv[2]
    store_folder = script_dir / sys.arv[3]

    if not Path(from_folder).exists():
        DataExtract.extract_format()
        raise ValueError("Provided from folder DNE")

    if not Path(dest_folder).exists():
        DataExtract.extract_format()
        raise ValueError("Provided to folder DNE")

    factory = DataExtract()
    factory.extract(from_folder, dest_folder)


if __name__ == "__main__":
    main()
