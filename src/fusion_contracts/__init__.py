from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
CONTRACTS_DIR = PACKAGE_ROOT / "contracts"

__version__ = "0.1.0"
from fusion_contracts.generated import *  # noqa: E402,F403

__all__ = ['BestRevision', 'BudgetConfig', 'CONTRACTS_DIR', 'DeckAST', 'DeckJobState', 'DeleteSlideOp', 'DeliveryResult', 'InsertAfterOp', 'JobState', 'LockedSource', 'PACKAGE_ROOT', 'PatchOperation', 'PatchOperationList', 'RawSearchHit', 'ReorderSlidesOp', 'ReplaceSlideOp', 'ResearchGateResult', 'RetryCounters', 'SlideNode', 'SlidePatchHistory', 'StaticGateResult', 'VisualGateResult', 'VlmSlideAssessment', '__version__']  # noqa: F405
