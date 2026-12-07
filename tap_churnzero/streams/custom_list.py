from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class CustomListStream(ChurnZeroStream):
    def __init__(self, *args, custom_list_stream_name=None, custom_list_identifier=None, **kwargs):
        self.name=f'custom_list_{custom_list_stream_name}'
        self.path=f'/public/v1/CustomList{custom_list_identifier}'
        super().__init__(*args, **kwargs)

    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the record was last modified. ISO 8601 formatted string."),
    ).to_dict()
