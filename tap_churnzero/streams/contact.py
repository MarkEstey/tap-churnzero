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
        Property('AccountId', IntegerType, description="The Id of the Account associated with this Contact."),
        Property('CrmId', StringType, description="The Id that this Contact is linked to in an external source."),
        Property('Email', StringType, description="The Contact's email."),
        Property('ExternalId', StringType, description="The Contact's External Id."),
        Property('FirstName', StringType, description="The Contact's first name."),
        Property('FullName', StringType, description="The Contact's full name. Typically this is just a combination of FirstName and LastName."),
        Property('LastName', StringType, description="The Contact's last name."),
        Property('MarketingEmailUnsubscribed', BooleanType, description="True if the Contact has chosen to unsubscribe from marketing emails."),
        Property('Name', StringType, description="The Contact's combined First Name, Last Name, and Email if available."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the Contact record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the Contact record was last modified. ISO 8601 formatted string."),
        Property('Tags', ArrayType(StringType), description="References the object."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
    ).to_dict()
