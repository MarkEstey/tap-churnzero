from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-taskpriority-get-all-taskpriorities

class TaskPriorityStream(ChurnZeroStream):
    name = 'task_priority'
    path = '/public/v1/TaskPriority'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsDefault', BooleanType, description="True if the Task Priority is the default."),
        Property('IsHighPriority', BooleanType, description="True if the Task Priority is high priority."),
        Property('Name', StringType, description="The Task Priority's name."),
    ).to_dict()
