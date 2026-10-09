from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-churnscorecalculation-get-all-churnscorecalculations

class ChurnScoreCalculationStream(ChurnZeroStream):
    name = 'churn_score_calculation'
    path = '/public/v1/ChurnScoreCalculation'
    primary_keys = ['Id']
    replication_key = 'CalculationDay'

    @property
    def is_timestamp_replication_key(self):
        return True

    def get_starting_timestamp(self, context):
        return super().get_starting_timestamp(context).date()

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this calculation applies to; see the Account entity."),
        Property('CalculationDay', DateType, required=True, description="The day (date-only) the calculation was performed. ChurnScores are recalculated nightly, producing one row per Account per ChurnScore per day."),
        Property('ChurnScoreId', IntegerType, description="The Id of the ChurnScore definition that was calculated; see the ChurnScore entity."),
        Property('IsActive', BooleanType, description="True if this row is the most recent calculation of this ChurnScore for this Account; earlier calculations remain as history rows with IsActive = false."),
        Property('IsPrimary', BooleanType, description="True if this calculation is for the Account's primary ChurnScore."),
        Property('Score', DecimalType, description="The calculated ChurnScore value for the Account, on a 0-100 scale where 0 means low churn risk (healthy) and 100 means high likelihood of churn — lower is healthier."),
        Property('Account@odata.navigationLink', StringType, description="References the Account object."),
        Property('ChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
    ).to_dict()
