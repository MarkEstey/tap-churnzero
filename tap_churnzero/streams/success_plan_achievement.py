from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanAchievementStream(ChurnZeroStream):
    name = 'success_plan_achievement'
    path = '/public/v1/SuccessPlanAchievement'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AchievedDay', DateType, description="The date this achievement was completed. Null until the achievement is achieved."),
        Property('Comments', StringType, description="Free-text comments associated with this achievement."),
        Property('DueDay', DateType, description="The date by which the achievement should be completed."),
        Property('EndDay', DateType, description="The date the achievement was closed. Null until then."),
        Property('Name', StringType, description="The name of the Success Plan Achievement."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlanAchievement record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlanAchievement record was last modified. ISO 8601 formatted string."),
        Property('StartDay', DateType, description="The start date of the achievement."),
        Property('SuccessPlanGoalId', IntegerType, description="The Id of the Success Plan Goal this achievement belongs to; see the SuccessPlanGoal entity."),
        Property('TaskStatusId', IntegerType, description="The Id of the Task Status of this achievement. Unlike SuccessPlan/SuccessPlanGoal (which expose a friendly Status string), achievements are backed by the shared TaskStatus entity — use $expand=TaskStatus or the TaskStatus entity set to resolve the display name."),
        Property('SuccessPlanGoal', ObjectType(), description="The parent Success Plan Goal. Use $expand=SuccessPlanGoal to include it. References the SuccessPlanGoal object."),
        Property('TaskStatus', ObjectType(), description="The achievement's status record. Use $expand=TaskStatus to include it. References the TaskStatus object."),
    ).to_dict()
