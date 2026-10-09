from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeymilestone-get-all-journeymilestones

class JourneyMilestoneStream(ChurnZeroStream):
    name = 'journey_milestone'
    path = '/public/v1/JourneyMilestone'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Description', StringType, description="The description for the JourneyMilestone."),
        Property('ExpectedDuration', IntegerType, description="The number of days an Account is expected to be in the JourneyMilestone."),
        Property('JourneyId', IntegerType, description="The Id of the Journey this JourneyMilestone belongs to; see the Journey entity."),
        Property('Name', StringType, description="The name of the JourneyMilestone."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestone record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestone record was last modified. ISO 8601 formatted string."),
        Property('ProgressBottom', IntegerType, description="Progress Scale threshold, in days from the Account's Milestone start. An Account at or below this many days in the Milestone is OnTrack; beyond it, Behind."),
        Property('ProgressTop', IntegerType, description="Progress Scale threshold, in days from the Account's Milestone start. Beyond this many days the Account is 'Stuck' in the Milestone; between ProgressBottom and ProgressTop it is 'Behind'. A Behind or Stuck Milestone also raises the Account's overall Journey status (see JourneyMilestoneProgress and JourneyProgress)."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
    ).to_dict()
