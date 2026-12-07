from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-event-get-all-events

class EventStream(ChurnZeroStream):
    name = 'event'
    path = '/public/v1/Event'
    primary_keys = ['Id']
    replication_key = 'EventDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account associated with this Event; see the Account entity. Events for deleted Accounts are never returned."),
        Property('ContactId', IntegerType, description="The Id of the Contact who performed this Event; see the Contact entity."),
        Property('Description', StringType, description="Optional free-text detail about this specific Event occurrence."),
        Property('EventDate', DateTimeType, description="The date/time the Event occurred, as reported by the tracking source. ISO 8601 formatted string."),
        Property('EventTypeId', IntegerType, description="The Id of the EventType that classifies this Event (e.g. Login, Export); see the EventType entity."),
        Property('Quantity', DecimalType, description="The number of times the Event occurred — a single Event row can report multiple occurrences via Quantity, and usage aggregations sum this value."),
        Property('Contact@odata.navigationLink', StringType, description="References the Contact object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('EventType@odata.navigationLink', StringType, description="References the EventType object."),
    ).to_dict()
