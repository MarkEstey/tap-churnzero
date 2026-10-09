from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-contact-get-all-contacts

class ContactStream(ChurnZeroStream):
    name = 'contact'
    path = '/public/v1/Contact'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this Contact belongs to; see the Account entity."),
        Property('CrmId', StringType, description="The Id of this Contact's linked record in an external source, such as the tenant's CRM."),
        Property('Email', StringType, description="The Contact's email address."),
        Property('ExternalId', StringType, description="The Contact's External Id — unique within its Account (not globally). Used together with the Account's ExternalId to match this Contact across data sources such as your application and the REST API."),
        Property('FirstName', StringType, description="The Contact's first name."),
        Property('FullName', StringType, description="The Contact's full name. Typically this is just a combination of FirstName and LastName."),
        Property('LastName', StringType, description="The Contact's last name."),
        Property('MarketingEmailUnsubscribed', BooleanType, description="True if the Contact has chosen to unsubscribe from marketing emails (e.g. emails sent via Plays)."),
        Property('Name', StringType, description="A calculated search field combining the Contact's First Name, Last Name, and Email when available."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Contact record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Contact record was last modified. ISO 8601 formatted string."),
        Property('OpenTrackingEnabled', BooleanType, description="True if ChurnZero records email opens for this Contact. True for every Contact unless it has been turned off. Independent of MarketingEmailUnsubscribed."),
        Property('Products', ArrayType(ObjectType(
            Property('ProductId', IntegerType, description="The Id of the Product; see the Product entity."),
            Property('ProductName', StringType, description="The name of the Product."),
            Property('ExternalId', StringType, description="The business identifier of the Product as supplied by the customer."),
        )), description="Collection of Products this Contact is subscribed to, returned only when requested via $select=Products. Each item is a RelatedProduct with ProductId, ProductName, and ExternalId. Not filterable or orderable; to filter Contacts by subscribed product, use the ProductName virtual filter property. Available when Multi-Product contact subscriptions are enabled. References the RelatedProduct object."),
        Property('Tags', ArrayType(StringType), description="The set of tag names applied to this Contact. Tags are free-form labels used for filtering and segmentation. Set-membership only: scalar operators (eq, ne, contains, in) are not supported. Filter with an any/all lambda, e.g. $filter=Tags/any(x: x eq 'value') to include or Tags/all(x: x ne 'value') to exclude — see $filter under Query Parameters."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
    ).to_dict()
