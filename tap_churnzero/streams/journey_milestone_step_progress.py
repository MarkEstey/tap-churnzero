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
        Property('AccountId', IntegerType, description="The Id of the Account whose step progress this record tracks; see the Account entity."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed this step (Task or Achievement)."),
        Property('JourneyId', IntegerType, description="The Id of the Journey containing the step; see the Journey entity."),
        Property('JourneyInstanceId', IntegerType, description="The Id of the JourneyInstance this progress belongs to; see the JourneyInstance entity. Accounts can re-enter Journeys — each entry is a separate JourneyInstance."),
        Property('JourneyMilestoneAchievementId', IntegerType, description="The Id of the Achievement step definition this progress tracks; see the JourneyMilestoneAchievement entity. Null for Task steps — mutually exclusive with JourneyMilestoneTaskId."),
        Property('JourneyMilestoneId', IntegerType, description="The Id of the JourneyMilestone containing the step; see the JourneyMilestone entity."),
        Property('JourneyMilestoneTaskId', IntegerType, description="The Id of the Task step definition this progress tracks; see the JourneyMilestoneTask entity. Null for Achievement steps — mutually exclusive with JourneyMilestoneAchievementId."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneStepProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneStepProgress record was last modified. ISO 8601 formatted string."),
        Property('TaskId', IntegerType, description="The Id of the ChurnZero Task created for this step for the Account, if one exists; see the Task entity."),
        Property('TaskStatusId', IntegerType, description="The Id of the tenant-defined status of the Task or Achievement represented by this progress; see the TaskStatus entity."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
        Property('JourneyMilestoneAchievement@odata.navigationLink', StringType, description="References the JourneyMilestoneAchievement object."),
        Property('JourneyMilestoneTask@odata.navigationLink', StringType, description="References the JourneyMilestoneTask object."),
        Property('Task@odata.navigationLink', StringType, description="References the Task object."),
        Property('TaskStatus@odata.navigationLink', StringType, description="References the TaskStatus object."),
    ).to_dict()
