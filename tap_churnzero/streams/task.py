from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-task-get-all-tasks

class TaskStream(ChurnZeroStream):
    name = 'task'
    path = '/public/v1/Task'
    primary_keys = ['Id']
    replication_key= 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account associated with this Task."),
        Property('CloseDate', DateTimeType, description="The close date of the Task. ISO 8601 formatted string."),
        Property('Comments', StringType, description="Comments related to the task."),
        Property('ContactId', IntegerType, description="The Id of the Contact associated with this Task."),
        Property('CrmId', StringType, description="The Id that this Task is linked to in an external source."),
        Property('DueDate', DateTimeType, description="The due date of the Task. ISO 8601 formatted string."),
        Property('IsClosed', BooleanType, description="True if the Task is closed."),
        Property('IsHighPriority', BooleanType, description="True if the Task is high priority."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Task record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Task record was last modified. ISO 8601 formatted string."),
        Property('Subject', StringType, description="The subject of the Task."),
        Property('TaskPriorityId', IntegerType, description="The Id of the Task's Priority."),
        Property('TaskStatusId', IntegerType, description="The Id of the Task's Status."),
        Property('TaskType', StringType, description="The type of the Task."),
        Property('UserAccountId', IntegerType, description="The Task owner's Id."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
        Property('TaskPriority@odata.navigationLink', StringType, description="References the TaskPriority object."),
        Property('TaskStatus@odata.navigationLink', StringType, description="References the TaskStatus object."),
    ).to_dict()
