from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

# API Reference: https://app.churnzero.net/developers#api-reference-churnscorefactor-get-all-churnscorefactors

class ChurnScoreFactorStream(ChurnZeroStream):
    name = 'churn_score_factor'
    path = '/public/v1/ChurnScoreFactor'
    primary_keys = ['Id']

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('ChurnScoreFactorType', StringType, description="The kind of signal this factor measures, as a string (e.g. EventCount, ActiveContacts, LicenseUtilization, Tenure, SurveyScore, JourneyProgress, ChurnScore — the last being a composite factor built from another ChurnScore)."),
        Property('ChurnScoreId', IntegerType, description="The Id of the ChurnScore this factor belongs to; see the ChurnScore entity."),
        Property('Name', StringType, description="The display name of the Churn Score Factor, as configured by the admin."),
        Property('Journey@odata.navigationLink', StringType, description="References the Journey object."),
        Property('ChurnScore@odata.navigationLink', StringType, description="References the ChurnScore object."),
    ).to_dict()
