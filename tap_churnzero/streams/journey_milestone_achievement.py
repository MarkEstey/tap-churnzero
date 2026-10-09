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
        Property('IsConditional', BooleanType, description="True if this Achievement is applied conditionally — it only applies to Accounts that meet its configured condition when they enter the Milestone. Unconditional Achievements apply to every Account entering the Milestone."),
        Property('IsExternallyVisible', BooleanType, description="True if this Achievement is visible to customer contacts in externally shared Journey views (see the Journey entity's IsSharedExternally)."),
        Property('IsOptional', BooleanType, description="True if this Achievement is optional: the Milestone can complete without it. A Milestone set to complete automatically requires all non-optional steps to be completed."),
        Property('JourneyMilestoneId', IntegerType, description="The Id of the JourneyMilestone this Achievement belongs to; see the JourneyMilestone entity."),
        Property('Name', StringType, description="The name of the Achievement."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the JourneyMilestoneAchievement record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the JourneyMilestoneAchievement record was last modified. ISO 8601 formatted string."),
        Property('JourneyMilestone@odata.navigationLink', StringType, description="References the JourneyMilestone object."),
    ).to_dict()
