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
        Property('ExpectedDuration', IntegerType, description="The number of days an Account is expected to be in the JourneyMilestone"),
        Property('JourneyId', IntegerType, description="The Journey that this JourneyMilestone belongs too."),
        Property('Name', StringType, description="The name of the JourneyMilestone."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestone record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestone record was last modified. ISO 8601 formatted string."),
        Property('ProgressBottom', IntegerType, description="The number of days beyond which the Account is considered Behind"),
        Property('ProgressTop', IntegerType, description="The number of days beyond which the Account is considered Stuck"),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
    ).to_dict()
