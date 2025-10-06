from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-account-get-all-accounts

class AccountStream(ChurnZeroStream):
    name = 'account'
    path = '/public/v1/Account'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('BillingAddressCity', StringType, description="The Account's billing address city."),
        Property('BillingAddressCountry', StringType, description="The Account's billing address country."),
        Property('BillingAddressLine1', StringType, description="The Account's billing address line 1."),
        Property('BillingAddressLine2', StringType, description="The Account's billing address line 2."),
        Property('BillingAddressState', StringType, description="The Account's billing address state."),
        Property('BillingAddressZip', StringType, description="The Account's billing address zip."),
        Property('ContactsCount', IntegerType, description="The number of Contacts associated with this Account."),
        Property('CrmId', StringType, description="The ID that this Account is linked to in an external source."),
        Property('DirectParentAccountId', IntegerType, description="The Id of the Direct Parent Account."),
        Property('EndDate', DateTimeType, description="The date/time this Account ended. ISO 8601 formatted StringType."),
        Property('ExternalId', StringType, description="The Account's External Id."),
        Property('IsActive', BooleanType, description="True if this Account is deemed active."),
        Property('LicenseCount', IntegerType, description="The Account's license count."),
        Property('Name', StringType, description="The Account name."),
        Property('NextRenewalDate', DateTimeType, description="The date/time for this Account's next renewal. ISO 8601 formatted StringType."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Account record was created. ISO 8601 formatted StringType."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Account record was last modified. ISO 8601 formatted StringType."),
        Property('ParentAccountId', IntegerType, description="The Id of the Parent Account."),
        Property('ParentNextRenewalDate', DateTimeType, description="The date/time for the Parent Account's next renewal. ISO 8601 formatted StringType."),
        Property('ParentTotalContractAmount', DecimalType, description="The Total Contract Amount of the Parent Account."),
        Property('PrimaryChurnScoreId', IntegerType, description="The Id of the ChurnScore that is marked as primary for this Account."),
        Property('PrimaryChurnScoreValue', DecimalType, description="The value of the Primary ChurnScore."),
        Property('StartDate', DateTimeType, description="The date/time this Account started. ISO 8601 formatted StringType."),
        Property('Tags', ArrayType(StringType), description="References the object."),
        Property('TenureInDays', IntegerType, description="The number of days since this Account's start date."),
        Property('TotalContractAmount', DecimalType, description="The Total Contract Amount of this Account."),
        Property('UltimateParentAccountId', IntegerType, description="The Id of the Ultimate Parent Account."),
        Property('UsageFrequency', StringType),
        Property('UserAccountId', IntegerType, description="The Account owner's Id."),
        Property('PrimaryChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
        Property('ParentAccount@odata.navigationLink', StringType, description="References the Account object."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
        Property('DirectParentAccount@odata.navigationLink', StringType, description="References the Account object."),
        Property('UltimateParentAccount@odata.navigationLink', StringType, description="References the Account object."),
    ).to_dict()
