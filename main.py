from src.extract import ExtractData
from src.load import Load

Extract = ExtractData()
LoadInstance = Load()

br = Extract.extract_data("Brazil")
LoadInstance.load_data(
    db_name="universities", table_name="universities_br", universities_list=br
)

it = Extract.extract_data("Italy")
LoadInstance.load_data(
    db_name="universities", table_name="universities_it", universities_list=it
)
