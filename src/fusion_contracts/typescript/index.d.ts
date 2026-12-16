/* Generated from canonical JSON Schema. Do not edit manually. */
export namespace BestRevision {
export type Revision = number;
export type PptxUri = string;
export type HarnessScore = number;
export type RemainingWarnings = number;
export type DiagnosticsSnapshot = {
    [k: string]: unknown;
}[];

export interface BestRevision {
    revision: Revision;
    pptx_uri: PptxUri;
    harness_score: HarnessScore;
    remaining_warnings?: RemainingWarnings;
    diagnostics_snapshot?: DiagnosticsSnapshot;
    [k: string]: unknown;
}

}
export namespace BudgetConfig {
export type MaxWallSec = number;
export type MaxTokens = number;
export type MaxResearchRetries = number;
export type MaxStaticPatchRounds = number;
export type MaxVisualPatchRounds = number;
export type MaxSlidePatches = number;
export type MaxTotalPatchCalls = number;
export type MinScoreGainPerRound = number;

export interface BudgetConfig {
    max_wall_sec?: MaxWallSec;
    max_tokens?: MaxTokens;
    max_research_retries?: MaxResearchRetries;
    max_static_patch_rounds?: MaxStaticPatchRounds;
    max_visual_patch_rounds?: MaxVisualPatchRounds;
    max_slide_patches?: MaxSlidePatches;
    max_total_patch_calls?: MaxTotalPatchCalls;
    min_score_gain_per_round?: MinScoreGainPerRound;
    [k: string]: unknown;
}

}
export namespace DeckAst {
export type SchemaVersion = string;
export type SlideId = string;
export type Layout = string;
export type Kicker = string;
export type Title = string;
export type Takeaway = string;
export type Citations = {
    [k: string]: unknown;
}[];
export type SpeakerNotes = string;
export type Slides = SlideNode[];

export interface DeckAST {
    schema_version?: SchemaVersion;
    meta: Meta;
    theme: Theme;
    slides: Slides;
    [k: string]: unknown;
}
export interface Meta {
    [k: string]: unknown;
}
export interface Theme {
    [k: string]: unknown;
}
export interface SlideNode {
    slide_id: SlideId;
    layout: Layout;
    kicker?: Kicker;
    title?: Title;
    takeaway?: Takeaway;
    body?: Body;
    citations?: Citations;
    speaker_notes?: SpeakerNotes;
    [k: string]: unknown;
}
export interface Body {
    [k: string]: unknown;
}

}
export namespace DeckJobState {
export type JobId = string;
export type UserPrompt = string;
export type RouteMode = "deep_research" | "direct_authoring";
export type JobState =
    | "INIT_TRIAGE"
    | "RESEARCHING"
    | "GATE_RESEARCH"
    | "PLANNING_AST"
    | "COMPILING"
    | "GATE_STATIC"
    | "PATCHING_STATIC"
    | "RENDERING_PREVIEW"
    | "VISUAL_REVIEW"
    | "PATCHING_VISUAL"
    | "DELIVERED"
    | "DELIVERED_DEGRADED"
    | "FAILED_SAFE";
export type DeckSchema = {
    [k: string]: unknown;
} | null;
export type ResearchDossier = {
    [k: string]: unknown;
} | null;
export type ResearchGapQueries = string[];
export type LastCitationCount = number;
export type ResearchStagnantRounds = number;
export type DeckId = string | null;
export type CurrentRevision = number;
export type CurrentPptxUri = string | null;
export type CurrentAst = {
    [k: string]: unknown;
} | null;
export type SlideManifest = {
    [k: string]: unknown;
}[];
export type LastDiagnostics = {
    [k: string]: unknown;
}[];
export type PendingPreviews = {
    [k: string]: unknown;
}[];
export type Revision = number;
export type PptxUri = string;
export type HarnessScore = number;
export type RemainingWarnings = number;
export type DiagnosticsSnapshot = {
    [k: string]: unknown;
}[];
export type LastStaticScore = number;
export type LastCompositeScore = number;
export type DirtySlideIds = string[];
export type PatchCount = number;
export type SeenHashes = string[];
export type LastDefectCount = number;
export type L1Downgraded = boolean;
export type Research = number;
export type StaticPatch = number;
export type VisualPatch = number;
export type TotalPatchCalls = number;
export type InfraTransient = number;
export type RevisionConflict = number;
export type MaxWallSec = number;
export type MaxTokens = number;
export type MaxResearchRetries = number;
export type MaxStaticPatchRounds = number;
export type MaxVisualPatchRounds = number;
export type MaxSlidePatches = number;
export type MaxTotalPatchCalls = number;
export type MinScoreGainPerRound = number;
export type UsedTokens = number;
export type DegradationFlags = string[];

export interface DeckJobState {
    job_id: JobId;
    user_prompt: UserPrompt;
    route_mode?: RouteMode;
    state?: JobState;
    deck_schema?: DeckSchema;
    research_dossier?: ResearchDossier;
    research_gap_queries?: ResearchGapQueries;
    last_citation_count?: LastCitationCount;
    research_stagnant_rounds?: ResearchStagnantRounds;
    deck_id?: DeckId;
    current_revision?: CurrentRevision;
    current_pptx_uri?: CurrentPptxUri;
    current_ast?: CurrentAst;
    slide_manifest?: SlideManifest;
    last_diagnostics?: LastDiagnostics;
    pending_previews?: PendingPreviews;
    visual_defects?: VisualDefects;
    best_revision?: BestRevision | null;
    last_static_score?: LastStaticScore;
    last_composite_score?: LastCompositeScore;
    dirty_slide_ids?: DirtySlideIds;
    slide_patch_history?: SlidePatchHistory;
    pending_l1_instructions?: PendingL1Instructions;
    retries?: RetryCounters;
    budget?: BudgetConfig;
    used_tokens?: UsedTokens;
    degradation_flags?: DegradationFlags;
    [k: string]: unknown;
}
export interface VisualDefects {
    [k: string]: string[];
}
export interface BestRevision {
    revision: Revision;
    pptx_uri: PptxUri;
    harness_score: HarnessScore;
    remaining_warnings?: RemainingWarnings;
    diagnostics_snapshot?: DiagnosticsSnapshot;
    [k: string]: unknown;
}
export interface SlidePatchHistory {
    [k: string]: SlidePatchHistory1;
}
export interface SlidePatchHistory1 {
    patch_count?: PatchCount;
    seen_hashes?: SeenHashes;
    last_defect_count?: LastDefectCount;
    l1_downgraded?: L1Downgraded;
    [k: string]: unknown;
}
export interface PendingL1Instructions {
    [k: string]: string;
}
export interface RetryCounters {
    research?: Research;
    static_patch?: StaticPatch;
    visual_patch?: VisualPatch;
    total_patch_calls?: TotalPatchCalls;
    infra_transient?: InfraTransient;
    revision_conflict?: RevisionConflict;
    [k: string]: unknown;
}
export interface BudgetConfig {
    max_wall_sec?: MaxWallSec;
    max_tokens?: MaxTokens;
    max_research_retries?: MaxResearchRetries;
    max_static_patch_rounds?: MaxStaticPatchRounds;
    max_visual_patch_rounds?: MaxVisualPatchRounds;
    max_slide_patches?: MaxSlidePatches;
    max_total_patch_calls?: MaxTotalPatchCalls;
    min_score_gain_per_round?: MinScoreGainPerRound;
    [k: string]: unknown;
}

}
export namespace DeliveryResult {
export type JobId = string;
export type JobState =
    | "INIT_TRIAGE"
    | "RESEARCHING"
    | "GATE_RESEARCH"
    | "PLANNING_AST"
    | "COMPILING"
    | "GATE_STATIC"
    | "PATCHING_STATIC"
    | "RENDERING_PREVIEW"
    | "VISUAL_REVIEW"
    | "PATCHING_VISUAL"
    | "DELIVERED"
    | "DELIVERED_DEGRADED"
    | "FAILED_SAFE";
export type PptxUri = string | null;
export type Revision = number | null;
export type HarnessScore = number | null;
export type DegradationFlags = string[];
export type ResidualWarnings = {
    [k: string]: unknown;
}[];
export type FallbackMarkdown = string | null;

export interface DeliveryResult {
    job_id: JobId;
    status: JobState;
    pptx_uri?: PptxUri;
    revision?: Revision;
    harness_score?: HarnessScore;
    degradation_flags?: DegradationFlags;
    residual_warnings?: ResidualWarnings;
    fallback_markdown?: FallbackMarkdown;
    [k: string]: unknown;
}

}
export namespace JobStateEnum {
export type JobState =
    | "INIT_TRIAGE"
    | "RESEARCHING"
    | "GATE_RESEARCH"
    | "PLANNING_AST"
    | "COMPILING"
    | "GATE_STATIC"
    | "PATCHING_STATIC"
    | "RENDERING_PREVIEW"
    | "VISUAL_REVIEW"
    | "PATCHING_VISUAL"
    | "DELIVERED"
    | "DELIVERED_DEGRADED"
    | "FAILED_SAFE";

}
export namespace LockedSource {
export type RefId = string;
export type Label = string;
export type Url = string;
export type Snippet = string;

export interface LockedSource {
    ref_id: RefId;
    label: Label;
    url: Url;
    snippet: Snippet;
    [k: string]: unknown;
}

}
export namespace PatchOperation {
export type Model = ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp;
export type Op = "replace_slide";
export type SlideId = string;
export type SlideId1 = string;
export type Layout = string;
export type Kicker = string;
export type Title = string;
export type Takeaway = string;
export type Citations = {
    [k: string]: unknown;
}[];
export type SpeakerNotes = string;
export type Op1 = "insert_after";
export type TargetSlideId = string;
export type Op2 = "delete_slide";
export type SlideId2 = string;
export type Op3 = "reorder_slides";
export type SlideIds = string[];

export interface ReplaceSlideOp {
    op: Op;
    slide_id: SlideId;
    slide: SlideNode;
}
export interface SlideNode {
    slide_id: SlideId1;
    layout: Layout;
    kicker?: Kicker;
    title?: Title;
    takeaway?: Takeaway;
    body?: Body;
    citations?: Citations;
    speaker_notes?: SpeakerNotes;
    [k: string]: unknown;
}
export interface Body {
    [k: string]: unknown;
}
export interface InsertAfterOp {
    op: Op1;
    target_slide_id: TargetSlideId;
    slide: SlideNode;
}
export interface DeleteSlideOp {
    op: Op2;
    slide_id: SlideId2;
}
export interface ReorderSlidesOp {
    op: Op3;
    slide_ids: SlideIds;
}

}
export namespace PatchOperationList {
export type Op = "replace_slide";
export type SlideId = string;
export type SlideId1 = string;
export type Layout = string;
export type Kicker = string;
export type Title = string;
export type Takeaway = string;
export type Citations = {
    [k: string]: unknown;
}[];
export type SpeakerNotes = string;
export type Op1 = "insert_after";
export type TargetSlideId = string;
export type Op2 = "delete_slide";
export type SlideId2 = string;
export type Op3 = "reorder_slides";
export type SlideIds = string[];
export type Model = (ReplaceSlideOp | InsertAfterOp | DeleteSlideOp | ReorderSlidesOp)[];

export interface ReplaceSlideOp {
    op: Op;
    slide_id: SlideId;
    slide: SlideNode;
}
export interface SlideNode {
    slide_id: SlideId1;
    layout: Layout;
    kicker?: Kicker;
    title?: Title;
    takeaway?: Takeaway;
    body?: Body;
    citations?: Citations;
    speaker_notes?: SpeakerNotes;
    [k: string]: unknown;
}
export interface Body {
    [k: string]: unknown;
}
export interface InsertAfterOp {
    op: Op1;
    target_slide_id: TargetSlideId;
    slide: SlideNode;
}
export interface DeleteSlideOp {
    op: Op2;
    slide_id: SlideId2;
}
export interface ReorderSlidesOp {
    op: Op3;
    slide_ids: SlideIds;
}

}
export namespace RawSearchHit {
export type Title = string;
export type Authors = string;
export type Year = number | null;
export type Venue = string;
export type Url = string;
export type Snippet = string;
export type ArxivId = string | null;

export interface RawSearchHit {
    title: Title;
    authors?: Authors;
    year?: Year;
    venue?: Venue;
    url: Url;
    snippet: Snippet;
    arxiv_id?: ArxivId;
    [k: string]: unknown;
}

}
export namespace ResearchGateResult {
export type Passed = boolean;
export type CitationCount = number;
export type GapQueries = string[];

export interface ResearchGateResult {
    passed: Passed;
    citation_count: CitationCount;
    gap_queries?: GapQueries;
    [k: string]: unknown;
}

}
export namespace RetryCounters {
export type Research = number;
export type StaticPatch = number;
export type VisualPatch = number;
export type TotalPatchCalls = number;
export type InfraTransient = number;
export type RevisionConflict = number;

export interface RetryCounters {
    research?: Research;
    static_patch?: StaticPatch;
    visual_patch?: VisualPatch;
    total_patch_calls?: TotalPatchCalls;
    infra_transient?: InfraTransient;
    revision_conflict?: RevisionConflict;
    [k: string]: unknown;
}

}
export namespace SlideNode {
export type SlideId = string;
export type Layout = string;
export type Kicker = string;
export type Title = string;
export type Takeaway = string;
export type Citations = {
    [k: string]: unknown;
}[];
export type SpeakerNotes = string;

export interface SlideNode {
    slide_id: SlideId;
    layout: Layout;
    kicker?: Kicker;
    title?: Title;
    takeaway?: Takeaway;
    body?: Body;
    citations?: Citations;
    speaker_notes?: SpeakerNotes;
    [k: string]: unknown;
}
export interface Body {
    [k: string]: unknown;
}

}
export namespace SlidePatchHistory {
export type PatchCount = number;
export type SeenHashes = string[];
export type LastDefectCount = number;
export type L1Downgraded = boolean;

export interface SlidePatchHistory {
    patch_count?: PatchCount;
    seen_hashes?: SeenHashes;
    last_defect_count?: LastDefectCount;
    l1_downgraded?: L1Downgraded;
    [k: string]: unknown;
}

}
export namespace StaticGateResult {
export type Passed = boolean;
export type StaticScore = number;
export type BlockingSlideIds = string[];
export type ErrorCount = number;
export type WarningCount = number;

export interface StaticGateResult {
    passed: Passed;
    static_score: StaticScore;
    blocking_slide_ids?: BlockingSlideIds;
    error_count?: ErrorCount;
    warning_count?: WarningCount;
    [k: string]: unknown;
}

}
export namespace VisualGateResult {
export type Passed = boolean;
export type VisualScore = number;

export interface VisualGateResult {
    passed: Passed;
    visual_score: VisualScore;
    failed_slide_defects?: FailedSlideDefects;
    [k: string]: unknown;
}
export interface FailedSlideDefects {
    [k: string]: string[];
}

}
export namespace VlmSlideAssessment {
export type SlideId = string;
export type CriticalDefects = ("text_truncated" | "element_occluded" | "unreadable_contrast")[];
/**
 * @maxItems 3
 */
export type ActionableFixes = [] | [string] | [string, string] | [string, string, string];
export type Readability = number;
export type Hierarchy = number;
export type Alignment = number;
export type DensityBalance = number;

export interface VlmSlideAssessment {
    slide_id: SlideId;
    critical_defects?: CriticalDefects;
    actionable_fixes?: ActionableFixes;
    readability: Readability;
    hierarchy: Hierarchy;
    alignment: Alignment;
    density_balance: DensityBalance;
}

}
