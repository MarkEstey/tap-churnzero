from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class PlayStream(ChurnZeroStream):
    name = 'play'
    path = '/public/v1/Play'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('ActiveCount', IntegerType, description="The number of enrolled records currently progressing through the Play (entered but not yet exited)."),
        Property('AllowManualEntry', BooleanType, description="True when users may manually add records to the Play, in addition to any automatic entry criteria."),
        Property('AllowReentry', BooleanType, description="True when a record that previously exited the Play can qualify to enter it again."),
        Property('CompletedCount', IntegerType, description="The number of records that exited the Play as Successful, GoalMet, NoLongerQualify, or ForcedExit. Does not count records that exited before starting or via play archival."),
        Property('CustomTableEntity', StringType, description="Name of the custom table this play targets (e.g. 'CustomListOpportunities'). Use this name to fetch the rows the play is acting on. Empty when the play targets accounts or contacts instead of a custom table."),
        Property('Description', StringType, description="A description of the Play's purpose, authored by the user who configured it."),
        Property('EntryEndDate', DateTimeType, description="The date after which new records can no longer enter the Play. Records already enrolled continue through the remaining steps. Null means entry is not restricted by an end date. ISO 8601 formatted string."),
        Property('EntryStartDate', StringType, description="The date new records may begin entering the Play. Null means entry is not restricted by a start date. ISO 8601 formatted string."),
        Property('IsActive', BooleanType, description="True when the Play is turned on and processing records. Draft and Paused plays are not active."),
        Property('IsGlobal', BooleanType, description="True when the Play is global (visible to every user in the instance). This API returns non-global Plays only to their owner; in-app, users with Full Configuration Control can also access them."),
        Property('Name', StringType, description="The name of the Play."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Play record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Play record was last modified. ISO 8601 formatted string."),
        Property('Status', StringType, description="The lifecycle status of the Play. Values are ordered: Draft, Paused, Running (shown as 'Active' in the app), Complete, Archived. Only Running plays process records."),
        Property('SuccessCount', IntegerType, description="The number of records that exited the Play by meeting one of its goals (the play's configured success/exit criteria)."),
        Property('TargetType', StringType, description="What kind of record this play targets. Values: Account, Contact, or CustomTable."),
        Property('Type', StringType, description="How the Play is scheduled. 'Continuous' plays run constantly, enrolling new records as they qualify (e.g. onboarding, renewals); 'OneTime' plays execute their steps at specific dates for a fixed audience (e.g. a feature launch)."),
        Property('UserAccountId', IntegerType, description="The Id of the UserAccount who owns this Play; see the UserAccount entity. Which records a Play messages is governed by its entry action's segment scope (All, Owned, or Purview), not by ownership alone."),
        Property('UserAccount', ObjectType(), description="The User who owns this Play. Use $expand=UserAccount to include it. References the UserAccount object."),
        Property('PlaySteps', ArrayType(ObjectType()), description="The ordered steps that make up this Play. Available only via $expand=PlaySteps (not $select); see the PlayStep entity. References the PlayStep object."),
    ).to_dict()
