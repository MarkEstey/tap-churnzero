from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeyprogress-get-all-journeyprogresses

class JourneyProgressStream(ChurnZeroStream):
    name = 'journey_progress'
    path = '/public/v1/JourneyProgress'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account whose Journey progress this record tracks; see the Account entity."),
        Property('BeginDate', DateTimeType, description="The date the Account entered the Journey. ISO 8601 formatted string."),
        Property('DaysIn', IntegerType, description="The number of days this Account has been in the Journey."),
        Property('DaysLeft', IntegerType, description="The number of days this Account has left in the Journey according to the Journey's expected duration (0 once the expectation is reached; see DaysOver for the overrun)."),
        Property('DaysOver', IntegerType, description="The number of days this Account is over the expected duration for the Journey (0 while still within the expectation)."),
        Property('EndDate', DateTimeType, description="The date the Account exited the Journey; null while the Account is still in the Journey. ISO 8601 formatted string."),
        Property('EvaluationDay', DateType, description="The day this Journey was evaluated for the Account."),
        Property('FailureComments', StringType, description="Free-form comments entered when the Account failed the Journey; null if none were provided."),
        Property('FailureReasons', StringType, description="The predefined reasons selected when the Account failed the Journey, returned as a comma-separated list of reason labels; null if none."),
        Property('InstanceName', StringType, description="The name of this run through the Journey - the value sent as InstanceName on create, or the server-generated name when none was sent. Same value as JourneyInstance.Name."),
        Property('IsCompleted', BooleanType, description="True if the Account has completed the Journey. When IsCompleted and IsFailed are both false, the Account is still in progress."),
        Property('IsFailed', BooleanType, description="True if the Account has failed the Journey (failed manually or by meeting the Journey's configured failure criteria)."),
        Property('JourneyId', IntegerType, description="The Id of the Journey the Account is progressing through; see the Journey entity."),
        Property('JourneyInstanceId', IntegerType, description="The Id of the JourneyInstance this progress belongs to; see the JourneyInstance entity. Accounts can re-enter Journeys — each entry is a separate JourneyInstance."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyProgress record was last modified. ISO 8601 formatted string."),
        Property('Status', StringType, description="The Account's progress status in the Journey: one of OnTrack, Behind, or Stuck (the green/yellow/red Progress Scale statuses configured on the Journey; the app shows OnTrack as 'On Track'). Filter and compare on those exact values. This is the authoritative, stored value — use it as-is; do NOT re-derive it from DaysIn/dates or a rule of thumb (the 0-90/91-120/121+ figures in the help center are only an example for a 90-day Journey, not a fixed rule). On the Journey timeline the Account is OnTrack until DaysIn passes the Journey's ProgressBottom, Behind after that, and Stuck once DaysIn passes the Journey's ProgressTop. The stored value also reflects Milestone progress: if any in-progress Milestone is Behind or Stuck on its own timeline, the Account's Journey Status is raised to that more severe status. Because of this, Status can read 'Behind' or 'Stuck' while Journey-level DaysIn is still low and DaysLeft large — this is expected, not a data error; check DaysOver and the per-Milestone JourneyMilestoneProgress records to see which Milestone is driving it. Distinct from the Journey entity's own Status, which is the Journey's configuration lifecycle (Active/Paused/Draft), not a progress status."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('JourneyInstance@odata.navigationLink', StringType, description="References the JourneyInstance object."),
    ).to_dict()
