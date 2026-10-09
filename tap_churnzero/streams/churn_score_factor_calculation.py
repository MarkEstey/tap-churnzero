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
        Property('AccountId', IntegerType, description="The Id of the Account this factor calculation applies to; see the Account entity."),
        Property('CalculationDay', DateType, required=True, description="The day (date-only) the calculation was performed. ChurnScores and their factors are recalculated nightly."),
        Property('ChurnScoreFactorId', IntegerType, description="The Id of the ChurnScoreFactor definition that was measured; see the ChurnScoreFactor entity."),
        Property('ChurnScoreId', IntegerType, description="The Id of the ChurnScore this factor calculation belongs to; see the ChurnScore entity."),
        Property('Score', DecimalType, description="The points this factor contributed to the Account's ChurnScore for the day, with the factor's weight already applied. Points measure health, not risk: the ChurnScore starts at 100 and each factor's points are subtracted, so a HIGHER factor Score means this factor REDUCED the Account's churn risk."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('ChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
        Property('ChurnScoreFactor@odata.navigationLink', StringType, description="References the ChurnScoreFactor object."),
    ).to_dict()
