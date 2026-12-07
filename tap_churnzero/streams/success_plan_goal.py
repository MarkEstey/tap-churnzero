from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanGoalStream(ChurnZeroStream):
    name = 'success_plan_goal'
    path = '/public/v1/SuccessPlanGoal'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AchievedDay', DateType, description="The date the goal's success criteria was met and the goal was marked achieved. Null until achieved."),
        Property('AutoClose', BooleanType, description="True if the goal closes automatically when its success criteria is met."),
        Property('AutoCloseSteps', BooleanType, description="True if the goal's child steps (tasks and achievements) close automatically when the goal closes."),
        Property('Color', StringType, description="The display color of this goal (hex color code), used to visually distinguish it from other goals in the plan."),
        Property('CriteriaName', StringType, description="The name describing the goal's success criteria — how the goal is evaluated as achieved (when the goal is closed, when segment criteria is met, or when a manually tracked value is reached)."),
        Property('DueDay', DateType, description="The date by which the goal should be completed."),
        Property('EndDay', DateType, description="The date the goal was closed. Set when the goal transitions to Closed status; null until then."),
        Property('Name', StringType, description="The name of the Success Plan Goal, used to distinguish it from other goals in the plan."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlanGoal record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlanGoal record was last modified. ISO 8601 formatted string."),
        Property('Sequence', IntegerType, description="The display order of this goal within the Success Plan."),
        Property('StartDay', DateType, description="The date the goal was started. Set when the goal transitions to Active status; null while the goal is in Draft."),
        Property('Status', StringType, description="The status of the Success Plan Goal. Valid values: Draft (shown as 'Not Started' in the app), Active (shown as 'In Progress' — only active goals can be achieved), Closed. Statuses only move forward; a Closed goal cannot return to Active or Draft."),
        Property('SuccessPlanGoalTypeId', IntegerType, description="The Id of the admin-defined type that categorizes this goal; see the SuccessPlanGoalType entity."),
        Property('SuccessPlanId', IntegerType, description="The Id of the Success Plan this goal belongs to; see the SuccessPlan entity."),
        Property('Summary', StringType, description="A free-text summary of the goal, which may include updates or highlights."),
        Property('UserAccountId', IntegerType, description="The Id of the User who owns this goal; see the UserAccount entity. Goal owners can be any active user, even one without a role on the account, and can edit their assigned goals."),
        Property('SuccessPlan', ObjectType(), description="The parent Success Plan. Use $expand=SuccessPlan to include it. References the SuccessPlan object."),
        Property('UserAccount', ObjectType(), description="The User who owns this goal. Use $expand=UserAccount to include it. References the UserAccount object."),
        Property('SuccessPlanGoalType', ObjectType(), description="References the SuccessPlanGoalType object."),
    ).to_dict()
