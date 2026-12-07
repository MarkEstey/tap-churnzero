from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class ProductSubscriptionHistoryStream(ChurnZeroStream):
    name = 'product_subscription_history'
    path = '/public/v1/ProductSubscriptionHistory'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the subscribed Account; see the Account entity."),
        Property('CreatedByUserAccountId', IntegerType, description="The Id of the UserAccount that created this subscription."),
        Property('EndDate', DateTimeType, description="When the subscription ended. Null while the subscription is open-ended. ISO 8601 formatted string."),
        Property('EnrollmentMethod', StringType, description="Which enrollment method created this subscription. Possible values: Manual (created by a user), CustomTableMapping (driven by rows in a custom table), Events (driven by incoming events)."),
        Property('IsAutoEnrolled', BooleanType, description="Whether this subscription was created and is managed by the product's Automatic Enrollment engine. Manually-created subscriptions are never modified by the engine."),
        Property('LastModifiedByUserAccountId', IntegerType, description="The Id of the UserAccount that last modified this subscription."),
        Property('LicenseCount', IntegerType, description="The number of licensed seats for this subscription. Null when license counts are not tracked."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the ProductSubscriptionHistory record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the ProductSubscriptionHistory record was last modified. ISO 8601 formatted string."),
        Property('ProductId', IntegerType, description="The Id of the Product the Account is subscribed to; see the Product entity. Use $expand=Product to include it."),
        Property('StartDate', DateTimeType, description="When the subscription started. ISO 8601 formatted string."),
        Property('Status', StringType, description="The subscription state. Possible values: Active (current subscription), Cancelled (ended subscription)."),
        Property('Product', ObjectType(), description="The Product this subscription is for. Use $expand=Product to include it. References the Product object."),
    ).to_dict()
