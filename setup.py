from setuptools import setup, find_packages

setup(
    name = "db_connector",
    version = "1.0.0",
    auther = "shiva",
    description = "postgres database connector",
    packages = find_packages(),
     entry_points = {
        "console_scrips" : [
            "db_connector=db_connector.main:run"
        ]
    }
)
