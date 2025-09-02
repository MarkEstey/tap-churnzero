from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeyinstance-get-all-journeyinstances

class JourneyInstanceStream(ChurnZeroStream):
    name = 'journey_instance'
    path = '/public/v1/JourneyInstance'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Account that this JourneyInstance belongs too."),
        Property('JourneyId', IntegerType, description="The Journey that this JourneyInstance belongs too."),
        Property('StartDate', DateTimeType, description="The start date of this JourneyInstance ISO 8601 formatted string."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
    ).to_dict()
