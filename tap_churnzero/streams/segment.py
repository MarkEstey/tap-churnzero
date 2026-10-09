from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-segment-get-all-segments

class SegmentStream(ChurnZeroStream):
    name = 'segment'
    path = '/public/v1/Segment'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Entity', StringType, description="The type of record this Segment filters. Through this API, one of: Account, Contact, Event, Task, or a Custom Table list name (starting with \"CustomList\")."),
        Property('IsGlobal', BooleanType, description="True if the Segment is global — shared with and visible to all users in the tenant. Non-global Segments are private to their owner."),
        Property('Name', StringType, description="The name of the Segment."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Segment record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Segment record was last modified. ISO 8601 formatted string."),
        Property('UserAccountId', IntegerType, description="The Id of the UserAccount who owns this Segment; see the UserAccount entity."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
    ).to_dict()
