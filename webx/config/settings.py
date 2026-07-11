from pathlib import Path
import yaml


class Settings:
    """
    Loads configuration from default.yaml
    """

    def __init__(self):

        config_file = Path(__file__).parent / "default.yaml"

        with open(config_file, "r") as f:
            self.config = yaml.safe_load(f)

    def get(self, *keys):

        data = self.config

        for key in keys:

            if isinstance(data, dict):

                data = data.get(key)

            else:

                return None

        return data

    def __getitem__(self, key):

        return self.config[key]