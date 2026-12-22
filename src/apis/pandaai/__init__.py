# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""PandaAI API for Chinese futures market."""

from .api import PandaAIAPI
from .api_model import (
    FuturesContract,
    FuturesContractInfo,
    FuturesDailyQuote,
    FuturesDailyQuoteOptimized,
    FuturesMainContract,
    FuturesMargin,
    FuturesSettlementRecord,
)

__all__ = [
    "PandaAIAPI",
    "FuturesContract",
    "FuturesContractInfo",
    "FuturesDailyQuote",
    "FuturesDailyQuoteOptimized",
    "FuturesMainContract",
    "FuturesMargin",
    "FuturesSettlementRecord",
]
