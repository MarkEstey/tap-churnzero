from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-useraccount-get-all-useraccounts

class UserAccountStream(ChurnZeroStream):
    name = 'user_account'
    path = '/public/v1/UserAccount'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AvatarUrl', StringType, description="The URL to this User's avatar image."),
        Property('CanLogIn', BooleanType, description="True if this UserAccount is allowed to log into ChurnZero. UserAccounts that cannot log in can still own Accounts."),
        Property('CrmId', StringType, description="The Id of this UserAccount's linked user record in an external source, such as the tenant's CRM."),
        Property('Email', StringType, description="The User's email address."),
        Property('FirstName', StringType, description="The User's first name."),
        Property('HasAccounts', BooleanType, description="True if this UserAccount owns at least one Account in ChurnZero (see Account.UserAccountId)."),
        Property('IsActive', BooleanType, description="True if the UserAccount is active in ChurnZero."),
        Property('LastName', StringType, description="The User's last name."),
        Property('MobilePhone', StringType, description="The User's mobile phone number."),
        Property('Name', StringType, description="The User's full name."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the UserAccount record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the UserAccount record was last modified. ISO 8601 formatted string."),
        Property('OfficePhone', StringType, description="The User's office phone number."),
        Property('Title', StringType, description="The User's job title."),
        Property('UserName', StringType, description="The UserName this User uses to log into ChurnZero."),
    ).to_dict()
