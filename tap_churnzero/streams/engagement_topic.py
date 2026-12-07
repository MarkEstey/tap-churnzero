from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class EngagementTopicStream(ChurnZeroStream):
    name = 'engagement_topic'
    path = '/public/v1/EngagementTopic'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('Description', StringType, description="An optional description of the topic."),
        Property('IsActive', BooleanType, description="True if the topic is actively being tracked."),
        Property('IsCustom', BooleanType, description="True if the topic was created by the tenant, false if it is a ChurnZero-provided topic."),
        Property('Name', StringType, description="The name of the topic. This is the value used to filter engagements by topic, e.g. Topics/any(t: t/Name eq '')."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the EngagementTopic record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the EngagementTopic record was last modified. ISO 8601 formatted string."),
    ).to_dict()
