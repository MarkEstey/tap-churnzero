from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-eventtype-get-all-eventtypes

class EventTypeStream(ChurnZeroStream):
    name = 'event_type'
    path = '/public/v1/EventType'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Name', StringType, required=True, description="The name of the Event Type."),
    ).to_dict()
