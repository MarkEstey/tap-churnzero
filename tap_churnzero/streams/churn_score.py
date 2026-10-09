from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-churnscore-get-all-churnscores

class ChurnScoreStream(ChurnZeroStream):
    name = 'churn_score'
    path = '/public/v1/ChurnScore'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('ChurnScoreType', StringType, description="The type of Churn Score: Standard (built from raw signal factors), Composite (built from other ChurnScores used as weighted factors), or Family."),
        Property('GradingBottom', DecimalType, description="The lower cut point of the red/yellow/green grading scale: calculated scores at or below this value grade green (healthy / low churn risk)."),
        Property('GradingTop', DecimalType, description="The upper cut point of the red/yellow/green grading scale: scores above GradingBottom and at or below this value grade yellow; scores above this value grade red (high churn risk)."),
        Property('Name', StringType, description="The name of the Churn Score, as configured by the admin."),
    ).to_dict()
