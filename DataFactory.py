from pathlib import Path
from zipfile import ZipFile, is_zipfile
import pandas as pd
import sys


class DataExtract:
    # ----------------------- Public ------------------------------#

    def getCWD(self) -> str:
        """Returns the current working directory"""
        return Path.cwd()

    def extract(
        self, directory_path: str, destination_path: str
    ) -> dict[str, pd.DataFrame]:
        d = {}
        for folder in Path(directory_path).iterdir():
            self.__unzip(folder, destination_path)

        for file in Path(destination_path).iterdir():
            d[file] = self.__extract_file(file)
        return d

    # ----------------------- Private ------------------------------#

    def __unzip(self, zip_path: str, destination_path: str):
        if is_zipfile(zip_path):
            with ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(path=destination_path)
        else:
            raise ValueError("File is not a zip")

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


def main():
    """Main function for the script"""

    script_dir = Path(__file__).resolve().parent
    from_folder = script_dir / sys.argv[1]
    dest_folder = script_dir / sys.argv[2]

    if not Path(from_folder).exists():
        raise ValueError("Provided from folder DNE")
    if not Path(dest_folder).exists():
        raise ValueError("Provided to folder DNE")

    factory = DataExtract()

    factory.extract(from_folder, dest_folder)


if __name__ == "__main__":
    main()
