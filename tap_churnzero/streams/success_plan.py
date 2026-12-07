from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanStream(ChurnZeroStream):
    name = 'success_plan'
    path = '/public/v1/SuccessPlan'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this Success Plan belongs to; see the Account entity. Each plan is specific to one account."),
        Property('DueDay', DateType, description="The date by which the plan should be completed. Optional — can be set or updated at any time."),
        Property('EndDay', DateType, description="The date the Success Plan was closed. Set when the plan transitions to Closed status; null until then."),
        Property('Name', StringType, description="The name of the Success Plan, used to distinguish it from other plans on the same account."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlan record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlan record was last modified. ISO 8601 formatted string."),
        Property('StartDay', DateType, description="The date the Success Plan was started. Set when the plan transitions to Active status; null while the plan is in Draft."),
        Property('Status', StringType, description="The status of the Success Plan. Valid values: Draft (shown as 'Not Started' in the app — notifications and plan-based segments are inactive), Active (shown as 'In Progress' — the plan is live), Closed (the plan has ended). Statuses only move forward; a Closed plan cannot return to Active or Draft."),
        Property('SuccessPlanTypeId', IntegerType, description="The Id of the admin-defined type that categorizes this plan (e.g. 'Quarterly'); see the SuccessPlanType entity."),
        Property('Summary', StringType, description="A free-text summary of the Success Plan."),
        Property('UserAccountId', IntegerType, description="The Id of the User who owns this Success Plan; see the UserAccount entity. The owner is the point of contact for the plan and must be in the domain of a user with a role on the account."),
        Property('Account', ObjectType(), description="The Account this plan belongs to. Use $expand=Account to include it. References the Account object."),
        Property('UserAccount', ObjectType(), description="The User who owns this plan. Use $expand=UserAccount to include it. References the UserAccount object."),
        Property('SuccessPlanType', ObjectType(), description="The plan's type. Use $expand=SuccessPlanType to include it. References the SuccessPlanType object."),
    ).to_dict()
