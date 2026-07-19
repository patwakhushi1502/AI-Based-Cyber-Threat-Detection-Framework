from pathlib import Path
import pandas as pd

from config import UPLOAD_DIR


class FileHandler:

    """
    Enterprise File Handler
    """

    ALLOWED_EXTENSIONS = [".csv"]

    def validate_file(self, filename: str):

        extension = Path(filename).suffix.lower()

        if extension not in self.ALLOWED_EXTENSIONS:

            raise ValueError(
                f"Unsupported file type : {extension}"
            )

        return True

    def save_file(
        self,
        uploaded_file
    ):

        self.validate_file(uploaded_file.filename)

        save_path = UPLOAD_DIR / uploaded_file.filename

        with open(save_path, "wb") as file:

            file.write(uploaded_file.file.read())

        return save_path

    def read_dataframe(self, file_path):

        return pd.read_csv(file_path)