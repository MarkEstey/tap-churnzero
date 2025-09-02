from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-taskstatus-get-all-taskstatuses

class TaskStatusStream(ChurnZeroStream):
    name = 'task_status'
    path = '/public/v1/TaskStatus'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsClosed', BooleanType, description="True if the Task Status is closed."),
        Property('IsDefault', BooleanType, description="True if the Task Status is the default."),
        Property('Name', StringType, description="The Task Status' name."),
    ).to_dict()
