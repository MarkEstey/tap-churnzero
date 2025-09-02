from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-journeymilestoneachievement-get-all-journeymilestoneachievements

class JourneyMilestoneAchievementStream(ChurnZeroStream):
    name = 'journey_milestone_achievement'
    path = '/public/v1/JourneyMilestoneAchievement'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsConditional', BooleanType, description="True if this Achievement is conditional."),
        Property('IsExternallyVisible', BooleanType, description="True if this Achievement is externally visible."),
        Property('IsOptional', BooleanType, description="True if this Achievement is optional."),
        Property('JourneyMilestoneId', IntegerType, description="The JourneyMilestone that this JourneyMilestoneAchievement belongs too."),
        Property('Name', StringType, description="The name of the JourneyMilestoneAchievement."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneAchievement record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneAchievement record was last modified. ISO 8601 formatted string."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
    ).to_dict()
