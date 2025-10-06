from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-churnscorefactorcalculation-get-all-churnscorefactorcalculations

class ChurnScoreFactorCalculationStream(ChurnZeroStream):
    name = 'churn_score_factor_calculation'
    path = '/public/v1/ChurnScoreFactorCalculation'
    primary_keys = ['Id']
    replication_key = 'CalculationDay'

    @property
    def is_timestamp_replication_key(self):
        return True

    def get_starting_timestamp(self, context):
        return super().get_starting_timestamp(context).date()

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The ID of the Account associated with this calculation."),
        Property('CalculationDay', DateType, required=True, description="The day the calculation was perfromed."),
        Property('ChurnScoreFactorId', IntegerType, description="The ID of the Churn Score Factor associated with this calculation."),
        Property('ChurnScoreId', IntegerType, description="The ID of the Churn Score associated with this calculation."),
        Property('Score', DecimalType, description="The calculated Churn Score Factor value."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('ChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
        Property('ChurnScoreFactor@odata.navigationLink', StringType, description="References the ChurnScoreFactor object."),
    ).to_dict()
