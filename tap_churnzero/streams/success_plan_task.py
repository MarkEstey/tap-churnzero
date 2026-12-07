from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanTaskStream(ChurnZeroStream):
    name = 'success_plan_task'
    path = '/public/v1/SuccessPlanTask'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account the parent Success Plan belongs to; see the Account entity. Stamped from the plan — it is not caller-supplied."),
        Property('Comments', StringType, description="Free-form plain-text detail for the task step."),
        Property('DueDate', DateTimeType, description="When the task step is due (ISO 8601). Carried onto the Task when the goal starts. ISO 8601 formatted string."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlanTask record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlanTask record was last modified. ISO 8601 formatted string."),
        Property('Subject', StringType, description="Short title of the action to perform, shown as the step's name on the goal."),
        Property('SuccessPlanGoalId', IntegerType, description="The Id of the Success Plan Goal this task step belongs to; see the SuccessPlanGoal entity. The goal must be in Draft status — a started goal's task steps are Tasks."),
        Property('TaskPriorityId', IntegerType, description="The Id of the task step's priority; see the TaskPriority entity."),
        Property('TaskStatusId', IntegerType, description="The Id of the task step's status; see the TaskStatus entity."),
        Property('TaskType', StringType, description="The type label of the task step, as text (e.g. Email, Call). Values come from the tenant's configured task types (often synced from the CRM's activity-type pick list), not a fixed enum."),
        Property('UserAccountId', IntegerType, description="The Id of the User the task step is assigned to; see the UserAccount entity."),
    ).to_dict()
