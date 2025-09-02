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
        Property('ExpectedDuration', IntegerType, description="The number of days an Account is expected to be in the Journey"),
        Property('IsActive', BooleanType, description="True if the journey is active."),
        Property('IsSharedExternally', BooleanType, description="True if this Journey is configured for sharing"),
        Property('Name', StringType, description="The name of the journey."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Journey record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Journey record was last modified. ISO 8601 formatted string."),
        Property('ProgressBottom', IntegerType, description="The number of days beyond which the Account is considered Behind"),
        Property('ProgressTop', IntegerType, description="The number of days beyond which the Account is considered Stuck"),
        Property('Status', StringType, description="The status of the Journey."),
    ).to_dict()
