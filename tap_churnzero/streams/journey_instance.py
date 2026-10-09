from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeyinstance-get-all-journeyinstances

class JourneyInstanceStream(ChurnZeroStream):
    name = 'journey_instance'
    path = '/public/v1/JourneyInstance'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account progressing through the Journey; see the Account entity."),
        Property('JourneyId', IntegerType, description="The Id of the Journey this JourneyInstance is a progression through; see the Journey entity."),
        Property('Name', StringType, description="The name of this run through the Journey. Set from InstanceName when the run is started through JourneyProgress; otherwise the server generates one."),
        Property('StartDate', DateTimeType, description="The date the Account entered the Journey for this instance. ISO 8601 formatted string."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
    ).to_dict()
