from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-eventtype-get-all-eventtypes

class EventTypeStream(ChurnZeroStream):
    name = 'event_type'
    path = '/public/v1/EventType'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Name', StringType, description="The display name of the EventType (e.g. Login, Report Exported). Names and aliases are unique within the tenant, and incoming Events are matched to an EventType by this name or one of its aliases; stored references (Events, ChurnScore factors, Segments, Plays) use the EventType's Id."),
        Property('ProductId', IntegerType, description="The Id of the Product this event type belongs to; see the Product entity. Null when the event type is not assigned to a product."),
    ).to_dict()
