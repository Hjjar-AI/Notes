---
title: Predictable Data Flow - Saved Review Findings
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# Predictable Data Flow - Saved Review Findings

## Contents

- [Item 5 — Predictable data flow](#note-section-1)
- [Item 8 — Race condition](#note-section-2)
- [Item 10 — Analytics report cards duplication](#note-section-3)
- [Item 11 — Nav active section duplication](#note-section-4)
- [Item 12 — MasterExamRunner reimplements flow](#note-section-5)
- [Item 13 — StatTile duplication](#note-section-6)
- [Item 17 — Services shape](#note-section-7)
- [Item 19 — Directory structure](#note-section-8)


<a id="note-section-1"></a>

### Item 5 — Predictable data flow

Stores that expose an `error` field but lack a `clearError()` action — all stores using `standardState` / `subResourceState`:

- `frontend/src/stores/activeUserStore.js`
- `frontend/src/stores/adminDatabaseStore.js`
- `frontend/src/stores/adminSettingsStore.js`
- `frontend/src/stores/adminVerificationStatsStore.js`
- `frontend/src/stores/analyticsStore.js`
- `frontend/src/stores/authStore.js`
- `frontend/src/stores/blueprintStore.js`
- `frontend/src/stores/bookmarkStore.js`
- `frontend/src/stores/categoryStore.js`
- `frontend/src/stores/configStore.js`
- `frontend/src/stores/flagStore.js`
- `frontend/src/stores/groupStore.js`
- `frontend/src/stores/masterExamAttemptStore.js`
- `frontend/src/stores/masterExamStore.js`
- `frontend/src/stores/preferencesStore.js`
- `frontend/src/stores/questionStore.js`
- `frontend/src/stores/studyPlannerStore.js`
- `frontend/src/stores/testHistoryStore.js`
- `frontend/src/stores/testSessionStore.js`
- `frontend/src/stores/toastStore.js`
- `frontend/src/stores/userStore.js`
- `frontend/src/stores/wrongAnswerStore.js`

Views/components that mutate `store.error = null` directly:

- `frontend/src/features/admin/views/ActiveUsers.vue`
- `frontend/src/features/admin/views/Blueprints.vue`
- `frontend/src/features/admin/views/DatabaseInfo.vue`
- `frontend/src/features/admin/views/Flags.vue`
- `frontend/src/features/admin/views/GroupDetail.vue`
- `frontend/src/features/admin/views/Groups.vue`
- `frontend/src/features/admin/views/Settings.vue`
- `frontend/src/features/admin/views/Users.vue`
- `frontend/src/features/admin/views/VerificationStats.vue`
- `frontend/src/features/analytics/views/Analytics.vue`
- `frontend/src/features/auth/views/Login.vue`
- `frontend/src/features/bookmarks/views/Bookmarks.vue`
- `frontend/src/features/categories/views/Categories.vue`
- `frontend/src/features/dashboard/views/Dashboard.vue`
- `frontend/src/features/groups/views/MyGroups.vue`
- `frontend/src/features/history/views/History.vue`
- `frontend/src/features/master_exams/views/MasterExamDrafts.vue`
- `frontend/src/features/master_exams/views/MasterExamList.vue`
- `frontend/src/features/master_exams/views/MasterExamResults.vue`
- `frontend/src/features/planner/views/StudyPlanner.vue`
- `frontend/src/features/questions/views/QuestionListPage.vue` *(via `useQuestionListController.js`)*

Also relevant: `frontend/src/composables/useCrudActions.js` keeps its cache outside Pinia.

---

<a id="note-section-2"></a>

### Item 8 — Race condition

- `frontend/src/services/api/client.js`
- `frontend/src/composables/useCrudActions.js`
- `frontend/src/features/questions/composables/useQuestionListController.js`
- `frontend/src/features/questions/components/FilterBar.vue`

Potentially affected list-fetch stores: `questionStore.js`, `userStore.js`, and any other store calling a GET list endpoint.

---

<a id="note-section-3"></a>

### Item 10 — Analytics report cards duplication

- `frontend/src/features/analytics/components/AuthorFlagRateCard.vue`
- `frontend/src/features/analytics/components/CohortComparisonCard.vue`
- `frontend/src/features/analytics/components/DifficultyCalibrationCard.vue`
- `frontend/src/features/analytics/components/WeeklyRetentionCard.vue`
- `frontend/src/features/analytics/components/CategoryMasteryCard.vue`
- `frontend/src/features/analytics/components/ExamDurationCard.vue`
- `frontend/src/features/analytics/components/StreakHistoryCard.vue`
- `frontend/src/features/analytics/components/ReportAccordion.vue`
- `frontend/src/components/base/BaseEmptyState.vue` *(should be reused)*
- `frontend/src/components/base/StatTile.vue` *(should be reused)*
- `frontend/src/assets/analytics.css`

---

<a id="note-section-4"></a>

### Item 11 — Nav active section duplication

- `frontend/src/components/layout/Navbar.vue`
- `frontend/src/components/layout/MobileBottomNav.vue`

Related existing shared registry: `frontend/src/constants/adminLinks.js`.

---

<a id="note-section-5"></a>

### Item 12 — MasterExamRunner reimplements flow

- `frontend/src/features/master_exams/views/MasterExamRunner.vue`
- `frontend/src/features/test_common/composables/useTestQuestionController.js`
- `frontend/src/composables/useTestNavigation.js`

---

<a id="note-section-6"></a>

### Item 13 — StatTile duplication

- `frontend/src/features/analytics/components/CategoryMasteryCard.vue`
- `frontend/src/features/analytics/components/ExamDurationCard.vue`
- `frontend/src/features/analytics/components/StreakHistoryCard.vue`
- `frontend/src/components/base/StatTile.vue`


<a id="note-section-7"></a>

### Item 17 — Services shape

Split candidate:

- `frontend/src/services/adminService.js`

Consumers of `adminService.js`:

- `frontend/src/stores/userStore.js`
- `frontend/src/stores/adminSettingsStore.js`
- `frontend/src/stores/adminDatabaseStore.js`
- `frontend/src/stores/adminVerificationStatsStore.js`
- `frontend/src/stores/activeUserStore.js`
- `frontend/src/features/admin/FileImport.vue`
- `frontend/src/features/admin/StateImport.vue`
- `frontend/src/features/admin/TelegramImport.vue`
- `frontend/src/features/admin/components/UserOverrideEditor.vue`
- `frontend/src/features/admin/views/GroupDetail.vue`
- `frontend/src/features/master_exams/composables/useMasterExamEditor.js`

Cohesive, no split needed:

- `frontend/src/services/questionService.js`
- `frontend/src/services/masterExamService.js`

Related note:

- `frontend/src/services/analyticsService.js` *(intentionally does not redeclare `getVerificationStats`)*

---

<a id="note-section-8"></a>

### Item 19 — Directory structure

- `frontend/src/features/test_common/`
  - `ExplanationSection.vue`
  - `QuestionDisplay.vue`
  - `TestNavigation.vue`
  - `TestQuestion.vue`
  - `TestResults.vue`
  - `TestResultsPage.vue`
  - `TestSetup.vue`
  - `TestSetupPage.vue`
  - `UnifiedTestSetup.vue`
  - `composables/useTestQuestionController.js`
  - `composables/useTestSetupState.js`
  - `modes.js`
- `frontend/src/components/dashboard/StudyActivityHeatmap.vue` → should move to `features/dashboard/components/`
- `frontend/src/features/dashboard/views/Dashboard.vue`
- `frontend/src/utils/constants.js`
- `frontend/src/constants/adminLinks.js`
- `frontend/src/composables/useAnswerSubmission.js` → should move to `features/test_common/composables/`
- `frontend/src/stores/reportFactory.js`
- `frontend/src/stores/resetAllStores.js`
- `frontend/src/stores/storeHelpers.js`
- `frontend/src/stores/index.js`
