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
        Property('IsConditional', BooleanType, description="True if this Task is conditional."),
        Property('IsExternallyVisible', BooleanType, description="True if this Task is externally visible."),
        Property('IsOptional', BooleanType, description="True if this Task is optional."),
        Property('JourneyMilestoneId', IntegerType, description="The JourneyMilestone that this JourneyMilestoneTask belongs too."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneTask record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneTask record was last modified. ISO 8601 formatted string."),
        Property('Subject', StringType, description="The subject of the JourneyMilestoneTask."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
    ).to_dict()
