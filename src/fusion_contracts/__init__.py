from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parent
CONTRACTS_DIR = PACKAGE_ROOT / "contracts"

__version__ = "0.1.1"
from fusion_contracts.generated import *  # noqa: E402,F403
from fusion_contracts.deck_body import *  # noqa: E402,F403

__all__ = ['BestRevision', 'BudgetConfig', 'CONTRACTS_DIR', 'DeckAST', 'DeckJobState', 'DeleteSlideOp', 'DeliveryResult', 'InsertAfterOp', 'JobState', 'LockedSource', 'PACKAGE_ROOT', 'PatchOperation', 'PatchOperationList', 'RawSearchHit', 'ReorderSlidesOp', 'ReplaceSlideOp', 'ResearchGateResult', 'RetryCounters', 'SlideNode', 'SlidePatchHistory', 'StaticGateResult', 'VisualGateResult', 'VlmSlideAssessment', '__version__'] + [
    n for n in dir(__import__('fusion_contracts.deck_body', fromlist=['*']))
    if not n.startswith('_')
]  # noqa: F405
