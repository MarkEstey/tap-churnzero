from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeymilestoneprogress-get-all-journeymilestoneprogresses

class JourneyMilestoneProgressStream(ChurnZeroStream):
    name = 'journey_milestone_progress'
    path = '/public/v1/JourneyMilestoneProgress'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Account associated with this progress."),
        Property('BeginDate', DateTimeType, description="The date the Account entered the JourneyMilestone. ISO 8601 formatted string."),
        Property('DaysIn', IntegerType, description="The number of days this Account has been in the JourneyMilestone."),
        Property('DaysLeft', IntegerType, description="The number of days this Account has left for the JourneyMilestone according to the epectation."),
        Property('DaysOver', IntegerType, description="The number of days this Account is over the expectation for the JourneyMilestone."),
        Property('EndDate', DateTimeType, description="The date the Account ended the JourneyMilestone. ISO 8601 formatted string."),
        Property('EvaluationDay', DateType, description="The day this JourneyMilestone was evaluated for the Account."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed the JourneyMilestone."),
        Property('IsFailed', BooleanType, description="True if the Account has failed the JourneyMilestone."),
        Property('JourneyId', IntegerType, description="The Journey associated with this progress."),
        Property('JourneyInstanceId', IntegerType, description="The JourneyInstance assocated with this progress"),
        Property('JourneyMilestoneId', IntegerType, description="The JourneyMilestone associated with this progress."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneProgress record was last modified. ISO 8601 formatted string."),
        Property('Status', StringType, description="The Account's status in the JourneyMilestone."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
    ).to_dict()
