# Curation: `llvmorg-22.1.0` → `llvmorg-23.1.0`

Drafts are executed against a clean LLVM checkout with assertions enabled:
the recorded test payload is installed at `base_commit` and at
`hints.fix_commit`, the family's tools are rebuilt, and the recorded tests
are run with `llvm-lit`. A draft is promoted only when lit reports FAIL at
`base_commit` and PASS at the fix, `base_commit` is the fix's first parent,
and its failure fits the family's bug types. Promoted records keep their
draft content except `verified`, the observed `bug_type`, and any stale test
file named in the reason. Every draft in this window has been executed; drafts
kept under `drafts/` failed one of these checks or fall outside the family's
bug types, for the reason given.

Middle-end cases are limited to crashes and miscompilations, matching the
existing corpus; missed optimizations, hangs, and performance regressions stay
out. When one fix commit closes several issues, one case is kept.

| Family | Draft | Decision | Bug type | Reason |
| --- | --- | --- | --- | --- |
| bolt | `192084.json` | promoted | correctness | reproduced |
| bolt | `198181.json` | kept as draft | — | real bug, but the test is a nondeterministic runtime startup race: about 4 crashes in 4,000 base runs, so one lit run cannot gate the case |
| bolt | `198455.json` | promoted | correctness | reproduced |
| bolt | `201371.json` | promoted | correctness | reproduced; AArch64/instrument-no-fini.s needs an AArch64 host and was UNSUPPORTED in both phases; the x86 tests gate the case |
| bolt | `201701.json` | promoted | correctness | reproduced |
| clang-tidy | `105508.json` | promoted | diagnostic | reproduced |
| clang-tidy | `124794.json` | promoted | diagnostic | reproduced |
| clang-tidy | `127658.json` | promoted | diagnostic | reproduced |
| clang-tidy | `132419.json` | kept as draft | — | feature request: base fails only on the RUN line that sets the new AllowImplicitMove option; the reported false positive is not tested |
| clang-tidy | `135249.json` | kept as draft | — | duplicate of 54276 (same fix commit b7c056a31cf8) |
| clang-tidy | `136105.json` | promoted | diagnostic | reproduced |
| clang-tidy | `141394.json` | promoted | diagnostic | reproduced |
| clang-tidy | `145415.json` | promoted | diagnostic | reproduced |
| clang-tidy | `145628-c800afd65e12.json` | kept as draft | — | this fix was reverted and relanded later; 145628 covers the same issue and test |
| clang-tidy | `145628.json` | promoted | diagnostic | reproduced |
| clang-tidy | `149152.json` | promoted | diagnostic | reproduced |
| clang-tidy | `150446.json` | promoted | diagnostic | reproduced |
| clang-tidy | `152024.json` | kept as draft | — | the fix adds an IgnoreMacros option for a false positive, but base_commit fails through an unrelated SourceManager assertion on macro initializers |
| clang-tidy | `154957.json` | kept as draft | — | base does not fail as recorded: the base failure depends on a .clang-tidy file above the build directory, not on the test itself |
| clang-tidy | `155416.json` | promoted | diagnostic | reproduced |
| clang-tidy | `156412.json` | promoted | diagnostic | reproduced |
| clang-tidy | `159518.json` | promoted | diagnostic | reproduced |
| clang-tidy | `160033.json` | promoted | diagnostic | reproduced |
| clang-tidy | `162287.json` | promoted | diagnostic | reproduced |
| clang-tidy | `162619.json` | promoted | diagnostic | reproduced |
| clang-tidy | `163425.json` | promoted | diagnostic | reproduced |
| clang-tidy | `163913.json` | promoted | diagnostic | reproduced |
| clang-tidy | `168360.json` | promoted | diagnostic | reproduced |
| clang-tidy | `171626.json` | promoted | diagnostic | reproduced |
| clang-tidy | `171842.json` | promoted | diagnostic | reproduced |
| clang-tidy | `176873.json` | promoted | diagnostic | reproduced |
| clang-tidy | `176889.json` | kept as draft | — | feature request: the fix adds a new opt-in option, so base_commit fails only because the option does not exist |
| clang-tidy | `177354.json` | promoted | diagnostic | reproduced |
| clang-tidy | `178102.json` | promoted | diagnostic | reproduced |
| clang-tidy | `178731.json` | kept as draft | — | feature request: the fix adds a new check, so base_commit has no bug to reproduce |
| clang-tidy | `180362.json` | promoted | diagnostic | reproduced |
| clang-tidy | `182012.json` | promoted | diagnostic | reproduced |
| clang-tidy | `182132.json` | promoted | diagnostic | reproduced |
| clang-tidy | `183752.json` | promoted | diagnostic | reproduced |
| clang-tidy | `184081.json` | promoted | diagnostic | reproduced |
| clang-tidy | `184083.json` | promoted | diagnostic | reproduced |
| clang-tidy | `184330.json` | promoted | diagnostic | reproduced |
| clang-tidy | `184781.json` | promoted | diagnostic | reproduced |
| clang-tidy | `184930.json` | kept as draft | — | feature request: extends readability-else-after-return to a new rewrite, not a wrong diagnostic |
| clang-tidy | `185007.json` | kept as draft | — | base does not fail: the fix only removes an extra note, which the test's CHECK-MESSAGES lines ignore |
| clang-tidy | `185593.json` | promoted | diagnostic | reproduced |
| clang-tidy | `185741.json` | promoted | diagnostic | reproduced |
| clang-tidy | `186059.json` | promoted | diagnostic | reproduced |
| clang-tidy | `186362.json` | promoted | diagnostic | reproduced |
| clang-tidy | `186749.json` | promoted | diagnostic | reproduced |
| clang-tidy | `187009.json` | promoted | diagnostic | reproduced |
| clang-tidy | `187716.json` | promoted | diagnostic | reproduced |
| clang-tidy | `187884.json` | promoted | diagnostic | reproduced |
| clang-tidy | `188730.json` | promoted | diagnostic | reproduced |
| clang-tidy | `189217.json` | promoted | diagnostic | reproduced |
| clang-tidy | `189755.json` | promoted | diagnostic | reproduced |
| clang-tidy | `191337.json` | promoted | diagnostic | reproduced |
| clang-tidy | `192436.json` | promoted | diagnostic | reproduced |
| clang-tidy | `192510.json` | promoted | diagnostic | reproduced |
| clang-tidy | `194694.json` | promoted | diagnostic | reproduced |
| clang-tidy | `195604.json` | promoted | diagnostic | reproduced |
| clang-tidy | `195844.json` | promoted | diagnostic | reproduced |
| clang-tidy | `196615.json` | promoted | diagnostic | reproduced |
| clang-tidy | `197261.json` | promoted | diagnostic | reproduced |
| clang-tidy | `198150.json` | promoted | diagnostic | reproduced |
| clang-tidy | `198494.json` | promoted | diagnostic | reproduced |
| clang-tidy | `198711.json` | promoted | diagnostic | reproduced |
| clang-tidy | `199197.json` | promoted | diagnostic | reproduced |
| clang-tidy | `201110.json` | promoted | diagnostic | reproduced |
| clang-tidy | `201115.json` | promoted | diagnostic | reproduced |
| clang-tidy | `202030.json` | kept as draft | — | feature request: adds a new modernize-use-override option, not a wrong diagnostic |
| clang-tidy | `202077.json` | promoted | diagnostic | reproduced |
| clang-tidy | `202312.json` | kept as draft | — | base_does_not_fail: base statuses: {'clang-tidy/checkers/readability/delete-null-pointer.cpp': 'PASS'} |
| clang-tidy | `202478.json` | promoted | diagnostic | reproduced |
| clang-tidy | `203856.json` | promoted | diagnostic | reproduced |
| clang-tidy | `204790.json` | promoted | diagnostic | reproduced |
| clang-tidy | `208474.json` | promoted | diagnostic | reproduced; the fix also adds an IgnoreMacros option, but the test checks the changed default behavior |
| clang-tidy | `208708.json` | promoted | diagnostic | reproduced |
| clang-tidy | `209112.json` | promoted | diagnostic | reproduced |
| clang-tidy | `209139.json` | kept as draft | — | feature request: the fix adds a new check, so base_commit has no bug to reproduce |
| clang-tidy | `209373.json` | promoted | diagnostic | reproduced |
| clang-tidy | `213891.json` | promoted | diagnostic | reproduced |
| clang-tidy | `213981.json` | promoted | diagnostic | reproduced |
| clang-tidy | `214086.json` | promoted | diagnostic | reproduced |
| clang-tidy | `214087.json` | kept as draft | — | duplicate of 214086 (same fix commit 6e294bcca832) |
| clang-tidy | `214291.json` | promoted | diagnostic | reproduced |
| clang-tidy | `215328.json` | promoted | diagnostic | reproduced |
| clang-tidy | `215732.json` | promoted | diagnostic | reproduced |
| clang-tidy | `217457.json` | promoted | diagnostic | reproduced |
| clang-tidy | `217649.json` | promoted | diagnostic | reproduced |
| clang-tidy | `217711.json` | promoted | diagnostic | reproduced |
| clang-tidy | `52790.json` | kept as draft | — | duplicate of 53777 (same fix commit 4f265ce6730f) |
| clang-tidy | `53777.json` | promoted | diagnostic | reproduced |
| clang-tidy | `54276.json` | promoted | diagnostic | reproduced |
| clang-tidy | `57258.json` | promoted | diagnostic | reproduced |
| clang-tidy | `60163.json` | promoted | diagnostic | reproduced |
| clang-tidy | `60789.json` | kept as draft | — | part of the base failure comes from options the fix adds; needs curator review before it can gate the case |
| clang-tidy | `62106.json` | promoted | diagnostic | reproduced |
| clang-tidy | `62206.json` | promoted | diagnostic | reproduced |
| clang-tidy | `63202.json` | promoted | diagnostic | reproduced |
| clang-tidy | `64825.json` | promoted | diagnostic | reproduced |
| clang-tidy | `85757.json` | promoted | diagnostic | reproduced |
| clang-tidy | `97012.json` | promoted | diagnostic | reproduced |
| csa | `137157.json` | promoted | diagnostic | reproduced |
| csa | `173113.json` | promoted | diagnostic | reproduced |
| csa | `182659.json` | promoted | crash | reproduced |
| csa | `183344.json` | promoted | crash | reproduced |
| csa | `184178.json` | kept as draft | — | base does not fail: the cc1 -verify run already hides system-header warnings, and the issue concerns clang-tidy |
| csa | `187925.json` | promoted | crash | reproduced |
| csa | `190457.json` | kept as draft | — | base does not fail: the RUN lines enable alpha.unix.cstring bounds checking, which stops the path before the reported crash |
| csa | `199271.json` | promoted | diagnostic | reproduced |
| csa | `203260.json` | promoted | diagnostic | reproduced |
| csa | `205037.json` | promoted | crash | reproduced after dropping a stale test; z3-logicalexpr-eval.c fails at both commits on a stale -analyzer-constraints=z3 value that upstream renamed in 6c632847812c; z3-unarysymexpr.c crashes at base and passes at the fix |
| csa | `206798.json` | promoted | diagnostic | reproduced |
| csa | `208107.json` | promoted | diagnostic | reproduced |
| csa | `209436.json` | promoted | crash | reproduced |
| csa | `209905.json` | promoted | diagnostic | reproduced |
| csa | `210183.json` | promoted | crash | reproduced |
| csa | `46089.json` | promoted | diagnostic | reproduced |
| middle | `114029.json` | promoted | crash | reproduced |
| middle | `114772.json` | kept as draft | — | duplicate of 63142 (same fix commit aa89092c0219) |
| middle | `115890.json` | promoted | miscompilation | reproduced |
| middle | `122412.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `125126.json` | kept as draft | — | feature request: the fix adds a new DirectX intrinsic, so base_commit fails only because the IR does not parse |
| middle | `128062-bd5f9384d831.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `128062.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `128152.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `132908.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `138650.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `143235.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `143649.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `146131.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `148851.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `149651.json` | kept as draft | — | base does not fail: the fix deletes a cost-model assertion and its only test change drops a flag, so no recorded test reproduces the crash |
| middle | `153949.json` | kept as draft | — | duplicate of 143235 (same fix commit 80603c667222) |
| middle | `156670.json` | promoted | crash | reproduced |
| middle | `159368.json` | promoted | crash | reproduced |
| middle | `159565.json` | promoted | miscompilation | reproduced |
| middle | `163110.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `163954.json` | promoted | crash | reproduced |
| middle | `165306.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `165813.json` | kept as draft | — | performance regression in x86 AVX2 shuffle codegen |
| middle | `167059.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `167190.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `167733.json` | promoted | crash | reproduced |
| middle | `168688.json` | kept as draft | — | missed optimization: folding assumes into operand bundles is off by default |
| middle | `173148.json` | kept as draft | — | hang report: outside the crash/miscompilation taxonomy |
| middle | `173260.json` | kept as draft | — | feature request: extends EVL mask optimization to more recipes |
| middle | `173706.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `174933.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `177185.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `178616.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `178805.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `179626.json` | promoted | crash | reproduced |
| middle | `180180.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `180338.json` | promoted | miscompilation | reproduced |
| middle | `180492.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `181195.json` | kept as draft | — | duplicate of 179626 (same fix commit 2ce48b2691a4) |
| middle | `182152.json` | promoted | crash | reproduced |
| middle | `182306-a0090c91e0e1.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `182306.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `182324.json` | kept as draft | — | feature request: adds constant folding for llvm.experimental.cttz.elts |
| middle | `182584.json` | kept as draft | — | duplicate of 143235 (same fix commit 80603c667222) |
| middle | `182646.json` | kept as draft | — | base does not fail: the fix deletes a cost-model assertion and its only test change drops a flag, so no recorded test reproduces the crash |
| middle | `183739.json` | kept as draft | — | base does not fail: the fix deletes a cost-model assertion and its only test change drops a flag, so no recorded test reproduces the crash |
| middle | `183994.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `184055.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `184088.json` | promoted | miscompilation | reproduced |
| middle | `184313.json` | kept as draft | — | performance regression in SLP vectorization on RISC-V |
| middle | `184317.json` | promoted | crash | reproduced |
| middle | `184372.json` | promoted | crash | reproduced |
| middle | `185153.json` | promoted | crash | reproduced |
| middle | `185155.json` | promoted | crash | reproduced |
| middle | `185159.json` | promoted | miscompilation | reproduced |
| middle | `185186.json` | promoted | miscompilation | reproduced |
| middle | `185188.json` | promoted | crash | reproduced |
| middle | `185236.json` | promoted | crash | reproduced |
| middle | `185244.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `185271.json` | promoted | miscompilation | reproduced |
| middle | `185274.json` | kept as draft | — | duplicate of 185155 (same fix commit 1e28b7ef9c74) |
| middle | `185277.json` | promoted | crash | reproduced |
| middle | `185362.json` | promoted | crash | reproduced |
| middle | `185561.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `185682.json` | promoted | crash | reproduced |
| middle | `185698.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `185860.json` | promoted | miscompilation | reproduced |
| middle | `186005.json` | kept as draft | — | crash report, but the test does not crash at base_commit |
| middle | `186327.json` | promoted | miscompilation | reproduced |
| middle | `186334.json` | promoted | crash | reproduced |
| middle | `186471.json` | promoted | crash | reproduced |
| middle | `186554.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `186558.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `186746.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `186846.json` | promoted | crash | reproduced |
| middle | `186922.json` | promoted | miscompilation | reproduced |
| middle | `186926-72d4ce9889a0.json` | kept as draft | — | the tests check the !inline_history metadata and debug text that the fix introduces, so they never exercise the exponential inlining |
| middle | `186926-82505fbfc870.json` | kept as draft | — | the tests check the !inline_history metadata and debug text that the fix introduces, so they never exercise the exponential inlining |
| middle | `186926.json` | kept as draft | — | the tests check the !inline_history metadata and debug text that the fix introduces, so they never exercise the exponential inlining |
| middle | `186952.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `187088.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `187270.json` | kept as draft | — | missed optimization: LSR builds an unneeded induction increment chain |
| middle | `187381.json` | kept as draft | — | hang report: outside the crash/miscompilation taxonomy |
| middle | `187523.json` | kept as draft | — | base does not fail: the fix deletes a cost-model assertion and its only test change drops a flag, so no recorded test reproduces the crash |
| middle | `187584.json` | promoted | crash | reproduced |
| middle | `187648.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `187928.json` | promoted | crash | reproduced |
| middle | `188035.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `188230.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `188470.json` | kept as draft | — | missed optimization: inefficient code for virtual constant propagation |
| middle | `189553.json` | kept as draft | — | missed optimization: extra vsetvli instructions around vp.merge |
| middle | `189729.json` | promoted | miscompilation | reproduced |
| middle | `190187.json` | promoted | miscompilation | reproduced |
| middle | `190324.json` | kept as draft | — | base_does_not_fail: base statuses: {'Transforms/InstCombine/gep-canonicalize-index-constfold.ll': 'PASS'} |
| middle | `190503.json` | kept as draft | — | performance regression: blocked double-to-float narrowing |
| middle | `190585.json` | promoted | crash | reproduced |
| middle | `190901.json` | promoted | crash | reproduced |
| middle | `190994.json` | kept as draft | — | switch tables ignore comdat, a linkage bug outside the crash/miscompilation taxonomy; needs curator triage |
| middle | `191157.json` | promoted | crash | reproduced |
| middle | `191171.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `191175.json` | promoted | crash | reproduced |
| middle | `191238.json` | promoted | miscompilation | reproduced |
| middle | `191292.json` | promoted | miscompilation | reproduced |
| middle | `191338.json` | promoted | miscompilation | reproduced |
| middle | `191382.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `191714.json` | promoted | crash | reproduced |
| middle | `191978.json` | promoted | crash | reproduced |
| middle | `191979.json` | kept as draft | — | build failure: upstream main did not build opt at either commit because of an unrelated MergeFunctions change |
| middle | `191985.json` | promoted | crash | reproduced |
| middle | `192012.json` | promoted | crash | reproduced |
| middle | `192017.json` | promoted | crash | reproduced |
| middle | `192094.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `192126.json` | kept as draft | — | crash report, but the test does not crash at base_commit |
| middle | `192849.json` | kept as draft | — | missed optimization: an InstCombine fold blocks SLP vectorization |
| middle | `192963.json` | promoted | crash | reproduced |
| middle | `193040.json` | promoted | crash | reproduced |
| middle | `193164.json` | promoted | crash | reproduced |
| middle | `193275.json` | promoted | crash | reproduced |
| middle | `193315.json` | promoted | crash | reproduced |
| middle | `193513.json` | promoted | crash | reproduced |
| middle | `193733.json` | kept as draft | — | hang report: outside the crash/miscompilation taxonomy |
| middle | `193746.json` | kept as draft | — | base does not fail: the test runs the default profitability model, so base_commit never reaches the asserting transform |
| middle | `193919.json` | promoted | crash | reproduced |
| middle | `194000-6fd4b82f8985.json` | promoted | crash | reproduced |
| middle | `194000.json` | promoted | crash | reproduced |
| middle | `194007.json` | kept as draft | — | missed optimization: a fold without a one-use check adds instructions |
| middle | `194185.json` | promoted | crash | reproduced |
| middle | `194191.json` | promoted | miscompilation | reproduced |
| middle | `194207.json` | kept as draft | — | missed optimization: popcount early exit is not reverted |
| middle | `194303.json` | promoted | crash | reproduced |
| middle | `194315.json` | promoted | crash | reproduced |
| middle | `194328.json` | promoted | crash | reproduced |
| middle | `194355.json` | promoted | crash | reproduced |
| middle | `194487.json` | promoted | crash | reproduced |
| middle | `194564.json` | promoted | crash | reproduced |
| middle | `194590.json` | promoted | crash | reproduced |
| middle | `194617-a2942d472aac.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `194617.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `194618.json` | promoted | crash | reproduced |
| middle | `194940.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `195088.json` | promoted | miscompilation | reproduced |
| middle | `195425.json` | promoted | crash | reproduced |
| middle | `195513.json` | promoted | miscompilation | reproduced |
| middle | `195607.json` | promoted | crash | reproduced |
| middle | `196015.json` | promoted | crash | reproduced |
| middle | `196233.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `196242.json` | promoted | crash | reproduced |
| middle | `196281.json` | promoted | crash | reproduced |
| middle | `196709.json` | kept as draft | — | duplicate of 197910 (same fix commit 2da84a8307e4) |
| middle | `196787.json` | promoted | miscompilation | reproduced |
| middle | `196914.json` | promoted | crash | reproduced |
| middle | `196935.json` | kept as draft | — | missed optimization: SCEV fails to prove a true predicate |
| middle | `196954.json` | promoted | crash | reproduced |
| middle | `197132.json` | promoted | crash | reproduced |
| middle | `197701.json` | promoted | crash | reproduced |
| middle | `197725.json` | promoted | miscompilation | reproduced |
| middle | `197765-8156fcedc45e.json` | promoted | miscompilation | reproduced |
| middle | `197765.json` | promoted | miscompilation | reproduced |
| middle | `197910.json` | promoted | crash | reproduced |
| middle | `197919.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `198040.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `198076.json` | promoted | crash | reproduced |
| middle | `198179.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `198195.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `198364.json` | promoted | crash | reproduced |
| middle | `199021.json` | promoted | crash | reproduced |
| middle | `199267.json` | kept as draft | — | performance regression in SLP vectorization |
| middle | `199406-3f561eab147a.json` | promoted | crash | reproduced |
| middle | `199406.json` | promoted | crash | reproduced |
| middle | `199418.json` | promoted | crash | reproduced |
| middle | `199506.json` | promoted | crash | reproduced |
| middle | `199509.json` | kept as draft | — | build failure: the fix commit does not compile upstream; the build fix 9def57af57cc lands two commits later |
| middle | `199548.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `199640.json` | kept as draft | — | the reported APInt assertion never fires; the tests fail only on the fix's new output |
| middle | `199662.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `199702.json` | kept as draft | — | fix is a revert that restores expected output; the base failure is a CHECK mismatch, not the reported assertion |
| middle | `199715.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `199782.json` | promoted | miscompilation | reproduced |
| middle | `199896.json` | kept as draft | — | the reported bug is a RISC-V backend crash, but the test runs only vector-combine and fails because a moved fold is missing at base |
| middle | `200511.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `200519.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `200538.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `200654.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `200742.json` | promoted | crash | reproduced |
| middle | `200766.json` | promoted | miscompilation | reproduced |
| middle | `200796.json` | promoted | miscompilation | reproduced |
| middle | `200811.json` | kept as draft | — | crash report, but the test does not crash at base_commit |
| middle | `200831.json` | promoted | crash | reproduced |
| middle | `200858.json` | promoted | crash | reproduced |
| middle | `200913.json` | promoted | miscompilation | reproduced |
| middle | `200987.json` | promoted | crash | reproduced |
| middle | `201020.json` | kept as draft | — | duplicate of 200742 (same fix commit bbc8fcb0e850) |
| middle | `201065.json` | promoted | miscompilation | reproduced |
| middle | `201181.json` | kept as draft | — | hang report: only the RUN line using an option the fix adds fails at base |
| middle | `201273.json` | kept as draft | — | hang report: outside the crash/miscompilation taxonomy |
| middle | `201534-96a53b1c5356.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `201534-d4c6c8623e9b.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `201534.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `201559.json` | promoted | miscompilation | reproduced |
| middle | `201571.json` | promoted | crash | reproduced |
| middle | `201582.json` | promoted | crash | reproduced |
| middle | `201756.json` | kept as draft | — | missed optimization: requests a new bitreverse/bswap fold |
| middle | `201760.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `201855.json` | promoted | crash | reproduced |
| middle | `201901.json` | kept as draft | — | the reported crash is in the DirectX backend; the opt-level tests fail only on CHECK lines, so they do not show the crash |
| middle | `202003-dee1687bdba7.json` | promoted | crash | reproduced |
| middle | `202003.json` | promoted | crash | reproduced |
| middle | `202027.json` | promoted | crash | reproduced |
| middle | `202028.json` | promoted | miscompilation | reproduced |
| middle | `202043.json` | promoted | crash | reproduced |
| middle | `202089.json` | promoted | miscompilation | reproduced |
| middle | `202220.json` | promoted | miscompilation | reproduced |
| middle | `202383.json` | promoted | miscompilation | reproduced |
| middle | `202463.json` | promoted | crash | reproduced |
| middle | `202576.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `203027.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `203104.json` | promoted | miscompilation | reproduced |
| middle | `203193.json` | promoted | crash | reproduced |
| middle | `203195.json` | promoted | crash | reproduced |
| middle | `203375.json` | promoted | crash | reproduced |
| middle | `203466.json` | promoted | crash | reproduced |
| middle | `203519.json` | promoted | crash | reproduced |
| middle | `203664.json` | promoted | crash | reproduced |
| middle | `203756.json` | kept as draft | — | feature request: adds masked load/store support to SLP |
| middle | `203868.json` | kept as draft | — | duplicate of 197725 (same fix commit 705aa2a864d1) |
| middle | `203887.json` | promoted | crash | reproduced |
| middle | `203921.json` | promoted | miscompilation | reproduced |
| middle | `204011.json` | kept as draft | — | unclear whether this is wrong code or an SLP costing problem; needs curator triage |
| middle | `204065.json` | promoted | crash | reproduced |
| middle | `204066.json` | promoted | crash | reproduced |
| middle | `204136.json` | kept as draft | — | feature request: adds known-bits support for pext and pdep |
| middle | `204522.json` | promoted | crash | reproduced |
| middle | `204537.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `204799.json` | promoted | crash | reproduced |
| middle | `204814.json` | kept as draft | — | base asserts in SLP reduction-cost code, not with the issue's reported assertion; needs curator triage |
| middle | `205028.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `205252.json` | promoted | miscompilation | reproduced |
| middle | `205282.json` | kept as draft | — | missed optimization: ConstraintElimination fails to derive a disequality |
| middle | `205305.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `205327.json` | promoted | crash | reproduced |
| middle | `205378.json` | promoted | crash | reproduced |
| middle | `205614.json` | kept as draft | — | base_does_not_fail: base statuses: {'Transforms/SLPVectorizer/X86/reduction-copyable-reused-scalars.ll': 'PASS'} |
| middle | `205707-95b1b6d95b0b.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `205707.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `205769.json` | promoted | crash | reproduced |
| middle | `205886.json` | promoted | crash | reproduced |
| middle | `206007-e64a71f09b01.json` | promoted | crash | reproduced |
| middle | `206007.json` | promoted | crash | reproduced |
| middle | `206272.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `206474.json` | promoted | miscompilation | reproduced |
| middle | `206476.json` | promoted | miscompilation | reproduced |
| middle | `207171.json` | kept as draft | — | feature request: relaxes VPlan stride-analysis constraints |
| middle | `207188.json` | promoted | crash | reproduced |
| middle | `207571.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `207572-3f928aec54e2.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `207572.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `207619.json` | promoted | miscompilation | reproduced |
| middle | `207744.json` | promoted | miscompilation | reproduced |
| middle | `207880.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `207990.json` | promoted | miscompilation | reproduced |
| middle | `208092.json` | promoted | miscompilation | reproduced |
| middle | `208192.json` | promoted | miscompilation | reproduced |
| middle | `208944.json` | promoted | miscompilation | reproduced |
| middle | `209005.json` | promoted | crash | reproduced |
| middle | `209010.json` | promoted | miscompilation | reproduced |
| middle | `209023.json` | promoted | miscompilation | reproduced |
| middle | `209159.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `209444.json` | promoted | crash | reproduced |
| middle | `210071.json` | promoted | crash | reproduced |
| middle | `210093.json` | promoted | miscompilation | reproduced |
| middle | `210137.json` | promoted | miscompilation | reproduced |
| middle | `210177.json` | promoted | miscompilation | reproduced |
| middle | `210342.json` | promoted | crash | reproduced |
| middle | `210605.json` | promoted | miscompilation | reproduced |
| middle | `210849.json` | promoted | crash | reproduced |
| middle | `210890.json` | promoted | crash | reproduced |
| middle | `210897.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `210903.json` | promoted | miscompilation | reproduced; triaged as miscompilation |
| middle | `210948.json` | kept as draft | — | feature request: adds a new VectorCombine fold |
| middle | `211034.json` | promoted | crash | reproduced |
| middle | `211132.json` | kept as draft | — | missed optimization: outlined OpenMP device regions are not inlined |
| middle | `211521.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `212165.json` | promoted | crash | reproduced |
| middle | `212220.json` | promoted | crash | reproduced |
| middle | `212300.json` | promoted | crash | reproduced |
| middle | `212468.json` | promoted | miscompilation | reproduced |
| middle | `212472.json` | promoted | miscompilation | reproduced |
| middle | `212542.json` | promoted | crash | reproduced |
| middle | `212811.json` | promoted | crash | reproduced |
| middle | `212983.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `212993.json` | promoted | miscompilation | reproduced |
| middle | `213206.json` | promoted | miscompilation | reproduced |
| middle | `213232.json` | promoted | miscompilation | reproduced |
| middle | `213247.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `213424.json` | promoted | miscompilation | reproduced |
| middle | `213674.json` | promoted | crash | reproduced |
| middle | `213688.json` | promoted | crash | reproduced |
| middle | `213708.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `213833.json` | promoted | crash | reproduced |
| middle | `213877.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `213881.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `214163.json` | promoted | crash | reproduced |
| middle | `214181.json` | kept as draft | — | duplicate of 214163 (same fix commit f6645af15a34) |
| middle | `214555-7e0a4eedf019.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `214555.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `214565.json` | promoted | crash | reproduced |
| middle | `214675.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `214782.json` | kept as draft | — | duplicate of 114029 (same fix commit 0cee5484785e) |
| middle | `215071.json` | promoted | crash | reproduced |
| middle | `215103.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `215236.json` | promoted | crash | reproduced |
| middle | `215251.json` | kept as draft | — | duplicate of 114029 (same fix commit 0cee5484785e) |
| middle | `215453.json` | promoted | miscompilation | reproduced |
| middle | `215959.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `216058.json` | promoted | crash | reproduced |
| middle | `216071.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `216146.json` | promoted | crash | reproduced |
| middle | `216295.json` | promoted | crash | reproduced |
| middle | `216304.json` | promoted | crash | reproduced |
| middle | `216453.json` | promoted | crash | reproduced |
| middle | `216544.json` | promoted | crash | reproduced |
| middle | `216557.json` | promoted | miscompilation | reproduced |
| middle | `216566.json` | promoted | miscompilation | reproduced |
| middle | `216715.json` | kept as draft | — | performance: SLP cost-model or profitability problem, outside the crash/miscompilation taxonomy |
| middle | `217052.json` | kept as draft | — | build failure: the fix commit does not compile upstream; the build fix 2e3d50b4111f lands five commits later |
| middle | `217408.json` | promoted | crash | reproduced |
| middle | `217537.json` | promoted | miscompilation | reproduced |
| middle | `217547.json` | promoted | crash | reproduced |
| middle | `217740.json` | promoted | crash | reproduced |
| middle | `218709.json` | promoted | crash | reproduced |
| middle | `31425.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `38780.json` | kept as draft | — | feature request: investigates new SLP seed points |
| middle | `40801.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `43353-c4c30cebec28.json` | kept as draft | — | missed optimization: complex math is not kept vectorized |
| middle | `43353.json` | kept as draft | — | missed optimization: complex math is not kept vectorized |
| middle | `49175.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `50590.json` | kept as draft | — | feature request: allows sequential fadd reductions in SLP |
| middle | `52689.json` | promoted | crash | reproduced |
| middle | `54682.json` | promoted | miscompilation | reproduced |
| middle | `57638.json` | kept as draft | — | performance regression: coroutine stack frames grow too large at low optimization levels |
| middle | `58569.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `59679.json` | promoted | miscompilation | reproduced |
| middle | `60532.json` | kept as draft | — | debug-info quality bug: Reassociate drops a variable's debug value; outside the crash/miscompilation taxonomy |
| middle | `60860.json` | kept as draft | — | build failure: the fix commit does not compile upstream; the build fix 2e3d50b4111f lands five commits later |
| middle | `61272.json` | kept as draft | — | debug-info quality bug: Reassociate stops tracking a variable's debug value; outside the crash/miscompilation taxonomy |
| middle | `63142.json` | promoted | miscompilation | reproduced |
| middle | `63505.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `74368.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
| middle | `93414.json` | promoted | miscompilation | reproduced |
| middle | `94676.json` | kept as draft | — | missed optimization: outside the crash/miscompilation taxonomy |
