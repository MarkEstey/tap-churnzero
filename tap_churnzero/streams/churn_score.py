from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-churnscore-get-all-churnscores

class ChurnScoreStream(ChurnZeroStream):
    name = 'churn_score'
    path = '/public/v1/ChurnScore'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('GradingBottom', DecimalType, description="The lower-bounds value of the grading scale."),
        Property('GradingTop', DecimalType, description="The higher-bounds value of the grading scale."),
        Property('Name', StringType, description="The name of the Churn Score."),
    ).to_dict()
