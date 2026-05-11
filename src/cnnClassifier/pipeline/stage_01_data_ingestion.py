from cnnClassifier.config.configuration import ConfigurationManager
from cnnClassifier.components.data_ingestion import DataIngestion
from cnnClassifier import logger

STAGE_NAME = "Data Ingestion Stage"

class DataIngestionTrainingPipeline: 
    def __init__(self): 
        pass

    def main(self): 
        config = ConfigurationManager() # point to config.yml and param.yaml
        data_ingestion_config = config.get_data_ingestion_config() # read the config data
        data_ingestion = DataIngestion(data_ingestion_config) # create obj to download data based on preset config
        data_ingestion.download_file()   # download data from source
        data_ingestion.extract_zip_file()  # extract data to target folder


if __name__ == "__main__":
    try: 
        logger.info(">>> Stage {} started <<<".format(STAGE_NAME))
        obj = DataIngestionTrainingPipeline()
        obj.main()
        logger.info(">>> Stage {} completed <<<\n\n X===========X".format(STAGE_NAME))
    
    except Exception as e:
        logger.exception(e)
        raise e