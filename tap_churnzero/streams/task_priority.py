from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-taskpriority-get-all-taskpriorities

class TaskPriorityStream(ChurnZeroStream):
    name = 'task_priority'
    path = '/public/v1/TaskPriority'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsDefault', BooleanType, description="True if this Task Priority is the tenant's default priority."),
        Property('IsHighPriority', BooleanType, description="True if this Task Priority represents high priority; Tasks carry a matching IsHighPriority flag that can be filtered on directly."),
        Property('Name', StringType, description="The display name of the Task Priority (e.g. High, Normal, Low)."),
    ).to_dict()
