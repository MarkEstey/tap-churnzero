from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-event-get-all-events

class EventStream(ChurnZeroStream):
    name = 'event'
    path = '/public/v1/Event'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account associated with this Event."),
        Property('ContactId', IntegerType, description="The Id of the Contact associated with this Event."),
        Property('Description', StringType, description="The Event's description."),
        Property('EventDate', DateTimeType, description="The date/time the Event occurred. ISO 8601 formatted string."),
        Property('EventTypeId', IntegerType, description="The Id of the type of Event."),
        Property('Quantity', DecimalType, description="The number of times the Event occurred."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('EventType@odata.navigationLink', StringType, description="References the EventType object."),
    ).to_dict()
