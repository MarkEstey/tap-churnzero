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
        Property('Entity', StringType, description="The type of record this SegmentColumnSet lays out. Through this API, one of: Account, Contact, Event, Task, or a Custom Table list name (starting with \"CustomList\")."),
        Property('Name', StringType, description="The name of the SegmentColumnSet."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SegmentColumnSet record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SegmentColumnSet record was last modified. ISO 8601 formatted string."),
        Property('ShareType', StringType, description="The sharing scope of this SegmentColumnSet. One of: Private (visible only to the owning user), Domain (shared with users within the owner's purview), or All (available to every user)."),
        Property('UserAccountId', IntegerType, description="The Id of the UserAccount who owns this SegmentColumnSet; see the UserAccount entity."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
    ).to_dict()
