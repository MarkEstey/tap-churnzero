from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class PlayProgressStream(ChurnZeroStream):
    name = 'play_progress'
    path = '/public/v1/PlayProgress'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this enrollment belongs to (also set for contact-targeted plays); see the Account entity."),
        Property('CompletionDate', DateTimeType, description="When the record finished or exited the play. Null while still active. ISO 8601 formatted string."),
        Property('ContactId', IntegerType, description="The Id of the enrolled Contact; see the Contact entity. Null when the play targets accounts or custom table rows."),
        Property('CustomTableEntity', StringType, description="Name of the custom table the enrolled record belongs to (e.g. 'CustomListOpportunities'). Use this name with CustomTableRowId to fetch the record. Empty when the play targets accounts or contacts."),
        Property('CustomTableRowId', IntegerType, description="The Id of the enrolled custom table record. Use with CustomTableEntity to identify the record, or $expand=CustomTableRow to include it. Null when the play targets accounts or contacts."),
        Property('DaysInPlay', IntegerType, description="Number of days between entry and completion, counting both the entry and completion days. Updated daily while the record is still in the play — a live days-so-far count, not 0 (0 appears only before the first daily evaluation)."),
        Property('EntryReason', StringType, description="How the record entered the play. Values: Manual (added by a user), Segment (qualified via the play's automatic entry criteria), Play (added by another play's Add to Play step)."),
        Property('ExitReason', StringType, description="How the record exited the play. Values: Manual (removed by a user), Segment (met the play's automatic exit criteria), Completed (finished all steps), RemovedByPlayStep (removed by a Remove from Play step), PlayArchived, ContactDeleted, AccountDeleted. Null while the record is still in the play."),
        Property('IsComplete', BooleanType, description="True once the record has finished or exited the play."),
        Property('LastPlayStepCompletionDate', DateTimeType, description="When the most recent step finished. ISO 8601 formatted string."),
        Property('LastPlayStepDate', DateTimeType, description="When the most recent step was started. ISO 8601 formatted string."),
        Property('LastPlayStepId', IntegerType, description="The Id of the most recently executed step. Use $expand=LastPlayStep for details."),
        Property('NextPlayStepId', IntegerType, description="The Id of the next scheduled step. Use $expand=NextPlayStep for details."),
        Property('NextStepDate', DateTimeType, description="When the next step is scheduled to execute. Null when nothing is pending. ISO 8601 formatted string."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the PlayProgress record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the PlayProgress record was last modified. ISO 8601 formatted string."),
        Property('PlayId', IntegerType, description="The Id of the Play this record is enrolled in; see the Play entity."),
        Property('Result', StringType, description="The outcome of the enrollment. Values: InProgress (still moving through the play's steps — filter these with Result eq 'InProgress', or equivalently IsComplete eq false), Successful (completed all steps), GoalMet (exited early because the play's goal criteria was met), NoLongerQualify (exited because it stopped meeting the play's qualifying criteria), ForcedExit (manually removed by a user), ExitedBeforeStarted (exited before the first step executed), PlayArchived (the play was archived before completion)."),
        Property('TargetType', StringType, description="What kind of record is enrolled. Values: Account, Contact, or CustomTable."),
        Property('Account', ObjectType(), description="References the Account object."),
        Property('Contact', ObjectType(), description="References the Contact object."),
        Property('LastPlayStep', ObjectType(), description="References the PlayStep object."),
        Property('NextPlayStep', ObjectType(), description="References the PlayStep object."),
        Property('Play', ObjectType(), description="The Play this record is enrolled in. Use $expand=Play to include it. References the Play object."),
        Property('CustomTableRow', ObjectType(), description="The enrolled custom table record. Use $expand=CustomTableRow to include it. Null when the play targets accounts or contacts. References the CustomTableRow object."),
    ).to_dict()
