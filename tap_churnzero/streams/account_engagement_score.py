from tap_churnzero.client import ChurnZeroStream
from singer_sdk.typing import *

class AccountEngagementScoreStream(ChurnZeroStream):
    name = 'account_engagement_score'
    path = '/public/v1/AccountEngagementScore'
    primary_keys = ['Id']
    replication_key = 'ObjectCreatedDate'

    schema = PropertiesList(
        Property('Id', IntegerType, required=True, description="Internal identifier for ChurnZero."),
        Property('AccountId', IntegerType, description="The Id of the Account this score belongs to."),
        Property('Date', DateType, description="The day this score applies to. This is a DATE-ONLY field: filter it with a bare date literal (e.g. Date ge 2026-03-31), NOT a date/time literal — Date ge 2026-03-31T00:00:00Z is rejected as an invalid filter expression. For a recency window use Date ge <bare-date>. Coverage is not continuous: daily rows are retained for roughly the last two weeks, and older history is thinned to one row per month (the 1st). Paging back through Date will therefore hit a gap where the daily rows stop — that is retention, not missing data."),
        Property('ObjectCreatedDate', DateTimeType, required=True, description="When this daily score snapshot was computed. Score rows are immutable — one row per Account per Date, never modified — so there is no last-modified timestamp. ISO 8601 formatted string."),
        Property('Result', StringType, description="The engagement-health result for the day, banded from Score by the tenant's Engagement AI score configuration. Possible values: Green, Yellow, Red — Green is the healthiest band (the lowest scores) and Red the worst (the highest)."),
        Property('Score', IntegerType, description="The numeric daily engagement-health score, 0-100 (the Engagement AI engagement score, distinct from the Account's churn score). This is a RISK measure: lower scores indicate lower risk, so a low Score is healthy (Green) and a high Score is not (Red). Do not assume higher is better. This is the value the UI labels \"Relationship Score\"; the Account entity's RelationshipScore property carries the same number for the most recent Date."),
    ).to_dict()
