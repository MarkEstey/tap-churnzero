from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanGoalTypeStream(ChurnZeroStream):
    name = 'success_plan_goal_type'
    path = '/public/v1/SuccessPlanGoalType'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsActive', BooleanType, description="True if the type can be selected when creating goals. Deactivated types remain on existing goals but cannot be selected again."),
        Property('Name', StringType, description="The display name of the Success Plan Goal Type."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlanGoalType record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlanGoalType record was last modified. ISO 8601 formatted string."),
    ).to_dict()
