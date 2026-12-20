from zipfile import ZipFile, is_zipfile
from pathlib import Path
import pandas as pd


class DataExtract:
    def unzip(self, zip_path: str, destination_path: str):
        if is_zipfile(zip_path):
            with ZipFile(zip_path, "r") as zip_ref:
                zip_ref.extractall(path=destination_path)
        else:
            raise ValueError("File is not a zip")

    def extract_file(self, file_path: str) -> dict[str, pd.DataFrame]:
        d = {}
        file = Path(file_path)

        match Path(file).suffix:
            case ".csv":
                d[file] = self.csv_to_frame(file)
            case ".exl":
                d[file] = self.excel_to_frame(file)
        return d

    def extract_folder(self, directory_path: str, destination_path: str) -> dict[str, pd.DataFrame]:
        d = {}
        for folder in Path(directory_path).iterdir():
            self.unzip(folder, destination_path)

        for file in Path(destination_path).iterdir():
            d[file] = self.extract_file(file)
        return d

    def csv_to_frame(self, file_path: str) -> pd.DataFrame:
        df = pd.read_csv(file_path)
        return df

    def excel_to_frame(self, file_path: str) -> pd.DataFrame:
        df = pd.read_excel(file_path)
        return df