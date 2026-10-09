from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeymilestonetask-get-all-journeymilestonetasks

class JourneyMilestoneTaskStream(ChurnZeroStream):
    name = 'journey_milestone_task'
    path = '/public/v1/JourneyMilestoneTask'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsConditional', BooleanType, description="True if this Task is applied conditionally — it only applies to Accounts that meet its configured condition when they enter the Milestone. Unconditional Tasks apply to every Account entering the Milestone."),
        Property('IsExternallyVisible', BooleanType, description="True if this Task is visible to customer contacts in externally shared Journey views (see the Journey entity's IsSharedExternally)."),
        Property('IsOptional', BooleanType, description="True if this Task is optional: the Milestone can complete without it. A Milestone set to complete automatically requires all non-optional steps to be completed."),
        Property('JourneyMilestoneId', IntegerType, description="The Id of the JourneyMilestone this Task belongs to; see the JourneyMilestone entity."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneTask record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneTask record was last modified. ISO 8601 formatted string."),
        Property('Subject', StringType, description="The subject (title) of the Task created for each Account that enters the Milestone."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
    ).to_dict()
