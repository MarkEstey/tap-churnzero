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
        Property('BillingAddressCity', StringType, description="The city of the Account's billing address."),
        Property('BillingAddressCountry', StringType, description="The country of the Account's billing address."),
        Property('BillingAddressLine1', StringType, description="The first line of the Account's billing address (usually the building number and street name)."),
        Property('BillingAddressLine2', StringType, description="The second line of the Account's billing address (usually an apartment, suite, or unit number)."),
        Property('BillingAddressState', StringType, description="The state of the Account's billing address."),
        Property('BillingAddressZip', StringType, description="The zip/postal code of the Account's billing address."),
        Property('CesScore', DecimalType, description="The Account's rolled-up Customer Effort Score (1 to 7): the average rating across responses, rounded to one decimal place. Higher is better - a higher rating means less customer effort. Calculated from the most recent qualifying response per Contact across this Account and its child Accounts, counting only Surveys with Include In Account Score enabled and responses inside the CES calculation window set in Survey admin settings (default: the last 365 days). Recalculated daily; null when the Account has no qualifying responses."),
        Property('ContactsCount', IntegerType, description="The number of Contacts associated with this Account."),
        Property('CrmId', StringType, description="The Id of this Account's linked record in an external source, such as the tenant's CRM. Connected to ChurnZero Aggregator."),
        Property('CsatScore', DecimalType, description="The Account's rolled-up Customer Satisfaction score (0 to 100): the percentage of responses rated 4 or higher on the CSAT scale. Higher is better. Calculated from the most recent qualifying response per Contact across this Account and its child Accounts, counting only Surveys with Include In Account Score enabled and responses inside the CSAT calculation window set in Survey admin settings (default: the last 365 days). Recalculated daily; null when the Account has no qualifying responses."),
        Property('DirectParentAccountId', IntegerType, description="The Id of the Account immediately above this one in the Account hierarchy; see the Account entity."),
        Property('EndDate', DateTimeType, description="The date this Account ceased to be a customer — the end or cancellation date for churned Accounts. ISO 8601 formatted string."),
        Property('ExternalId', StringType, description="The Account's External Id — the unique identifier used to tie the Account's data together across integrations and data sources (CRM sync, REST API, JS tracker)."),
        Property('IsActive', BooleanType, description="True if this Account is deemed active per the tenant's active criteria. Standard reports and segmentation include only active Accounts by default; inactive Accounts usually represent churned customers, and ChurnScores are not calculated for them."),
        Property('LicenseCount', IntegerType, description="The number of licenses this Account has available. For customers with a license model, used to calculate license utilization (active Contacts / allotted licenses). Connected to ChurnZero Aggregator field CALCULATED."),
        Property('Name', StringType, description="The Account's name — typically the company name."),
        Property('NextRenewalDate', DateTimeType, description="The date this Account is next up for renewal. Used heavily in ChurnZero renewal reporting and segmentation. ISO 8601 formatted string."),
        Property('NpsScore', IntegerType, description="The Account's rolled-up Net Promoter Score (-100 to 100): the percentage of promoters (ratings 9-10) minus the percentage of detractors (ratings 0-6). Higher is better. Calculated from the most recent qualifying response per Contact across this Account and its child Accounts, counting only Surveys with Include In Account Score enabled and responses inside the NPS calculation window set in Survey admin settings (default: the last 365 days). Recalculated daily; null when the Account has no qualifying responses."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Account record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Account record was last modified. ISO 8601 formatted string."),
        Property('ParentAccountId', IntegerType, description="The Id of this Account's Parent Account (null when the Account has no parent); see the Account entity."),
        Property('ParentNextRenewalDate', DateTimeType, description="The next renewal date of this Account's Parent Account, when the Account is part of a parent/child hierarchy. ISO 8601 formatted string."),
        Property('ParentTotalContractAmount', DecimalType, description="The Total Contract Amount of this Account's Parent Account, when the Account is part of a parent/child hierarchy."),
        Property('PrimaryChurnScoreId', IntegerType, description="The Id of the ChurnScore that is marked as primary for this Account; see the ChurnScore entity."),
        Property('PrimaryChurnScoreValue', DecimalType, description="The value of the Primary ChurnScore (0-100). Lower is better: a lower value means a healthier Account with less churn risk; a higher value means more churn risk."),
        Property('ProductSubscriptions', ArrayType(ObjectType(
            Property('ProductId', IntegerType, description="The Id of the subscribed Product; see the Product entity."),
            Property('ProductName', StringType, description="The name of the subscribed Product."),
            Property('StartDate', DateTimeType, description="When the subscription started."),
            Property('EndDate', DateTimeType, description="When the subscription ends. Null while the subscription is open-ended."),
            Property('LicenseCount', IntegerType, description="The number of licensed seats for this subscription. Null when license counts are not tracked."),
            Property('Status', StringType, description="The subscription state. Always 'Active' — only active subscriptions are returned."),
        )), description="Collection of the Account's active Product subscriptions, returned only when requested via $select=ProductSubscriptions. Each item is a RelatedProductSubscription with ProductId, ProductName, StartDate, EndDate, LicenseCount, and Status. Not filterable or orderable; to filter Accounts by subscribed product, use the ProductName virtual filter property. For the full subscription history, including cancelled subscriptions, see the ProductSubscriptionHistory entity. Available when Multi-Product is enabled. References the RelatedProductSubscription object."),
        Property('RelationshipScore', IntegerType, description="The Engagement AI relationship score for this Account (0-100), updated nightly from engagements over the trailing 180 days; lower scores indicate lower risk. This is the value the UI shows as \"Relationship Score\", and it is the current value only - for the day-by-day history of the same score see the AccountEngagementScore entity, where it appears as Score. Available when the Engagement AI add-on is enabled. Selectable, filterable, and sortable."),
        Property('StartDate', DateTimeType, description="The date this Account became a customer. Used to calculate customer tenure (see TenureInDays). ISO 8601 formatted string."),
        Property('Tags', ArrayType(StringType), description="The set of tag names applied to this Account. Tags are free-form labels used for filtering and segmentation. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter with an any/all lambda, e.g. $filter=Tags/any(x: x eq 'value') to include or Tags/all(x: x ne 'value') to exclude — see $filter under Query Parameters."),
        Property('TenureInDays', IntegerType, description="The customer's tenure: the number of days from this Account's StartDate to its EndDate (or to today, while still a customer). Calculated automatically by ChurnZero."),
        Property('TotalContractAmount', DecimalType, description="The Total Contract Amount of this Account — how much the customer is worth. For most SaaS companies this is equivalent to ARR."),
        Property('UltimateParentAccountId', IntegerType, description="The Id of the top-most Account in this Account's parent/child hierarchy; see the Account entity."),
        Property('UsageFrequency', StringType, description="How frequently this Account used your product over the trailing 14 days. One of: Daily (used 9+ of the last 14 days), Weekly (5-8 days), Occasionally (2-4 days), or Inactive (0-1 days)."),
        Property('UserAccountId', IntegerType, description="The Id of the UserAccount who owns this Account (the account Owner, typically its CSM); see the UserAccount entity."),
        Property('PrimaryChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
        Property('ParentAccount@odata.navigationLink', StringType, description="References the Account object."),
        Property('UserAccount@odata.navigationLink', StringType, description="References the UserAccount object."),
        Property('DirectParentAccount@odata.navigationLink', StringType, description="References the Account object."),
        Property('UltimateParentAccount@odata.navigationLink', StringType, description="References the Account object."),
    ).to_dict()
