from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journey-get-all-journeys

class JourneyStream(ChurnZeroStream):
    name = 'journey'
    path = '/public/v1/Journey'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Description', StringType, description="The description for the Journey."),
        Property('ExpectedDuration', IntegerType, description="The number of days an Account is expected to be in the Journey."),
        Property('IsActive', BooleanType, description="True if the Journey is currently running and being evaluated. Kept in sync with Status: activating a Draft or Paused Journey sets Status to Running, and deactivating a Running Journey sets Status to Paused."),
        Property('IsSharedExternally', BooleanType, description="True if this Journey is configured for external sharing, which lets designated customer contacts view the Journey's progress and externally visible steps outside of ChurnZero."),
        Property('Name', StringType, description="The name of the Journey."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Journey record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Journey record was last modified. ISO 8601 formatted string."),
        Property('ProgressBottom', IntegerType, description="Progress Scale threshold, in days from the Account's Journey start (Days In). An Account at or below this many days is OnTrack; beyond it is Behind. (Set per Journey in the Progress Scale; need not be a fixed fraction of ExpectedDuration.)"),
        Property('ProgressTop', IntegerType, description="Progress Scale threshold, in days from the Account's Journey start (Days In). Beyond this the Account is 'Stuck'; between ProgressBottom and ProgressTop it is 'Behind'. Note an Account's overall Journey Status (JourneyProgress.Status) is also raised to the worst of its in-progress Milestones, so it can read 'Stuck' before Days In reaches ProgressTop."),
        Property('Status', StringType, description="The Journey's configuration lifecycle state: Draft, Paused, Running (shown as 'Active' in the ChurnZero UI), or MarkedForDeletion. This describes the Journey definition itself, NOT an Account's progress — an Account's OnTrack/Behind/Stuck progress status lives on the JourneyProgress entity's Status."),
    ).to_dict()
