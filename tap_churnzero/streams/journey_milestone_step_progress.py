from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeymilestonestepprogress-get-all-journeymilestonestepprogresses

class JourneyMilestoneStepProgressStream(ChurnZeroStream):
    name = 'journey_milestone_step_progress'
    path = '/public/v1/JourneyMilestoneStepProgress'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Account associated with this progress."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed the JourneyMilestone."),
        Property('JourneyId', IntegerType, description="The Journey associated with this progress."),
        Property('JourneyInstanceId', IntegerType, description="The JourneyInstance assocated with this progress."),
        Property('JourneyMilestoneAchievementId', IntegerType, description="The JourneyMilestoneAchievement associated with this progress. This may be null and is mutually exclusive with JourneyMilestoneTaskId."),
        Property('JourneyMilestoneId', IntegerType, description="The JourneyMilestone associated with this progress."),
        Property('JourneyMilestoneTaskId', IntegerType, description="The JourneyMilestoneTask associated with this progress. This may be null and is mutually exclusive with JourneyMilestoneAchievementId."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneStepProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneStepProgress record was last modified. ISO 8601 formatted string."),
        Property('TaskId', IntegerType, description="The Task associated with this progress."),
        Property('TaskStatusId', IntegerType, description="The overall status associated with the Task or Achievement represented by this progress."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
        Property('JourneyMilestoneAchievement@odata.navigationLink', StringType, description="References the JourneyMilestoneAchievement object."),
        Property('JourneyMilestoneTask@odata.navigationLink', StringType, description="References the JourneyMilestoneTask object."),
        Property('Task@odata.navigationLink', StringType, description="References the Task object."),
        Property('TaskStatus@odata.navigationLink', StringType, description="References the TaskStatus object."),
    ).to_dict()
