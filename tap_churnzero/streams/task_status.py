from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-taskstatus-get-all-taskstatuses

class TaskStatusStream(ChurnZeroStream):
    name = 'task_status'
    path = '/public/v1/TaskStatus'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsClosed', BooleanType, description="True if this Task Status is a closed (terminal) state. A Task's own IsClosed flag is set automatically from its status's IsClosed value, and Tasks in a closed status count as Activities."),
        Property('IsDefault', BooleanType, description="True if this Task Status is the tenant's default status."),
        Property('Name', StringType, description="The display name of the Task Status (e.g. Not Started, In Progress, Completed)."),
    ).to_dict()
