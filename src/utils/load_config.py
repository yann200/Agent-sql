import os
from dotenv import load_dotenv
import yaml
from pyprojroot import here
import shutil
from langchain_openai import ChatOpenAI



print("Environment variables are loaded:", load_dotenv())


class LoadConfig:
    def __init__(self) -> None:
        with open(here("configs/app_config.yml")) as cfg:
            app_config = yaml.load(cfg, Loader=yaml.FullLoader)

        self.load_directories(app_config=app_config)
        self.load_llm_configs(app_config=app_config)
        self.load_openai_models()
        

    def load_directories(self, app_config):
        self.stored_csv_xlsx_directory = here(
            app_config["directories"]["stored_csv_xlsx_directory"])
        self.sqldb_directory = str(here(
            app_config["directories"]["sqldb_directory"]))
        self.uploaded_files_sqldb_directory = str(here(
            app_config["directories"]["uploaded_files_sqldb_directory"]))
        self.stored_csv_xlsx_sqldb_directory = str(here(
            app_config["directories"]["stored_csv_xlsx_sqldb_directory"]))
        

    def load_llm_configs(self, app_config):
        self.model_name = "gpt-4.1"  
        self.agent_llm_system_role = app_config["llm_config"]["agent_llm_system_role"]
        self.temperature = app_config["llm_config"]["temperature"]
        

    def load_openai_models(self):
        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing in environment variables.")

        # Initialisation du modèle OpenAI standard
        self.langchain_llm = ChatOpenAI(
            model=self.model_name,       # ex: "gpt-4.1"
            temperature=self.temperature,
            api_key=api_key
        )



    
































































