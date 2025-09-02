from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-segmentcolumnset-get-all-segmentcolumnsets

class SegmentColumnSetStream(ChurnZeroStream):
    name = 'segment_column_set'
    path = '/public/v1/SegmentColumnSet'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Entity', StringType, description="The entity associated with this SegmentColumnSet."),
        Property('Name', StringType, description="The name of the SegmentSegmentColumnSet."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SegmentColumnSet record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SegmentColumnSet record was last modified. ISO 8601 formatted string."),
        Property('ShareType', StringType, description="The accessibility of the SegmentColumnSet."),
        Property('UserAccountId', IntegerType, description="The SegmentColumnSet owner's Id."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
    ).to_dict()
