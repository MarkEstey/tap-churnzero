from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class SuccessPlanTypeStream(ChurnZeroStream):
    name = 'success_plan_type'
    path = '/public/v1/SuccessPlanType'
    primary_keys = ['Id']
    replication_key = 'ObjectLastModifiedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('IsActive', BooleanType, description="True if the type can be selected when creating Success Plans. Deactivated types remain on existing plans but cannot be selected again."),
        Property('Name', StringType, description="The display name of the Success Plan Type (e.g. 'ROI Success')."),
        Property('ObjectCreatedDate', DateTimeType, description="The date/time the SuccessPlanType record was created. ISO 8601 formatted string."),
        Property('ObjectLastModifiedDate', DateTimeType, required=True, description="The date/time the SuccessPlanType record was last modified. ISO 8601 formatted string."),
    ).to_dict()
