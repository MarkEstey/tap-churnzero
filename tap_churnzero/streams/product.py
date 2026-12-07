from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class ProductStream(ChurnZeroStream):
    name = 'product'
    path = '/public/v1/Product'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AutomaticEnrollment', BooleanType, description="Whether Accounts are automatically enrolled in this Product based on the configured enrollment method, instead of subscriptions being managed manually."),
        Property('CreatedByUserAccountId', IntegerType, description="The Id of the UserAccount that created this Product."),
        Property('EnrollmentMethod', StringType, description="How Accounts are enrolled in this Product. Possible values: Manual (subscriptions managed by users), CustomTableMapping (driven by rows in a custom table), Events (driven by incoming events of configured event types)."),
        Property('ExternalId', StringType, description="The business identifier of the Product as supplied by the customer (unique within the tenant). Distinct from Id, the ChurnZero-internal key."),
        Property('IsActive', BooleanType, description="Whether this Product is active. Inactive products are hidden from pickers and no longer drive enrollment."),
        Property('IsDefault', BooleanType, description="Whether this is the tenant's default Product. Exactly one Product is the default; historical data with no product association rolls up to it."),
        Property('LastModifiedByUserAccountId', IntegerType, description="The Id of the UserAccount that last modified this Product."),
        Property('Name', StringType, description="The display name of the Product."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Product record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Product record was last modified. ISO 8601 formatted string."),
    ).to_dict()
