from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
CONTRACTS_DIR = PACKAGE_ROOT / "contracts"

__version__ = "0.1.2"
from fusion_contracts.deck_body import *  # noqa: E402,F403
from fusion_contracts.generated import *  # noqa: E402,F403

__all__ = ['ArchEdge', 'ArchLayer', 'ArchNode', 'ArchitectureFlowBody', 'BestRevision', 'BudgetConfig', 'CONTRACTS_DIR', 'CardGridBody', 'ChartCalloutBody', 'ChartInsight', 'ChartSeries', 'ChartSpec', 'CodeBlock', 'ColumnItem', 'ColumnPane', 'ComparisonMatrixBody', 'ContentCard', 'CoverBody', 'DeckAST', 'DeckBody', 'DeckJobState', 'DeckSlidePayload', 'DeleteSlideOp', 'DeliveryResult', 'InsertAfterOp', 'JobState', 'KpiCard', 'KpiGridBody', 'LockedSource', 'MatrixColumn', 'PACKAGE_ROOT', 'PatchOperation', 'PatchOperationList', 'RawSearchHit', 'ReorderSlidesOp', 'ReplaceSlideOp', 'ResearchGateResult', 'RetryCounters', 'SectionDividerBody', 'SlideNode', 'SlidePatchHistory', 'StaticGateResult', 'TimelineBody', 'TimelineMilestone', 'TwoColumnSplitBody', 'VisualGateResult', 'VlmSlideAssessment', '__version__', 'validate_deck_slide_payload']  # noqa: F405
