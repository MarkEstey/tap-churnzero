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
        Property('Entity', StringType, description="The Entity associated with this Segment."),
        Property('IsGlobal', BooleanType, description="True if the Segment is globally accessible."),
        Property('Name', StringType, description="The name of the Segment."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Segment record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Segment record was last modified. ISO 8601 formatted string."),
        Property('UserAccountId', IntegerType, description="The Segment owner's Id."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
    ).to_dict()
