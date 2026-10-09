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
        Property('AccountId', IntegerType, description="The Id of the Account whose Milestone progress this record tracks; see the Account entity."),
        Property('BeginDate', DateTimeType, description="The date the Account entered the JourneyMilestone. ISO 8601 formatted string."),
        Property('DaysIn', IntegerType, description="The number of days this Account has been in the JourneyMilestone."),
        Property('DaysLeft', IntegerType, description="The number of days this Account has left in the JourneyMilestone according to the Milestone's expected duration (0 once the expectation is reached; see DaysOver for the overrun)."),
        Property('DaysOver', IntegerType, description="The number of days this Account is over the expected duration for the JourneyMilestone (0 while still within the expectation)."),
        Property('EndDate', DateTimeType, description="The date the Account completed the JourneyMilestone; null while the Milestone is still in progress. ISO 8601 formatted string."),
        Property('EvaluationDay', DateType, description="The day this JourneyMilestone was evaluated for the Account."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed the JourneyMilestone."),
        Property('IsFailed', BooleanType, description="True if the Account has failed the JourneyMilestone."),
        Property('JourneyId', IntegerType, description="The Id of the Journey the Milestone belongs to; see the Journey entity."),
        Property('JourneyInstanceId', IntegerType, description="The Id of the JourneyInstance this progress belongs to; see the JourneyInstance entity. Accounts can re-enter Journeys — each entry is a separate JourneyInstance."),
        Property('JourneyMilestoneId', IntegerType, description="The Id of the JourneyMilestone this progress is measured against; see the JourneyMilestone entity."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneProgress record was last modified. ISO 8601 formatted string."),
        Property('Status', StringType, description="The Account's progress status in this Milestone: OnTrack, Behind, or Stuck (the app shows OnTrack as 'On Track'; filter and compare on the exact values), evaluated against this Milestone's OWN duration thresholds and measured from this Milestone's BeginDate — independent of the overall Journey timeline. While in progress, a 'Behind' or 'Stuck' Milestone raises the parent JourneyProgress Status to at least the same severity, which is why an Account's Journey Status can be 'Stuck' while still early in the Journey's overall duration. Authoritative and stored — use as-is."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
    ).to_dict()
