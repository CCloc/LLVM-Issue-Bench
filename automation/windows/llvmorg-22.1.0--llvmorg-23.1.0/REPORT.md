# LLVM-Issue-Bench evolution: `llvmorg-22.1.0` → `llvmorg-23.1.0`

This report is generated. Draft cases are **not benchmark members** until their tests
are shown to fail at `base_commit`, pass at `hints.fix_commit`, and pass review.

## Summary

- Draft cases ready for reproduction: **469**
- bolt: **5**
- clang-tidy: **98**
- csa: **16**
- middle: **350**

## Findings

| Family | PR | Issue | Status | Reason / draft |
| --- | ---: | ---: | --- | --- |
| clang-tidy | [#218425](https://github.com/llvm/llvm-project/pull/218425) | — | excluded | no linked fixing issue |
| clang-tidy | [#218256](https://github.com/llvm/llvm-project/pull/218256) | #214291 | ready_for_reproduction | drafts/frontend/clang-tidy/214291.json |
| clang-tidy | [#218067](https://github.com/llvm/llvm-project/pull/218067) | #217649 | ready_for_reproduction | drafts/frontend/clang-tidy/217649.json |
| clang-tidy | [#217713](https://github.com/llvm/llvm-project/pull/217713) | #217711 | ready_for_reproduction | drafts/frontend/clang-tidy/217711.json |
| clang-tidy | [#217672](https://github.com/llvm/llvm-project/pull/217672) | — | excluded | no linked fixing issue |
| clang-tidy | [#217671](https://github.com/llvm/llvm-project/pull/217671) | — | excluded | no linked fixing issue |
| clang-tidy | [#217637](https://github.com/llvm/llvm-project/pull/217637) | — | excluded | no linked fixing issue |
| clang-tidy | [#217458](https://github.com/llvm/llvm-project/pull/217458) | #217457 | ready_for_reproduction | drafts/frontend/clang-tidy/217457.json |
| clang-tidy | [#217229](https://github.com/llvm/llvm-project/pull/217229) | #213891 | ready_for_reproduction | drafts/frontend/clang-tidy/213891.json |
| clang-tidy | [#216946](https://github.com/llvm/llvm-project/pull/216946) | — | excluded | no linked fixing issue |
| clang-tidy | [#216549](https://github.com/llvm/llvm-project/pull/216549) | — | excluded | no linked fixing issue |
| clang-tidy | [#216497](https://github.com/llvm/llvm-project/pull/216497) | — | excluded | no linked fixing issue |
| clang-tidy | [#216050](https://github.com/llvm/llvm-project/pull/216050) | #216048 | excluded | no target-family production source change |
| clang-tidy | [#215980](https://github.com/llvm/llvm-project/pull/215980) | — | excluded | no linked fixing issue |
| clang-tidy | [#215934](https://github.com/llvm/llvm-project/pull/215934) | #214086 | ready_for_reproduction | drafts/frontend/clang-tidy/214086.json |
| clang-tidy | [#215934](https://github.com/llvm/llvm-project/pull/215934) | #214087 | ready_for_reproduction | drafts/frontend/clang-tidy/214087.json |
| clang-tidy | [#215775](https://github.com/llvm/llvm-project/pull/215775) | — | excluded | no linked fixing issue |
| clang-tidy | [#215734](https://github.com/llvm/llvm-project/pull/215734) | #215732 | ready_for_reproduction | drafts/frontend/clang-tidy/215732.json |
| clang-tidy | [#215724](https://github.com/llvm/llvm-project/pull/215724) | — | excluded | no linked fixing issue |
| clang-tidy | [#215352](https://github.com/llvm/llvm-project/pull/215352) | #215328 | ready_for_reproduction | drafts/frontend/clang-tidy/215328.json |
| clang-tidy | [#215285](https://github.com/llvm/llvm-project/pull/215285) | #215161 | excluded | no target-family production source change |
| clang-tidy | [#215239](https://github.com/llvm/llvm-project/pull/215239) | — | excluded | no linked fixing issue |
| clang-tidy | [#215082](https://github.com/llvm/llvm-project/pull/215082) | #214281 | excluded | no target-family production source change |
| clang-tidy | [#215063](https://github.com/llvm/llvm-project/pull/215063) | — | excluded | no linked fixing issue |
| clang-tidy | [#215055](https://github.com/llvm/llvm-project/pull/215055) | #173414 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#214704](https://github.com/llvm/llvm-project/pull/214704) | #213981 | ready_for_reproduction | drafts/frontend/clang-tidy/213981.json |
| clang-tidy | [#214697](https://github.com/llvm/llvm-project/pull/214697) | #62334 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#214693](https://github.com/llvm/llvm-project/pull/214693) | — | excluded | no linked fixing issue |
| clang-tidy | [#214661](https://github.com/llvm/llvm-project/pull/214661) | #160940 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#214426](https://github.com/llvm/llvm-project/pull/214426) | — | excluded | no linked fixing issue |
| clang-tidy | [#214421](https://github.com/llvm/llvm-project/pull/214421) | — | excluded | no linked fixing issue |
| clang-tidy | [#214418](https://github.com/llvm/llvm-project/pull/214418) | — | excluded | no linked fixing issue |
| clang-tidy | [#214412](https://github.com/llvm/llvm-project/pull/214412) | — | excluded | no linked fixing issue |
| clang-tidy | [#214351](https://github.com/llvm/llvm-project/pull/214351) | — | excluded | no linked fixing issue |
| clang-tidy | [#214318](https://github.com/llvm/llvm-project/pull/214318) | #214067 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#214026](https://github.com/llvm/llvm-project/pull/214026) | — | excluded | no linked fixing issue |
| clang-tidy | [#214024](https://github.com/llvm/llvm-project/pull/214024) | — | excluded | no linked fixing issue |
| clang-tidy | [#214022](https://github.com/llvm/llvm-project/pull/214022) | — | excluded | no linked fixing issue |
| clang-tidy | [#214017](https://github.com/llvm/llvm-project/pull/214017) | — | excluded | no linked fixing issue |
| clang-tidy | [#213962](https://github.com/llvm/llvm-project/pull/213962) | — | excluded | no linked fixing issue |
| clang-tidy | [#213959](https://github.com/llvm/llvm-project/pull/213959) | — | excluded | no linked fixing issue |
| clang-tidy | [#213939](https://github.com/llvm/llvm-project/pull/213939) | — | excluded | no linked fixing issue |
| clang-tidy | [#213873](https://github.com/llvm/llvm-project/pull/213873) | — | excluded | no linked fixing issue |
| clang-tidy | [#213848](https://github.com/llvm/llvm-project/pull/213848) | — | excluded | no linked fixing issue |
| clang-tidy | [#213844](https://github.com/llvm/llvm-project/pull/213844) | — | excluded | no linked fixing issue |
| clang-tidy | [#213843](https://github.com/llvm/llvm-project/pull/213843) | — | excluded | no linked fixing issue |
| clang-tidy | [#213842](https://github.com/llvm/llvm-project/pull/213842) | — | excluded | no linked fixing issue |
| clang-tidy | [#213841](https://github.com/llvm/llvm-project/pull/213841) | — | excluded | no linked fixing issue |
| clang-tidy | [#213840](https://github.com/llvm/llvm-project/pull/213840) | — | excluded | no linked fixing issue |
| clang-tidy | [#213839](https://github.com/llvm/llvm-project/pull/213839) | — | excluded | no linked fixing issue |
| clang-tidy | [#213835](https://github.com/llvm/llvm-project/pull/213835) | — | excluded | no linked fixing issue |
| clang-tidy | [#213834](https://github.com/llvm/llvm-project/pull/213834) | — | excluded | no linked fixing issue |
| clang-tidy | [#213681](https://github.com/llvm/llvm-project/pull/213681) | #213633 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#213562](https://github.com/llvm/llvm-project/pull/213562) | — | excluded | no linked fixing issue |
| clang-tidy | [#212881](https://github.com/llvm/llvm-project/pull/212881) | #212749 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#212741](https://github.com/llvm/llvm-project/pull/212741) | #212612 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#212692](https://github.com/llvm/llvm-project/pull/212692) | — | excluded | no linked fixing issue |
| clang-tidy | [#212633](https://github.com/llvm/llvm-project/pull/212633) | — | excluded | no linked fixing issue |
| clang-tidy | [#212617](https://github.com/llvm/llvm-project/pull/212617) | — | excluded | no linked fixing issue |
| clang-tidy | [#212564](https://github.com/llvm/llvm-project/pull/212564) | — | excluded | no linked fixing issue |
| clang-tidy | [#212094](https://github.com/llvm/llvm-project/pull/212094) | — | excluded | no linked fixing issue |
| clang-tidy | [#212004](https://github.com/llvm/llvm-project/pull/212004) | — | excluded | no linked fixing issue |
| clang-tidy | [#212003](https://github.com/llvm/llvm-project/pull/212003) | #201242 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#211795](https://github.com/llvm/llvm-project/pull/211795) | — | excluded | no linked fixing issue |
| clang-tidy | [#211512](https://github.com/llvm/llvm-project/pull/211512) | — | excluded | no linked fixing issue |
| clang-tidy | [#211449](https://github.com/llvm/llvm-project/pull/211449) | — | excluded | no linked fixing issue |
| clang-tidy | [#211448](https://github.com/llvm/llvm-project/pull/211448) | — | excluded | no linked fixing issue |
| clang-tidy | [#211119](https://github.com/llvm/llvm-project/pull/211119) | — | excluded | no linked fixing issue |
| clang-tidy | [#210886](https://github.com/llvm/llvm-project/pull/210886) | #210675 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#210577](https://github.com/llvm/llvm-project/pull/210577) | #201242 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#210576](https://github.com/llvm/llvm-project/pull/210576) | #201242 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#210574](https://github.com/llvm/llvm-project/pull/210574) | #201242 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#210467](https://github.com/llvm/llvm-project/pull/210467) | — | excluded | no linked fixing issue |
| clang-tidy | [#210466](https://github.com/llvm/llvm-project/pull/210466) | — | excluded | no linked fixing issue |
| clang-tidy | [#209625](https://github.com/llvm/llvm-project/pull/209625) | — | excluded | no linked fixing issue |
| clang-tidy | [#209473](https://github.com/llvm/llvm-project/pull/209473) | — | excluded | no linked fixing issue |
| clang-tidy | [#209385](https://github.com/llvm/llvm-project/pull/209385) | #209373 | ready_for_reproduction | drafts/frontend/clang-tidy/209373.json |
| clang-tidy | [#209367](https://github.com/llvm/llvm-project/pull/209367) | #209139 | ready_for_reproduction | drafts/frontend/clang-tidy/209139.json |
| clang-tidy | [#209350](https://github.com/llvm/llvm-project/pull/209350) | — | excluded | no linked fixing issue |
| clang-tidy | [#209272](https://github.com/llvm/llvm-project/pull/209272) | #209112 | ready_for_reproduction | drafts/frontend/clang-tidy/209112.json |
| clang-tidy | [#209257](https://github.com/llvm/llvm-project/pull/209257) | — | excluded | no linked fixing issue |
| clang-tidy | [#209071](https://github.com/llvm/llvm-project/pull/209071) | — | excluded | no linked fixing issue |
| clang-tidy | [#209008](https://github.com/llvm/llvm-project/pull/209008) | — | excluded | no linked fixing issue |
| clang-tidy | [#208843](https://github.com/llvm/llvm-project/pull/208843) | — | excluded | no linked fixing issue |
| clang-tidy | [#208840](https://github.com/llvm/llvm-project/pull/208840) | — | excluded | no linked fixing issue |
| clang-tidy | [#208830](https://github.com/llvm/llvm-project/pull/208830) | — | excluded | no linked fixing issue |
| clang-tidy | [#208795](https://github.com/llvm/llvm-project/pull/208795) | — | excluded | no linked fixing issue |
| clang-tidy | [#208782](https://github.com/llvm/llvm-project/pull/208782) | #208708 | ready_for_reproduction | drafts/frontend/clang-tidy/208708.json |
| clang-tidy | [#208759](https://github.com/llvm/llvm-project/pull/208759) | — | excluded | no linked fixing issue |
| clang-tidy | [#208730](https://github.com/llvm/llvm-project/pull/208730) | #208448 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#208682](https://github.com/llvm/llvm-project/pull/208682) | #207618 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#208622](https://github.com/llvm/llvm-project/pull/208622) | #208474 | ready_for_reproduction | drafts/frontend/clang-tidy/208474.json |
| clang-tidy | [#208426](https://github.com/llvm/llvm-project/pull/208426) | — | excluded | no linked fixing issue |
| clang-tidy | [#208302](https://github.com/llvm/llvm-project/pull/208302) | #208290 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#208285](https://github.com/llvm/llvm-project/pull/208285) | — | excluded | more than 30 changed files |
| clang-tidy | [#208064](https://github.com/llvm/llvm-project/pull/208064) | — | excluded | no linked fixing issue |
| clang-tidy | [#207893](https://github.com/llvm/llvm-project/pull/207893) | — | excluded | no linked fixing issue |
| clang-tidy | [#207856](https://github.com/llvm/llvm-project/pull/207856) | — | excluded | no linked fixing issue |
| clang-tidy | [#207825](https://github.com/llvm/llvm-project/pull/207825) | — | excluded | more than 30 changed files |
| clang-tidy | [#207586](https://github.com/llvm/llvm-project/pull/207586) | #196615 | ready_for_reproduction | drafts/frontend/clang-tidy/196615.json |
| clang-tidy | [#207499](https://github.com/llvm/llvm-project/pull/207499) | #207396 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#207476](https://github.com/llvm/llvm-project/pull/207476) | — | excluded | no linked fixing issue |
| clang-tidy | [#207407](https://github.com/llvm/llvm-project/pull/207407) | — | excluded | no linked fixing issue |
| clang-tidy | [#207323](https://github.com/llvm/llvm-project/pull/207323) | #207139 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#207318](https://github.com/llvm/llvm-project/pull/207318) | #206995 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#207202](https://github.com/llvm/llvm-project/pull/207202) | — | excluded | no linked fixing issue |
| clang-tidy | [#206809](https://github.com/llvm/llvm-project/pull/206809) | #154957 | ready_for_reproduction | drafts/frontend/clang-tidy/154957.json |
| clang-tidy | [#206716](https://github.com/llvm/llvm-project/pull/206716) | — | excluded | no linked fixing issue |
| clang-tidy | [#206515](https://github.com/llvm/llvm-project/pull/206515) | #206429 | excluded | no target-family production source change |
| clang-tidy | [#206358](https://github.com/llvm/llvm-project/pull/206358) | — | excluded | no linked fixing issue |
| clang-tidy | [#206312](https://github.com/llvm/llvm-project/pull/206312) | — | excluded | no linked fixing issue |
| clang-tidy | [#206309](https://github.com/llvm/llvm-project/pull/206309) | — | excluded | no linked fixing issue |
| clang-tidy | [#206288](https://github.com/llvm/llvm-project/pull/206288) | — | excluded | no linked fixing issue |
| clang-tidy | [#206239](https://github.com/llvm/llvm-project/pull/206239) | #97012 | ready_for_reproduction | drafts/frontend/clang-tidy/97012.json |
| clang-tidy | [#206116](https://github.com/llvm/llvm-project/pull/206116) | — | excluded | no linked fixing issue |
| clang-tidy | [#206111](https://github.com/llvm/llvm-project/pull/206111) | #202030 | ready_for_reproduction | drafts/frontend/clang-tidy/202030.json |
| clang-tidy | [#205711](https://github.com/llvm/llvm-project/pull/205711) | — | excluded | no linked fixing issue |
| clang-tidy | [#205609](https://github.com/llvm/llvm-project/pull/205609) | — | excluded | no linked fixing issue |
| clang-tidy | [#205586](https://github.com/llvm/llvm-project/pull/205586) | — | excluded | no linked fixing issue |
| clang-tidy | [#205585](https://github.com/llvm/llvm-project/pull/205585) | — | excluded | no linked fixing issue |
| clang-tidy | [#205477](https://github.com/llvm/llvm-project/pull/205477) | — | excluded | no linked fixing issue |
| clang-tidy | [#205455](https://github.com/llvm/llvm-project/pull/205455) | — | excluded | no linked fixing issue |
| clang-tidy | [#205449](https://github.com/llvm/llvm-project/pull/205449) | — | excluded | no linked fixing issue |
| clang-tidy | [#205440](https://github.com/llvm/llvm-project/pull/205440) | — | excluded | no linked fixing issue |
| clang-tidy | [#205111](https://github.com/llvm/llvm-project/pull/205111) | — | excluded | no linked fixing issue |
| clang-tidy | [#205086](https://github.com/llvm/llvm-project/pull/205086) | — | excluded | more than 30 changed files |
| clang-tidy | [#205033](https://github.com/llvm/llvm-project/pull/205033) | — | excluded | no linked fixing issue |
| clang-tidy | [#204994](https://github.com/llvm/llvm-project/pull/204994) | — | excluded | no linked fixing issue |
| clang-tidy | [#204990](https://github.com/llvm/llvm-project/pull/204990) | — | excluded | no linked fixing issue |
| clang-tidy | [#204913](https://github.com/llvm/llvm-project/pull/204913) | #204790 | ready_for_reproduction | drafts/frontend/clang-tidy/204790.json |
| clang-tidy | [#204789](https://github.com/llvm/llvm-project/pull/204789) | — | excluded | no linked fixing issue |
| clang-tidy | [#204511](https://github.com/llvm/llvm-project/pull/204511) | — | excluded | no linked fixing issue |
| clang-tidy | [#204073](https://github.com/llvm/llvm-project/pull/204073) | — | excluded | no linked fixing issue |
| clang-tidy | [#203987](https://github.com/llvm/llvm-project/pull/203987) | — | excluded | no linked fixing issue |
| clang-tidy | [#203962](https://github.com/llvm/llvm-project/pull/203962) | — | excluded | no linked fixing issue |
| clang-tidy | [#203952](https://github.com/llvm/llvm-project/pull/203952) | #203799 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#203865](https://github.com/llvm/llvm-project/pull/203865) | #203856 | ready_for_reproduction | drafts/frontend/clang-tidy/203856.json |
| clang-tidy | [#203823](https://github.com/llvm/llvm-project/pull/203823) | — | excluded | no linked fixing issue |
| clang-tidy | [#203716](https://github.com/llvm/llvm-project/pull/203716) | #200677 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#203332](https://github.com/llvm/llvm-project/pull/203332) | — | excluded | no linked fixing issue |
| clang-tidy | [#203121](https://github.com/llvm/llvm-project/pull/203121) | — | excluded | no linked fixing issue |
| clang-tidy | [#203081](https://github.com/llvm/llvm-project/pull/203081) | — | excluded | no linked fixing issue |
| clang-tidy | [#203042](https://github.com/llvm/llvm-project/pull/203042) | — | excluded | no linked fixing issue |
| clang-tidy | [#203008](https://github.com/llvm/llvm-project/pull/203008) | — | excluded | no linked fixing issue |
| clang-tidy | [#202999](https://github.com/llvm/llvm-project/pull/202999) | — | excluded | no linked fixing issue |
| clang-tidy | [#202869](https://github.com/llvm/llvm-project/pull/202869) | #194694 | ready_for_reproduction | drafts/frontend/clang-tidy/194694.json |
| clang-tidy | [#202840](https://github.com/llvm/llvm-project/pull/202840) | — | excluded | no linked fixing issue |
| clang-tidy | [#202626](https://github.com/llvm/llvm-project/pull/202626) | — | excluded | no linked fixing issue |
| clang-tidy | [#202495](https://github.com/llvm/llvm-project/pull/202495) | — | excluded | no linked fixing issue |
| clang-tidy | [#202490](https://github.com/llvm/llvm-project/pull/202490) | #202478 | ready_for_reproduction | drafts/frontend/clang-tidy/202478.json |
| clang-tidy | [#202488](https://github.com/llvm/llvm-project/pull/202488) | #202312 | ready_for_reproduction | drafts/frontend/clang-tidy/202312.json |
| clang-tidy | [#202483](https://github.com/llvm/llvm-project/pull/202483) | — | excluded | no linked fixing issue |
| clang-tidy | [#202441](https://github.com/llvm/llvm-project/pull/202441) | — | excluded | no linked fixing issue |
| clang-tidy | [#202429](https://github.com/llvm/llvm-project/pull/202429) | — | excluded | no linked fixing issue |
| clang-tidy | [#202420](https://github.com/llvm/llvm-project/pull/202420) | — | excluded | no linked fixing issue |
| clang-tidy | [#202412](https://github.com/llvm/llvm-project/pull/202412) | — | excluded | no linked fixing issue |
| clang-tidy | [#202365](https://github.com/llvm/llvm-project/pull/202365) | #185108 | excluded | no changed lit test |
| clang-tidy | [#202271](https://github.com/llvm/llvm-project/pull/202271) | — | excluded | no linked fixing issue |
| clang-tidy | [#202247](https://github.com/llvm/llvm-project/pull/202247) | — | excluded | no linked fixing issue |
| clang-tidy | [#202121](https://github.com/llvm/llvm-project/pull/202121) | — | excluded | no linked fixing issue |
| clang-tidy | [#202105](https://github.com/llvm/llvm-project/pull/202105) | #202077 | ready_for_reproduction | drafts/frontend/clang-tidy/202077.json |
| clang-tidy | [#202088](https://github.com/llvm/llvm-project/pull/202088) | — | excluded | no linked fixing issue |
| clang-tidy | [#202060](https://github.com/llvm/llvm-project/pull/202060) | — | excluded | no linked fixing issue |
| clang-tidy | [#202059](https://github.com/llvm/llvm-project/pull/202059) | — | excluded | no linked fixing issue |
| clang-tidy | [#202058](https://github.com/llvm/llvm-project/pull/202058) | — | excluded | no linked fixing issue |
| clang-tidy | [#202054](https://github.com/llvm/llvm-project/pull/202054) | #61593 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#202015](https://github.com/llvm/llvm-project/pull/202015) | #105508 | ready_for_reproduction | drafts/frontend/clang-tidy/105508.json |
| clang-tidy | [#201987](https://github.com/llvm/llvm-project/pull/201987) | — | excluded | no linked fixing issue |
| clang-tidy | [#201864](https://github.com/llvm/llvm-project/pull/201864) | — | excluded | no linked fixing issue |
| clang-tidy | [#201481](https://github.com/llvm/llvm-project/pull/201481) | #198616 | excluded | no target-family production source change |
| clang-tidy | [#201463](https://github.com/llvm/llvm-project/pull/201463) | — | excluded | no linked fixing issue |
| clang-tidy | [#201419](https://github.com/llvm/llvm-project/pull/201419) | — | excluded | no linked fixing issue |
| clang-tidy | [#201388](https://github.com/llvm/llvm-project/pull/201388) | #200915 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#201373](https://github.com/llvm/llvm-project/pull/201373) | — | excluded | no linked fixing issue |
| clang-tidy | [#201363](https://github.com/llvm/llvm-project/pull/201363) | #201115 | ready_for_reproduction | drafts/frontend/clang-tidy/201115.json |
| clang-tidy | [#201287](https://github.com/llvm/llvm-project/pull/201287) | #201110 | ready_for_reproduction | drafts/frontend/clang-tidy/201110.json |
| clang-tidy | [#201264](https://github.com/llvm/llvm-project/pull/201264) | #198588 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#201232](https://github.com/llvm/llvm-project/pull/201232) | #200999 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#201231](https://github.com/llvm/llvm-project/pull/201231) | #198494 | ready_for_reproduction | drafts/frontend/clang-tidy/198494.json |
| clang-tidy | [#201138](https://github.com/llvm/llvm-project/pull/201138) | — | excluded | no linked fixing issue |
| clang-tidy | [#201093](https://github.com/llvm/llvm-project/pull/201093) | — | excluded | no linked fixing issue |
| clang-tidy | [#200769](https://github.com/llvm/llvm-project/pull/200769) | — | excluded | no linked fixing issue |
| clang-tidy | [#200714](https://github.com/llvm/llvm-project/pull/200714) | #197716 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#200660](https://github.com/llvm/llvm-project/pull/200660) | #52790 | ready_for_reproduction | drafts/frontend/clang-tidy/52790.json |
| clang-tidy | [#200660](https://github.com/llvm/llvm-project/pull/200660) | #53777 | ready_for_reproduction | drafts/frontend/clang-tidy/53777.json |
| clang-tidy | [#200634](https://github.com/llvm/llvm-project/pull/200634) | — | excluded | no linked fixing issue |
| clang-tidy | [#200365](https://github.com/llvm/llvm-project/pull/200365) | — | excluded | no linked fixing issue |
| clang-tidy | [#200178](https://github.com/llvm/llvm-project/pull/200178) | #199197 | ready_for_reproduction | drafts/frontend/clang-tidy/199197.json |
| clang-tidy | [#200169](https://github.com/llvm/llvm-project/pull/200169) | — | excluded | no linked fixing issue |
| clang-tidy | [#200166](https://github.com/llvm/llvm-project/pull/200166) | — | excluded | no linked fixing issue |
| clang-tidy | [#200001](https://github.com/llvm/llvm-project/pull/200001) | — | excluded | no linked fixing issue |
| clang-tidy | [#199905](https://github.com/llvm/llvm-project/pull/199905) | #63202 | ready_for_reproduction | drafts/frontend/clang-tidy/63202.json |
| clang-tidy | [#199549](https://github.com/llvm/llvm-project/pull/199549) | #112835 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#199528](https://github.com/llvm/llvm-project/pull/199528) | — | excluded | more than 30 changed files |
| clang-tidy | [#199480](https://github.com/llvm/llvm-project/pull/199480) | — | excluded | no linked fixing issue |
| clang-tidy | [#199460](https://github.com/llvm/llvm-project/pull/199460) | #199389 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#199343](https://github.com/llvm/llvm-project/pull/199343) | — | excluded | no linked fixing issue |
| clang-tidy | [#199311](https://github.com/llvm/llvm-project/pull/199311) | — | excluded | no linked fixing issue |
| clang-tidy | [#199189](https://github.com/llvm/llvm-project/pull/199189) | #141394 | ready_for_reproduction | drafts/frontend/clang-tidy/141394.json |
| clang-tidy | [#199152](https://github.com/llvm/llvm-project/pull/199152) | — | excluded | no linked fixing issue |
| clang-tidy | [#198866](https://github.com/llvm/llvm-project/pull/198866) | — | excluded | no linked fixing issue |
| clang-tidy | [#198788](https://github.com/llvm/llvm-project/pull/198788) | #198711 | ready_for_reproduction | drafts/frontend/clang-tidy/198711.json |
| clang-tidy | [#198452](https://github.com/llvm/llvm-project/pull/198452) | — | excluded | no linked fixing issue |
| clang-tidy | [#198411](https://github.com/llvm/llvm-project/pull/198411) | — | excluded | no linked fixing issue |
| clang-tidy | [#198329](https://github.com/llvm/llvm-project/pull/198329) | — | excluded | no linked fixing issue |
| clang-tidy | [#198315](https://github.com/llvm/llvm-project/pull/198315) | — | excluded | no linked fixing issue |
| clang-tidy | [#198237](https://github.com/llvm/llvm-project/pull/198237) | — | excluded | no linked fixing issue |
| clang-tidy | [#198183](https://github.com/llvm/llvm-project/pull/198183) | — | excluded | no linked fixing issue |
| clang-tidy | [#198155](https://github.com/llvm/llvm-project/pull/198155) | #198150 | ready_for_reproduction | drafts/frontend/clang-tidy/198150.json |
| clang-tidy | [#198152](https://github.com/llvm/llvm-project/pull/198152) | — | excluded | no linked fixing issue |
| clang-tidy | [#198093](https://github.com/llvm/llvm-project/pull/198093) | #173530 | excluded | no target-family production source change |
| clang-tidy | [#198085](https://github.com/llvm/llvm-project/pull/198085) | #145415 | ready_for_reproduction | drafts/frontend/clang-tidy/145415.json |
| clang-tidy | [#198072](https://github.com/llvm/llvm-project/pull/198072) | — | excluded | no linked fixing issue |
| clang-tidy | [#198071](https://github.com/llvm/llvm-project/pull/198071) | — | excluded | no linked fixing issue |
| clang-tidy | [#198070](https://github.com/llvm/llvm-project/pull/198070) | — | excluded | no linked fixing issue |
| clang-tidy | [#198069](https://github.com/llvm/llvm-project/pull/198069) | — | excluded | no linked fixing issue |
| clang-tidy | [#198068](https://github.com/llvm/llvm-project/pull/198068) | — | excluded | no linked fixing issue |
| clang-tidy | [#198067](https://github.com/llvm/llvm-project/pull/198067) | — | excluded | no linked fixing issue |
| clang-tidy | [#198066](https://github.com/llvm/llvm-project/pull/198066) | — | excluded | no linked fixing issue |
| clang-tidy | [#198019](https://github.com/llvm/llvm-project/pull/198019) | #196225 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#197829](https://github.com/llvm/llvm-project/pull/197829) | — | excluded | no linked fixing issue |
| clang-tidy | [#197826](https://github.com/llvm/llvm-project/pull/197826) | — | excluded | no linked fixing issue |
| clang-tidy | [#197817](https://github.com/llvm/llvm-project/pull/197817) | — | excluded | no linked fixing issue |
| clang-tidy | [#197680](https://github.com/llvm/llvm-project/pull/197680) | — | excluded | no linked fixing issue |
| clang-tidy | [#197609](https://github.com/llvm/llvm-project/pull/197609) | — | excluded | no linked fixing issue |
| clang-tidy | [#197595](https://github.com/llvm/llvm-project/pull/197595) | — | excluded | no linked fixing issue |
| clang-tidy | [#197554](https://github.com/llvm/llvm-project/pull/197554) | #197261 | ready_for_reproduction | drafts/frontend/clang-tidy/197261.json |
| clang-tidy | [#197470](https://github.com/llvm/llvm-project/pull/197470) | — | excluded | no linked fixing issue |
| clang-tidy | [#197438](https://github.com/llvm/llvm-project/pull/197438) | #62206 | ready_for_reproduction | drafts/frontend/clang-tidy/62206.json |
| clang-tidy | [#197384](https://github.com/llvm/llvm-project/pull/197384) | #183462 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#197356](https://github.com/llvm/llvm-project/pull/197356) | — | excluded | no linked fixing issue |
| clang-tidy | [#197354](https://github.com/llvm/llvm-project/pull/197354) | #183462 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#197249](https://github.com/llvm/llvm-project/pull/197249) | — | excluded | no linked fixing issue |
| clang-tidy | [#197076](https://github.com/llvm/llvm-project/pull/197076) | #183462 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#197021](https://github.com/llvm/llvm-project/pull/197021) | — | excluded | no linked fixing issue |
| clang-tidy | [#196997](https://github.com/llvm/llvm-project/pull/196997) | — | excluded | no linked fixing issue |
| clang-tidy | [#196992](https://github.com/llvm/llvm-project/pull/196992) | — | excluded | no linked fixing issue |
| clang-tidy | [#196873](https://github.com/llvm/llvm-project/pull/196873) | — | excluded | no linked fixing issue |
| clang-tidy | [#196870](https://github.com/llvm/llvm-project/pull/196870) | #183462 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#196820](https://github.com/llvm/llvm-project/pull/196820) | — | excluded | no linked fixing issue |
| clang-tidy | [#196721](https://github.com/llvm/llvm-project/pull/196721) | — | excluded | no linked fixing issue |
| clang-tidy | [#196682](https://github.com/llvm/llvm-project/pull/196682) | — | excluded | no linked fixing issue |
| clang-tidy | [#196661](https://github.com/llvm/llvm-project/pull/196661) | #163425 | ready_for_reproduction | drafts/frontend/clang-tidy/163425.json |
| clang-tidy | [#196631](https://github.com/llvm/llvm-project/pull/196631) | — | excluded | no linked fixing issue |
| clang-tidy | [#196387](https://github.com/llvm/llvm-project/pull/196387) | — | excluded | no linked fixing issue |
| clang-tidy | [#196112](https://github.com/llvm/llvm-project/pull/196112) | #196072 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#196036](https://github.com/llvm/llvm-project/pull/196036) | #124794 | ready_for_reproduction | drafts/frontend/clang-tidy/124794.json |
| clang-tidy | [#196035](https://github.com/llvm/llvm-project/pull/196035) | #127658 | ready_for_reproduction | drafts/frontend/clang-tidy/127658.json |
| clang-tidy | [#195974](https://github.com/llvm/llvm-project/pull/195974) | — | excluded | no linked fixing issue |
| clang-tidy | [#195963](https://github.com/llvm/llvm-project/pull/195963) | — | excluded | no linked fixing issue |
| clang-tidy | [#195939](https://github.com/llvm/llvm-project/pull/195939) | #195788 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#195913](https://github.com/llvm/llvm-project/pull/195913) | #195604 | ready_for_reproduction | drafts/frontend/clang-tidy/195604.json |
| clang-tidy | [#195846](https://github.com/llvm/llvm-project/pull/195846) | #195844 | ready_for_reproduction | drafts/frontend/clang-tidy/195844.json |
| clang-tidy | [#195701](https://github.com/llvm/llvm-project/pull/195701) | — | excluded | no linked fixing issue |
| clang-tidy | [#195609](https://github.com/llvm/llvm-project/pull/195609) | — | excluded | no linked fixing issue |
| clang-tidy | [#195507](https://github.com/llvm/llvm-project/pull/195507) | #45991 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#195207](https://github.com/llvm/llvm-project/pull/195207) | — | excluded | no linked fixing issue |
| clang-tidy | [#195175](https://github.com/llvm/llvm-project/pull/195175) | — | excluded | no linked fixing issue |
| clang-tidy | [#195126](https://github.com/llvm/llvm-project/pull/195126) | — | excluded | no linked fixing issue |
| clang-tidy | [#194999](https://github.com/llvm/llvm-project/pull/194999) | — | excluded | no linked fixing issue |
| clang-tidy | [#194977](https://github.com/llvm/llvm-project/pull/194977) | — | excluded | no linked fixing issue |
| clang-tidy | [#194851](https://github.com/llvm/llvm-project/pull/194851) | — | excluded | no linked fixing issue |
| clang-tidy | [#194807](https://github.com/llvm/llvm-project/pull/194807) | #126032 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#194709](https://github.com/llvm/llvm-project/pull/194709) | — | excluded | no linked fixing issue |
| clang-tidy | [#194701](https://github.com/llvm/llvm-project/pull/194701) | — | excluded | no linked fixing issue |
| clang-tidy | [#194613](https://github.com/llvm/llvm-project/pull/194613) | — | excluded | no linked fixing issue |
| clang-tidy | [#194610](https://github.com/llvm/llvm-project/pull/194610) | — | excluded | no linked fixing issue |
| clang-tidy | [#194600](https://github.com/llvm/llvm-project/pull/194600) | — | excluded | no linked fixing issue |
| clang-tidy | [#194521](https://github.com/llvm/llvm-project/pull/194521) | — | excluded | no linked fixing issue |
| clang-tidy | [#194516](https://github.com/llvm/llvm-project/pull/194516) | #183462 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#194442](https://github.com/llvm/llvm-project/pull/194442) | — | excluded | no linked fixing issue |
| clang-tidy | [#194407](https://github.com/llvm/llvm-project/pull/194407) | — | excluded | no linked fixing issue |
| clang-tidy | [#194297](https://github.com/llvm/llvm-project/pull/194297) | — | excluded | no linked fixing issue |
| clang-tidy | [#194133](https://github.com/llvm/llvm-project/pull/194133) | — | excluded | no linked fixing issue |
| clang-tidy | [#194006](https://github.com/llvm/llvm-project/pull/194006) | #192713 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#193973](https://github.com/llvm/llvm-project/pull/193973) | — | excluded | no linked fixing issue |
| clang-tidy | [#193888](https://github.com/llvm/llvm-project/pull/193888) | — | excluded | no linked fixing issue |
| clang-tidy | [#193883](https://github.com/llvm/llvm-project/pull/193883) | — | excluded | no linked fixing issue |
| clang-tidy | [#193838](https://github.com/llvm/llvm-project/pull/193838) | — | excluded | no linked fixing issue |
| clang-tidy | [#193774](https://github.com/llvm/llvm-project/pull/193774) | — | excluded | no linked fixing issue |
| clang-tidy | [#193675](https://github.com/llvm/llvm-project/pull/193675) | #183009 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#193549](https://github.com/llvm/llvm-project/pull/193549) | — | excluded | no linked fixing issue |
| clang-tidy | [#193413](https://github.com/llvm/llvm-project/pull/193413) | — | excluded | no linked fixing issue |
| clang-tidy | [#193408](https://github.com/llvm/llvm-project/pull/193408) | — | excluded | no linked fixing issue |
| clang-tidy | [#193200](https://github.com/llvm/llvm-project/pull/193200) | — | excluded | no linked fixing issue |
| clang-tidy | [#193182](https://github.com/llvm/llvm-project/pull/193182) | — | excluded | no linked fixing issue |
| clang-tidy | [#193165](https://github.com/llvm/llvm-project/pull/193165) | — | excluded | no linked fixing issue |
| clang-tidy | [#193160](https://github.com/llvm/llvm-project/pull/193160) | — | excluded | no linked fixing issue |
| clang-tidy | [#193158](https://github.com/llvm/llvm-project/pull/193158) | — | excluded | no linked fixing issue |
| clang-tidy | [#193156](https://github.com/llvm/llvm-project/pull/193156) | — | excluded | no linked fixing issue |
| clang-tidy | [#193134](https://github.com/llvm/llvm-project/pull/193134) | — | excluded | no linked fixing issue |
| clang-tidy | [#193133](https://github.com/llvm/llvm-project/pull/193133) | — | excluded | no linked fixing issue |
| clang-tidy | [#193128](https://github.com/llvm/llvm-project/pull/193128) | — | excluded | no linked fixing issue |
| clang-tidy | [#192953](https://github.com/llvm/llvm-project/pull/192953) | — | excluded | no linked fixing issue |
| clang-tidy | [#192895](https://github.com/llvm/llvm-project/pull/192895) | #136105 | ready_for_reproduction | drafts/frontend/clang-tidy/136105.json |
| clang-tidy | [#192786](https://github.com/llvm/llvm-project/pull/192786) | #192510 | ready_for_reproduction | drafts/frontend/clang-tidy/192510.json |
| clang-tidy | [#192707](https://github.com/llvm/llvm-project/pull/192707) | #190944 | excluded | no target-family production source change |
| clang-tidy | [#192658](https://github.com/llvm/llvm-project/pull/192658) | #192436 | ready_for_reproduction | drafts/frontend/clang-tidy/192436.json |
| clang-tidy | [#192495](https://github.com/llvm/llvm-project/pull/192495) | — | excluded | no linked fixing issue |
| clang-tidy | [#192254](https://github.com/llvm/llvm-project/pull/192254) | #189217 | ready_for_reproduction | drafts/frontend/clang-tidy/189217.json |
| clang-tidy | [#192228](https://github.com/llvm/llvm-project/pull/192228) | — | excluded | no linked fixing issue |
| clang-tidy | [#192224](https://github.com/llvm/llvm-project/pull/192224) | — | excluded | no linked fixing issue |
| clang-tidy | [#192044](https://github.com/llvm/llvm-project/pull/192044) | — | excluded | no linked fixing issue |
| clang-tidy | [#192031](https://github.com/llvm/llvm-project/pull/192031) | — | excluded | no linked fixing issue |
| clang-tidy | [#191922](https://github.com/llvm/llvm-project/pull/191922) | — | excluded | no linked fixing issue |
| clang-tidy | [#191712](https://github.com/llvm/llvm-project/pull/191712) | #149152 | ready_for_reproduction | drafts/frontend/clang-tidy/149152.json |
| clang-tidy | [#191696](https://github.com/llvm/llvm-project/pull/191696) | #191337 | ready_for_reproduction | drafts/frontend/clang-tidy/191337.json |
| clang-tidy | [#191681](https://github.com/llvm/llvm-project/pull/191681) | — | excluded | no linked fixing issue |
| clang-tidy | [#191668](https://github.com/llvm/llvm-project/pull/191668) | — | excluded | no linked fixing issue |
| clang-tidy | [#191658](https://github.com/llvm/llvm-project/pull/191658) | — | excluded | more than 30 changed files |
| clang-tidy | [#191654](https://github.com/llvm/llvm-project/pull/191654) | #188914 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#191641](https://github.com/llvm/llvm-project/pull/191641) | — | excluded | no linked fixing issue |
| clang-tidy | [#191637](https://github.com/llvm/llvm-project/pull/191637) | — | excluded | no linked fixing issue |
| clang-tidy | [#191635](https://github.com/llvm/llvm-project/pull/191635) | #182526 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#191625](https://github.com/llvm/llvm-project/pull/191625) | #183464 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#191607](https://github.com/llvm/llvm-project/pull/191607) | #156412 | ready_for_reproduction | drafts/frontend/clang-tidy/156412.json |
| clang-tidy | [#191570](https://github.com/llvm/llvm-project/pull/191570) | — | excluded | no linked fixing issue |
| clang-tidy | [#191501](https://github.com/llvm/llvm-project/pull/191501) | — | excluded | no linked fixing issue |
| clang-tidy | [#191435](https://github.com/llvm/llvm-project/pull/191435) | — | excluded | no linked fixing issue |
| clang-tidy | [#191432](https://github.com/llvm/llvm-project/pull/191432) | #171626 | ready_for_reproduction | drafts/frontend/clang-tidy/171626.json |
| clang-tidy | [#191386](https://github.com/llvm/llvm-project/pull/191386) | #182132 | ready_for_reproduction | drafts/frontend/clang-tidy/182132.json |
| clang-tidy | [#191306](https://github.com/llvm/llvm-project/pull/191306) | #62106 | ready_for_reproduction | drafts/frontend/clang-tidy/62106.json |
| clang-tidy | [#191252](https://github.com/llvm/llvm-project/pull/191252) | #181771 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#191096](https://github.com/llvm/llvm-project/pull/191096) | — | excluded | no linked fixing issue |
| clang-tidy | [#191081](https://github.com/llvm/llvm-project/pull/191081) | — | excluded | no linked fixing issue |
| clang-tidy | [#191011](https://github.com/llvm/llvm-project/pull/191011) | — | excluded | no linked fixing issue |
| clang-tidy | [#190936](https://github.com/llvm/llvm-project/pull/190936) | #60163 | ready_for_reproduction | drafts/frontend/clang-tidy/60163.json |
| clang-tidy | [#190899](https://github.com/llvm/llvm-project/pull/190899) | — | excluded | no linked fixing issue |
| clang-tidy | [#190822](https://github.com/llvm/llvm-project/pull/190822) | — | excluded | no linked fixing issue |
| clang-tidy | [#190733](https://github.com/llvm/llvm-project/pull/190733) | #145628 | ready_for_reproduction | drafts/frontend/clang-tidy/145628.json |
| clang-tidy | [#190593](https://github.com/llvm/llvm-project/pull/190593) | #188730 | ready_for_reproduction | drafts/frontend/clang-tidy/188730.json |
| clang-tidy | [#190541](https://github.com/llvm/llvm-project/pull/190541) | #132419 | ready_for_reproduction | drafts/frontend/clang-tidy/132419.json |
| clang-tidy | [#190535](https://github.com/llvm/llvm-project/pull/190535) | #162287 | ready_for_reproduction | drafts/frontend/clang-tidy/162287.json |
| clang-tidy | [#190530](https://github.com/llvm/llvm-project/pull/190530) | #152024 | ready_for_reproduction | drafts/frontend/clang-tidy/152024.json |
| clang-tidy | [#190522](https://github.com/llvm/llvm-project/pull/190522) | #150446 | ready_for_reproduction | drafts/frontend/clang-tidy/150446.json |
| clang-tidy | [#190521](https://github.com/llvm/llvm-project/pull/190521) | #155416 | ready_for_reproduction | drafts/frontend/clang-tidy/155416.json |
| clang-tidy | [#190449](https://github.com/llvm/llvm-project/pull/190449) | #183465 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#190438](https://github.com/llvm/llvm-project/pull/190438) | #190396 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#190437](https://github.com/llvm/llvm-project/pull/190437) | — | excluded | no linked fixing issue |
| clang-tidy | [#190428](https://github.com/llvm/llvm-project/pull/190428) | — | excluded | no linked fixing issue |
| clang-tidy | [#190427](https://github.com/llvm/llvm-project/pull/190427) | — | excluded | no linked fixing issue |
| clang-tidy | [#190426](https://github.com/llvm/llvm-project/pull/190426) | — | excluded | no linked fixing issue |
| clang-tidy | [#190425](https://github.com/llvm/llvm-project/pull/190425) | — | excluded | no linked fixing issue |
| clang-tidy | [#190421](https://github.com/llvm/llvm-project/pull/190421) | #190218 | excluded | no target-family production source change |
| clang-tidy | [#190421](https://github.com/llvm/llvm-project/pull/190421) | #157730 | excluded | no target-family production source change |
| clang-tidy | [#190420](https://github.com/llvm/llvm-project/pull/190420) | — | excluded | no linked fixing issue |
| clang-tidy | [#190302](https://github.com/llvm/llvm-project/pull/190302) | — | excluded | no linked fixing issue |
| clang-tidy | [#190094](https://github.com/llvm/llvm-project/pull/190094) | — | excluded | no linked fixing issue |
| clang-tidy | [#190056](https://github.com/llvm/llvm-project/pull/190056) | — | excluded | no linked fixing issue |
| clang-tidy | [#190055](https://github.com/llvm/llvm-project/pull/190055) | — | excluded | no linked fixing issue |
| clang-tidy | [#190054](https://github.com/llvm/llvm-project/pull/190054) | — | excluded | no linked fixing issue |
| clang-tidy | [#190053](https://github.com/llvm/llvm-project/pull/190053) | — | excluded | no linked fixing issue |
| clang-tidy | [#190052](https://github.com/llvm/llvm-project/pull/190052) | — | excluded | no linked fixing issue |
| clang-tidy | [#190051](https://github.com/llvm/llvm-project/pull/190051) | — | excluded | no linked fixing issue |
| clang-tidy | [#190050](https://github.com/llvm/llvm-project/pull/190050) | — | excluded | no linked fixing issue |
| clang-tidy | [#190049](https://github.com/llvm/llvm-project/pull/190049) | — | excluded | no linked fixing issue |
| clang-tidy | [#190048](https://github.com/llvm/llvm-project/pull/190048) | — | excluded | no linked fixing issue |
| clang-tidy | [#190047](https://github.com/llvm/llvm-project/pull/190047) | — | excluded | no linked fixing issue |
| clang-tidy | [#190046](https://github.com/llvm/llvm-project/pull/190046) | — | excluded | no linked fixing issue |
| clang-tidy | [#190045](https://github.com/llvm/llvm-project/pull/190045) | — | excluded | no linked fixing issue |
| clang-tidy | [#190044](https://github.com/llvm/llvm-project/pull/190044) | — | excluded | no linked fixing issue |
| clang-tidy | [#190043](https://github.com/llvm/llvm-project/pull/190043) | — | excluded | no linked fixing issue |
| clang-tidy | [#190014](https://github.com/llvm/llvm-project/pull/190014) | — | excluded | no linked fixing issue |
| clang-tidy | [#189974](https://github.com/llvm/llvm-project/pull/189974) | — | excluded | no linked fixing issue |
| clang-tidy | [#189788](https://github.com/llvm/llvm-project/pull/189788) | #189755 | ready_for_reproduction | drafts/frontend/clang-tidy/189755.json |
| clang-tidy | [#189638](https://github.com/llvm/llvm-project/pull/189638) | — | excluded | no linked fixing issue |
| clang-tidy | [#189522](https://github.com/llvm/llvm-project/pull/189522) | — | excluded | no linked fixing issue |
| clang-tidy | [#189500](https://github.com/llvm/llvm-project/pull/189500) | — | excluded | no linked fixing issue |
| clang-tidy | [#189459](https://github.com/llvm/llvm-project/pull/189459) | — | excluded | no linked fixing issue |
| clang-tidy | [#189364](https://github.com/llvm/llvm-project/pull/189364) | — | excluded | no linked fixing issue |
| clang-tidy | [#189284](https://github.com/llvm/llvm-project/pull/189284) | #181770 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#189274](https://github.com/llvm/llvm-project/pull/189274) | — | excluded | no linked fixing issue |
| clang-tidy | [#189202](https://github.com/llvm/llvm-project/pull/189202) | — | excluded | no linked fixing issue |
| clang-tidy | [#189149](https://github.com/llvm/llvm-project/pull/189149) | #176889 | ready_for_reproduction | drafts/frontend/clang-tidy/176889.json |
| clang-tidy | [#189145](https://github.com/llvm/llvm-project/pull/189145) | #163913 | ready_for_reproduction | drafts/frontend/clang-tidy/163913.json |
| clang-tidy | [#189113](https://github.com/llvm/llvm-project/pull/189113) | #187716 | ready_for_reproduction | drafts/frontend/clang-tidy/187716.json |
| clang-tidy | [#188866](https://github.com/llvm/llvm-project/pull/188866) | — | excluded | no linked fixing issue |
| clang-tidy | [#188844](https://github.com/llvm/llvm-project/pull/188844) | #56777 | excluded | no target-family production source change |
| clang-tidy | [#188694](https://github.com/llvm/llvm-project/pull/188694) | — | excluded | no linked fixing issue |
| clang-tidy | [#188679](https://github.com/llvm/llvm-project/pull/188679) | #187884 | ready_for_reproduction | drafts/frontend/clang-tidy/187884.json |
| clang-tidy | [#188420](https://github.com/llvm/llvm-project/pull/188420) | — | excluded | no linked fixing issue |
| clang-tidy | [#188399](https://github.com/llvm/llvm-project/pull/188399) | — | excluded | no linked fixing issue |
| clang-tidy | [#188394](https://github.com/llvm/llvm-project/pull/188394) | — | excluded | no linked fixing issue |
| clang-tidy | [#188247](https://github.com/llvm/llvm-project/pull/188247) | — | excluded | no linked fixing issue |
| clang-tidy | [#188152](https://github.com/llvm/llvm-project/pull/188152) | — | excluded | no linked fixing issue |
| clang-tidy | [#187971](https://github.com/llvm/llvm-project/pull/187971) | #184781 | ready_for_reproduction | drafts/frontend/clang-tidy/184781.json |
| clang-tidy | [#187886](https://github.com/llvm/llvm-project/pull/187886) | — | excluded | no linked fixing issue |
| clang-tidy | [#187858](https://github.com/llvm/llvm-project/pull/187858) | #181358 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#187818](https://github.com/llvm/llvm-project/pull/187818) | — | excluded | no linked fixing issue |
| clang-tidy | [#187761](https://github.com/llvm/llvm-project/pull/187761) | — | excluded | no linked fixing issue |
| clang-tidy | [#187654](https://github.com/llvm/llvm-project/pull/187654) | — | excluded | no linked fixing issue |
| clang-tidy | [#187653](https://github.com/llvm/llvm-project/pull/187653) | — | excluded | no linked fixing issue |
| clang-tidy | [#187630](https://github.com/llvm/llvm-project/pull/187630) | — | excluded | no linked fixing issue |
| clang-tidy | [#187623](https://github.com/llvm/llvm-project/pull/187623) | — | excluded | no linked fixing issue |
| clang-tidy | [#187558](https://github.com/llvm/llvm-project/pull/187558) | — | excluded | no linked fixing issue |
| clang-tidy | [#187536](https://github.com/llvm/llvm-project/pull/187536) | — | excluded | no linked fixing issue |
| clang-tidy | [#187508](https://github.com/llvm/llvm-project/pull/187508) | #187012 | excluded | no target-family production source change |
| clang-tidy | [#187461](https://github.com/llvm/llvm-project/pull/187461) | — | excluded | no linked fixing issue |
| clang-tidy | [#187454](https://github.com/llvm/llvm-project/pull/187454) | #187201 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#187452](https://github.com/llvm/llvm-project/pull/187452) | #187009 | ready_for_reproduction | drafts/frontend/clang-tidy/187009.json |
| clang-tidy | [#187448](https://github.com/llvm/llvm-project/pull/187448) | — | excluded | no linked fixing issue |
| clang-tidy | [#187437](https://github.com/llvm/llvm-project/pull/187437) | #57258 | ready_for_reproduction | drafts/frontend/clang-tidy/57258.json |
| clang-tidy | [#187363](https://github.com/llvm/llvm-project/pull/187363) | — | excluded | no linked fixing issue |
| clang-tidy | [#187287](https://github.com/llvm/llvm-project/pull/187287) | — | excluded | no linked fixing issue |
| clang-tidy | [#187054](https://github.com/llvm/llvm-project/pull/187054) | #186749 | ready_for_reproduction | drafts/frontend/clang-tidy/186749.json |
| clang-tidy | [#186953](https://github.com/llvm/llvm-project/pull/186953) | #177354 | ready_for_reproduction | drafts/frontend/clang-tidy/177354.json |
| clang-tidy | [#186950](https://github.com/llvm/llvm-project/pull/186950) | — | excluded | no linked fixing issue |
| clang-tidy | [#186946](https://github.com/llvm/llvm-project/pull/186946) | #186853 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#186903](https://github.com/llvm/llvm-project/pull/186903) | — | excluded | no linked fixing issue |
| clang-tidy | [#186704](https://github.com/llvm/llvm-project/pull/186704) | — | excluded | no linked fixing issue |
| clang-tidy | [#186669](https://github.com/llvm/llvm-project/pull/186669) | — | excluded | no linked fixing issue |
| clang-tidy | [#186657](https://github.com/llvm/llvm-project/pull/186657) | #186058 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#186652](https://github.com/llvm/llvm-project/pull/186652) | — | excluded | no linked fixing issue |
| clang-tidy | [#186649](https://github.com/llvm/llvm-project/pull/186649) | — | excluded | no linked fixing issue |
| clang-tidy | [#186607](https://github.com/llvm/llvm-project/pull/186607) | #186362 | ready_for_reproduction | drafts/frontend/clang-tidy/186362.json |
| clang-tidy | [#186370](https://github.com/llvm/llvm-project/pull/186370) | — | excluded | no linked fixing issue |
| clang-tidy | [#186363](https://github.com/llvm/llvm-project/pull/186363) | #181737 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#186324](https://github.com/llvm/llvm-project/pull/186324) | — | excluded | no linked fixing issue |
| clang-tidy | [#186310](https://github.com/llvm/llvm-project/pull/186310) | — | excluded | no linked fixing issue |
| clang-tidy | [#186234](https://github.com/llvm/llvm-project/pull/186234) | — | excluded | no linked fixing issue |
| clang-tidy | [#186103](https://github.com/llvm/llvm-project/pull/186103) | #186059 | ready_for_reproduction | drafts/frontend/clang-tidy/186059.json |
| clang-tidy | [#185995](https://github.com/llvm/llvm-project/pull/185995) | — | excluded | no linked fixing issue |
| clang-tidy | [#185994](https://github.com/llvm/llvm-project/pull/185994) | — | excluded | no linked fixing issue |
| clang-tidy | [#185875](https://github.com/llvm/llvm-project/pull/185875) | #185741 | ready_for_reproduction | drafts/frontend/clang-tidy/185741.json |
| clang-tidy | [#185832](https://github.com/llvm/llvm-project/pull/185832) | — | excluded | no linked fixing issue |
| clang-tidy | [#185797](https://github.com/llvm/llvm-project/pull/185797) | — | excluded | no linked fixing issue |
| clang-tidy | [#185791](https://github.com/llvm/llvm-project/pull/185791) | #185593 | ready_for_reproduction | drafts/frontend/clang-tidy/185593.json |
| clang-tidy | [#185765](https://github.com/llvm/llvm-project/pull/185765) | — | excluded | no linked fixing issue |
| clang-tidy | [#185740](https://github.com/llvm/llvm-project/pull/185740) | — | excluded | no linked fixing issue |
| clang-tidy | [#185704](https://github.com/llvm/llvm-project/pull/185704) | — | excluded | no linked fixing issue |
| clang-tidy | [#185695](https://github.com/llvm/llvm-project/pull/185695) | — | excluded | no linked fixing issue |
| clang-tidy | [#185570](https://github.com/llvm/llvm-project/pull/185570) | — | excluded | no linked fixing issue |
| clang-tidy | [#185559](https://github.com/llvm/llvm-project/pull/185559) | #182012 | ready_for_reproduction | drafts/frontend/clang-tidy/182012.json |
| clang-tidy | [#185533](https://github.com/llvm/llvm-project/pull/185533) | — | excluded | no linked fixing issue |
| clang-tidy | [#185528](https://github.com/llvm/llvm-project/pull/185528) | — | excluded | no linked fixing issue |
| clang-tidy | [#185499](https://github.com/llvm/llvm-project/pull/185499) | — | excluded | no linked fixing issue |
| clang-tidy | [#185493](https://github.com/llvm/llvm-project/pull/185493) | — | excluded | no linked fixing issue |
| clang-tidy | [#185482](https://github.com/llvm/llvm-project/pull/185482) | — | excluded | no linked fixing issue |
| clang-tidy | [#185469](https://github.com/llvm/llvm-project/pull/185469) | — | excluded | no linked fixing issue |
| clang-tidy | [#185442](https://github.com/llvm/llvm-project/pull/185442) | — | excluded | no linked fixing issue |
| clang-tidy | [#185435](https://github.com/llvm/llvm-project/pull/185435) | — | excluded | no linked fixing issue |
| clang-tidy | [#185431](https://github.com/llvm/llvm-project/pull/185431) | — | excluded | no linked fixing issue |
| clang-tidy | [#185319](https://github.com/llvm/llvm-project/pull/185319) | — | excluded | no linked fixing issue |
| clang-tidy | [#185210](https://github.com/llvm/llvm-project/pull/185210) | — | excluded | no linked fixing issue |
| clang-tidy | [#185202](https://github.com/llvm/llvm-project/pull/185202) | #184930 | ready_for_reproduction | drafts/frontend/clang-tidy/184930.json |
| clang-tidy | [#185197](https://github.com/llvm/llvm-project/pull/185197) | — | excluded | no linked fixing issue |
| clang-tidy | [#185185](https://github.com/llvm/llvm-project/pull/185185) | #184759 | excluded | no target-family production source change; no changed lit test |
| clang-tidy | [#185169](https://github.com/llvm/llvm-project/pull/185169) | — | excluded | no linked fixing issue |
| clang-tidy | [#185121](https://github.com/llvm/llvm-project/pull/185121) | — | excluded | no linked fixing issue |
| clang-tidy | [#185085](https://github.com/llvm/llvm-project/pull/185085) | #185007 | ready_for_reproduction | drafts/frontend/clang-tidy/185007.json |
| clang-tidy | [#185065](https://github.com/llvm/llvm-project/pull/185065) | — | excluded | no linked fixing issue |
| clang-tidy | [#184873](https://github.com/llvm/llvm-project/pull/184873) | — | excluded | no linked fixing issue |
| clang-tidy | [#184872](https://github.com/llvm/llvm-project/pull/184872) | — | excluded | no linked fixing issue |
| clang-tidy | [#184871](https://github.com/llvm/llvm-project/pull/184871) | — | excluded | no linked fixing issue |
| clang-tidy | [#184870](https://github.com/llvm/llvm-project/pull/184870) | — | excluded | no linked fixing issue |
| clang-tidy | [#184869](https://github.com/llvm/llvm-project/pull/184869) | — | excluded | no linked fixing issue |
| clang-tidy | [#184834](https://github.com/llvm/llvm-project/pull/184834) | — | excluded | no linked fixing issue |
| clang-tidy | [#184831](https://github.com/llvm/llvm-project/pull/184831) | — | excluded | no linked fixing issue |
| clang-tidy | [#184809](https://github.com/llvm/llvm-project/pull/184809) | #184559 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| clang-tidy | [#184769](https://github.com/llvm/llvm-project/pull/184769) | — | excluded | no linked fixing issue |
| clang-tidy | [#184750](https://github.com/llvm/llvm-project/pull/184750) | — | excluded | no linked fixing issue |
| clang-tidy | [#184742](https://github.com/llvm/llvm-project/pull/184742) | — | excluded | no linked fixing issue |
| clang-tidy | [#184741](https://github.com/llvm/llvm-project/pull/184741) | — | excluded | no linked fixing issue |
| clang-tidy | [#184708](https://github.com/llvm/llvm-project/pull/184708) | — | excluded | no linked fixing issue |
| clang-tidy | [#184684](https://github.com/llvm/llvm-project/pull/184684) | — | excluded | no linked fixing issue |
| clang-tidy | [#184677](https://github.com/llvm/llvm-project/pull/184677) | — | excluded | no linked fixing issue |
| clang-tidy | [#184675](https://github.com/llvm/llvm-project/pull/184675) | — | excluded | no linked fixing issue |
| clang-tidy | [#184671](https://github.com/llvm/llvm-project/pull/184671) | — | excluded | no linked fixing issue |
| clang-tidy | [#184663](https://github.com/llvm/llvm-project/pull/184663) | #181767 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| clang-tidy | [#184547](https://github.com/llvm/llvm-project/pull/184547) | #183518 | excluded | no changed lit test; no concrete reproducer signal |
| clang-tidy | [#184388](https://github.com/llvm/llvm-project/pull/184388) | #184330 | ready_for_reproduction | drafts/frontend/clang-tidy/184330.json |
| clang-tidy | [#184301](https://github.com/llvm/llvm-project/pull/184301) | #184083 | ready_for_reproduction | drafts/frontend/clang-tidy/184083.json |
| clang-tidy | [#184279](https://github.com/llvm/llvm-project/pull/184279) | — | excluded | no linked fixing issue |
| clang-tidy | [#184146](https://github.com/llvm/llvm-project/pull/184146) | — | excluded | no linked fixing issue |
| clang-tidy | [#184136](https://github.com/llvm/llvm-project/pull/184136) | — | excluded | no linked fixing issue |
| clang-tidy | [#184095](https://github.com/llvm/llvm-project/pull/184095) | #184081 | ready_for_reproduction | drafts/frontend/clang-tidy/184081.json |
| clang-tidy | [#184072](https://github.com/llvm/llvm-project/pull/184072) | — | excluded | no linked fixing issue |
| clang-tidy | [#184030](https://github.com/llvm/llvm-project/pull/184030) | #183466 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#184029](https://github.com/llvm/llvm-project/pull/184029) | — | excluded | no linked fixing issue |
| clang-tidy | [#184022](https://github.com/llvm/llvm-project/pull/184022) | #168360 | ready_for_reproduction | drafts/frontend/clang-tidy/168360.json |
| clang-tidy | [#184015](https://github.com/llvm/llvm-project/pull/184015) | — | excluded | no linked fixing issue |
| clang-tidy | [#183996](https://github.com/llvm/llvm-project/pull/183996) | — | excluded | no linked fixing issue |
| clang-tidy | [#183984](https://github.com/llvm/llvm-project/pull/183984) | #183752 | ready_for_reproduction | drafts/frontend/clang-tidy/183752.json |
| clang-tidy | [#183963](https://github.com/llvm/llvm-project/pull/183963) | — | excluded | no linked fixing issue |
| clang-tidy | [#183941](https://github.com/llvm/llvm-project/pull/183941) | — | excluded | no linked fixing issue |
| clang-tidy | [#183940](https://github.com/llvm/llvm-project/pull/183940) | — | excluded | no linked fixing issue |
| clang-tidy | [#183921](https://github.com/llvm/llvm-project/pull/183921) | — | excluded | no linked fixing issue |
| clang-tidy | [#183883](https://github.com/llvm/llvm-project/pull/183883) | — | excluded | no linked fixing issue |
| clang-tidy | [#183754](https://github.com/llvm/llvm-project/pull/183754) | — | excluded | no linked fixing issue |
| clang-tidy | [#183638](https://github.com/llvm/llvm-project/pull/183638) | #162619 | ready_for_reproduction | drafts/frontend/clang-tidy/162619.json |
| clang-tidy | [#183474](https://github.com/llvm/llvm-project/pull/183474) | #183463 | needs_manual_reproducer | no concrete reproducer signal |
| clang-tidy | [#183300](https://github.com/llvm/llvm-project/pull/183300) | #85757 | ready_for_reproduction | drafts/frontend/clang-tidy/85757.json |
| clang-tidy | [#183242](https://github.com/llvm/llvm-project/pull/183242) | — | excluded | no linked fixing issue |
| clang-tidy | [#183173](https://github.com/llvm/llvm-project/pull/183173) | — | excluded | no linked fixing issue |
| clang-tidy | [#183085](https://github.com/llvm/llvm-project/pull/183085) | — | excluded | no linked fixing issue |
| clang-tidy | [#183020](https://github.com/llvm/llvm-project/pull/183020) | — | excluded | no linked fixing issue |
| clang-tidy | [#182916](https://github.com/llvm/llvm-project/pull/182916) | — | excluded | no linked fixing issue |
| clang-tidy | [#182912](https://github.com/llvm/llvm-project/pull/182912) | — | excluded | no linked fixing issue |
| clang-tidy | [#182783](https://github.com/llvm/llvm-project/pull/182783) | — | excluded | no linked fixing issue |
| clang-tidy | [#182738](https://github.com/llvm/llvm-project/pull/182738) | — | excluded | no linked fixing issue |
| clang-tidy | [#182697](https://github.com/llvm/llvm-project/pull/182697) | — | excluded | no linked fixing issue |
| clang-tidy | [#182621](https://github.com/llvm/llvm-project/pull/182621) | — | excluded | no linked fixing issue |
| clang-tidy | [#182620](https://github.com/llvm/llvm-project/pull/182620) | — | excluded | no linked fixing issue |
| clang-tidy | [#182577](https://github.com/llvm/llvm-project/pull/182577) | #54276 | ready_for_reproduction | drafts/frontend/clang-tidy/54276.json |
| clang-tidy | [#182577](https://github.com/llvm/llvm-project/pull/182577) | #135249 | ready_for_reproduction | drafts/frontend/clang-tidy/135249.json |
| clang-tidy | [#182543](https://github.com/llvm/llvm-project/pull/182543) | #178731 | ready_for_reproduction | drafts/frontend/clang-tidy/178731.json |
| clang-tidy | [#182038](https://github.com/llvm/llvm-project/pull/182038) | #180362 | ready_for_reproduction | drafts/frontend/clang-tidy/180362.json |
| clang-tidy | [#181878](https://github.com/llvm/llvm-project/pull/181878) | #160033 | ready_for_reproduction | drafts/frontend/clang-tidy/160033.json |
| clang-tidy | [#181734](https://github.com/llvm/llvm-project/pull/181734) | #64825 | ready_for_reproduction | drafts/frontend/clang-tidy/64825.json |
| clang-tidy | [#181587](https://github.com/llvm/llvm-project/pull/181587) | — | excluded | no linked fixing issue |
| clang-tidy | [#181558](https://github.com/llvm/llvm-project/pull/181558) | — | excluded | no linked fixing issue |
| clang-tidy | [#181417](https://github.com/llvm/llvm-project/pull/181417) | — | excluded | no linked fixing issue |
| clang-tidy | [#180408](https://github.com/llvm/llvm-project/pull/180408) | #171842 | ready_for_reproduction | drafts/frontend/clang-tidy/171842.json |
| clang-tidy | [#180404](https://github.com/llvm/llvm-project/pull/180404) | — | excluded | no linked fixing issue |
| clang-tidy | [#180372](https://github.com/llvm/llvm-project/pull/180372) | #159518 | ready_for_reproduction | drafts/frontend/clang-tidy/159518.json |
| clang-tidy | [#180219](https://github.com/llvm/llvm-project/pull/180219) | — | excluded | no linked fixing issue |
| clang-tidy | [#179467](https://github.com/llvm/llvm-project/pull/179467) | — | excluded | no linked fixing issue |
| clang-tidy | [#178651](https://github.com/llvm/llvm-project/pull/178651) | #176873 | ready_for_reproduction | drafts/frontend/clang-tidy/176873.json |
| clang-tidy | [#178471](https://github.com/llvm/llvm-project/pull/178471) | #178102 | ready_for_reproduction | drafts/frontend/clang-tidy/178102.json |
| clang-tidy | [#177221](https://github.com/llvm/llvm-project/pull/177221) | — | excluded | no linked fixing issue |
| clang-tidy | [#175342](https://github.com/llvm/llvm-project/pull/175342) | — | excluded | no linked fixing issue |
| clang-tidy | [#171230](https://github.com/llvm/llvm-project/pull/171230) | — | excluded | no linked fixing issue |
| clang-tidy | [#170112](https://github.com/llvm/llvm-project/pull/170112) | — | excluded | no linked fixing issue |
| clang-tidy | [#168153](https://github.com/llvm/llvm-project/pull/168153) | — | excluded | no linked fixing issue |
| clang-tidy | [#165916](https://github.com/llvm/llvm-project/pull/165916) | — | excluded | no linked fixing issue |
| clang-tidy | [#157319](https://github.com/llvm/llvm-project/pull/157319) | #60789 | ready_for_reproduction | drafts/frontend/clang-tidy/60789.json |
| clang-tidy | [#145630](https://github.com/llvm/llvm-project/pull/145630) | #145628 | ready_for_reproduction | drafts/frontend/clang-tidy/145628-c800afd65e12.json |
| clang-tidy | [#127924](https://github.com/llvm/llvm-project/pull/127924) | — | excluded | no linked fixing issue |
| clang-tidy | [#98134](https://github.com/llvm/llvm-project/pull/98134) | — | excluded | no linked fixing issue |
| clang-tidy | [#71950](https://github.com/llvm/llvm-project/pull/71950) | — | excluded | no linked fixing issue |
| csa | [#218651](https://github.com/llvm/llvm-project/pull/218651) | — | excluded | no linked fixing issue |
| csa | [#218617](https://github.com/llvm/llvm-project/pull/218617) | — | excluded | no linked fixing issue |
| csa | [#218572](https://github.com/llvm/llvm-project/pull/218572) | — | excluded | no linked fixing issue |
| csa | [#218472](https://github.com/llvm/llvm-project/pull/218472) | — | excluded | no linked fixing issue |
| csa | [#218442](https://github.com/llvm/llvm-project/pull/218442) | — | excluded | no linked fixing issue |
| csa | [#218092](https://github.com/llvm/llvm-project/pull/218092) | — | excluded | no linked fixing issue |
| csa | [#217962](https://github.com/llvm/llvm-project/pull/217962) | — | excluded | no linked fixing issue |
| csa | [#217938](https://github.com/llvm/llvm-project/pull/217938) | — | excluded | no linked fixing issue |
| csa | [#217799](https://github.com/llvm/llvm-project/pull/217799) | — | excluded | no linked fixing issue |
| csa | [#217319](https://github.com/llvm/llvm-project/pull/217319) | — | excluded | no linked fixing issue |
| csa | [#216946](https://github.com/llvm/llvm-project/pull/216946) | — | excluded | no linked fixing issue |
| csa | [#216729](https://github.com/llvm/llvm-project/pull/216729) | — | excluded | no linked fixing issue |
| csa | [#216541](https://github.com/llvm/llvm-project/pull/216541) | — | excluded | no linked fixing issue |
| csa | [#216526](https://github.com/llvm/llvm-project/pull/216526) | — | excluded | no linked fixing issue |
| csa | [#216462](https://github.com/llvm/llvm-project/pull/216462) | #146838 | excluded | no changed lit test; no concrete reproducer signal |
| csa | [#216244](https://github.com/llvm/llvm-project/pull/216244) | — | excluded | no linked fixing issue |
| csa | [#216229](https://github.com/llvm/llvm-project/pull/216229) | — | excluded | no linked fixing issue |
| csa | [#216077](https://github.com/llvm/llvm-project/pull/216077) | — | excluded | no linked fixing issue |
| csa | [#216049](https://github.com/llvm/llvm-project/pull/216049) | — | excluded | no linked fixing issue |
| csa | [#216008](https://github.com/llvm/llvm-project/pull/216008) | — | excluded | no linked fixing issue |
| csa | [#215905](https://github.com/llvm/llvm-project/pull/215905) | — | excluded | no linked fixing issue |
| csa | [#215828](https://github.com/llvm/llvm-project/pull/215828) | — | excluded | no linked fixing issue |
| csa | [#215651](https://github.com/llvm/llvm-project/pull/215651) | — | excluded | no linked fixing issue |
| csa | [#215409](https://github.com/llvm/llvm-project/pull/215409) | — | excluded | no linked fixing issue |
| csa | [#215349](https://github.com/llvm/llvm-project/pull/215349) | — | excluded | no linked fixing issue |
| csa | [#215240](https://github.com/llvm/llvm-project/pull/215240) | — | excluded | no linked fixing issue |
| csa | [#214553](https://github.com/llvm/llvm-project/pull/214553) | — | excluded | no linked fixing issue |
| csa | [#214540](https://github.com/llvm/llvm-project/pull/214540) | — | excluded | no linked fixing issue |
| csa | [#214530](https://github.com/llvm/llvm-project/pull/214530) | — | excluded | no linked fixing issue |
| csa | [#214463](https://github.com/llvm/llvm-project/pull/214463) | — | excluded | no linked fixing issue |
| csa | [#214462](https://github.com/llvm/llvm-project/pull/214462) | — | excluded | no linked fixing issue |
| csa | [#214208](https://github.com/llvm/llvm-project/pull/214208) | — | excluded | no linked fixing issue |
| csa | [#214102](https://github.com/llvm/llvm-project/pull/214102) | — | excluded | no linked fixing issue |
| csa | [#214008](https://github.com/llvm/llvm-project/pull/214008) | — | excluded | no linked fixing issue |
| csa | [#213991](https://github.com/llvm/llvm-project/pull/213991) | — | excluded | no linked fixing issue |
| csa | [#213957](https://github.com/llvm/llvm-project/pull/213957) | — | excluded | no linked fixing issue |
| csa | [#213779](https://github.com/llvm/llvm-project/pull/213779) | — | excluded | no linked fixing issue |
| csa | [#213678](https://github.com/llvm/llvm-project/pull/213678) | — | excluded | no linked fixing issue |
| csa | [#213342](https://github.com/llvm/llvm-project/pull/213342) | — | excluded | no linked fixing issue |
| csa | [#213281](https://github.com/llvm/llvm-project/pull/213281) | — | excluded | no linked fixing issue |
| csa | [#213113](https://github.com/llvm/llvm-project/pull/213113) | — | excluded | no linked fixing issue |
| csa | [#213092](https://github.com/llvm/llvm-project/pull/213092) | — | excluded | no linked fixing issue |
| csa | [#213048](https://github.com/llvm/llvm-project/pull/213048) | — | excluded | no linked fixing issue |
| csa | [#213030](https://github.com/llvm/llvm-project/pull/213030) | — | excluded | no linked fixing issue |
| csa | [#212883](https://github.com/llvm/llvm-project/pull/212883) | — | excluded | no linked fixing issue |
| csa | [#212847](https://github.com/llvm/llvm-project/pull/212847) | — | excluded | no linked fixing issue |
| csa | [#212804](https://github.com/llvm/llvm-project/pull/212804) | — | excluded | no linked fixing issue |
| csa | [#212254](https://github.com/llvm/llvm-project/pull/212254) | — | excluded | no linked fixing issue |
| csa | [#212158](https://github.com/llvm/llvm-project/pull/212158) | — | excluded | no linked fixing issue |
| csa | [#212124](https://github.com/llvm/llvm-project/pull/212124) | — | excluded | no linked fixing issue |
| csa | [#212116](https://github.com/llvm/llvm-project/pull/212116) | — | excluded | no linked fixing issue |
| csa | [#212115](https://github.com/llvm/llvm-project/pull/212115) | — | excluded | no linked fixing issue |
| csa | [#212053](https://github.com/llvm/llvm-project/pull/212053) | — | excluded | no linked fixing issue |
| csa | [#212050](https://github.com/llvm/llvm-project/pull/212050) | — | excluded | no linked fixing issue |
| csa | [#212024](https://github.com/llvm/llvm-project/pull/212024) | — | excluded | no linked fixing issue |
| csa | [#211983](https://github.com/llvm/llvm-project/pull/211983) | — | excluded | no linked fixing issue |
| csa | [#211877](https://github.com/llvm/llvm-project/pull/211877) | — | excluded | no linked fixing issue |
| csa | [#211865](https://github.com/llvm/llvm-project/pull/211865) | — | excluded | no linked fixing issue |
| csa | [#211857](https://github.com/llvm/llvm-project/pull/211857) | — | excluded | no linked fixing issue |
| csa | [#211818](https://github.com/llvm/llvm-project/pull/211818) | — | excluded | no linked fixing issue |
| csa | [#211582](https://github.com/llvm/llvm-project/pull/211582) | — | excluded | no linked fixing issue |
| csa | [#211552](https://github.com/llvm/llvm-project/pull/211552) | — | excluded | no linked fixing issue |
| csa | [#211518](https://github.com/llvm/llvm-project/pull/211518) | — | excluded | no linked fixing issue |
| csa | [#211517](https://github.com/llvm/llvm-project/pull/211517) | — | excluded | no linked fixing issue |
| csa | [#211515](https://github.com/llvm/llvm-project/pull/211515) | — | excluded | no linked fixing issue |
| csa | [#211489](https://github.com/llvm/llvm-project/pull/211489) | — | excluded | no linked fixing issue |
| csa | [#211432](https://github.com/llvm/llvm-project/pull/211432) | — | excluded | no linked fixing issue |
| csa | [#211342](https://github.com/llvm/llvm-project/pull/211342) | — | excluded | no linked fixing issue |
| csa | [#211304](https://github.com/llvm/llvm-project/pull/211304) | — | excluded | no linked fixing issue |
| csa | [#211045](https://github.com/llvm/llvm-project/pull/211045) | — | excluded | no linked fixing issue |
| csa | [#211038](https://github.com/llvm/llvm-project/pull/211038) | — | excluded | no linked fixing issue |
| csa | [#210945](https://github.com/llvm/llvm-project/pull/210945) | #38934 | excluded | no target-family production source change |
| csa | [#210938](https://github.com/llvm/llvm-project/pull/210938) | — | excluded | no linked fixing issue |
| csa | [#210912](https://github.com/llvm/llvm-project/pull/210912) | — | excluded | no linked fixing issue |
| csa | [#210838](https://github.com/llvm/llvm-project/pull/210838) | — | excluded | no linked fixing issue |
| csa | [#210823](https://github.com/llvm/llvm-project/pull/210823) | — | excluded | no linked fixing issue |
| csa | [#210801](https://github.com/llvm/llvm-project/pull/210801) | — | excluded | no linked fixing issue |
| csa | [#210649](https://github.com/llvm/llvm-project/pull/210649) | #210183 | ready_for_reproduction | drafts/frontend/csa/210183.json |
| csa | [#210525](https://github.com/llvm/llvm-project/pull/210525) | — | excluded | no linked fixing issue |
| csa | [#210411](https://github.com/llvm/llvm-project/pull/210411) | — | excluded | no linked fixing issue |
| csa | [#210195](https://github.com/llvm/llvm-project/pull/210195) | — | excluded | no linked fixing issue |
| csa | [#210180](https://github.com/llvm/llvm-project/pull/210180) | — | excluded | no linked fixing issue |
| csa | [#210167](https://github.com/llvm/llvm-project/pull/210167) | — | excluded | no linked fixing issue |
| csa | [#210154](https://github.com/llvm/llvm-project/pull/210154) | #209905 | ready_for_reproduction | drafts/frontend/csa/209905.json |
| csa | [#209875](https://github.com/llvm/llvm-project/pull/209875) | #206798 | ready_for_reproduction | drafts/frontend/csa/206798.json |
| csa | [#209862](https://github.com/llvm/llvm-project/pull/209862) | — | excluded | no linked fixing issue |
| csa | [#209655](https://github.com/llvm/llvm-project/pull/209655) | #209436 | ready_for_reproduction | drafts/frontend/csa/209436.json |
| csa | [#209564](https://github.com/llvm/llvm-project/pull/209564) | — | excluded | no linked fixing issue |
| csa | [#209519](https://github.com/llvm/llvm-project/pull/209519) | — | excluded | no linked fixing issue |
| csa | [#209443](https://github.com/llvm/llvm-project/pull/209443) | — | excluded | no linked fixing issue |
| csa | [#209354](https://github.com/llvm/llvm-project/pull/209354) | — | excluded | no linked fixing issue |
| csa | [#209263](https://github.com/llvm/llvm-project/pull/209263) | #208107 | ready_for_reproduction | drafts/frontend/csa/208107.json |
| csa | [#209228](https://github.com/llvm/llvm-project/pull/209228) | — | excluded | no linked fixing issue |
| csa | [#209217](https://github.com/llvm/llvm-project/pull/209217) | — | excluded | no linked fixing issue |
| csa | [#209198](https://github.com/llvm/llvm-project/pull/209198) | — | excluded | no linked fixing issue |
| csa | [#209185](https://github.com/llvm/llvm-project/pull/209185) | — | excluded | no linked fixing issue |
| csa | [#209048](https://github.com/llvm/llvm-project/pull/209048) | #173113 | ready_for_reproduction | drafts/frontend/csa/173113.json |
| csa | [#208855](https://github.com/llvm/llvm-project/pull/208855) | — | excluded | no linked fixing issue |
| csa | [#208799](https://github.com/llvm/llvm-project/pull/208799) | — | excluded | no linked fixing issue |
| csa | [#208729](https://github.com/llvm/llvm-project/pull/208729) | — | excluded | no linked fixing issue |
| csa | [#208590](https://github.com/llvm/llvm-project/pull/208590) | — | excluded | no linked fixing issue |
| csa | [#208578](https://github.com/llvm/llvm-project/pull/208578) | — | excluded | no linked fixing issue |
| csa | [#208577](https://github.com/llvm/llvm-project/pull/208577) | — | excluded | no linked fixing issue |
| csa | [#208426](https://github.com/llvm/llvm-project/pull/208426) | — | excluded | no linked fixing issue |
| csa | [#208342](https://github.com/llvm/llvm-project/pull/208342) | — | excluded | no linked fixing issue |
| csa | [#208285](https://github.com/llvm/llvm-project/pull/208285) | — | excluded | more than 30 changed files |
| csa | [#208173](https://github.com/llvm/llvm-project/pull/208173) | — | excluded | no linked fixing issue |
| csa | [#208064](https://github.com/llvm/llvm-project/pull/208064) | — | excluded | no linked fixing issue |
| csa | [#208012](https://github.com/llvm/llvm-project/pull/208012) | — | excluded | no linked fixing issue |
| csa | [#207840](https://github.com/llvm/llvm-project/pull/207840) | — | excluded | no linked fixing issue |
| csa | [#207825](https://github.com/llvm/llvm-project/pull/207825) | — | excluded | more than 30 changed files |
| csa | [#207793](https://github.com/llvm/llvm-project/pull/207793) | #46089 | ready_for_reproduction | drafts/frontend/csa/46089.json |
| csa | [#207726](https://github.com/llvm/llvm-project/pull/207726) | — | excluded | no linked fixing issue |
| csa | [#207596](https://github.com/llvm/llvm-project/pull/207596) | #105512 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| csa | [#207267](https://github.com/llvm/llvm-project/pull/207267) | #203260 | ready_for_reproduction | drafts/frontend/csa/203260.json |
| csa | [#207225](https://github.com/llvm/llvm-project/pull/207225) | — | excluded | no linked fixing issue |
| csa | [#207217](https://github.com/llvm/llvm-project/pull/207217) | — | excluded | no linked fixing issue |
| csa | [#206854](https://github.com/llvm/llvm-project/pull/206854) | — | excluded | no linked fixing issue |
| csa | [#206288](https://github.com/llvm/llvm-project/pull/206288) | — | excluded | no linked fixing issue |
| csa | [#206148](https://github.com/llvm/llvm-project/pull/206148) | — | excluded | no linked fixing issue |
| csa | [#205946](https://github.com/llvm/llvm-project/pull/205946) | — | excluded | no linked fixing issue |
| csa | [#205656](https://github.com/llvm/llvm-project/pull/205656) | — | excluded | no linked fixing issue |
| csa | [#205527](https://github.com/llvm/llvm-project/pull/205527) | — | excluded | no linked fixing issue |
| csa | [#205521](https://github.com/llvm/llvm-project/pull/205521) | — | excluded | no linked fixing issue |
| csa | [#205446](https://github.com/llvm/llvm-project/pull/205446) | — | excluded | no linked fixing issue |
| csa | [#205430](https://github.com/llvm/llvm-project/pull/205430) | — | excluded | no linked fixing issue |
| csa | [#205371](https://github.com/llvm/llvm-project/pull/205371) | — | excluded | no linked fixing issue |
| csa | [#205370](https://github.com/llvm/llvm-project/pull/205370) | — | excluded | no linked fixing issue |
| csa | [#205319](https://github.com/llvm/llvm-project/pull/205319) | — | excluded | no linked fixing issue |
| csa | [#205078](https://github.com/llvm/llvm-project/pull/205078) | #205037 | ready_for_reproduction | drafts/frontend/csa/205037.json |
| csa | [#204994](https://github.com/llvm/llvm-project/pull/204994) | — | excluded | no linked fixing issue |
| csa | [#204830](https://github.com/llvm/llvm-project/pull/204830) | — | excluded | no linked fixing issue |
| csa | [#204697](https://github.com/llvm/llvm-project/pull/204697) | — | excluded | no linked fixing issue |
| csa | [#204557](https://github.com/llvm/llvm-project/pull/204557) | — | excluded | no linked fixing issue |
| csa | [#204482](https://github.com/llvm/llvm-project/pull/204482) | — | excluded | no linked fixing issue |
| csa | [#204409](https://github.com/llvm/llvm-project/pull/204409) | — | excluded | no linked fixing issue |
| csa | [#204371](https://github.com/llvm/llvm-project/pull/204371) | — | excluded | no linked fixing issue |
| csa | [#204354](https://github.com/llvm/llvm-project/pull/204354) | — | excluded | no linked fixing issue |
| csa | [#204259](https://github.com/llvm/llvm-project/pull/204259) | — | excluded | no linked fixing issue |
| csa | [#204236](https://github.com/llvm/llvm-project/pull/204236) | — | excluded | no linked fixing issue |
| csa | [#204218](https://github.com/llvm/llvm-project/pull/204218) | — | excluded | no linked fixing issue |
| csa | [#204207](https://github.com/llvm/llvm-project/pull/204207) | — | excluded | no linked fixing issue |
| csa | [#204187](https://github.com/llvm/llvm-project/pull/204187) | — | excluded | no linked fixing issue |
| csa | [#204027](https://github.com/llvm/llvm-project/pull/204027) | — | excluded | no linked fixing issue |
| csa | [#204018](https://github.com/llvm/llvm-project/pull/204018) | — | excluded | no linked fixing issue |
| csa | [#203633](https://github.com/llvm/llvm-project/pull/203633) | — | excluded | no linked fixing issue |
| csa | [#203345](https://github.com/llvm/llvm-project/pull/203345) | — | excluded | no linked fixing issue |
| csa | [#202724](https://github.com/llvm/llvm-project/pull/202724) | — | excluded | no linked fixing issue |
| csa | [#202709](https://github.com/llvm/llvm-project/pull/202709) | — | excluded | no linked fixing issue |
| csa | [#202675](https://github.com/llvm/llvm-project/pull/202675) | — | excluded | no linked fixing issue |
| csa | [#202662](https://github.com/llvm/llvm-project/pull/202662) | — | excluded | no linked fixing issue |
| csa | [#202580](https://github.com/llvm/llvm-project/pull/202580) | — | excluded | no linked fixing issue |
| csa | [#202473](https://github.com/llvm/llvm-project/pull/202473) | — | excluded | no linked fixing issue |
| csa | [#202452](https://github.com/llvm/llvm-project/pull/202452) | — | excluded | no linked fixing issue |
| csa | [#202088](https://github.com/llvm/llvm-project/pull/202088) | — | excluded | no linked fixing issue |
| csa | [#201987](https://github.com/llvm/llvm-project/pull/201987) | — | excluded | no linked fixing issue |
| csa | [#201946](https://github.com/llvm/llvm-project/pull/201946) | — | excluded | no linked fixing issue |
| csa | [#201864](https://github.com/llvm/llvm-project/pull/201864) | — | excluded | no linked fixing issue |
| csa | [#201544](https://github.com/llvm/llvm-project/pull/201544) | — | excluded | no linked fixing issue |
| csa | [#201373](https://github.com/llvm/llvm-project/pull/201373) | — | excluded | no linked fixing issue |
| csa | [#201147](https://github.com/llvm/llvm-project/pull/201147) | — | excluded | no linked fixing issue |
| csa | [#201123](https://github.com/llvm/llvm-project/pull/201123) | — | excluded | no linked fixing issue |
| csa | [#201093](https://github.com/llvm/llvm-project/pull/201093) | — | excluded | no linked fixing issue |
| csa | [#201044](https://github.com/llvm/llvm-project/pull/201044) | — | excluded | no linked fixing issue |
| csa | [#200912](https://github.com/llvm/llvm-project/pull/200912) | — | excluded | no linked fixing issue |
| csa | [#200837](https://github.com/llvm/llvm-project/pull/200837) | — | excluded | no linked fixing issue |
| csa | [#200634](https://github.com/llvm/llvm-project/pull/200634) | — | excluded | no linked fixing issue |
| csa | [#200357](https://github.com/llvm/llvm-project/pull/200357) | — | excluded | no linked fixing issue |
| csa | [#200309](https://github.com/llvm/llvm-project/pull/200309) | — | excluded | no linked fixing issue |
| csa | [#200294](https://github.com/llvm/llvm-project/pull/200294) | — | excluded | no linked fixing issue |
| csa | [#200253](https://github.com/llvm/llvm-project/pull/200253) | — | excluded | no linked fixing issue |
| csa | [#200044](https://github.com/llvm/llvm-project/pull/200044) | #199271 | ready_for_reproduction | drafts/frontend/csa/199271.json |
| csa | [#199528](https://github.com/llvm/llvm-project/pull/199528) | — | excluded | more than 30 changed files |
| csa | [#199473](https://github.com/llvm/llvm-project/pull/199473) | — | excluded | no linked fixing issue |
| csa | [#199184](https://github.com/llvm/llvm-project/pull/199184) | — | excluded | no linked fixing issue |
| csa | [#199131](https://github.com/llvm/llvm-project/pull/199131) | #198903 | excluded | no target-family production source change |
| csa | [#199131](https://github.com/llvm/llvm-project/pull/199131) | #169302 | excluded | no target-family production source change |
| csa | [#198950](https://github.com/llvm/llvm-project/pull/198950) | — | excluded | no linked fixing issue |
| csa | [#198713](https://github.com/llvm/llvm-project/pull/198713) | — | excluded | no linked fixing issue |
| csa | [#198709](https://github.com/llvm/llvm-project/pull/198709) | — | excluded | no linked fixing issue |
| csa | [#198695](https://github.com/llvm/llvm-project/pull/198695) | — | excluded | no linked fixing issue |
| csa | [#198688](https://github.com/llvm/llvm-project/pull/198688) | — | excluded | no linked fixing issue |
| csa | [#198618](https://github.com/llvm/llvm-project/pull/198618) | — | excluded | no linked fixing issue |
| csa | [#198582](https://github.com/llvm/llvm-project/pull/198582) | — | excluded | no linked fixing issue |
| csa | [#198454](https://github.com/llvm/llvm-project/pull/198454) | — | excluded | no linked fixing issue |
| csa | [#198436](https://github.com/llvm/llvm-project/pull/198436) | — | excluded | no linked fixing issue |
| csa | [#198346](https://github.com/llvm/llvm-project/pull/198346) | — | excluded | no linked fixing issue |
| csa | [#198345](https://github.com/llvm/llvm-project/pull/198345) | — | excluded | no linked fixing issue |
| csa | [#197933](https://github.com/llvm/llvm-project/pull/197933) | — | excluded | no linked fixing issue |
| csa | [#197407](https://github.com/llvm/llvm-project/pull/197407) | — | excluded | no linked fixing issue |
| csa | [#196980](https://github.com/llvm/llvm-project/pull/196980) | — | excluded | no linked fixing issue |
| csa | [#196974](https://github.com/llvm/llvm-project/pull/196974) | — | excluded | no linked fixing issue |
| csa | [#196602](https://github.com/llvm/llvm-project/pull/196602) | #137157 | ready_for_reproduction | drafts/frontend/csa/137157.json |
| csa | [#196313](https://github.com/llvm/llvm-project/pull/196313) | — | excluded | no linked fixing issue |
| csa | [#196298](https://github.com/llvm/llvm-project/pull/196298) | — | excluded | no linked fixing issue |
| csa | [#196292](https://github.com/llvm/llvm-project/pull/196292) | — | excluded | no linked fixing issue |
| csa | [#196124](https://github.com/llvm/llvm-project/pull/196124) | — | excluded | no linked fixing issue |
| csa | [#195993](https://github.com/llvm/llvm-project/pull/195993) | — | excluded | no linked fixing issue |
| csa | [#195802](https://github.com/llvm/llvm-project/pull/195802) | — | excluded | no linked fixing issue |
| csa | [#195196](https://github.com/llvm/llvm-project/pull/195196) | — | excluded | no linked fixing issue |
| csa | [#194857](https://github.com/llvm/llvm-project/pull/194857) | — | excluded | no linked fixing issue |
| csa | [#194843](https://github.com/llvm/llvm-project/pull/194843) | — | excluded | no linked fixing issue |
| csa | [#194539](https://github.com/llvm/llvm-project/pull/194539) | — | excluded | no linked fixing issue |
| csa | [#194459](https://github.com/llvm/llvm-project/pull/194459) | — | excluded | no linked fixing issue |
| csa | [#194448](https://github.com/llvm/llvm-project/pull/194448) | — | excluded | no linked fixing issue |
| csa | [#194297](https://github.com/llvm/llvm-project/pull/194297) | — | excluded | no linked fixing issue |
| csa | [#194174](https://github.com/llvm/llvm-project/pull/194174) | #194136 | excluded | no changed lit test |
| csa | [#193535](https://github.com/llvm/llvm-project/pull/193535) | — | excluded | no linked fixing issue |
| csa | [#193456](https://github.com/llvm/llvm-project/pull/193456) | #59382 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| csa | [#193295](https://github.com/llvm/llvm-project/pull/193295) | — | excluded | no linked fixing issue |
| csa | [#193089](https://github.com/llvm/llvm-project/pull/193089) | — | excluded | no linked fixing issue |
| csa | [#193001](https://github.com/llvm/llvm-project/pull/193001) | — | excluded | no linked fixing issue |
| csa | [#192813](https://github.com/llvm/llvm-project/pull/192813) | — | excluded | no linked fixing issue |
| csa | [#192738](https://github.com/llvm/llvm-project/pull/192738) | — | excluded | no linked fixing issue |
| csa | [#192252](https://github.com/llvm/llvm-project/pull/192252) | — | excluded | no linked fixing issue |
| csa | [#192187](https://github.com/llvm/llvm-project/pull/192187) | — | excluded | no linked fixing issue |
| csa | [#192024](https://github.com/llvm/llvm-project/pull/192024) | — | excluded | no linked fixing issue |
| csa | [#191880](https://github.com/llvm/llvm-project/pull/191880) | — | excluded | no linked fixing issue |
| csa | [#191489](https://github.com/llvm/llvm-project/pull/191489) | — | excluded | no linked fixing issue |
| csa | [#191333](https://github.com/llvm/llvm-project/pull/191333) | — | excluded | no linked fixing issue |
| csa | [#191197](https://github.com/llvm/llvm-project/pull/191197) | — | excluded | no linked fixing issue |
| csa | [#191168](https://github.com/llvm/llvm-project/pull/191168) | — | excluded | no linked fixing issue |
| csa | [#191162](https://github.com/llvm/llvm-project/pull/191162) | — | excluded | no linked fixing issue |
| csa | [#191061](https://github.com/llvm/llvm-project/pull/191061) | #190457 | ready_for_reproduction | drafts/frontend/csa/190457.json |
| csa | [#191058](https://github.com/llvm/llvm-project/pull/191058) | — | excluded | no linked fixing issue |
| csa | [#191005](https://github.com/llvm/llvm-project/pull/191005) | — | excluded | no linked fixing issue |
| csa | [#190909](https://github.com/llvm/llvm-project/pull/190909) | — | excluded | no linked fixing issue |
| csa | [#190570](https://github.com/llvm/llvm-project/pull/190570) | — | excluded | no linked fixing issue |
| csa | [#190397](https://github.com/llvm/llvm-project/pull/190397) | — | excluded | no linked fixing issue |
| csa | [#190335](https://github.com/llvm/llvm-project/pull/190335) | — | excluded | no linked fixing issue |
| csa | [#190155](https://github.com/llvm/llvm-project/pull/190155) | — | excluded | no linked fixing issue |
| csa | [#190145](https://github.com/llvm/llvm-project/pull/190145) | — | excluded | no linked fixing issue |
| csa | [#190131](https://github.com/llvm/llvm-project/pull/190131) | #187925 | ready_for_reproduction | drafts/frontend/csa/187925.json |
| csa | [#189681](https://github.com/llvm/llvm-project/pull/189681) | — | excluded | no linked fixing issue |
| csa | [#189361](https://github.com/llvm/llvm-project/pull/189361) | — | excluded | no linked fixing issue |
| csa | [#189319](https://github.com/llvm/llvm-project/pull/189319) | — | excluded | no linked fixing issue |
| csa | [#189064](https://github.com/llvm/llvm-project/pull/189064) | — | excluded | no linked fixing issue |
| csa | [#188881](https://github.com/llvm/llvm-project/pull/188881) | — | excluded | no linked fixing issue |
| csa | [#188795](https://github.com/llvm/llvm-project/pull/188795) | — | excluded | no linked fixing issue |
| csa | [#188773](https://github.com/llvm/llvm-project/pull/188773) | — | excluded | no linked fixing issue |
| csa | [#188760](https://github.com/llvm/llvm-project/pull/188760) | — | excluded | no linked fixing issue |
| csa | [#188709](https://github.com/llvm/llvm-project/pull/188709) | — | excluded | no linked fixing issue |
| csa | [#188683](https://github.com/llvm/llvm-project/pull/188683) | — | excluded | no linked fixing issue |
| csa | [#188674](https://github.com/llvm/llvm-project/pull/188674) | — | excluded | no linked fixing issue |
| csa | [#188654](https://github.com/llvm/llvm-project/pull/188654) | — | excluded | no linked fixing issue |
| csa | [#188162](https://github.com/llvm/llvm-project/pull/188162) | — | excluded | no linked fixing issue |
| csa | [#188096](https://github.com/llvm/llvm-project/pull/188096) | — | excluded | no linked fixing issue |
| csa | [#187742](https://github.com/llvm/llvm-project/pull/187742) | — | excluded | no linked fixing issue |
| csa | [#187646](https://github.com/llvm/llvm-project/pull/187646) | — | excluded | no linked fixing issue |
| csa | [#187530](https://github.com/llvm/llvm-project/pull/187530) | — | excluded | no linked fixing issue |
| csa | [#187343](https://github.com/llvm/llvm-project/pull/187343) | — | excluded | no linked fixing issue |
| csa | [#187333](https://github.com/llvm/llvm-project/pull/187333) | — | excluded | no linked fixing issue |
| csa | [#187156](https://github.com/llvm/llvm-project/pull/187156) | — | excluded | no linked fixing issue |
| csa | [#187080](https://github.com/llvm/llvm-project/pull/187080) | — | excluded | no linked fixing issue |
| csa | [#187043](https://github.com/llvm/llvm-project/pull/187043) | — | excluded | no linked fixing issue |
| csa | [#187020](https://github.com/llvm/llvm-project/pull/187020) | — | excluded | no linked fixing issue |
| csa | [#186852](https://github.com/llvm/llvm-project/pull/186852) | — | excluded | no linked fixing issue |
| csa | [#186802](https://github.com/llvm/llvm-project/pull/186802) | — | excluded | no linked fixing issue |
| csa | [#186614](https://github.com/llvm/llvm-project/pull/186614) | — | excluded | no linked fixing issue |
| csa | [#186522](https://github.com/llvm/llvm-project/pull/186522) | #142230 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| csa | [#186463](https://github.com/llvm/llvm-project/pull/186463) | — | excluded | no linked fixing issue |
| csa | [#186447](https://github.com/llvm/llvm-project/pull/186447) | — | excluded | no linked fixing issue |
| csa | [#186303](https://github.com/llvm/llvm-project/pull/186303) | — | excluded | no linked fixing issue |
| csa | [#186209](https://github.com/llvm/llvm-project/pull/186209) | — | excluded | no linked fixing issue |
| csa | [#186201](https://github.com/llvm/llvm-project/pull/186201) | — | excluded | no linked fixing issue |
| csa | [#186186](https://github.com/llvm/llvm-project/pull/186186) | — | excluded | no linked fixing issue |
| csa | [#186169](https://github.com/llvm/llvm-project/pull/186169) | — | excluded | no linked fixing issue |
| csa | [#185651](https://github.com/llvm/llvm-project/pull/185651) | — | excluded | no linked fixing issue |
| csa | [#185631](https://github.com/llvm/llvm-project/pull/185631) | — | excluded | no linked fixing issue |
| csa | [#185616](https://github.com/llvm/llvm-project/pull/185616) | — | excluded | no linked fixing issue |
| csa | [#185575](https://github.com/llvm/llvm-project/pull/185575) | — | excluded | no linked fixing issue |
| csa | [#185499](https://github.com/llvm/llvm-project/pull/185499) | — | excluded | no linked fixing issue |
| csa | [#185429](https://github.com/llvm/llvm-project/pull/185429) | — | excluded | no linked fixing issue |
| csa | [#185428](https://github.com/llvm/llvm-project/pull/185428) | — | excluded | no linked fixing issue |
| csa | [#185414](https://github.com/llvm/llvm-project/pull/185414) | — | excluded | no linked fixing issue |
| csa | [#185391](https://github.com/llvm/llvm-project/pull/185391) | — | excluded | no linked fixing issue |
| csa | [#185122](https://github.com/llvm/llvm-project/pull/185122) | — | excluded | no linked fixing issue |
| csa | [#185020](https://github.com/llvm/llvm-project/pull/185020) | — | excluded | no linked fixing issue |
| csa | [#184742](https://github.com/llvm/llvm-project/pull/184742) | — | excluded | no linked fixing issue |
| csa | [#184713](https://github.com/llvm/llvm-project/pull/184713) | — | excluded | no linked fixing issue |
| csa | [#184563](https://github.com/llvm/llvm-project/pull/184563) | — | excluded | no linked fixing issue |
| csa | [#184421](https://github.com/llvm/llvm-project/pull/184421) | — | excluded | no linked fixing issue |
| csa | [#184349](https://github.com/llvm/llvm-project/pull/184349) | — | excluded | no linked fixing issue |
| csa | [#184243](https://github.com/llvm/llvm-project/pull/184243) | — | excluded | no linked fixing issue |
| csa | [#184208](https://github.com/llvm/llvm-project/pull/184208) | — | excluded | no linked fixing issue |
| csa | [#184183](https://github.com/llvm/llvm-project/pull/184183) | #184178 | ready_for_reproduction | drafts/frontend/csa/184178.json |
| csa | [#184144](https://github.com/llvm/llvm-project/pull/184144) | — | excluded | no linked fixing issue |
| csa | [#183970](https://github.com/llvm/llvm-project/pull/183970) | — | excluded | no linked fixing issue |
| csa | [#183727](https://github.com/llvm/llvm-project/pull/183727) | #182659 | ready_for_reproduction | drafts/frontend/csa/182659.json |
| csa | [#183724](https://github.com/llvm/llvm-project/pull/183724) | — | excluded | no linked fixing issue |
| csa | [#183711](https://github.com/llvm/llvm-project/pull/183711) | — | excluded | no linked fixing issue |
| csa | [#183583](https://github.com/llvm/llvm-project/pull/183583) | #183344 | ready_for_reproduction | drafts/frontend/csa/183344.json |
| csa | [#183540](https://github.com/llvm/llvm-project/pull/183540) | — | excluded | no linked fixing issue |
| csa | [#183478](https://github.com/llvm/llvm-project/pull/183478) | — | excluded | no linked fixing issue |
| csa | [#183477](https://github.com/llvm/llvm-project/pull/183477) | — | excluded | no linked fixing issue |
| csa | [#183365](https://github.com/llvm/llvm-project/pull/183365) | — | excluded | no linked fixing issue |
| csa | [#183354](https://github.com/llvm/llvm-project/pull/183354) | — | excluded | no linked fixing issue |
| csa | [#183278](https://github.com/llvm/llvm-project/pull/183278) | — | excluded | no linked fixing issue |
| csa | [#183034](https://github.com/llvm/llvm-project/pull/183034) | — | excluded | no linked fixing issue |
| csa | [#183004](https://github.com/llvm/llvm-project/pull/183004) | #83728 | excluded | no target-family production source change |
| csa | [#182377](https://github.com/llvm/llvm-project/pull/182377) | — | excluded | no linked fixing issue |
| csa | [#178054](https://github.com/llvm/llvm-project/pull/178054) | — | excluded | no linked fixing issue |
| csa | [#169680](https://github.com/llvm/llvm-project/pull/169680) | — | excluded | no linked fixing issue |
| csa | [#169504](https://github.com/llvm/llvm-project/pull/169504) | — | excluded | no linked fixing issue |
| csa | [#168153](https://github.com/llvm/llvm-project/pull/168153) | — | excluded | no linked fixing issue |
| csa | [#160569](https://github.com/llvm/llvm-project/pull/160569) | — | excluded | no linked fixing issue |
| middle | [#191524](https://github.com/llvm/llvm-project/pull/191524) | — | excluded | no linked fixing issue |
| middle | [#191517](https://github.com/llvm/llvm-project/pull/191517) | — | excluded | no linked fixing issue |
| middle | [#191505](https://github.com/llvm/llvm-project/pull/191505) | #191036 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#191443](https://github.com/llvm/llvm-project/pull/191443) | #191382 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#191431](https://github.com/llvm/llvm-project/pull/191431) | — | excluded | no linked fixing issue |
| middle | [#191375](https://github.com/llvm/llvm-project/pull/191375) | — | excluded | no linked fixing issue |
| middle | [#191293](https://github.com/llvm/llvm-project/pull/191293) | — | excluded | no linked fixing issue |
| middle | [#191286](https://github.com/llvm/llvm-project/pull/191286) | — | excluded | no linked fixing issue |
| middle | [#191267](https://github.com/llvm/llvm-project/pull/191267) | — | excluded | no linked fixing issue |
| middle | [#191250](https://github.com/llvm/llvm-project/pull/191250) | — | excluded | no linked fixing issue |
| middle | [#191242](https://github.com/llvm/llvm-project/pull/191242) | — | excluded | no linked fixing issue |
| middle | [#191240](https://github.com/llvm/llvm-project/pull/191240) | — | excluded | no linked fixing issue |
| middle | [#191213](https://github.com/llvm/llvm-project/pull/191213) | — | excluded | no linked fixing issue |
| middle | [#191192](https://github.com/llvm/llvm-project/pull/191192) | — | excluded | no linked fixing issue |
| middle | [#191182](https://github.com/llvm/llvm-project/pull/191182) | #190538 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#191181](https://github.com/llvm/llvm-project/pull/191181) | — | excluded | no linked fixing issue |
| middle | [#191180](https://github.com/llvm/llvm-project/pull/191180) | #191157 | ready_for_reproduction | drafts/middle/191157.json |
| middle | [#191176](https://github.com/llvm/llvm-project/pull/191176) | — | excluded | no linked fixing issue |
| middle | [#191166](https://github.com/llvm/llvm-project/pull/191166) | — | excluded | no linked fixing issue |
| middle | [#191163](https://github.com/llvm/llvm-project/pull/191163) | — | excluded | no linked fixing issue |
| middle | [#191153](https://github.com/llvm/llvm-project/pull/191153) | — | excluded | no linked fixing issue |
| middle | [#191143](https://github.com/llvm/llvm-project/pull/191143) | — | excluded | no linked fixing issue |
| middle | [#191055](https://github.com/llvm/llvm-project/pull/191055) | — | excluded | no linked fixing issue |
| middle | [#191053](https://github.com/llvm/llvm-project/pull/191053) | — | excluded | no linked fixing issue |
| middle | [#191049](https://github.com/llvm/llvm-project/pull/191049) | — | excluded | no linked fixing issue |
| middle | [#191047](https://github.com/llvm/llvm-project/pull/191047) | — | excluded | no linked fixing issue |
| middle | [#191033](https://github.com/llvm/llvm-project/pull/191033) | — | excluded | no linked fixing issue |
| middle | [#191030](https://github.com/llvm/llvm-project/pull/191030) | — | excluded | no linked fixing issue |
| middle | [#191028](https://github.com/llvm/llvm-project/pull/191028) | — | excluded | no linked fixing issue |
| middle | [#191009](https://github.com/llvm/llvm-project/pull/191009) | — | excluded | no linked fixing issue |
| middle | [#191006](https://github.com/llvm/llvm-project/pull/191006) | — | excluded | no linked fixing issue |
| middle | [#190993](https://github.com/llvm/llvm-project/pull/190993) | — | excluded | no linked fixing issue |
| middle | [#190982](https://github.com/llvm/llvm-project/pull/190982) | #190901 | ready_for_reproduction | drafts/middle/190901.json |
| middle | [#190980](https://github.com/llvm/llvm-project/pull/190980) | — | excluded | no linked fixing issue |
| middle | [#190952](https://github.com/llvm/llvm-project/pull/190952) | — | excluded | no linked fixing issue |
| middle | [#190876](https://github.com/llvm/llvm-project/pull/190876) | #186926 | ready_for_reproduction | drafts/middle/186926.json |
| middle | [#190852](https://github.com/llvm/llvm-project/pull/190852) | #188897 | excluded | no changed lit test |
| middle | [#190849](https://github.com/llvm/llvm-project/pull/190849) | — | excluded | no linked fixing issue |
| middle | [#190844](https://github.com/llvm/llvm-project/pull/190844) | — | excluded | no linked fixing issue |
| middle | [#190839](https://github.com/llvm/llvm-project/pull/190839) | — | excluded | no linked fixing issue |
| middle | [#190837](https://github.com/llvm/llvm-project/pull/190837) | — | excluded | no linked fixing issue |
| middle | [#190824](https://github.com/llvm/llvm-project/pull/190824) | — | excluded | no linked fixing issue |
| middle | [#190794](https://github.com/llvm/llvm-project/pull/190794) | — | excluded | no linked fixing issue |
| middle | [#190786](https://github.com/llvm/llvm-project/pull/190786) | — | excluded | no linked fixing issue |
| middle | [#190780](https://github.com/llvm/llvm-project/pull/190780) | — | excluded | no linked fixing issue |
| middle | [#190770](https://github.com/llvm/llvm-project/pull/190770) | — | excluded | no linked fixing issue |
| middle | [#190753](https://github.com/llvm/llvm-project/pull/190753) | — | excluded | no linked fixing issue |
| middle | [#190700](https://github.com/llvm/llvm-project/pull/190700) | #186926 | ready_for_reproduction | drafts/middle/186926-82505fbfc870.json |
| middle | [#190669](https://github.com/llvm/llvm-project/pull/190669) | — | excluded | no linked fixing issue |
| middle | [#190666](https://github.com/llvm/llvm-project/pull/190666) | — | excluded | no linked fixing issue |
| middle | [#190651](https://github.com/llvm/llvm-project/pull/190651) | — | excluded | no linked fixing issue |
| middle | [#190640](https://github.com/llvm/llvm-project/pull/190640) | — | excluded | no linked fixing issue |
| middle | [#190638](https://github.com/llvm/llvm-project/pull/190638) | — | excluded | no linked fixing issue |
| middle | [#190620](https://github.com/llvm/llvm-project/pull/190620) | #188035 | ready_for_reproduction | drafts/middle/188035.json |
| middle | [#190609](https://github.com/llvm/llvm-project/pull/190609) | — | excluded | no linked fixing issue |
| middle | [#190608](https://github.com/llvm/llvm-project/pull/190608) | — | excluded | no linked fixing issue |
| middle | [#190586](https://github.com/llvm/llvm-project/pull/190586) | — | excluded | no linked fixing issue |
| middle | [#190559](https://github.com/llvm/llvm-project/pull/190559) | — | excluded | no linked fixing issue |
| middle | [#190554](https://github.com/llvm/llvm-project/pull/190554) | — | excluded | no linked fixing issue |
| middle | [#190553](https://github.com/llvm/llvm-project/pull/190553) | — | excluded | no linked fixing issue |
| middle | [#190550](https://github.com/llvm/llvm-project/pull/190550) | #190503 | ready_for_reproduction | drafts/middle/190503.json |
| middle | [#190548](https://github.com/llvm/llvm-project/pull/190548) | — | excluded | no linked fixing issue |
| middle | [#190547](https://github.com/llvm/llvm-project/pull/190547) | — | excluded | no linked fixing issue |
| middle | [#190537](https://github.com/llvm/llvm-project/pull/190537) | — | excluded | no linked fixing issue |
| middle | [#190536](https://github.com/llvm/llvm-project/pull/190536) | — | excluded | no linked fixing issue |
| middle | [#190534](https://github.com/llvm/llvm-project/pull/190534) | — | excluded | no linked fixing issue |
| middle | [#190510](https://github.com/llvm/llvm-project/pull/190510) | — | excluded | no linked fixing issue |
| middle | [#190506](https://github.com/llvm/llvm-project/pull/190506) | — | excluded | no linked fixing issue |
| middle | [#190472](https://github.com/llvm/llvm-project/pull/190472) | — | excluded | no linked fixing issue |
| middle | [#190469](https://github.com/llvm/llvm-project/pull/190469) | — | excluded | no linked fixing issue |
| middle | [#190468](https://github.com/llvm/llvm-project/pull/190468) | — | excluded | no linked fixing issue |
| middle | [#190463](https://github.com/llvm/llvm-project/pull/190463) | — | excluded | no linked fixing issue |
| middle | [#190454](https://github.com/llvm/llvm-project/pull/190454) | — | excluded | no linked fixing issue |
| middle | [#190442](https://github.com/llvm/llvm-project/pull/190442) | — | excluded | no linked fixing issue |
| middle | [#190434](https://github.com/llvm/llvm-project/pull/190434) | — | excluded | no linked fixing issue |
| middle | [#190403](https://github.com/llvm/llvm-project/pull/190403) | — | excluded | no linked fixing issue |
| middle | [#190395](https://github.com/llvm/llvm-project/pull/190395) | — | excluded | no linked fixing issue |
| middle | [#190393](https://github.com/llvm/llvm-project/pull/190393) | — | excluded | no linked fixing issue |
| middle | [#190385](https://github.com/llvm/llvm-project/pull/190385) | — | excluded | no linked fixing issue |
| middle | [#190368](https://github.com/llvm/llvm-project/pull/190368) | — | excluded | no linked fixing issue |
| middle | [#190367](https://github.com/llvm/llvm-project/pull/190367) | — | excluded | no linked fixing issue |
| middle | [#190365](https://github.com/llvm/llvm-project/pull/190365) | #190072 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#190355](https://github.com/llvm/llvm-project/pull/190355) | — | excluded | no linked fixing issue |
| middle | [#190352](https://github.com/llvm/llvm-project/pull/190352) | — | excluded | no linked fixing issue |
| middle | [#190350](https://github.com/llvm/llvm-project/pull/190350) | #189183 | excluded | no target-family production source change |
| middle | [#190338](https://github.com/llvm/llvm-project/pull/190338) | — | excluded | no linked fixing issue |
| middle | [#190331](https://github.com/llvm/llvm-project/pull/190331) | — | excluded | no linked fixing issue |
| middle | [#190327](https://github.com/llvm/llvm-project/pull/190327) | — | excluded | no linked fixing issue |
| middle | [#190279](https://github.com/llvm/llvm-project/pull/190279) | #187381 | ready_for_reproduction | drafts/middle/187381.json |
| middle | [#190269](https://github.com/llvm/llvm-project/pull/190269) | — | excluded | no linked fixing issue |
| middle | [#190263](https://github.com/llvm/llvm-project/pull/190263) | — | excluded | no linked fixing issue |
| middle | [#190262](https://github.com/llvm/llvm-project/pull/190262) | — | excluded | no linked fixing issue |
| middle | [#190254](https://github.com/llvm/llvm-project/pull/190254) | — | excluded | no linked fixing issue |
| middle | [#190251](https://github.com/llvm/llvm-project/pull/190251) | — | excluded | no linked fixing issue |
| middle | [#190235](https://github.com/llvm/llvm-project/pull/190235) | — | excluded | no linked fixing issue |
| middle | [#190228](https://github.com/llvm/llvm-project/pull/190228) | — | excluded | no linked fixing issue |
| middle | [#190226](https://github.com/llvm/llvm-project/pull/190226) | — | excluded | no linked fixing issue |
| middle | [#190214](https://github.com/llvm/llvm-project/pull/190214) | — | excluded | no linked fixing issue |
| middle | [#190210](https://github.com/llvm/llvm-project/pull/190210) | — | excluded | no linked fixing issue |
| middle | [#190199](https://github.com/llvm/llvm-project/pull/190199) | — | excluded | no linked fixing issue |
| middle | [#190192](https://github.com/llvm/llvm-project/pull/190192) | #190187 | ready_for_reproduction | drafts/middle/190187.json |
| middle | [#190182](https://github.com/llvm/llvm-project/pull/190182) | — | excluded | no linked fixing issue |
| middle | [#190181](https://github.com/llvm/llvm-project/pull/190181) | — | excluded | no linked fixing issue |
| middle | [#190176](https://github.com/llvm/llvm-project/pull/190176) | — | excluded | no linked fixing issue |
| middle | [#190168](https://github.com/llvm/llvm-project/pull/190168) | — | excluded | no linked fixing issue |
| middle | [#190162](https://github.com/llvm/llvm-project/pull/190162) | — | excluded | no linked fixing issue |
| middle | [#190149](https://github.com/llvm/llvm-project/pull/190149) | — | excluded | no linked fixing issue |
| middle | [#190124](https://github.com/llvm/llvm-project/pull/190124) | — | excluded | no linked fixing issue |
| middle | [#190118](https://github.com/llvm/llvm-project/pull/190118) | — | excluded | no linked fixing issue |
| middle | [#190092](https://github.com/llvm/llvm-project/pull/190092) | #186926 | ready_for_reproduction | drafts/middle/186926-72d4ce9889a0.json |
| middle | [#190040](https://github.com/llvm/llvm-project/pull/190040) | — | excluded | no linked fixing issue |
| middle | [#190038](https://github.com/llvm/llvm-project/pull/190038) | — | excluded | no linked fixing issue |
| middle | [#190032](https://github.com/llvm/llvm-project/pull/190032) | — | excluded | no linked fixing issue |
| middle | [#190027](https://github.com/llvm/llvm-project/pull/190027) | — | excluded | no linked fixing issue |
| middle | [#190024](https://github.com/llvm/llvm-project/pull/190024) | — | excluded | no linked fixing issue |
| middle | [#190011](https://github.com/llvm/llvm-project/pull/190011) | — | excluded | no linked fixing issue |
| middle | [#189994](https://github.com/llvm/llvm-project/pull/189994) | — | excluded | no linked fixing issue |
| middle | [#189992](https://github.com/llvm/llvm-project/pull/189992) | — | excluded | more than 30 changed files |
| middle | [#189991](https://github.com/llvm/llvm-project/pull/189991) | — | excluded | no linked fixing issue |
| middle | [#189976](https://github.com/llvm/llvm-project/pull/189976) | — | excluded | no linked fixing issue |
| middle | [#189963](https://github.com/llvm/llvm-project/pull/189963) | — | excluded | no linked fixing issue |
| middle | [#189956](https://github.com/llvm/llvm-project/pull/189956) | — | excluded | no linked fixing issue |
| middle | [#189952](https://github.com/llvm/llvm-project/pull/189952) | — | excluded | no linked fixing issue |
| middle | [#189951](https://github.com/llvm/llvm-project/pull/189951) | — | excluded | no linked fixing issue |
| middle | [#189948](https://github.com/llvm/llvm-project/pull/189948) | — | excluded | no linked fixing issue |
| middle | [#189941](https://github.com/llvm/llvm-project/pull/189941) | — | excluded | no linked fixing issue |
| middle | [#189935](https://github.com/llvm/llvm-project/pull/189935) | — | excluded | no linked fixing issue |
| middle | [#189929](https://github.com/llvm/llvm-project/pull/189929) | — | excluded | no linked fixing issue |
| middle | [#189922](https://github.com/llvm/llvm-project/pull/189922) | — | excluded | no linked fixing issue |
| middle | [#189917](https://github.com/llvm/llvm-project/pull/189917) | — | excluded | no linked fixing issue |
| middle | [#189916](https://github.com/llvm/llvm-project/pull/189916) | #189800 | excluded | no target-family production source change; no changed lit test |
| middle | [#189916](https://github.com/llvm/llvm-project/pull/189916) | #189289 | excluded | no target-family production source change; no changed lit test |
| middle | [#189916](https://github.com/llvm/llvm-project/pull/189916) | #189234 | excluded | no target-family production source change; no changed lit test |
| middle | [#189916](https://github.com/llvm/llvm-project/pull/189916) | #189180 | excluded | no target-family production source change; no changed lit test |
| middle | [#189790](https://github.com/llvm/llvm-project/pull/189790) | — | excluded | no linked fixing issue |
| middle | [#189784](https://github.com/llvm/llvm-project/pull/189784) | — | excluded | no linked fixing issue |
| middle | [#189769](https://github.com/llvm/llvm-project/pull/189769) | — | excluded | no linked fixing issue |
| middle | [#189768](https://github.com/llvm/llvm-project/pull/189768) | — | excluded | no linked fixing issue |
| middle | [#189763](https://github.com/llvm/llvm-project/pull/189763) | — | excluded | no linked fixing issue |
| middle | [#189746](https://github.com/llvm/llvm-project/pull/189746) | — | excluded | no linked fixing issue |
| middle | [#189740](https://github.com/llvm/llvm-project/pull/189740) | — | excluded | no linked fixing issue |
| middle | [#189739](https://github.com/llvm/llvm-project/pull/189739) | — | excluded | no linked fixing issue |
| middle | [#189716](https://github.com/llvm/llvm-project/pull/189716) | — | excluded | no linked fixing issue |
| middle | [#189705](https://github.com/llvm/llvm-project/pull/189705) | — | excluded | no linked fixing issue |
| middle | [#189703](https://github.com/llvm/llvm-project/pull/189703) | — | excluded | no linked fixing issue |
| middle | [#189692](https://github.com/llvm/llvm-project/pull/189692) | — | excluded | no linked fixing issue |
| middle | [#189687](https://github.com/llvm/llvm-project/pull/189687) | — | excluded | no linked fixing issue |
| middle | [#189680](https://github.com/llvm/llvm-project/pull/189680) | — | excluded | no linked fixing issue |
| middle | [#189637](https://github.com/llvm/llvm-project/pull/189637) | — | excluded | no linked fixing issue |
| middle | [#189615](https://github.com/llvm/llvm-project/pull/189615) | — | excluded | no linked fixing issue |
| middle | [#189600](https://github.com/llvm/llvm-project/pull/189600) | #187928 | ready_for_reproduction | drafts/middle/187928.json |
| middle | [#189581](https://github.com/llvm/llvm-project/pull/189581) | — | excluded | no linked fixing issue |
| middle | [#189578](https://github.com/llvm/llvm-project/pull/189578) | — | excluded | no linked fixing issue |
| middle | [#189577](https://github.com/llvm/llvm-project/pull/189577) | — | excluded | no linked fixing issue |
| middle | [#189572](https://github.com/llvm/llvm-project/pull/189572) | — | excluded | no linked fixing issue |
| middle | [#189564](https://github.com/llvm/llvm-project/pull/189564) | — | excluded | no linked fixing issue |
| middle | [#189551](https://github.com/llvm/llvm-project/pull/189551) | — | excluded | no linked fixing issue |
| middle | [#189537](https://github.com/llvm/llvm-project/pull/189537) | — | excluded | no linked fixing issue |
| middle | [#189536](https://github.com/llvm/llvm-project/pull/189536) | — | excluded | no linked fixing issue |
| middle | [#189535](https://github.com/llvm/llvm-project/pull/189535) | — | excluded | no linked fixing issue |
| middle | [#189521](https://github.com/llvm/llvm-project/pull/189521) | — | excluded | no linked fixing issue |
| middle | [#189502](https://github.com/llvm/llvm-project/pull/189502) | — | excluded | no linked fixing issue |
| middle | [#189468](https://github.com/llvm/llvm-project/pull/189468) | — | excluded | no linked fixing issue |
| middle | [#189461](https://github.com/llvm/llvm-project/pull/189461) | — | excluded | no linked fixing issue |
| middle | [#189452](https://github.com/llvm/llvm-project/pull/189452) | #187902 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#189448](https://github.com/llvm/llvm-project/pull/189448) | — | excluded | no linked fixing issue |
| middle | [#189430](https://github.com/llvm/llvm-project/pull/189430) | — | excluded | no linked fixing issue |
| middle | [#189428](https://github.com/llvm/llvm-project/pull/189428) | — | excluded | no linked fixing issue |
| middle | [#189416](https://github.com/llvm/llvm-project/pull/189416) | — | excluded | no linked fixing issue |
| middle | [#189414](https://github.com/llvm/llvm-project/pull/189414) | — | excluded | no linked fixing issue |
| middle | [#189407](https://github.com/llvm/llvm-project/pull/189407) | — | excluded | no linked fixing issue |
| middle | [#189406](https://github.com/llvm/llvm-project/pull/189406) | — | excluded | no linked fixing issue |
| middle | [#189405](https://github.com/llvm/llvm-project/pull/189405) | — | excluded | no linked fixing issue |
| middle | [#189402](https://github.com/llvm/llvm-project/pull/189402) | — | excluded | no linked fixing issue |
| middle | [#189401](https://github.com/llvm/llvm-project/pull/189401) | — | excluded | no linked fixing issue |
| middle | [#189382](https://github.com/llvm/llvm-project/pull/189382) | — | excluded | no linked fixing issue |
| middle | [#189372](https://github.com/llvm/llvm-project/pull/189372) | — | excluded | no linked fixing issue |
| middle | [#189352](https://github.com/llvm/llvm-project/pull/189352) | — | excluded | no linked fixing issue |
| middle | [#189346](https://github.com/llvm/llvm-project/pull/189346) | #189335 | excluded | no target-family production source change |
| middle | [#189342](https://github.com/llvm/llvm-project/pull/189342) | — | excluded | no linked fixing issue |
| middle | [#189341](https://github.com/llvm/llvm-project/pull/189341) | — | excluded | no linked fixing issue |
| middle | [#189311](https://github.com/llvm/llvm-project/pull/189311) | — | excluded | no linked fixing issue |
| middle | [#189295](https://github.com/llvm/llvm-project/pull/189295) | #57638 | ready_for_reproduction | drafts/middle/57638.json |
| middle | [#189283](https://github.com/llvm/llvm-project/pull/189283) | — | excluded | no linked fixing issue |
| middle | [#189278](https://github.com/llvm/llvm-project/pull/189278) | — | excluded | no linked fixing issue |
| middle | [#189275](https://github.com/llvm/llvm-project/pull/189275) | — | excluded | no linked fixing issue |
| middle | [#189259](https://github.com/llvm/llvm-project/pull/189259) | — | excluded | no linked fixing issue |
| middle | [#189192](https://github.com/llvm/llvm-project/pull/189192) | — | excluded | no linked fixing issue |
| middle | [#189191](https://github.com/llvm/llvm-project/pull/189191) | — | excluded | no linked fixing issue |
| middle | [#189122](https://github.com/llvm/llvm-project/pull/189122) | — | excluded | no linked fixing issue |
| middle | [#189115](https://github.com/llvm/llvm-project/pull/189115) | — | excluded | no linked fixing issue |
| middle | [#189105](https://github.com/llvm/llvm-project/pull/189105) | — | excluded | no linked fixing issue |
| middle | [#189100](https://github.com/llvm/llvm-project/pull/189100) | — | excluded | no linked fixing issue |
| middle | [#189094](https://github.com/llvm/llvm-project/pull/189094) | — | excluded | no linked fixing issue |
| middle | [#189079](https://github.com/llvm/llvm-project/pull/189079) | #189021 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#189067](https://github.com/llvm/llvm-project/pull/189067) | — | excluded | no linked fixing issue |
| middle | [#189003](https://github.com/llvm/llvm-project/pull/189003) | — | excluded | no linked fixing issue |
| middle | [#189002](https://github.com/llvm/llvm-project/pull/189002) | — | excluded | no linked fixing issue |
| middle | [#188989](https://github.com/llvm/llvm-project/pull/188989) | #180338 | ready_for_reproduction | drafts/middle/180338.json |
| middle | [#188979](https://github.com/llvm/llvm-project/pull/188979) | #188470 | ready_for_reproduction | drafts/middle/188470.json |
| middle | [#188966](https://github.com/llvm/llvm-project/pull/188966) | — | excluded | no linked fixing issue |
| middle | [#188947](https://github.com/llvm/llvm-project/pull/188947) | — | excluded | no linked fixing issue |
| middle | [#188934](https://github.com/llvm/llvm-project/pull/188934) | — | excluded | no linked fixing issue |
| middle | [#188933](https://github.com/llvm/llvm-project/pull/188933) | — | excluded | no linked fixing issue |
| middle | [#188928](https://github.com/llvm/llvm-project/pull/188928) | — | excluded | no linked fixing issue |
| middle | [#188922](https://github.com/llvm/llvm-project/pull/188922) | — | excluded | no linked fixing issue |
| middle | [#188899](https://github.com/llvm/llvm-project/pull/188899) | — | excluded | no linked fixing issue |
| middle | [#188873](https://github.com/llvm/llvm-project/pull/188873) | — | excluded | no linked fixing issue |
| middle | [#188872](https://github.com/llvm/llvm-project/pull/188872) | — | excluded | no linked fixing issue |
| middle | [#188869](https://github.com/llvm/llvm-project/pull/188869) | — | excluded | no linked fixing issue |
| middle | [#188868](https://github.com/llvm/llvm-project/pull/188868) | — | excluded | no linked fixing issue |
| middle | [#188863](https://github.com/llvm/llvm-project/pull/188863) | — | excluded | no linked fixing issue |
| middle | [#188861](https://github.com/llvm/llvm-project/pull/188861) | #185153 | ready_for_reproduction | drafts/middle/185153.json |
| middle | [#188858](https://github.com/llvm/llvm-project/pull/188858) | — | excluded | no linked fixing issue |
| middle | [#188834](https://github.com/llvm/llvm-project/pull/188834) | — | excluded | no linked fixing issue |
| middle | [#188833](https://github.com/llvm/llvm-project/pull/188833) | — | excluded | no linked fixing issue |
| middle | [#188821](https://github.com/llvm/llvm-project/pull/188821) | — | excluded | no linked fixing issue |
| middle | [#188819](https://github.com/llvm/llvm-project/pull/188819) | — | excluded | no linked fixing issue |
| middle | [#188818](https://github.com/llvm/llvm-project/pull/188818) | — | excluded | no linked fixing issue |
| middle | [#188815](https://github.com/llvm/llvm-project/pull/188815) | — | excluded | no linked fixing issue |
| middle | [#188721](https://github.com/llvm/llvm-project/pull/188721) | #185236 | ready_for_reproduction | drafts/middle/185236.json |
| middle | [#188689](https://github.com/llvm/llvm-project/pull/188689) | — | excluded | no linked fixing issue |
| middle | [#188678](https://github.com/llvm/llvm-project/pull/188678) | — | excluded | no linked fixing issue |
| middle | [#188669](https://github.com/llvm/llvm-project/pull/188669) | — | excluded | no linked fixing issue |
| middle | [#188667](https://github.com/llvm/llvm-project/pull/188667) | — | excluded | no linked fixing issue |
| middle | [#188649](https://github.com/llvm/llvm-project/pull/188649) | — | excluded | no linked fixing issue |
| middle | [#188634](https://github.com/llvm/llvm-project/pull/188634) | — | excluded | no linked fixing issue |
| middle | [#188601](https://github.com/llvm/llvm-project/pull/188601) | #182417 | excluded | no changed lit test |
| middle | [#188589](https://github.com/llvm/llvm-project/pull/188589) | — | excluded | no linked fixing issue |
| middle | [#188583](https://github.com/llvm/llvm-project/pull/188583) | — | excluded | no linked fixing issue |
| middle | [#188574](https://github.com/llvm/llvm-project/pull/188574) | — | excluded | no linked fixing issue |
| middle | [#188573](https://github.com/llvm/llvm-project/pull/188573) | — | excluded | no linked fixing issue |
| middle | [#188562](https://github.com/llvm/llvm-project/pull/188562) | — | excluded | no linked fixing issue |
| middle | [#188545](https://github.com/llvm/llvm-project/pull/188545) | — | excluded | no linked fixing issue |
| middle | [#188532](https://github.com/llvm/llvm-project/pull/188532) | — | excluded | no linked fixing issue |
| middle | [#188517](https://github.com/llvm/llvm-project/pull/188517) | — | excluded | no linked fixing issue |
| middle | [#188506](https://github.com/llvm/llvm-project/pull/188506) | — | excluded | no linked fixing issue |
| middle | [#188493](https://github.com/llvm/llvm-project/pull/188493) | — | excluded | no linked fixing issue |
| middle | [#188464](https://github.com/llvm/llvm-project/pull/188464) | — | excluded | no linked fixing issue |
| middle | [#188450](https://github.com/llvm/llvm-project/pull/188450) | — | excluded | no linked fixing issue |
| middle | [#188443](https://github.com/llvm/llvm-project/pull/188443) | — | excluded | no linked fixing issue |
| middle | [#188437](https://github.com/llvm/llvm-project/pull/188437) | — | excluded | no linked fixing issue |
| middle | [#188370](https://github.com/llvm/llvm-project/pull/188370) | — | excluded | no linked fixing issue |
| middle | [#188355](https://github.com/llvm/llvm-project/pull/188355) | — | excluded | no linked fixing issue |
| middle | [#188342](https://github.com/llvm/llvm-project/pull/188342) | — | excluded | no linked fixing issue |
| middle | [#188337](https://github.com/llvm/llvm-project/pull/188337) | — | excluded | no linked fixing issue |
| middle | [#188316](https://github.com/llvm/llvm-project/pull/188316) | — | excluded | no linked fixing issue |
| middle | [#188308](https://github.com/llvm/llvm-project/pull/188308) | — | excluded | no linked fixing issue |
| middle | [#188272](https://github.com/llvm/llvm-project/pull/188272) | — | excluded | no linked fixing issue |
| middle | [#188271](https://github.com/llvm/llvm-project/pull/188271) | — | excluded | no linked fixing issue |
| middle | [#188270](https://github.com/llvm/llvm-project/pull/188270) | — | excluded | no linked fixing issue |
| middle | [#188253](https://github.com/llvm/llvm-project/pull/188253) | — | excluded | no linked fixing issue |
| middle | [#188212](https://github.com/llvm/llvm-project/pull/188212) | — | excluded | no linked fixing issue |
| middle | [#188203](https://github.com/llvm/llvm-project/pull/188203) | — | excluded | no linked fixing issue |
| middle | [#188185](https://github.com/llvm/llvm-project/pull/188185) | — | excluded | no linked fixing issue |
| middle | [#188183](https://github.com/llvm/llvm-project/pull/188183) | — | excluded | no linked fixing issue |
| middle | [#188160](https://github.com/llvm/llvm-project/pull/188160) | #187458 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#188149](https://github.com/llvm/llvm-project/pull/188149) | — | excluded | no linked fixing issue |
| middle | [#188135](https://github.com/llvm/llvm-project/pull/188135) | — | excluded | no linked fixing issue |
| middle | [#188134](https://github.com/llvm/llvm-project/pull/188134) | — | excluded | more than 30 changed files |
| middle | [#188126](https://github.com/llvm/llvm-project/pull/188126) | — | excluded | no linked fixing issue |
| middle | [#188103](https://github.com/llvm/llvm-project/pull/188103) | — | excluded | no linked fixing issue |
| middle | [#188098](https://github.com/llvm/llvm-project/pull/188098) | — | excluded | no linked fixing issue |
| middle | [#188097](https://github.com/llvm/llvm-project/pull/188097) | — | excluded | no linked fixing issue |
| middle | [#188091](https://github.com/llvm/llvm-project/pull/188091) | — | excluded | no linked fixing issue |
| middle | [#188053](https://github.com/llvm/llvm-project/pull/188053) | — | excluded | no linked fixing issue |
| middle | [#188040](https://github.com/llvm/llvm-project/pull/188040) | — | excluded | no linked fixing issue |
| middle | [#188022](https://github.com/llvm/llvm-project/pull/188022) | — | excluded | no linked fixing issue |
| middle | [#188002](https://github.com/llvm/llvm-project/pull/188002) | — | excluded | no linked fixing issue |
| middle | [#187899](https://github.com/llvm/llvm-project/pull/187899) | — | excluded | no linked fixing issue |
| middle | [#187794](https://github.com/llvm/llvm-project/pull/187794) | #56205 | excluded | no changed lit test |
| middle | [#187782](https://github.com/llvm/llvm-project/pull/187782) | — | excluded | no linked fixing issue |
| middle | [#187769](https://github.com/llvm/llvm-project/pull/187769) | — | excluded | no linked fixing issue |
| middle | [#187752](https://github.com/llvm/llvm-project/pull/187752) | — | excluded | no linked fixing issue |
| middle | [#187751](https://github.com/llvm/llvm-project/pull/187751) | #187728 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#187744](https://github.com/llvm/llvm-project/pull/187744) | — | excluded | no linked fixing issue |
| middle | [#187710](https://github.com/llvm/llvm-project/pull/187710) | — | excluded | no linked fixing issue |
| middle | [#187709](https://github.com/llvm/llvm-project/pull/187709) | #34392 | excluded | no changed lit test |
| middle | [#187702](https://github.com/llvm/llvm-project/pull/187702) | — | excluded | no linked fixing issue |
| middle | [#187681](https://github.com/llvm/llvm-project/pull/187681) | — | excluded | no linked fixing issue |
| middle | [#187678](https://github.com/llvm/llvm-project/pull/187678) | — | excluded | no linked fixing issue |
| middle | [#187631](https://github.com/llvm/llvm-project/pull/187631) | — | excluded | no linked fixing issue |
| middle | [#187627](https://github.com/llvm/llvm-project/pull/187627) | — | excluded | no linked fixing issue |
| middle | [#187605](https://github.com/llvm/llvm-project/pull/187605) | #187584 | ready_for_reproduction | drafts/middle/187584.json |
| middle | [#187596](https://github.com/llvm/llvm-project/pull/187596) | #178940 | excluded | no target-family production source change |
| middle | [#187594](https://github.com/llvm/llvm-project/pull/187594) | — | excluded | no linked fixing issue |
| middle | [#187587](https://github.com/llvm/llvm-project/pull/187587) | — | excluded | no linked fixing issue |
| middle | [#187576](https://github.com/llvm/llvm-project/pull/187576) | — | excluded | no linked fixing issue |
| middle | [#187551](https://github.com/llvm/llvm-project/pull/187551) | — | excluded | no linked fixing issue |
| middle | [#187548](https://github.com/llvm/llvm-project/pull/187548) | #187499 | excluded | no changed lit test |
| middle | [#187504](https://github.com/llvm/llvm-project/pull/187504) | — | excluded | no linked fixing issue |
| middle | [#187498](https://github.com/llvm/llvm-project/pull/187498) | — | excluded | no linked fixing issue |
| middle | [#187491](https://github.com/llvm/llvm-project/pull/187491) | — | excluded | no linked fixing issue |
| middle | [#187489](https://github.com/llvm/llvm-project/pull/187489) | — | excluded | no linked fixing issue |
| middle | [#187483](https://github.com/llvm/llvm-project/pull/187483) | — | excluded | no linked fixing issue |
| middle | [#187469](https://github.com/llvm/llvm-project/pull/187469) | — | excluded | no linked fixing issue |
| middle | [#187459](https://github.com/llvm/llvm-project/pull/187459) | — | excluded | no linked fixing issue |
| middle | [#187440](https://github.com/llvm/llvm-project/pull/187440) | #99176 | excluded | no changed lit test |
| middle | [#187435](https://github.com/llvm/llvm-project/pull/187435) | — | excluded | no linked fixing issue |
| middle | [#187422](https://github.com/llvm/llvm-project/pull/187422) | — | excluded | no linked fixing issue |
| middle | [#187391](https://github.com/llvm/llvm-project/pull/187391) | — | excluded | no linked fixing issue |
| middle | [#187388](https://github.com/llvm/llvm-project/pull/187388) | — | excluded | no linked fixing issue |
| middle | [#187360](https://github.com/llvm/llvm-project/pull/187360) | — | excluded | no linked fixing issue |
| middle | [#187316](https://github.com/llvm/llvm-project/pull/187316) | — | excluded | no linked fixing issue |
| middle | [#187314](https://github.com/llvm/llvm-project/pull/187314) | — | excluded | no linked fixing issue |
| middle | [#187309](https://github.com/llvm/llvm-project/pull/187309) | — | excluded | no linked fixing issue |
| middle | [#187297](https://github.com/llvm/llvm-project/pull/187297) | — | excluded | no linked fixing issue |
| middle | [#187291](https://github.com/llvm/llvm-project/pull/187291) | #54682 | ready_for_reproduction | drafts/middle/54682.json |
| middle | [#187290](https://github.com/llvm/llvm-project/pull/187290) | — | excluded | no linked fixing issue |
| middle | [#187282](https://github.com/llvm/llvm-project/pull/187282) | #187270 | ready_for_reproduction | drafts/middle/187270.json |
| middle | [#187240](https://github.com/llvm/llvm-project/pull/187240) | — | excluded | no linked fixing issue |
| middle | [#187232](https://github.com/llvm/llvm-project/pull/187232) | — | excluded | no linked fixing issue |
| middle | [#187220](https://github.com/llvm/llvm-project/pull/187220) | — | excluded | no linked fixing issue |
| middle | [#187218](https://github.com/llvm/llvm-project/pull/187218) | — | excluded | no linked fixing issue |
| middle | [#187210](https://github.com/llvm/llvm-project/pull/187210) | — | excluded | no linked fixing issue |
| middle | [#187207](https://github.com/llvm/llvm-project/pull/187207) | — | excluded | no linked fixing issue |
| middle | [#187199](https://github.com/llvm/llvm-project/pull/187199) | — | excluded | no linked fixing issue |
| middle | [#187196](https://github.com/llvm/llvm-project/pull/187196) | — | excluded | no linked fixing issue |
| middle | [#187185](https://github.com/llvm/llvm-project/pull/187185) | #186952 | ready_for_reproduction | drafts/middle/186952.json |
| middle | [#187170](https://github.com/llvm/llvm-project/pull/187170) | — | excluded | no linked fixing issue |
| middle | [#187149](https://github.com/llvm/llvm-project/pull/187149) | #99166 | excluded | no changed lit test |
| middle | [#187148](https://github.com/llvm/llvm-project/pull/187148) | — | excluded | no linked fixing issue |
| middle | [#187143](https://github.com/llvm/llvm-project/pull/187143) | — | excluded | no linked fixing issue |
| middle | [#187140](https://github.com/llvm/llvm-project/pull/187140) | — | excluded | no linked fixing issue |
| middle | [#187136](https://github.com/llvm/llvm-project/pull/187136) | — | excluded | no linked fixing issue |
| middle | [#187130](https://github.com/llvm/llvm-project/pull/187130) | — | excluded | no linked fixing issue |
| middle | [#187126](https://github.com/llvm/llvm-project/pull/187126) | — | excluded | no linked fixing issue |
| middle | [#187125](https://github.com/llvm/llvm-project/pull/187125) | — | excluded | no linked fixing issue |
| middle | [#187118](https://github.com/llvm/llvm-project/pull/187118) | — | excluded | no linked fixing issue |
| middle | [#187117](https://github.com/llvm/llvm-project/pull/187117) | — | excluded | no linked fixing issue |
| middle | [#187104](https://github.com/llvm/llvm-project/pull/187104) | — | excluded | no linked fixing issue |
| middle | [#187067](https://github.com/llvm/llvm-project/pull/187067) | — | excluded | no linked fixing issue |
| middle | [#187047](https://github.com/llvm/llvm-project/pull/187047) | — | excluded | no linked fixing issue |
| middle | [#187035](https://github.com/llvm/llvm-project/pull/187035) | — | excluded | no linked fixing issue |
| middle | [#187030](https://github.com/llvm/llvm-project/pull/187030) | — | excluded | no linked fixing issue |
| middle | [#187029](https://github.com/llvm/llvm-project/pull/187029) | — | excluded | no linked fixing issue |
| middle | [#187023](https://github.com/llvm/llvm-project/pull/187023) | #186922 | ready_for_reproduction | drafts/middle/186922.json |
| middle | [#187017](https://github.com/llvm/llvm-project/pull/187017) | — | excluded | no linked fixing issue |
| middle | [#187016](https://github.com/llvm/llvm-project/pull/187016) | #186846 | ready_for_reproduction | drafts/middle/186846.json |
| middle | [#187005](https://github.com/llvm/llvm-project/pull/187005) | — | excluded | no linked fixing issue |
| middle | [#186985](https://github.com/llvm/llvm-project/pull/186985) | #186975 | excluded | no target-family production source change |
| middle | [#186925](https://github.com/llvm/llvm-project/pull/186925) | — | excluded | no linked fixing issue |
| middle | [#186920](https://github.com/llvm/llvm-project/pull/186920) | — | excluded | no linked fixing issue |
| middle | [#186898](https://github.com/llvm/llvm-project/pull/186898) | #184906 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#186892](https://github.com/llvm/llvm-project/pull/186892) | — | excluded | no linked fixing issue |
| middle | [#186888](https://github.com/llvm/llvm-project/pull/186888) | — | excluded | no linked fixing issue |
| middle | [#186886](https://github.com/llvm/llvm-project/pull/186886) | — | excluded | no linked fixing issue |
| middle | [#186883](https://github.com/llvm/llvm-project/pull/186883) | — | excluded | no linked fixing issue |
| middle | [#186858](https://github.com/llvm/llvm-project/pull/186858) | — | excluded | no linked fixing issue |
| middle | [#186831](https://github.com/llvm/llvm-project/pull/186831) | — | excluded | no linked fixing issue |
| middle | [#186827](https://github.com/llvm/llvm-project/pull/186827) | — | excluded | no linked fixing issue |
| middle | [#186825](https://github.com/llvm/llvm-project/pull/186825) | — | excluded | no linked fixing issue |
| middle | [#186820](https://github.com/llvm/llvm-project/pull/186820) | — | excluded | no linked fixing issue |
| middle | [#186811](https://github.com/llvm/llvm-project/pull/186811) | — | excluded | no linked fixing issue |
| middle | [#186803](https://github.com/llvm/llvm-project/pull/186803) | — | excluded | no linked fixing issue |
| middle | [#186797](https://github.com/llvm/llvm-project/pull/186797) | — | excluded | no linked fixing issue |
| middle | [#186791](https://github.com/llvm/llvm-project/pull/186791) | — | excluded | no linked fixing issue |
| middle | [#186790](https://github.com/llvm/llvm-project/pull/186790) | — | excluded | no linked fixing issue |
| middle | [#186777](https://github.com/llvm/llvm-project/pull/186777) | — | excluded | no linked fixing issue |
| middle | [#186767](https://github.com/llvm/llvm-project/pull/186767) | — | excluded | no linked fixing issue |
| middle | [#186751](https://github.com/llvm/llvm-project/pull/186751) | — | excluded | no linked fixing issue |
| middle | [#186748](https://github.com/llvm/llvm-project/pull/186748) | #186746 | ready_for_reproduction | drafts/middle/186746.json |
| middle | [#186728](https://github.com/llvm/llvm-project/pull/186728) | #143235 | ready_for_reproduction | drafts/middle/143235.json |
| middle | [#186728](https://github.com/llvm/llvm-project/pull/186728) | #153949 | ready_for_reproduction | drafts/middle/153949.json |
| middle | [#186728](https://github.com/llvm/llvm-project/pull/186728) | #182584 | ready_for_reproduction | drafts/middle/182584.json |
| middle | [#186722](https://github.com/llvm/llvm-project/pull/186722) | #184055 | ready_for_reproduction | drafts/middle/184055.json |
| middle | [#186713](https://github.com/llvm/llvm-project/pull/186713) | — | excluded | no linked fixing issue |
| middle | [#186709](https://github.com/llvm/llvm-project/pull/186709) | #186536 | excluded | no target-family production source change; no changed lit test |
| middle | [#186671](https://github.com/llvm/llvm-project/pull/186671) | #186327 | ready_for_reproduction | drafts/middle/186327.json |
| middle | [#186668](https://github.com/llvm/llvm-project/pull/186668) | — | excluded | no linked fixing issue |
| middle | [#186666](https://github.com/llvm/llvm-project/pull/186666) | — | excluded | no linked fixing issue |
| middle | [#186664](https://github.com/llvm/llvm-project/pull/186664) | — | excluded | no linked fixing issue |
| middle | [#186658](https://github.com/llvm/llvm-project/pull/186658) | — | excluded | no linked fixing issue |
| middle | [#186648](https://github.com/llvm/llvm-project/pull/186648) | — | excluded | no linked fixing issue |
| middle | [#186646](https://github.com/llvm/llvm-project/pull/186646) | — | excluded | no linked fixing issue |
| middle | [#186616](https://github.com/llvm/llvm-project/pull/186616) | — | excluded | no linked fixing issue |
| middle | [#186615](https://github.com/llvm/llvm-project/pull/186615) | — | excluded | no linked fixing issue |
| middle | [#186609](https://github.com/llvm/llvm-project/pull/186609) | — | excluded | no linked fixing issue |
| middle | [#186606](https://github.com/llvm/llvm-project/pull/186606) | — | excluded | no linked fixing issue |
| middle | [#186605](https://github.com/llvm/llvm-project/pull/186605) | — | excluded | no linked fixing issue |
| middle | [#186604](https://github.com/llvm/llvm-project/pull/186604) | — | excluded | no linked fixing issue |
| middle | [#186596](https://github.com/llvm/llvm-project/pull/186596) | — | excluded | no linked fixing issue |
| middle | [#186592](https://github.com/llvm/llvm-project/pull/186592) | — | excluded | no linked fixing issue |
| middle | [#186591](https://github.com/llvm/llvm-project/pull/186591) | #186558 | ready_for_reproduction | drafts/middle/186558.json |
| middle | [#186586](https://github.com/llvm/llvm-project/pull/186586) | — | excluded | no linked fixing issue |
| middle | [#186580](https://github.com/llvm/llvm-project/pull/186580) | — | excluded | no linked fixing issue |
| middle | [#186550](https://github.com/llvm/llvm-project/pull/186550) | — | excluded | no linked fixing issue |
| middle | [#186548](https://github.com/llvm/llvm-project/pull/186548) | — | excluded | no linked fixing issue |
| middle | [#186503](https://github.com/llvm/llvm-project/pull/186503) | — | excluded | no linked fixing issue |
| middle | [#186498](https://github.com/llvm/llvm-project/pull/186498) | — | excluded | no linked fixing issue |
| middle | [#186474](https://github.com/llvm/llvm-project/pull/186474) | — | excluded | no linked fixing issue |
| middle | [#186459](https://github.com/llvm/llvm-project/pull/186459) | — | excluded | no linked fixing issue |
| middle | [#186454](https://github.com/llvm/llvm-project/pull/186454) | #128062 | ready_for_reproduction | drafts/middle/128062.json |
| middle | [#186436](https://github.com/llvm/llvm-project/pull/186436) | — | excluded | no linked fixing issue |
| middle | [#186422](https://github.com/llvm/llvm-project/pull/186422) | — | excluded | no linked fixing issue |
| middle | [#186418](https://github.com/llvm/llvm-project/pull/186418) | — | excluded | no linked fixing issue |
| middle | [#186395](https://github.com/llvm/llvm-project/pull/186395) | — | excluded | no linked fixing issue |
| middle | [#186389](https://github.com/llvm/llvm-project/pull/186389) | — | excluded | no linked fixing issue |
| middle | [#186387](https://github.com/llvm/llvm-project/pull/186387) | — | excluded | no linked fixing issue |
| middle | [#186386](https://github.com/llvm/llvm-project/pull/186386) | — | excluded | no linked fixing issue |
| middle | [#186378](https://github.com/llvm/llvm-project/pull/186378) | — | excluded | no linked fixing issue |
| middle | [#186374](https://github.com/llvm/llvm-project/pull/186374) | — | excluded | no linked fixing issue |
| middle | [#186361](https://github.com/llvm/llvm-project/pull/186361) | #186005 | ready_for_reproduction | drafts/middle/186005.json |
| middle | [#186355](https://github.com/llvm/llvm-project/pull/186355) | — | excluded | no linked fixing issue |
| middle | [#186352](https://github.com/llvm/llvm-project/pull/186352) | — | excluded | no linked fixing issue |
| middle | [#186345](https://github.com/llvm/llvm-project/pull/186345) | — | excluded | no linked fixing issue |
| middle | [#186339](https://github.com/llvm/llvm-project/pull/186339) | #186334 | ready_for_reproduction | drafts/middle/186334.json |
| middle | [#186304](https://github.com/llvm/llvm-project/pull/186304) | #185277 | ready_for_reproduction | drafts/middle/185277.json |
| middle | [#186301](https://github.com/llvm/llvm-project/pull/186301) | — | excluded | no linked fixing issue |
| middle | [#186285](https://github.com/llvm/llvm-project/pull/186285) | — | excluded | no linked fixing issue |
| middle | [#186252](https://github.com/llvm/llvm-project/pull/186252) | — | excluded | no linked fixing issue |
| middle | [#186225](https://github.com/llvm/llvm-project/pull/186225) | — | excluded | no linked fixing issue |
| middle | [#186211](https://github.com/llvm/llvm-project/pull/186211) | — | excluded | no linked fixing issue |
| middle | [#186181](https://github.com/llvm/llvm-project/pull/186181) | #185860 | ready_for_reproduction | drafts/middle/185860.json |
| middle | [#186171](https://github.com/llvm/llvm-project/pull/186171) | — | excluded | no linked fixing issue |
| middle | [#186149](https://github.com/llvm/llvm-project/pull/186149) | — | excluded | no linked fixing issue |
| middle | [#186110](https://github.com/llvm/llvm-project/pull/186110) | — | excluded | no linked fixing issue |
| middle | [#186096](https://github.com/llvm/llvm-project/pull/186096) | — | excluded | no linked fixing issue |
| middle | [#186076](https://github.com/llvm/llvm-project/pull/186076) | #185159 | ready_for_reproduction | drafts/middle/185159.json |
| middle | [#186072](https://github.com/llvm/llvm-project/pull/186072) | — | excluded | no linked fixing issue |
| middle | [#186044](https://github.com/llvm/llvm-project/pull/186044) | — | excluded | no linked fixing issue |
| middle | [#186022](https://github.com/llvm/llvm-project/pull/186022) | #183367 | excluded | no changed lit test |
| middle | [#185997](https://github.com/llvm/llvm-project/pull/185997) | — | excluded | no linked fixing issue |
| middle | [#185990](https://github.com/llvm/llvm-project/pull/185990) | — | excluded | no linked fixing issue |
| middle | [#185979](https://github.com/llvm/llvm-project/pull/185979) | — | excluded | no linked fixing issue |
| middle | [#185972](https://github.com/llvm/llvm-project/pull/185972) | — | excluded | no linked fixing issue |
| middle | [#185969](https://github.com/llvm/llvm-project/pull/185969) | — | excluded | more than 30 changed files |
| middle | [#185964](https://github.com/llvm/llvm-project/pull/185964) | — | excluded | no linked fixing issue |
| middle | [#185963](https://github.com/llvm/llvm-project/pull/185963) | — | excluded | no linked fixing issue |
| middle | [#185955](https://github.com/llvm/llvm-project/pull/185955) | — | excluded | no linked fixing issue |
| middle | [#185931](https://github.com/llvm/llvm-project/pull/185931) | — | excluded | no linked fixing issue |
| middle | [#185901](https://github.com/llvm/llvm-project/pull/185901) | — | excluded | no linked fixing issue |
| middle | [#185900](https://github.com/llvm/llvm-project/pull/185900) | — | excluded | no linked fixing issue |
| middle | [#185895](https://github.com/llvm/llvm-project/pull/185895) | — | excluded | no linked fixing issue |
| middle | [#185868](https://github.com/llvm/llvm-project/pull/185868) | — | excluded | no linked fixing issue |
| middle | [#185857](https://github.com/llvm/llvm-project/pull/185857) | — | excluded | no linked fixing issue |
| middle | [#185826](https://github.com/llvm/llvm-project/pull/185826) | #185561 | ready_for_reproduction | drafts/middle/185561.json |
| middle | [#185825](https://github.com/llvm/llvm-project/pull/185825) | — | excluded | no linked fixing issue |
| middle | [#185821](https://github.com/llvm/llvm-project/pull/185821) | — | excluded | no linked fixing issue |
| middle | [#185806](https://github.com/llvm/llvm-project/pull/185806) | — | excluded | no linked fixing issue |
| middle | [#185805](https://github.com/llvm/llvm-project/pull/185805) | — | excluded | no linked fixing issue |
| middle | [#185804](https://github.com/llvm/llvm-project/pull/185804) | — | excluded | no linked fixing issue |
| middle | [#185787](https://github.com/llvm/llvm-project/pull/185787) | — | excluded | no linked fixing issue |
| middle | [#185776](https://github.com/llvm/llvm-project/pull/185776) | #99168 | excluded | no changed lit test |
| middle | [#185769](https://github.com/llvm/llvm-project/pull/185769) | — | excluded | no linked fixing issue |
| middle | [#185763](https://github.com/llvm/llvm-project/pull/185763) | — | excluded | no linked fixing issue |
| middle | [#185758](https://github.com/llvm/llvm-project/pull/185758) | — | excluded | no linked fixing issue |
| middle | [#185719](https://github.com/llvm/llvm-project/pull/185719) | — | excluded | no linked fixing issue |
| middle | [#185713](https://github.com/llvm/llvm-project/pull/185713) | #183625 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#185712](https://github.com/llvm/llvm-project/pull/185712) | #185682 | ready_for_reproduction | drafts/middle/185682.json |
| middle | [#185707](https://github.com/llvm/llvm-project/pull/185707) | — | excluded | no linked fixing issue |
| middle | [#185697](https://github.com/llvm/llvm-project/pull/185697) | #184313 | ready_for_reproduction | drafts/middle/184313.json |
| middle | [#185668](https://github.com/llvm/llvm-project/pull/185668) | — | excluded | no linked fixing issue |
| middle | [#185623](https://github.com/llvm/llvm-project/pull/185623) | — | excluded | no linked fixing issue |
| middle | [#185621](https://github.com/llvm/llvm-project/pull/185621) | — | excluded | no linked fixing issue |
| middle | [#185618](https://github.com/llvm/llvm-project/pull/185618) | #185362 | ready_for_reproduction | drafts/middle/185362.json |
| middle | [#185607](https://github.com/llvm/llvm-project/pull/185607) | — | excluded | no linked fixing issue |
| middle | [#185605](https://github.com/llvm/llvm-project/pull/185605) | — | excluded | no linked fixing issue |
| middle | [#185599](https://github.com/llvm/llvm-project/pull/185599) | — | excluded | no linked fixing issue |
| middle | [#185595](https://github.com/llvm/llvm-project/pull/185595) | #173260 | ready_for_reproduction | drafts/middle/173260.json |
| middle | [#185580](https://github.com/llvm/llvm-project/pull/185580) | — | excluded | no linked fixing issue |
| middle | [#185579](https://github.com/llvm/llvm-project/pull/185579) | — | excluded | no linked fixing issue |
| middle | [#185578](https://github.com/llvm/llvm-project/pull/185578) | — | excluded | no linked fixing issue |
| middle | [#185577](https://github.com/llvm/llvm-project/pull/185577) | — | excluded | no linked fixing issue |
| middle | [#185576](https://github.com/llvm/llvm-project/pull/185576) | — | excluded | no linked fixing issue |
| middle | [#185555](https://github.com/llvm/llvm-project/pull/185555) | — | excluded | no linked fixing issue |
| middle | [#185527](https://github.com/llvm/llvm-project/pull/185527) | — | excluded | no linked fixing issue |
| middle | [#185524](https://github.com/llvm/llvm-project/pull/185524) | — | excluded | no linked fixing issue |
| middle | [#185523](https://github.com/llvm/llvm-project/pull/185523) | — | excluded | no linked fixing issue |
| middle | [#185519](https://github.com/llvm/llvm-project/pull/185519) | — | excluded | no linked fixing issue |
| middle | [#185517](https://github.com/llvm/llvm-project/pull/185517) | — | excluded | no linked fixing issue |
| middle | [#185514](https://github.com/llvm/llvm-project/pull/185514) | — | excluded | no linked fixing issue |
| middle | [#185510](https://github.com/llvm/llvm-project/pull/185510) | — | excluded | no linked fixing issue |
| middle | [#185485](https://github.com/llvm/llvm-project/pull/185485) | — | excluded | no linked fixing issue |
| middle | [#185468](https://github.com/llvm/llvm-project/pull/185468) | — | excluded | no linked fixing issue |
| middle | [#185418](https://github.com/llvm/llvm-project/pull/185418) | — | excluded | no linked fixing issue |
| middle | [#185407](https://github.com/llvm/llvm-project/pull/185407) | — | excluded | no linked fixing issue |
| middle | [#185383](https://github.com/llvm/llvm-project/pull/185383) | — | excluded | no linked fixing issue |
| middle | [#185369](https://github.com/llvm/llvm-project/pull/185369) | — | excluded | no linked fixing issue |
| middle | [#185354](https://github.com/llvm/llvm-project/pull/185354) | — | excluded | no linked fixing issue |
| middle | [#185347](https://github.com/llvm/llvm-project/pull/185347) | — | excluded | no linked fixing issue |
| middle | [#185337](https://github.com/llvm/llvm-project/pull/185337) | #185155 | ready_for_reproduction | drafts/middle/185155.json |
| middle | [#185337](https://github.com/llvm/llvm-project/pull/185337) | #185274 | ready_for_reproduction | drafts/middle/185274.json |
| middle | [#185323](https://github.com/llvm/llvm-project/pull/185323) | — | excluded | no linked fixing issue |
| middle | [#185320](https://github.com/llvm/llvm-project/pull/185320) | — | excluded | no linked fixing issue |
| middle | [#185317](https://github.com/llvm/llvm-project/pull/185317) | #185271 | ready_for_reproduction | drafts/middle/185271.json |
| middle | [#185305](https://github.com/llvm/llvm-project/pull/185305) | — | excluded | no linked fixing issue |
| middle | [#185304](https://github.com/llvm/llvm-project/pull/185304) | #99117 | excluded | no target-family production source change; no changed lit test |
| middle | [#185259](https://github.com/llvm/llvm-project/pull/185259) | #185244 | ready_for_reproduction | drafts/middle/185244.json |
| middle | [#185239](https://github.com/llvm/llvm-project/pull/185239) | — | excluded | no linked fixing issue |
| middle | [#185238](https://github.com/llvm/llvm-project/pull/185238) | — | excluded | no linked fixing issue |
| middle | [#185230](https://github.com/llvm/llvm-project/pull/185230) | #185186 | ready_for_reproduction | drafts/middle/185186.json |
| middle | [#185228](https://github.com/llvm/llvm-project/pull/185228) | — | excluded | no linked fixing issue |
| middle | [#185226](https://github.com/llvm/llvm-project/pull/185226) | #185188 | ready_for_reproduction | drafts/middle/185188.json |
| middle | [#185164](https://github.com/llvm/llvm-project/pull/185164) | — | excluded | no linked fixing issue |
| middle | [#185160](https://github.com/llvm/llvm-project/pull/185160) | — | excluded | no linked fixing issue |
| middle | [#185124](https://github.com/llvm/llvm-project/pull/185124) | — | excluded | no linked fixing issue |
| middle | [#185075](https://github.com/llvm/llvm-project/pull/185075) | — | excluded | no linked fixing issue |
| middle | [#185053](https://github.com/llvm/llvm-project/pull/185053) | — | excluded | no linked fixing issue |
| middle | [#185046](https://github.com/llvm/llvm-project/pull/185046) | — | excluded | no linked fixing issue |
| middle | [#185045](https://github.com/llvm/llvm-project/pull/185045) | — | excluded | no linked fixing issue |
| middle | [#185041](https://github.com/llvm/llvm-project/pull/185041) | — | excluded | no linked fixing issue |
| middle | [#185031](https://github.com/llvm/llvm-project/pull/185031) | — | excluded | no linked fixing issue |
| middle | [#185013](https://github.com/llvm/llvm-project/pull/185013) | — | excluded | no linked fixing issue |
| middle | [#184998](https://github.com/llvm/llvm-project/pull/184998) | — | excluded | no linked fixing issue |
| middle | [#184997](https://github.com/llvm/llvm-project/pull/184997) | — | excluded | no linked fixing issue |
| middle | [#184993](https://github.com/llvm/llvm-project/pull/184993) | — | excluded | no linked fixing issue |
| middle | [#184946](https://github.com/llvm/llvm-project/pull/184946) | — | excluded | no linked fixing issue |
| middle | [#184942](https://github.com/llvm/llvm-project/pull/184942) | #181308 | excluded | no target-family production source change; more than 1500 changed lines; no concrete reproducer signal |
| middle | [#184931](https://github.com/llvm/llvm-project/pull/184931) | — | excluded | no linked fixing issue |
| middle | [#184902](https://github.com/llvm/llvm-project/pull/184902) | — | excluded | no linked fixing issue |
| middle | [#184830](https://github.com/llvm/llvm-project/pull/184830) | — | excluded | no linked fixing issue |
| middle | [#184829](https://github.com/llvm/llvm-project/pull/184829) | — | excluded | no linked fixing issue |
| middle | [#184816](https://github.com/llvm/llvm-project/pull/184816) | — | excluded | no linked fixing issue |
| middle | [#184808](https://github.com/llvm/llvm-project/pull/184808) | — | excluded | no linked fixing issue |
| middle | [#184805](https://github.com/llvm/llvm-project/pull/184805) | — | excluded | no linked fixing issue |
| middle | [#184742](https://github.com/llvm/llvm-project/pull/184742) | — | excluded | no linked fixing issue |
| middle | [#184715](https://github.com/llvm/llvm-project/pull/184715) | #174933 | ready_for_reproduction | drafts/middle/174933.json |
| middle | [#184689](https://github.com/llvm/llvm-project/pull/184689) | — | excluded | no linked fixing issue |
| middle | [#184687](https://github.com/llvm/llvm-project/pull/184687) | — | excluded | no linked fixing issue |
| middle | [#184670](https://github.com/llvm/llvm-project/pull/184670) | — | excluded | no linked fixing issue |
| middle | [#184668](https://github.com/llvm/llvm-project/pull/184668) | — | excluded | no linked fixing issue |
| middle | [#184591](https://github.com/llvm/llvm-project/pull/184591) | — | excluded | no linked fixing issue |
| middle | [#184586](https://github.com/llvm/llvm-project/pull/184586) | — | excluded | no linked fixing issue |
| middle | [#184583](https://github.com/llvm/llvm-project/pull/184583) | — | excluded | no linked fixing issue |
| middle | [#184529](https://github.com/llvm/llvm-project/pull/184529) | — | excluded | no linked fixing issue |
| middle | [#184526](https://github.com/llvm/llvm-project/pull/184526) | — | excluded | no linked fixing issue |
| middle | [#184464](https://github.com/llvm/llvm-project/pull/184464) | — | excluded | no linked fixing issue |
| middle | [#184463](https://github.com/llvm/llvm-project/pull/184463) | — | excluded | no linked fixing issue |
| middle | [#184461](https://github.com/llvm/llvm-project/pull/184461) | — | excluded | no linked fixing issue |
| middle | [#184457](https://github.com/llvm/llvm-project/pull/184457) | — | excluded | no linked fixing issue |
| middle | [#184453](https://github.com/llvm/llvm-project/pull/184453) | #184372 | ready_for_reproduction | drafts/middle/184372.json |
| middle | [#184409](https://github.com/llvm/llvm-project/pull/184409) | — | excluded | no linked fixing issue |
| middle | [#184387](https://github.com/llvm/llvm-project/pull/184387) | — | excluded | no linked fixing issue |
| middle | [#184364](https://github.com/llvm/llvm-project/pull/184364) | — | excluded | no linked fixing issue |
| middle | [#184360](https://github.com/llvm/llvm-project/pull/184360) | #99175 | excluded | no changed lit test |
| middle | [#184359](https://github.com/llvm/llvm-project/pull/184359) | — | excluded | no linked fixing issue |
| middle | [#184358](https://github.com/llvm/llvm-project/pull/184358) | — | excluded | no linked fixing issue |
| middle | [#184348](https://github.com/llvm/llvm-project/pull/184348) | — | excluded | no linked fixing issue |
| middle | [#184347](https://github.com/llvm/llvm-project/pull/184347) | #159368 | ready_for_reproduction | drafts/middle/159368.json |
| middle | [#184340](https://github.com/llvm/llvm-project/pull/184340) | #182152 | ready_for_reproduction | drafts/middle/182152.json |
| middle | [#184329](https://github.com/llvm/llvm-project/pull/184329) | #184317 | ready_for_reproduction | drafts/middle/184317.json |
| middle | [#184325](https://github.com/llvm/llvm-project/pull/184325) | — | excluded | no linked fixing issue |
| middle | [#184323](https://github.com/llvm/llvm-project/pull/184323) | — | excluded | no linked fixing issue |
| middle | [#184311](https://github.com/llvm/llvm-project/pull/184311) | #184088 | ready_for_reproduction | drafts/middle/184088.json |
| middle | [#184255](https://github.com/llvm/llvm-project/pull/184255) | — | excluded | no linked fixing issue |
| middle | [#184246](https://github.com/llvm/llvm-project/pull/184246) | — | excluded | no linked fixing issue |
| middle | [#184207](https://github.com/llvm/llvm-project/pull/184207) | — | excluded | no linked fixing issue |
| middle | [#184198](https://github.com/llvm/llvm-project/pull/184198) | — | excluded | no linked fixing issue |
| middle | [#184193](https://github.com/llvm/llvm-project/pull/184193) | — | excluded | no linked fixing issue |
| middle | [#184192](https://github.com/llvm/llvm-project/pull/184192) | — | excluded | no linked fixing issue |
| middle | [#184191](https://github.com/llvm/llvm-project/pull/184191) | — | excluded | no linked fixing issue |
| middle | [#184173](https://github.com/llvm/llvm-project/pull/184173) | — | excluded | no linked fixing issue |
| middle | [#184171](https://github.com/llvm/llvm-project/pull/184171) | — | excluded | no linked fixing issue |
| middle | [#184149](https://github.com/llvm/llvm-project/pull/184149) | — | excluded | no linked fixing issue |
| middle | [#184143](https://github.com/llvm/llvm-project/pull/184143) | — | excluded | no linked fixing issue |
| middle | [#184138](https://github.com/llvm/llvm-project/pull/184138) | — | excluded | no linked fixing issue |
| middle | [#184127](https://github.com/llvm/llvm-project/pull/184127) | — | excluded | no linked fixing issue |
| middle | [#184125](https://github.com/llvm/llvm-project/pull/184125) | — | excluded | no linked fixing issue |
| middle | [#184124](https://github.com/llvm/llvm-project/pull/184124) | — | excluded | no linked fixing issue |
| middle | [#184123](https://github.com/llvm/llvm-project/pull/184123) | — | excluded | no linked fixing issue |
| middle | [#184113](https://github.com/llvm/llvm-project/pull/184113) | — | excluded | no linked fixing issue |
| middle | [#184108](https://github.com/llvm/llvm-project/pull/184108) | — | excluded | no linked fixing issue |
| middle | [#184107](https://github.com/llvm/llvm-project/pull/184107) | — | excluded | no linked fixing issue |
| middle | [#184101](https://github.com/llvm/llvm-project/pull/184101) | — | excluded | no linked fixing issue |
| middle | [#184099](https://github.com/llvm/llvm-project/pull/184099) | — | excluded | no linked fixing issue |
| middle | [#184096](https://github.com/llvm/llvm-project/pull/184096) | — | excluded | no linked fixing issue |
| middle | [#184089](https://github.com/llvm/llvm-project/pull/184089) | — | excluded | no linked fixing issue |
| middle | [#184085](https://github.com/llvm/llvm-project/pull/184085) | — | excluded | no linked fixing issue |
| middle | [#184073](https://github.com/llvm/llvm-project/pull/184073) | — | excluded | no linked fixing issue |
| middle | [#184068](https://github.com/llvm/llvm-project/pull/184068) | — | excluded | no linked fixing issue |
| middle | [#184067](https://github.com/llvm/llvm-project/pull/184067) | — | excluded | no linked fixing issue |
| middle | [#184058](https://github.com/llvm/llvm-project/pull/184058) | — | excluded | no linked fixing issue |
| middle | [#184027](https://github.com/llvm/llvm-project/pull/184027) | — | excluded | no linked fixing issue |
| middle | [#184018](https://github.com/llvm/llvm-project/pull/184018) | — | excluded | no linked fixing issue |
| middle | [#183925](https://github.com/llvm/llvm-project/pull/183925) | — | excluded | no linked fixing issue |
| middle | [#183911](https://github.com/llvm/llvm-project/pull/183911) | — | excluded | no linked fixing issue |
| middle | [#183863](https://github.com/llvm/llvm-project/pull/183863) | — | excluded | no linked fixing issue |
| middle | [#183861](https://github.com/llvm/llvm-project/pull/183861) | — | excluded | no linked fixing issue |
| middle | [#183858](https://github.com/llvm/llvm-project/pull/183858) | — | excluded | no linked fixing issue |
| middle | [#183852](https://github.com/llvm/llvm-project/pull/183852) | — | excluded | no linked fixing issue |
| middle | [#183835](https://github.com/llvm/llvm-project/pull/183835) | — | excluded | no linked fixing issue |
| middle | [#183813](https://github.com/llvm/llvm-project/pull/183813) | — | excluded | no linked fixing issue |
| middle | [#183809](https://github.com/llvm/llvm-project/pull/183809) | — | excluded | no linked fixing issue |
| middle | [#183793](https://github.com/llvm/llvm-project/pull/183793) | — | excluded | no linked fixing issue |
| middle | [#183792](https://github.com/llvm/llvm-project/pull/183792) | — | excluded | no linked fixing issue |
| middle | [#183782](https://github.com/llvm/llvm-project/pull/183782) | — | excluded | no linked fixing issue |
| middle | [#183777](https://github.com/llvm/llvm-project/pull/183777) | — | excluded | no linked fixing issue |
| middle | [#183764](https://github.com/llvm/llvm-project/pull/183764) | — | excluded | no linked fixing issue |
| middle | [#183762](https://github.com/llvm/llvm-project/pull/183762) | — | excluded | no linked fixing issue |
| middle | [#183755](https://github.com/llvm/llvm-project/pull/183755) | #183605 | excluded | no target-family production source change; no concrete reproducer signal |
| middle | [#183750](https://github.com/llvm/llvm-project/pull/183750) | — | excluded | no linked fixing issue |
| middle | [#183748](https://github.com/llvm/llvm-project/pull/183748) | — | excluded | no linked fixing issue |
| middle | [#183738](https://github.com/llvm/llvm-project/pull/183738) | — | excluded | no linked fixing issue |
| middle | [#183737](https://github.com/llvm/llvm-project/pull/183737) | — | excluded | no linked fixing issue |
| middle | [#183736](https://github.com/llvm/llvm-project/pull/183736) | — | excluded | no linked fixing issue |
| middle | [#183735](https://github.com/llvm/llvm-project/pull/183735) | — | excluded | no linked fixing issue |
| middle | [#183729](https://github.com/llvm/llvm-project/pull/183729) | — | excluded | no linked fixing issue |
| middle | [#183719](https://github.com/llvm/llvm-project/pull/183719) | — | excluded | no linked fixing issue |
| middle | [#183716](https://github.com/llvm/llvm-project/pull/183716) | — | excluded | no linked fixing issue |
| middle | [#183698](https://github.com/llvm/llvm-project/pull/183698) | — | excluded | no linked fixing issue |
| middle | [#183693](https://github.com/llvm/llvm-project/pull/183693) | — | excluded | no linked fixing issue |
| middle | [#183692](https://github.com/llvm/llvm-project/pull/183692) | #183498 | excluded | test file exceeds 262144 bytes |
| middle | [#183689](https://github.com/llvm/llvm-project/pull/183689) | — | excluded | no linked fixing issue |
| middle | [#183688](https://github.com/llvm/llvm-project/pull/183688) | — | excluded | no linked fixing issue |
| middle | [#183641](https://github.com/llvm/llvm-project/pull/183641) | — | excluded | no linked fixing issue |
| middle | [#183634](https://github.com/llvm/llvm-project/pull/183634) | #99162 | excluded | no changed lit test |
| middle | [#183627](https://github.com/llvm/llvm-project/pull/183627) | — | excluded | no linked fixing issue |
| middle | [#183575](https://github.com/llvm/llvm-project/pull/183575) | #165813 | ready_for_reproduction | drafts/middle/165813.json |
| middle | [#183569](https://github.com/llvm/llvm-project/pull/183569) | — | excluded | no linked fixing issue |
| middle | [#183562](https://github.com/llvm/llvm-project/pull/183562) | — | excluded | no linked fixing issue |
| middle | [#183526](https://github.com/llvm/llvm-project/pull/183526) | — | excluded | no linked fixing issue |
| middle | [#183523](https://github.com/llvm/llvm-project/pull/183523) | — | excluded | no linked fixing issue |
| middle | [#183520](https://github.com/llvm/llvm-project/pull/183520) | — | excluded | no linked fixing issue |
| middle | [#183512](https://github.com/llvm/llvm-project/pull/183512) | — | excluded | no linked fixing issue |
| middle | [#183509](https://github.com/llvm/llvm-project/pull/183509) | — | excluded | no linked fixing issue |
| middle | [#183502](https://github.com/llvm/llvm-project/pull/183502) | — | excluded | no linked fixing issue |
| middle | [#183479](https://github.com/llvm/llvm-project/pull/183479) | — | excluded | no linked fixing issue |
| middle | [#183437](https://github.com/llvm/llvm-project/pull/183437) | — | excluded | no linked fixing issue |
| middle | [#183431](https://github.com/llvm/llvm-project/pull/183431) | — | excluded | no linked fixing issue |
| middle | [#183421](https://github.com/llvm/llvm-project/pull/183421) | — | excluded | no linked fixing issue |
| middle | [#183406](https://github.com/llvm/llvm-project/pull/183406) | — | excluded | no linked fixing issue |
| middle | [#183402](https://github.com/llvm/llvm-project/pull/183402) | — | excluded | no linked fixing issue |
| middle | [#183387](https://github.com/llvm/llvm-project/pull/183387) | — | excluded | no linked fixing issue |
| middle | [#183373](https://github.com/llvm/llvm-project/pull/183373) | — | excluded | no linked fixing issue |
| middle | [#183353](https://github.com/llvm/llvm-project/pull/183353) | — | excluded | no linked fixing issue |
| middle | [#183329](https://github.com/llvm/llvm-project/pull/183329) | — | excluded | no linked fixing issue |
| middle | [#183323](https://github.com/llvm/llvm-project/pull/183323) | #175630 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#183319](https://github.com/llvm/llvm-project/pull/183319) | — | excluded | no linked fixing issue |
| middle | [#183318](https://github.com/llvm/llvm-project/pull/183318) | — | excluded | no linked fixing issue |
| middle | [#183316](https://github.com/llvm/llvm-project/pull/183316) | — | excluded | no linked fixing issue |
| middle | [#183309](https://github.com/llvm/llvm-project/pull/183309) | — | excluded | no linked fixing issue |
| middle | [#183306](https://github.com/llvm/llvm-project/pull/183306) | — | excluded | no linked fixing issue |
| middle | [#183303](https://github.com/llvm/llvm-project/pull/183303) | — | excluded | no linked fixing issue |
| middle | [#183301](https://github.com/llvm/llvm-project/pull/183301) | — | excluded | no linked fixing issue |
| middle | [#183292](https://github.com/llvm/llvm-project/pull/183292) | — | excluded | no linked fixing issue |
| middle | [#183288](https://github.com/llvm/llvm-project/pull/183288) | — | excluded | no linked fixing issue |
| middle | [#183277](https://github.com/llvm/llvm-project/pull/183277) | — | excluded | no linked fixing issue |
| middle | [#183252](https://github.com/llvm/llvm-project/pull/183252) | — | excluded | no linked fixing issue |
| middle | [#183240](https://github.com/llvm/llvm-project/pull/183240) | #167059 | ready_for_reproduction | drafts/middle/167059.json |
| middle | [#183229](https://github.com/llvm/llvm-project/pull/183229) | — | excluded | no linked fixing issue |
| middle | [#183216](https://github.com/llvm/llvm-project/pull/183216) | — | excluded | no linked fixing issue |
| middle | [#183204](https://github.com/llvm/llvm-project/pull/183204) | #128062 | ready_for_reproduction | drafts/middle/128062-bd5f9384d831.json |
| middle | [#183160](https://github.com/llvm/llvm-project/pull/183160) | — | excluded | no linked fixing issue |
| middle | [#183159](https://github.com/llvm/llvm-project/pull/183159) | — | excluded | no linked fixing issue |
| middle | [#183157](https://github.com/llvm/llvm-project/pull/183157) | — | excluded | no linked fixing issue |
| middle | [#183116](https://github.com/llvm/llvm-project/pull/183116) | — | excluded | no linked fixing issue |
| middle | [#183099](https://github.com/llvm/llvm-project/pull/183099) | — | excluded | no linked fixing issue |
| middle | [#183098](https://github.com/llvm/llvm-project/pull/183098) | — | excluded | no linked fixing issue |
| middle | [#183096](https://github.com/llvm/llvm-project/pull/183096) | — | excluded | no linked fixing issue |
| middle | [#183082](https://github.com/llvm/llvm-project/pull/183082) | — | excluded | no linked fixing issue |
| middle | [#183080](https://github.com/llvm/llvm-project/pull/183080) | — | excluded | no linked fixing issue |
| middle | [#183072](https://github.com/llvm/llvm-project/pull/183072) | — | excluded | no linked fixing issue |
| middle | [#183066](https://github.com/llvm/llvm-project/pull/183066) | — | excluded | no linked fixing issue |
| middle | [#183057](https://github.com/llvm/llvm-project/pull/183057) | — | excluded | no linked fixing issue |
| middle | [#183029](https://github.com/llvm/llvm-project/pull/183029) | — | excluded | no linked fixing issue |
| middle | [#183014](https://github.com/llvm/llvm-project/pull/183014) | — | excluded | no linked fixing issue |
| middle | [#183005](https://github.com/llvm/llvm-project/pull/183005) | — | excluded | no linked fixing issue |
| middle | [#182982](https://github.com/llvm/llvm-project/pull/182982) | — | excluded | no linked fixing issue |
| middle | [#182981](https://github.com/llvm/llvm-project/pull/182981) | — | excluded | no linked fixing issue |
| middle | [#182976](https://github.com/llvm/llvm-project/pull/182976) | — | excluded | no linked fixing issue |
| middle | [#182970](https://github.com/llvm/llvm-project/pull/182970) | — | excluded | no linked fixing issue |
| middle | [#182929](https://github.com/llvm/llvm-project/pull/182929) | — | excluded | no linked fixing issue |
| middle | [#182919](https://github.com/llvm/llvm-project/pull/182919) | — | excluded | no linked fixing issue |
| middle | [#182917](https://github.com/llvm/llvm-project/pull/182917) | — | excluded | no linked fixing issue |
| middle | [#182915](https://github.com/llvm/llvm-project/pull/182915) | — | excluded | no linked fixing issue |
| middle | [#182911](https://github.com/llvm/llvm-project/pull/182911) | — | excluded | no linked fixing issue |
| middle | [#182904](https://github.com/llvm/llvm-project/pull/182904) | #166410 | excluded | no target-family production source change; no changed lit test |
| middle | [#182895](https://github.com/llvm/llvm-project/pull/182895) | #182324 | ready_for_reproduction | drafts/middle/182324.json |
| middle | [#182874](https://github.com/llvm/llvm-project/pull/182874) | — | excluded | no linked fixing issue |
| middle | [#182860](https://github.com/llvm/llvm-project/pull/182860) | — | excluded | no linked fixing issue |
| middle | [#182760](https://github.com/llvm/llvm-project/pull/182760) | — | excluded | no linked fixing issue |
| middle | [#182730](https://github.com/llvm/llvm-project/pull/182730) | #60532 | ready_for_reproduction | drafts/middle/60532.json |
| middle | [#182730](https://github.com/llvm/llvm-project/pull/182730) | #61272 | ready_for_reproduction | drafts/middle/61272.json |
| middle | [#182669](https://github.com/llvm/llvm-project/pull/182669) | — | excluded | no linked fixing issue |
| middle | [#182663](https://github.com/llvm/llvm-project/pull/182663) | — | excluded | no linked fixing issue |
| middle | [#182644](https://github.com/llvm/llvm-project/pull/182644) | #50590 | ready_for_reproduction | drafts/middle/50590.json |
| middle | [#182632](https://github.com/llvm/llvm-project/pull/182632) | — | excluded | no linked fixing issue |
| middle | [#182630](https://github.com/llvm/llvm-project/pull/182630) | — | excluded | no linked fixing issue |
| middle | [#182597](https://github.com/llvm/llvm-project/pull/182597) | #146131 | ready_for_reproduction | drafts/middle/146131.json |
| middle | [#182596](https://github.com/llvm/llvm-project/pull/182596) | — | excluded | no linked fixing issue |
| middle | [#182578](https://github.com/llvm/llvm-project/pull/182578) | — | excluded | no linked fixing issue |
| middle | [#182563](https://github.com/llvm/llvm-project/pull/182563) | — | excluded | no linked fixing issue |
| middle | [#182555](https://github.com/llvm/llvm-project/pull/182555) | — | excluded | no linked fixing issue |
| middle | [#182539](https://github.com/llvm/llvm-project/pull/182539) | — | excluded | no linked fixing issue |
| middle | [#182530](https://github.com/llvm/llvm-project/pull/182530) | — | excluded | no linked fixing issue |
| middle | [#182519](https://github.com/llvm/llvm-project/pull/182519) | — | excluded | no linked fixing issue |
| middle | [#182510](https://github.com/llvm/llvm-project/pull/182510) | — | excluded | no linked fixing issue |
| middle | [#182507](https://github.com/llvm/llvm-project/pull/182507) | — | excluded | no linked fixing issue |
| middle | [#182492](https://github.com/llvm/llvm-project/pull/182492) | — | excluded | no linked fixing issue |
| middle | [#182430](https://github.com/llvm/llvm-project/pull/182430) | — | excluded | no linked fixing issue |
| middle | [#182429](https://github.com/llvm/llvm-project/pull/182429) | — | excluded | no linked fixing issue |
| middle | [#182425](https://github.com/llvm/llvm-project/pull/182425) | — | excluded | no linked fixing issue |
| middle | [#182396](https://github.com/llvm/llvm-project/pull/182396) | — | excluded | no linked fixing issue |
| middle | [#182395](https://github.com/llvm/llvm-project/pull/182395) | — | excluded | no linked fixing issue |
| middle | [#182381](https://github.com/llvm/llvm-project/pull/182381) | — | excluded | no linked fixing issue |
| middle | [#182354](https://github.com/llvm/llvm-project/pull/182354) | — | excluded | no linked fixing issue |
| middle | [#182325](https://github.com/llvm/llvm-project/pull/182325) | — | excluded | no linked fixing issue |
| middle | [#182320](https://github.com/llvm/llvm-project/pull/182320) | — | excluded | no linked fixing issue |
| middle | [#182318](https://github.com/llvm/llvm-project/pull/182318) | — | excluded | no linked fixing issue |
| middle | [#182254](https://github.com/llvm/llvm-project/pull/182254) | — | excluded | no linked fixing issue |
| middle | [#182206](https://github.com/llvm/llvm-project/pull/182206) | — | excluded | no linked fixing issue |
| middle | [#182146](https://github.com/llvm/llvm-project/pull/182146) | — | excluded | no linked fixing issue |
| middle | [#182107](https://github.com/llvm/llvm-project/pull/182107) | — | excluded | no linked fixing issue |
| middle | [#181989](https://github.com/llvm/llvm-project/pull/181989) | — | excluded | no linked fixing issue |
| middle | [#181709](https://github.com/llvm/llvm-project/pull/181709) | — | excluded | no linked fixing issue |
| middle | [#181707](https://github.com/llvm/llvm-project/pull/181707) | — | excluded | no linked fixing issue |
| middle | [#181706](https://github.com/llvm/llvm-project/pull/181706) | — | excluded | no linked fixing issue |
| middle | [#181629](https://github.com/llvm/llvm-project/pull/181629) | — | excluded | no linked fixing issue |
| middle | [#181608](https://github.com/llvm/llvm-project/pull/181608) | — | excluded | no linked fixing issue |
| middle | [#181572](https://github.com/llvm/llvm-project/pull/181572) | — | excluded | no linked fixing issue |
| middle | [#181571](https://github.com/llvm/llvm-project/pull/181571) | — | excluded | no linked fixing issue |
| middle | [#181386](https://github.com/llvm/llvm-project/pull/181386) | — | excluded | no linked fixing issue |
| middle | [#181329](https://github.com/llvm/llvm-project/pull/181329) | — | excluded | no linked fixing issue |
| middle | [#181267](https://github.com/llvm/llvm-project/pull/181267) | — | excluded | no linked fixing issue |
| middle | [#181257](https://github.com/llvm/llvm-project/pull/181257) | — | excluded | no linked fixing issue |
| middle | [#181252](https://github.com/llvm/llvm-project/pull/181252) | — | excluded | no linked fixing issue |
| middle | [#181241](https://github.com/llvm/llvm-project/pull/181241) | — | excluded | no linked fixing issue |
| middle | [#180906](https://github.com/llvm/llvm-project/pull/180906) | — | excluded | no linked fixing issue |
| middle | [#180896](https://github.com/llvm/llvm-project/pull/180896) | — | excluded | no linked fixing issue |
| middle | [#180882](https://github.com/llvm/llvm-project/pull/180882) | — | excluded | no linked fixing issue |
| middle | [#180745](https://github.com/llvm/llvm-project/pull/180745) | — | excluded | no linked fixing issue |
| middle | [#180739](https://github.com/llvm/llvm-project/pull/180739) | — | excluded | no linked fixing issue |
| middle | [#180660](https://github.com/llvm/llvm-project/pull/180660) | — | excluded | no linked fixing issue |
| middle | [#180654](https://github.com/llvm/llvm-project/pull/180654) | — | excluded | no linked fixing issue |
| middle | [#180617](https://github.com/llvm/llvm-project/pull/180617) | — | excluded | no linked fixing issue |
| middle | [#180596](https://github.com/llvm/llvm-project/pull/180596) | #180492 | ready_for_reproduction | drafts/middle/180492.json |
| middle | [#180570](https://github.com/llvm/llvm-project/pull/180570) | — | excluded | no linked fixing issue |
| middle | [#180509](https://github.com/llvm/llvm-project/pull/180509) | — | excluded | no linked fixing issue |
| middle | [#180014](https://github.com/llvm/llvm-project/pull/180014) | #179106 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#180002](https://github.com/llvm/llvm-project/pull/180002) | #177185 | ready_for_reproduction | drafts/middle/177185.json |
| middle | [#179997](https://github.com/llvm/llvm-project/pull/179997) | — | excluded | no linked fixing issue |
| middle | [#179743](https://github.com/llvm/llvm-project/pull/179743) | — | excluded | no linked fixing issue |
| middle | [#179665](https://github.com/llvm/llvm-project/pull/179665) | — | excluded | no linked fixing issue |
| middle | [#179646](https://github.com/llvm/llvm-project/pull/179646) | — | excluded | no linked fixing issue |
| middle | [#179640](https://github.com/llvm/llvm-project/pull/179640) | #179626 | ready_for_reproduction | drafts/middle/179626.json |
| middle | [#179640](https://github.com/llvm/llvm-project/pull/179640) | #181195 | ready_for_reproduction | drafts/middle/181195.json |
| middle | [#179504](https://github.com/llvm/llvm-project/pull/179504) | — | excluded | no linked fixing issue |
| middle | [#179393](https://github.com/llvm/llvm-project/pull/179393) | — | excluded | no linked fixing issue |
| middle | [#179164](https://github.com/llvm/llvm-project/pull/179164) | — | excluded | no linked fixing issue |
| middle | [#179040](https://github.com/llvm/llvm-project/pull/179040) | — | excluded | no linked fixing issue |
| middle | [#178666](https://github.com/llvm/llvm-project/pull/178666) | — | excluded | no linked fixing issue |
| middle | [#178587](https://github.com/llvm/llvm-project/pull/178587) | — | excluded | no linked fixing issue |
| middle | [#178359](https://github.com/llvm/llvm-project/pull/178359) | — | excluded | no linked fixing issue |
| middle | [#178061](https://github.com/llvm/llvm-project/pull/178061) | — | excluded | no linked fixing issue |
| middle | [#177683](https://github.com/llvm/llvm-project/pull/177683) | — | excluded | no linked fixing issue |
| middle | [#177592](https://github.com/llvm/llvm-project/pull/177592) | — | excluded | no linked fixing issue |
| middle | [#177147](https://github.com/llvm/llvm-project/pull/177147) | — | excluded | no linked fixing issue |
| middle | [#176968](https://github.com/llvm/llvm-project/pull/176968) | — | excluded | no linked fixing issue |
| middle | [#176304](https://github.com/llvm/llvm-project/pull/176304) | — | excluded | no linked fixing issue |
| middle | [#176143](https://github.com/llvm/llvm-project/pull/176143) | — | excluded | no linked fixing issue |
| middle | [#174899](https://github.com/llvm/llvm-project/pull/174899) | — | excluded | no linked fixing issue |
| middle | [#174892](https://github.com/llvm/llvm-project/pull/174892) | — | excluded | no linked fixing issue |
| middle | [#174239](https://github.com/llvm/llvm-project/pull/174239) | — | excluded | no linked fixing issue |
| middle | [#174171](https://github.com/llvm/llvm-project/pull/174171) | — | excluded | no linked fixing issue |
| middle | [#173912](https://github.com/llvm/llvm-project/pull/173912) | — | excluded | no linked fixing issue |
| middle | [#173265](https://github.com/llvm/llvm-project/pull/173265) | — | excluded | no linked fixing issue |
| middle | [#172998](https://github.com/llvm/llvm-project/pull/172998) | — | excluded | no linked fixing issue |
| middle | [#172997](https://github.com/llvm/llvm-project/pull/172997) | — | excluded | no linked fixing issue |
| middle | [#172004](https://github.com/llvm/llvm-project/pull/172004) | — | excluded | no linked fixing issue |
| middle | [#172003](https://github.com/llvm/llvm-project/pull/172003) | — | excluded | no linked fixing issue |
| middle | [#172002](https://github.com/llvm/llvm-project/pull/172002) | — | excluded | no linked fixing issue |
| middle | [#171151](https://github.com/llvm/llvm-project/pull/171151) | — | excluded | no linked fixing issue |
| middle | [#170212](https://github.com/llvm/llvm-project/pull/170212) | — | excluded | no linked fixing issue |
| middle | [#170053](https://github.com/llvm/llvm-project/pull/170053) | — | excluded | no linked fixing issue |
| middle | [#169923](https://github.com/llvm/llvm-project/pull/169923) | #168688 | ready_for_reproduction | drafts/middle/168688.json |
| middle | [#169509](https://github.com/llvm/llvm-project/pull/169509) | — | excluded | no linked fixing issue |
| middle | [#167310](https://github.com/llvm/llvm-project/pull/167310) | — | excluded | no linked fixing issue |
| middle | [#167309](https://github.com/llvm/llvm-project/pull/167309) | — | excluded | no linked fixing issue |
| middle | [#165975](https://github.com/llvm/llvm-project/pull/165975) | #163110 | ready_for_reproduction | drafts/middle/163110.json |
| middle | [#165156](https://github.com/llvm/llvm-project/pull/165156) | — | excluded | no linked fixing issue |
| middle | [#164382](https://github.com/llvm/llvm-project/pull/164382) | #114772 | ready_for_reproduction | drafts/middle/114772.json |
| middle | [#164382](https://github.com/llvm/llvm-project/pull/164382) | #63142 | ready_for_reproduction | drafts/middle/63142.json |
| middle | [#155590](https://github.com/llvm/llvm-project/pull/155590) | — | excluded | no linked fixing issue |
| middle | [#155579](https://github.com/llvm/llvm-project/pull/155579) | — | excluded | no linked fixing issue |
| middle | [#155079](https://github.com/llvm/llvm-project/pull/155079) | — | excluded | no linked fixing issue |
| middle | [#152823](https://github.com/llvm/llvm-project/pull/152823) | — | excluded | no linked fixing issue |
| middle | [#150450](https://github.com/llvm/llvm-project/pull/150450) | — | excluded | no linked fixing issue |
| middle | [#137639](https://github.com/llvm/llvm-project/pull/137639) | #131779 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#134016](https://github.com/llvm/llvm-project/pull/134016) | — | excluded | no linked fixing issue |
| middle | [#103400](https://github.com/llvm/llvm-project/pull/103400) | — | excluded | no linked fixing issue |
| middle | [#95103](https://github.com/llvm/llvm-project/pull/95103) | — | excluded | no linked fixing issue |
| middle | [#91961](https://github.com/llvm/llvm-project/pull/91961) | — | excluded | no linked fixing issue |
| middle | [#91196](https://github.com/llvm/llvm-project/pull/91196) | — | excluded | no linked fixing issue |
| middle | [#77370](https://github.com/llvm/llvm-project/pull/77370) | — | excluded | no linked fixing issue |
| middle | [#70794](https://github.com/llvm/llvm-project/pull/70794) | — | excluded | no linked fixing issue |
| middle | [#199774](https://github.com/llvm/llvm-project/pull/199774) | — | excluded | no linked fixing issue |
| middle | [#199763](https://github.com/llvm/llvm-project/pull/199763) | — | excluded | no linked fixing issue |
| middle | [#199734](https://github.com/llvm/llvm-project/pull/199734) | — | excluded | no linked fixing issue |
| middle | [#199728](https://github.com/llvm/llvm-project/pull/199728) | — | excluded | no linked fixing issue |
| middle | [#199725](https://github.com/llvm/llvm-project/pull/199725) | — | excluded | no linked fixing issue |
| middle | [#199724](https://github.com/llvm/llvm-project/pull/199724) | — | excluded | no linked fixing issue |
| middle | [#199713](https://github.com/llvm/llvm-project/pull/199713) | #199702 | ready_for_reproduction | drafts/middle/199702.json |
| middle | [#199706](https://github.com/llvm/llvm-project/pull/199706) | — | excluded | no linked fixing issue |
| middle | [#199696](https://github.com/llvm/llvm-project/pull/199696) | #199662 | ready_for_reproduction | drafts/middle/199662.json |
| middle | [#199693](https://github.com/llvm/llvm-project/pull/199693) | — | excluded | no linked fixing issue |
| middle | [#199679](https://github.com/llvm/llvm-project/pull/199679) | — | excluded | no linked fixing issue |
| middle | [#199656](https://github.com/llvm/llvm-project/pull/199656) | — | excluded | no linked fixing issue |
| middle | [#199612](https://github.com/llvm/llvm-project/pull/199612) | — | excluded | no linked fixing issue |
| middle | [#199592](https://github.com/llvm/llvm-project/pull/199592) | — | excluded | no linked fixing issue |
| middle | [#199571](https://github.com/llvm/llvm-project/pull/199571) | — | excluded | no linked fixing issue |
| middle | [#199568](https://github.com/llvm/llvm-project/pull/199568) | — | excluded | no linked fixing issue |
| middle | [#199559](https://github.com/llvm/llvm-project/pull/199559) | #199406 | ready_for_reproduction | drafts/middle/199406.json |
| middle | [#199539](https://github.com/llvm/llvm-project/pull/199539) | — | excluded | no linked fixing issue |
| middle | [#199498](https://github.com/llvm/llvm-project/pull/199498) | — | excluded | no linked fixing issue |
| middle | [#199468](https://github.com/llvm/llvm-project/pull/199468) | — | excluded | no linked fixing issue |
| middle | [#199461](https://github.com/llvm/llvm-project/pull/199461) | — | excluded | no linked fixing issue |
| middle | [#199443](https://github.com/llvm/llvm-project/pull/199443) | #199406 | ready_for_reproduction | drafts/middle/199406-3f561eab147a.json |
| middle | [#199433](https://github.com/llvm/llvm-project/pull/199433) | — | excluded | no linked fixing issue |
| middle | [#199428](https://github.com/llvm/llvm-project/pull/199428) | #199267 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#199423](https://github.com/llvm/llvm-project/pull/199423) | — | excluded | no linked fixing issue |
| middle | [#199421](https://github.com/llvm/llvm-project/pull/199421) | — | excluded | no linked fixing issue |
| middle | [#199408](https://github.com/llvm/llvm-project/pull/199408) | — | excluded | no linked fixing issue |
| middle | [#199401](https://github.com/llvm/llvm-project/pull/199401) | — | excluded | no linked fixing issue |
| middle | [#199388](https://github.com/llvm/llvm-project/pull/199388) | #199267 | ready_for_reproduction | drafts/middle/199267.json |
| middle | [#199380](https://github.com/llvm/llvm-project/pull/199380) | — | excluded | no linked fixing issue |
| middle | [#199378](https://github.com/llvm/llvm-project/pull/199378) | — | excluded | no linked fixing issue |
| middle | [#199372](https://github.com/llvm/llvm-project/pull/199372) | — | excluded | no linked fixing issue |
| middle | [#199370](https://github.com/llvm/llvm-project/pull/199370) | — | excluded | no linked fixing issue |
| middle | [#199365](https://github.com/llvm/llvm-project/pull/199365) | — | excluded | no linked fixing issue |
| middle | [#199341](https://github.com/llvm/llvm-project/pull/199341) | — | excluded | no linked fixing issue |
| middle | [#199335](https://github.com/llvm/llvm-project/pull/199335) | — | excluded | no linked fixing issue |
| middle | [#199310](https://github.com/llvm/llvm-project/pull/199310) | — | excluded | no linked fixing issue |
| middle | [#199309](https://github.com/llvm/llvm-project/pull/199309) | — | excluded | no linked fixing issue |
| middle | [#199306](https://github.com/llvm/llvm-project/pull/199306) | — | excluded | no linked fixing issue |
| middle | [#199286](https://github.com/llvm/llvm-project/pull/199286) | — | excluded | no linked fixing issue |
| middle | [#199284](https://github.com/llvm/llvm-project/pull/199284) | — | excluded | no linked fixing issue |
| middle | [#199275](https://github.com/llvm/llvm-project/pull/199275) | — | excluded | no linked fixing issue |
| middle | [#199268](https://github.com/llvm/llvm-project/pull/199268) | #173360 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#199242](https://github.com/llvm/llvm-project/pull/199242) | — | excluded | no linked fixing issue |
| middle | [#199235](https://github.com/llvm/llvm-project/pull/199235) | — | excluded | no linked fixing issue |
| middle | [#199233](https://github.com/llvm/llvm-project/pull/199233) | — | excluded | no linked fixing issue |
| middle | [#199231](https://github.com/llvm/llvm-project/pull/199231) | — | excluded | no linked fixing issue |
| middle | [#199222](https://github.com/llvm/llvm-project/pull/199222) | — | excluded | no linked fixing issue |
| middle | [#199213](https://github.com/llvm/llvm-project/pull/199213) | — | excluded | no linked fixing issue |
| middle | [#199208](https://github.com/llvm/llvm-project/pull/199208) | — | excluded | no linked fixing issue |
| middle | [#199202](https://github.com/llvm/llvm-project/pull/199202) | — | excluded | no linked fixing issue |
| middle | [#199170](https://github.com/llvm/llvm-project/pull/199170) | — | excluded | no linked fixing issue |
| middle | [#199150](https://github.com/llvm/llvm-project/pull/199150) | — | excluded | no linked fixing issue |
| middle | [#199129](https://github.com/llvm/llvm-project/pull/199129) | — | excluded | no linked fixing issue |
| middle | [#199128](https://github.com/llvm/llvm-project/pull/199128) | — | excluded | no linked fixing issue |
| middle | [#199118](https://github.com/llvm/llvm-project/pull/199118) | — | excluded | no linked fixing issue |
| middle | [#199109](https://github.com/llvm/llvm-project/pull/199109) | — | excluded | no linked fixing issue |
| middle | [#199106](https://github.com/llvm/llvm-project/pull/199106) | — | excluded | no linked fixing issue |
| middle | [#199089](https://github.com/llvm/llvm-project/pull/199089) | #199021 | ready_for_reproduction | drafts/middle/199021.json |
| middle | [#199077](https://github.com/llvm/llvm-project/pull/199077) | — | excluded | no linked fixing issue |
| middle | [#199074](https://github.com/llvm/llvm-project/pull/199074) | — | excluded | no linked fixing issue |
| middle | [#199042](https://github.com/llvm/llvm-project/pull/199042) | — | excluded | no linked fixing issue |
| middle | [#199041](https://github.com/llvm/llvm-project/pull/199041) | — | excluded | no linked fixing issue |
| middle | [#198993](https://github.com/llvm/llvm-project/pull/198993) | — | excluded | no linked fixing issue |
| middle | [#198982](https://github.com/llvm/llvm-project/pull/198982) | — | excluded | no linked fixing issue |
| middle | [#198940](https://github.com/llvm/llvm-project/pull/198940) | — | excluded | no linked fixing issue |
| middle | [#198930](https://github.com/llvm/llvm-project/pull/198930) | — | excluded | no linked fixing issue |
| middle | [#198920](https://github.com/llvm/llvm-project/pull/198920) | — | excluded | no linked fixing issue |
| middle | [#198917](https://github.com/llvm/llvm-project/pull/198917) | — | excluded | no linked fixing issue |
| middle | [#198915](https://github.com/llvm/llvm-project/pull/198915) | #198364 | ready_for_reproduction | drafts/middle/198364.json |
| middle | [#198874](https://github.com/llvm/llvm-project/pull/198874) | — | excluded | no linked fixing issue |
| middle | [#198833](https://github.com/llvm/llvm-project/pull/198833) | — | excluded | no linked fixing issue |
| middle | [#198819](https://github.com/llvm/llvm-project/pull/198819) | — | excluded | no linked fixing issue |
| middle | [#198813](https://github.com/llvm/llvm-project/pull/198813) | — | excluded | no linked fixing issue |
| middle | [#198802](https://github.com/llvm/llvm-project/pull/198802) | — | excluded | no linked fixing issue |
| middle | [#198790](https://github.com/llvm/llvm-project/pull/198790) | — | excluded | no linked fixing issue |
| middle | [#198760](https://github.com/llvm/llvm-project/pull/198760) | — | excluded | no linked fixing issue |
| middle | [#198756](https://github.com/llvm/llvm-project/pull/198756) | — | excluded | no linked fixing issue |
| middle | [#198714](https://github.com/llvm/llvm-project/pull/198714) | — | excluded | no linked fixing issue |
| middle | [#198666](https://github.com/llvm/llvm-project/pull/198666) | — | excluded | no linked fixing issue |
| middle | [#198658](https://github.com/llvm/llvm-project/pull/198658) | — | excluded | no linked fixing issue |
| middle | [#198650](https://github.com/llvm/llvm-project/pull/198650) | — | excluded | no linked fixing issue |
| middle | [#198646](https://github.com/llvm/llvm-project/pull/198646) | — | excluded | no linked fixing issue |
| middle | [#198623](https://github.com/llvm/llvm-project/pull/198623) | — | excluded | no linked fixing issue |
| middle | [#198592](https://github.com/llvm/llvm-project/pull/198592) | — | excluded | no linked fixing issue |
| middle | [#198571](https://github.com/llvm/llvm-project/pull/198571) | — | excluded | no linked fixing issue |
| middle | [#198564](https://github.com/llvm/llvm-project/pull/198564) | — | excluded | no linked fixing issue |
| middle | [#198562](https://github.com/llvm/llvm-project/pull/198562) | — | excluded | no linked fixing issue |
| middle | [#198560](https://github.com/llvm/llvm-project/pull/198560) | — | excluded | no linked fixing issue |
| middle | [#198543](https://github.com/llvm/llvm-project/pull/198543) | — | excluded | no linked fixing issue |
| middle | [#198539](https://github.com/llvm/llvm-project/pull/198539) | — | excluded | no linked fixing issue |
| middle | [#198535](https://github.com/llvm/llvm-project/pull/198535) | — | excluded | no linked fixing issue |
| middle | [#198531](https://github.com/llvm/llvm-project/pull/198531) | — | excluded | no linked fixing issue |
| middle | [#198520](https://github.com/llvm/llvm-project/pull/198520) | — | excluded | no linked fixing issue |
| middle | [#198518](https://github.com/llvm/llvm-project/pull/198518) | — | excluded | no linked fixing issue |
| middle | [#198498](https://github.com/llvm/llvm-project/pull/198498) | — | excluded | no linked fixing issue |
| middle | [#198496](https://github.com/llvm/llvm-project/pull/198496) | — | excluded | no linked fixing issue |
| middle | [#198446](https://github.com/llvm/llvm-project/pull/198446) | — | excluded | no linked fixing issue |
| middle | [#198431](https://github.com/llvm/llvm-project/pull/198431) | — | excluded | no linked fixing issue |
| middle | [#198408](https://github.com/llvm/llvm-project/pull/198408) | — | excluded | no linked fixing issue |
| middle | [#198407](https://github.com/llvm/llvm-project/pull/198407) | — | excluded | no linked fixing issue |
| middle | [#198400](https://github.com/llvm/llvm-project/pull/198400) | — | excluded | no linked fixing issue |
| middle | [#198389](https://github.com/llvm/llvm-project/pull/198389) | — | excluded | no linked fixing issue |
| middle | [#198387](https://github.com/llvm/llvm-project/pull/198387) | #198274 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#198383](https://github.com/llvm/llvm-project/pull/198383) | — | excluded | no linked fixing issue |
| middle | [#198378](https://github.com/llvm/llvm-project/pull/198378) | — | excluded | no linked fixing issue |
| middle | [#198336](https://github.com/llvm/llvm-project/pull/198336) | — | excluded | no linked fixing issue |
| middle | [#198334](https://github.com/llvm/llvm-project/pull/198334) | #197765 | ready_for_reproduction | drafts/middle/197765.json |
| middle | [#198322](https://github.com/llvm/llvm-project/pull/198322) | — | excluded | no linked fixing issue |
| middle | [#198321](https://github.com/llvm/llvm-project/pull/198321) | #198274 | excluded | no changed lit test |
| middle | [#198305](https://github.com/llvm/llvm-project/pull/198305) | — | excluded | no linked fixing issue |
| middle | [#198302](https://github.com/llvm/llvm-project/pull/198302) | — | excluded | no linked fixing issue |
| middle | [#198272](https://github.com/llvm/llvm-project/pull/198272) | #198264 | excluded | no target-family production source change |
| middle | [#198265](https://github.com/llvm/llvm-project/pull/198265) | — | excluded | no linked fixing issue |
| middle | [#198253](https://github.com/llvm/llvm-project/pull/198253) | — | excluded | no linked fixing issue |
| middle | [#198225](https://github.com/llvm/llvm-project/pull/198225) | #198179 | ready_for_reproduction | drafts/middle/198179.json |
| middle | [#198214](https://github.com/llvm/llvm-project/pull/198214) | — | excluded | no linked fixing issue |
| middle | [#198210](https://github.com/llvm/llvm-project/pull/198210) | — | excluded | no linked fixing issue |
| middle | [#198203](https://github.com/llvm/llvm-project/pull/198203) | — | excluded | no linked fixing issue |
| middle | [#198194](https://github.com/llvm/llvm-project/pull/198194) | #43353 | ready_for_reproduction | drafts/middle/43353.json |
| middle | [#198186](https://github.com/llvm/llvm-project/pull/198186) | — | excluded | no linked fixing issue |
| middle | [#198178](https://github.com/llvm/llvm-project/pull/198178) | — | excluded | no linked fixing issue |
| middle | [#198174](https://github.com/llvm/llvm-project/pull/198174) | #198040 | ready_for_reproduction | drafts/middle/198040.json |
| middle | [#198151](https://github.com/llvm/llvm-project/pull/198151) | — | excluded | no linked fixing issue |
| middle | [#198144](https://github.com/llvm/llvm-project/pull/198144) | — | excluded | no linked fixing issue |
| middle | [#198141](https://github.com/llvm/llvm-project/pull/198141) | — | excluded | no linked fixing issue |
| middle | [#198140](https://github.com/llvm/llvm-project/pull/198140) | — | excluded | no linked fixing issue |
| middle | [#198124](https://github.com/llvm/llvm-project/pull/198124) | — | excluded | no linked fixing issue |
| middle | [#198123](https://github.com/llvm/llvm-project/pull/198123) | #198076 | ready_for_reproduction | drafts/middle/198076.json |
| middle | [#198122](https://github.com/llvm/llvm-project/pull/198122) | — | excluded | no linked fixing issue |
| middle | [#198120](https://github.com/llvm/llvm-project/pull/198120) | #197765 | ready_for_reproduction | drafts/middle/197765-8156fcedc45e.json |
| middle | [#198119](https://github.com/llvm/llvm-project/pull/198119) | — | excluded | no linked fixing issue |
| middle | [#198118](https://github.com/llvm/llvm-project/pull/198118) | — | excluded | no linked fixing issue |
| middle | [#198114](https://github.com/llvm/llvm-project/pull/198114) | — | excluded | no linked fixing issue |
| middle | [#198080](https://github.com/llvm/llvm-project/pull/198080) | — | excluded | no linked fixing issue |
| middle | [#198024](https://github.com/llvm/llvm-project/pull/198024) | — | excluded | no linked fixing issue |
| middle | [#198011](https://github.com/llvm/llvm-project/pull/198011) | — | excluded | no linked fixing issue |
| middle | [#197994](https://github.com/llvm/llvm-project/pull/197994) | — | excluded | no linked fixing issue |
| middle | [#197986](https://github.com/llvm/llvm-project/pull/197986) | — | excluded | no linked fixing issue |
| middle | [#197969](https://github.com/llvm/llvm-project/pull/197969) | — | excluded | no linked fixing issue |
| middle | [#197948](https://github.com/llvm/llvm-project/pull/197948) | #196787 | ready_for_reproduction | drafts/middle/196787.json |
| middle | [#197939](https://github.com/llvm/llvm-project/pull/197939) | — | excluded | no linked fixing issue |
| middle | [#197936](https://github.com/llvm/llvm-project/pull/197936) | — | excluded | no linked fixing issue |
| middle | [#197935](https://github.com/llvm/llvm-project/pull/197935) | — | excluded | no linked fixing issue |
| middle | [#197931](https://github.com/llvm/llvm-project/pull/197931) | — | excluded | no linked fixing issue |
| middle | [#197923](https://github.com/llvm/llvm-project/pull/197923) | #148851 | ready_for_reproduction | drafts/middle/148851.json |
| middle | [#197922](https://github.com/llvm/llvm-project/pull/197922) | — | excluded | no linked fixing issue |
| middle | [#197914](https://github.com/llvm/llvm-project/pull/197914) | #197910 | ready_for_reproduction | drafts/middle/197910.json |
| middle | [#197914](https://github.com/llvm/llvm-project/pull/197914) | #196709 | ready_for_reproduction | drafts/middle/196709.json |
| middle | [#197900](https://github.com/llvm/llvm-project/pull/197900) | #197701 | ready_for_reproduction | drafts/middle/197701.json |
| middle | [#197891](https://github.com/llvm/llvm-project/pull/197891) | — | excluded | no linked fixing issue |
| middle | [#197870](https://github.com/llvm/llvm-project/pull/197870) | — | excluded | no linked fixing issue |
| middle | [#197850](https://github.com/llvm/llvm-project/pull/197850) | — | excluded | no linked fixing issue |
| middle | [#197794](https://github.com/llvm/llvm-project/pull/197794) | — | excluded | no linked fixing issue |
| middle | [#197763](https://github.com/llvm/llvm-project/pull/197763) | — | excluded | no linked fixing issue |
| middle | [#197761](https://github.com/llvm/llvm-project/pull/197761) | — | excluded | no linked fixing issue |
| middle | [#197750](https://github.com/llvm/llvm-project/pull/197750) | — | excluded | no linked fixing issue |
| middle | [#197734](https://github.com/llvm/llvm-project/pull/197734) | — | excluded | no linked fixing issue |
| middle | [#197723](https://github.com/llvm/llvm-project/pull/197723) | — | excluded | no linked fixing issue |
| middle | [#197722](https://github.com/llvm/llvm-project/pull/197722) | — | excluded | no linked fixing issue |
| middle | [#197710](https://github.com/llvm/llvm-project/pull/197710) | — | excluded | no linked fixing issue |
| middle | [#197703](https://github.com/llvm/llvm-project/pull/197703) | — | excluded | no linked fixing issue |
| middle | [#197698](https://github.com/llvm/llvm-project/pull/197698) | — | excluded | no linked fixing issue |
| middle | [#197697](https://github.com/llvm/llvm-project/pull/197697) | — | excluded | no linked fixing issue |
| middle | [#197695](https://github.com/llvm/llvm-project/pull/197695) | — | excluded | no linked fixing issue |
| middle | [#197675](https://github.com/llvm/llvm-project/pull/197675) | #194328 | ready_for_reproduction | drafts/middle/194328.json |
| middle | [#197659](https://github.com/llvm/llvm-project/pull/197659) | #194617 | ready_for_reproduction | drafts/middle/194617.json |
| middle | [#197656](https://github.com/llvm/llvm-project/pull/197656) | — | excluded | no linked fixing issue |
| middle | [#197632](https://github.com/llvm/llvm-project/pull/197632) | — | excluded | no linked fixing issue |
| middle | [#197617](https://github.com/llvm/llvm-project/pull/197617) | — | excluded | no linked fixing issue |
| middle | [#197616](https://github.com/llvm/llvm-project/pull/197616) | — | excluded | no linked fixing issue |
| middle | [#197615](https://github.com/llvm/llvm-project/pull/197615) | — | excluded | no linked fixing issue |
| middle | [#197599](https://github.com/llvm/llvm-project/pull/197599) | — | excluded | no linked fixing issue |
| middle | [#197589](https://github.com/llvm/llvm-project/pull/197589) | — | excluded | no linked fixing issue |
| middle | [#197577](https://github.com/llvm/llvm-project/pull/197577) | — | excluded | no linked fixing issue |
| middle | [#197552](https://github.com/llvm/llvm-project/pull/197552) | — | excluded | no linked fixing issue |
| middle | [#197550](https://github.com/llvm/llvm-project/pull/197550) | — | excluded | no linked fixing issue |
| middle | [#197545](https://github.com/llvm/llvm-project/pull/197545) | — | excluded | no linked fixing issue |
| middle | [#197544](https://github.com/llvm/llvm-project/pull/197544) | — | excluded | no linked fixing issue |
| middle | [#197541](https://github.com/llvm/llvm-project/pull/197541) | — | excluded | no linked fixing issue |
| middle | [#197536](https://github.com/llvm/llvm-project/pull/197536) | — | excluded | no linked fixing issue |
| middle | [#197535](https://github.com/llvm/llvm-project/pull/197535) | — | excluded | no linked fixing issue |
| middle | [#197530](https://github.com/llvm/llvm-project/pull/197530) | — | excluded | no linked fixing issue |
| middle | [#197512](https://github.com/llvm/llvm-project/pull/197512) | — | excluded | no linked fixing issue |
| middle | [#197504](https://github.com/llvm/llvm-project/pull/197504) | — | excluded | no linked fixing issue |
| middle | [#197499](https://github.com/llvm/llvm-project/pull/197499) | — | excluded | no linked fixing issue |
| middle | [#197496](https://github.com/llvm/llvm-project/pull/197496) | — | excluded | no linked fixing issue |
| middle | [#197494](https://github.com/llvm/llvm-project/pull/197494) | — | excluded | no linked fixing issue |
| middle | [#197481](https://github.com/llvm/llvm-project/pull/197481) | — | excluded | no linked fixing issue |
| middle | [#197448](https://github.com/llvm/llvm-project/pull/197448) | — | excluded | no linked fixing issue |
| middle | [#197427](https://github.com/llvm/llvm-project/pull/197427) | — | excluded | no linked fixing issue |
| middle | [#197417](https://github.com/llvm/llvm-project/pull/197417) | — | excluded | no linked fixing issue |
| middle | [#197388](https://github.com/llvm/llvm-project/pull/197388) | — | excluded | no linked fixing issue |
| middle | [#197373](https://github.com/llvm/llvm-project/pull/197373) | — | excluded | no linked fixing issue |
| middle | [#197357](https://github.com/llvm/llvm-project/pull/197357) | — | excluded | no linked fixing issue |
| middle | [#197353](https://github.com/llvm/llvm-project/pull/197353) | — | excluded | no linked fixing issue |
| middle | [#197350](https://github.com/llvm/llvm-project/pull/197350) | — | excluded | no linked fixing issue |
| middle | [#197339](https://github.com/llvm/llvm-project/pull/197339) | — | excluded | no linked fixing issue |
| middle | [#197335](https://github.com/llvm/llvm-project/pull/197335) | — | excluded | no linked fixing issue |
| middle | [#197331](https://github.com/llvm/llvm-project/pull/197331) | — | excluded | no linked fixing issue |
| middle | [#197301](https://github.com/llvm/llvm-project/pull/197301) | #197132 | ready_for_reproduction | drafts/middle/197132.json |
| middle | [#197291](https://github.com/llvm/llvm-project/pull/197291) | #196914 | ready_for_reproduction | drafts/middle/196914.json |
| middle | [#197283](https://github.com/llvm/llvm-project/pull/197283) | — | excluded | no linked fixing issue |
| middle | [#197279](https://github.com/llvm/llvm-project/pull/197279) | — | excluded | no linked fixing issue |
| middle | [#197264](https://github.com/llvm/llvm-project/pull/197264) | — | excluded | no linked fixing issue |
| middle | [#197243](https://github.com/llvm/llvm-project/pull/197243) | — | excluded | no linked fixing issue |
| middle | [#197236](https://github.com/llvm/llvm-project/pull/197236) | — | excluded | no linked fixing issue |
| middle | [#197231](https://github.com/llvm/llvm-project/pull/197231) | — | excluded | no linked fixing issue |
| middle | [#197225](https://github.com/llvm/llvm-project/pull/197225) | #196954 | ready_for_reproduction | drafts/middle/196954.json |
| middle | [#197216](https://github.com/llvm/llvm-project/pull/197216) | — | excluded | no linked fixing issue |
| middle | [#197209](https://github.com/llvm/llvm-project/pull/197209) | — | excluded | no linked fixing issue |
| middle | [#197194](https://github.com/llvm/llvm-project/pull/197194) | — | excluded | no linked fixing issue |
| middle | [#197192](https://github.com/llvm/llvm-project/pull/197192) | — | excluded | no linked fixing issue |
| middle | [#197188](https://github.com/llvm/llvm-project/pull/197188) | — | excluded | no linked fixing issue |
| middle | [#197172](https://github.com/llvm/llvm-project/pull/197172) | — | excluded | no linked fixing issue |
| middle | [#197164](https://github.com/llvm/llvm-project/pull/197164) | — | excluded | no linked fixing issue |
| middle | [#197163](https://github.com/llvm/llvm-project/pull/197163) | — | excluded | no linked fixing issue |
| middle | [#197157](https://github.com/llvm/llvm-project/pull/197157) | — | excluded | no linked fixing issue |
| middle | [#197146](https://github.com/llvm/llvm-project/pull/197146) | — | excluded | no linked fixing issue |
| middle | [#197141](https://github.com/llvm/llvm-project/pull/197141) | — | excluded | no linked fixing issue |
| middle | [#197138](https://github.com/llvm/llvm-project/pull/197138) | — | excluded | no linked fixing issue |
| middle | [#197134](https://github.com/llvm/llvm-project/pull/197134) | — | excluded | no linked fixing issue |
| middle | [#197118](https://github.com/llvm/llvm-project/pull/197118) | — | excluded | no linked fixing issue |
| middle | [#197114](https://github.com/llvm/llvm-project/pull/197114) | — | excluded | no linked fixing issue |
| middle | [#197105](https://github.com/llvm/llvm-project/pull/197105) | — | excluded | no linked fixing issue |
| middle | [#197082](https://github.com/llvm/llvm-project/pull/197082) | — | excluded | no linked fixing issue |
| middle | [#197017](https://github.com/llvm/llvm-project/pull/197017) | — | excluded | no linked fixing issue |
| middle | [#196965](https://github.com/llvm/llvm-project/pull/196965) | — | excluded | no linked fixing issue |
| middle | [#196961](https://github.com/llvm/llvm-project/pull/196961) | — | excluded | no linked fixing issue |
| middle | [#196956](https://github.com/llvm/llvm-project/pull/196956) | — | excluded | no linked fixing issue |
| middle | [#196950](https://github.com/llvm/llvm-project/pull/196950) | — | excluded | no linked fixing issue |
| middle | [#196947](https://github.com/llvm/llvm-project/pull/196947) | — | excluded | no linked fixing issue |
| middle | [#196942](https://github.com/llvm/llvm-project/pull/196942) | #196935 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#196923](https://github.com/llvm/llvm-project/pull/196923) | — | excluded | no linked fixing issue |
| middle | [#196922](https://github.com/llvm/llvm-project/pull/196922) | — | excluded | no linked fixing issue |
| middle | [#196921](https://github.com/llvm/llvm-project/pull/196921) | — | excluded | no linked fixing issue |
| middle | [#196918](https://github.com/llvm/llvm-project/pull/196918) | — | excluded | no linked fixing issue |
| middle | [#196897](https://github.com/llvm/llvm-project/pull/196897) | — | excluded | no linked fixing issue |
| middle | [#196890](https://github.com/llvm/llvm-project/pull/196890) | — | excluded | no linked fixing issue |
| middle | [#196883](https://github.com/llvm/llvm-project/pull/196883) | — | excluded | no linked fixing issue |
| middle | [#196875](https://github.com/llvm/llvm-project/pull/196875) | — | excluded | no linked fixing issue |
| middle | [#196854](https://github.com/llvm/llvm-project/pull/196854) | — | excluded | no linked fixing issue |
| middle | [#196841](https://github.com/llvm/llvm-project/pull/196841) | — | excluded | no linked fixing issue |
| middle | [#196840](https://github.com/llvm/llvm-project/pull/196840) | — | excluded | no linked fixing issue |
| middle | [#196839](https://github.com/llvm/llvm-project/pull/196839) | — | excluded | no linked fixing issue |
| middle | [#196838](https://github.com/llvm/llvm-project/pull/196838) | — | excluded | no linked fixing issue |
| middle | [#196825](https://github.com/llvm/llvm-project/pull/196825) | — | excluded | no linked fixing issue |
| middle | [#196811](https://github.com/llvm/llvm-project/pull/196811) | — | excluded | no linked fixing issue |
| middle | [#196806](https://github.com/llvm/llvm-project/pull/196806) | — | excluded | no linked fixing issue |
| middle | [#196802](https://github.com/llvm/llvm-project/pull/196802) | — | excluded | no linked fixing issue |
| middle | [#196796](https://github.com/llvm/llvm-project/pull/196796) | — | excluded | no linked fixing issue |
| middle | [#196795](https://github.com/llvm/llvm-project/pull/196795) | — | excluded | no linked fixing issue |
| middle | [#196784](https://github.com/llvm/llvm-project/pull/196784) | — | excluded | no linked fixing issue |
| middle | [#196756](https://github.com/llvm/llvm-project/pull/196756) | — | excluded | no linked fixing issue |
| middle | [#196748](https://github.com/llvm/llvm-project/pull/196748) | — | excluded | no linked fixing issue |
| middle | [#196747](https://github.com/llvm/llvm-project/pull/196747) | — | excluded | no linked fixing issue |
| middle | [#196740](https://github.com/llvm/llvm-project/pull/196740) | — | excluded | no linked fixing issue |
| middle | [#196732](https://github.com/llvm/llvm-project/pull/196732) | — | excluded | no linked fixing issue |
| middle | [#196722](https://github.com/llvm/llvm-project/pull/196722) | — | excluded | no linked fixing issue |
| middle | [#196691](https://github.com/llvm/llvm-project/pull/196691) | #196242 | ready_for_reproduction | drafts/middle/196242.json |
| middle | [#196649](https://github.com/llvm/llvm-project/pull/196649) | — | excluded | no linked fixing issue |
| middle | [#196634](https://github.com/llvm/llvm-project/pull/196634) | — | excluded | no linked fixing issue |
| middle | [#196630](https://github.com/llvm/llvm-project/pull/196630) | — | excluded | no linked fixing issue |
| middle | [#196591](https://github.com/llvm/llvm-project/pull/196591) | — | excluded | no linked fixing issue |
| middle | [#196581](https://github.com/llvm/llvm-project/pull/196581) | — | excluded | no linked fixing issue |
| middle | [#196563](https://github.com/llvm/llvm-project/pull/196563) | — | excluded | no linked fixing issue |
| middle | [#196562](https://github.com/llvm/llvm-project/pull/196562) | — | excluded | no linked fixing issue |
| middle | [#196556](https://github.com/llvm/llvm-project/pull/196556) | — | excluded | no linked fixing issue |
| middle | [#196494](https://github.com/llvm/llvm-project/pull/196494) | — | excluded | no linked fixing issue |
| middle | [#196475](https://github.com/llvm/llvm-project/pull/196475) | — | excluded | no linked fixing issue |
| middle | [#196461](https://github.com/llvm/llvm-project/pull/196461) | — | excluded | no linked fixing issue |
| middle | [#196449](https://github.com/llvm/llvm-project/pull/196449) | #196281 | ready_for_reproduction | drafts/middle/196281.json |
| middle | [#196429](https://github.com/llvm/llvm-project/pull/196429) | — | excluded | no linked fixing issue |
| middle | [#196415](https://github.com/llvm/llvm-project/pull/196415) | — | excluded | no linked fixing issue |
| middle | [#196362](https://github.com/llvm/llvm-project/pull/196362) | — | excluded | no linked fixing issue |
| middle | [#196360](https://github.com/llvm/llvm-project/pull/196360) | — | excluded | no linked fixing issue |
| middle | [#196357](https://github.com/llvm/llvm-project/pull/196357) | — | excluded | no linked fixing issue |
| middle | [#196355](https://github.com/llvm/llvm-project/pull/196355) | — | excluded | no linked fixing issue |
| middle | [#196345](https://github.com/llvm/llvm-project/pull/196345) | — | excluded | no linked fixing issue |
| middle | [#196333](https://github.com/llvm/llvm-project/pull/196333) | — | excluded | no linked fixing issue |
| middle | [#196317](https://github.com/llvm/llvm-project/pull/196317) | — | excluded | no linked fixing issue |
| middle | [#196309](https://github.com/llvm/llvm-project/pull/196309) | — | excluded | no linked fixing issue |
| middle | [#196299](https://github.com/llvm/llvm-project/pull/196299) | — | excluded | no linked fixing issue |
| middle | [#196297](https://github.com/llvm/llvm-project/pull/196297) | — | excluded | no linked fixing issue |
| middle | [#196273](https://github.com/llvm/llvm-project/pull/196273) | — | excluded | no linked fixing issue |
| middle | [#196257](https://github.com/llvm/llvm-project/pull/196257) | — | excluded | no linked fixing issue |
| middle | [#196254](https://github.com/llvm/llvm-project/pull/196254) | — | excluded | no linked fixing issue |
| middle | [#196251](https://github.com/llvm/llvm-project/pull/196251) | — | excluded | no linked fixing issue |
| middle | [#196239](https://github.com/llvm/llvm-project/pull/196239) | — | excluded | no linked fixing issue |
| middle | [#196235](https://github.com/llvm/llvm-project/pull/196235) | — | excluded | no linked fixing issue |
| middle | [#196232](https://github.com/llvm/llvm-project/pull/196232) | #128152 | ready_for_reproduction | drafts/middle/128152.json |
| middle | [#196173](https://github.com/llvm/llvm-project/pull/196173) | — | excluded | no linked fixing issue |
| middle | [#196150](https://github.com/llvm/llvm-project/pull/196150) | #196015 | ready_for_reproduction | drafts/middle/196015.json |
| middle | [#196130](https://github.com/llvm/llvm-project/pull/196130) | — | excluded | no linked fixing issue |
| middle | [#196126](https://github.com/llvm/llvm-project/pull/196126) | — | excluded | no linked fixing issue |
| middle | [#196121](https://github.com/llvm/llvm-project/pull/196121) | — | excluded | no linked fixing issue |
| middle | [#196106](https://github.com/llvm/llvm-project/pull/196106) | — | excluded | no linked fixing issue |
| middle | [#196097](https://github.com/llvm/llvm-project/pull/196097) | — | excluded | no linked fixing issue |
| middle | [#196060](https://github.com/llvm/llvm-project/pull/196060) | — | excluded | no linked fixing issue |
| middle | [#196055](https://github.com/llvm/llvm-project/pull/196055) | — | excluded | no linked fixing issue |
| middle | [#196053](https://github.com/llvm/llvm-project/pull/196053) | — | excluded | no linked fixing issue |
| middle | [#196052](https://github.com/llvm/llvm-project/pull/196052) | — | excluded | no linked fixing issue |
| middle | [#196031](https://github.com/llvm/llvm-project/pull/196031) | — | excluded | no linked fixing issue |
| middle | [#196026](https://github.com/llvm/llvm-project/pull/196026) | — | excluded | no linked fixing issue |
| middle | [#196018](https://github.com/llvm/llvm-project/pull/196018) | — | excluded | no linked fixing issue |
| middle | [#195935](https://github.com/llvm/llvm-project/pull/195935) | — | excluded | no linked fixing issue |
| middle | [#195931](https://github.com/llvm/llvm-project/pull/195931) | — | excluded | no linked fixing issue |
| middle | [#195930](https://github.com/llvm/llvm-project/pull/195930) | — | excluded | no linked fixing issue |
| middle | [#195929](https://github.com/llvm/llvm-project/pull/195929) | — | excluded | no linked fixing issue |
| middle | [#195908](https://github.com/llvm/llvm-project/pull/195908) | — | excluded | no linked fixing issue |
| middle | [#195901](https://github.com/llvm/llvm-project/pull/195901) | — | excluded | no linked fixing issue |
| middle | [#195894](https://github.com/llvm/llvm-project/pull/195894) | — | excluded | no linked fixing issue |
| middle | [#195891](https://github.com/llvm/llvm-project/pull/195891) | — | excluded | no linked fixing issue |
| middle | [#195868](https://github.com/llvm/llvm-project/pull/195868) | — | excluded | no linked fixing issue |
| middle | [#195864](https://github.com/llvm/llvm-project/pull/195864) | #194821 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#195863](https://github.com/llvm/llvm-project/pull/195863) | — | excluded | no linked fixing issue |
| middle | [#195862](https://github.com/llvm/llvm-project/pull/195862) | — | excluded | no linked fixing issue |
| middle | [#195859](https://github.com/llvm/llvm-project/pull/195859) | — | excluded | no linked fixing issue |
| middle | [#195857](https://github.com/llvm/llvm-project/pull/195857) | — | excluded | no linked fixing issue |
| middle | [#195852](https://github.com/llvm/llvm-project/pull/195852) | — | excluded | no linked fixing issue |
| middle | [#195845](https://github.com/llvm/llvm-project/pull/195845) | — | excluded | no linked fixing issue |
| middle | [#195840](https://github.com/llvm/llvm-project/pull/195840) | — | excluded | no linked fixing issue |
| middle | [#195833](https://github.com/llvm/llvm-project/pull/195833) | — | excluded | no linked fixing issue |
| middle | [#195826](https://github.com/llvm/llvm-project/pull/195826) | — | excluded | no linked fixing issue |
| middle | [#195817](https://github.com/llvm/llvm-project/pull/195817) | — | excluded | no linked fixing issue |
| middle | [#195798](https://github.com/llvm/llvm-project/pull/195798) | — | excluded | no linked fixing issue |
| middle | [#195769](https://github.com/llvm/llvm-project/pull/195769) | — | excluded | no linked fixing issue |
| middle | [#195764](https://github.com/llvm/llvm-project/pull/195764) | #195693 | excluded | no target-family production source change; no changed lit test |
| middle | [#195752](https://github.com/llvm/llvm-project/pull/195752) | — | excluded | no linked fixing issue |
| middle | [#195744](https://github.com/llvm/llvm-project/pull/195744) | — | excluded | no linked fixing issue |
| middle | [#195730](https://github.com/llvm/llvm-project/pull/195730) | — | excluded | no linked fixing issue |
| middle | [#195729](https://github.com/llvm/llvm-project/pull/195729) | — | excluded | no linked fixing issue |
| middle | [#195709](https://github.com/llvm/llvm-project/pull/195709) | — | excluded | no linked fixing issue |
| middle | [#195708](https://github.com/llvm/llvm-project/pull/195708) | — | excluded | no linked fixing issue |
| middle | [#195678](https://github.com/llvm/llvm-project/pull/195678) | — | excluded | no linked fixing issue |
| middle | [#195676](https://github.com/llvm/llvm-project/pull/195676) | — | excluded | no linked fixing issue |
| middle | [#195656](https://github.com/llvm/llvm-project/pull/195656) | — | excluded | no linked fixing issue |
| middle | [#195653](https://github.com/llvm/llvm-project/pull/195653) | — | excluded | no linked fixing issue |
| middle | [#195647](https://github.com/llvm/llvm-project/pull/195647) | #194487 | ready_for_reproduction | drafts/middle/194487.json |
| middle | [#195635](https://github.com/llvm/llvm-project/pull/195635) | #195607 | ready_for_reproduction | drafts/middle/195607.json |
| middle | [#195631](https://github.com/llvm/llvm-project/pull/195631) | — | excluded | no linked fixing issue |
| middle | [#195629](https://github.com/llvm/llvm-project/pull/195629) | — | excluded | no linked fixing issue |
| middle | [#195610](https://github.com/llvm/llvm-project/pull/195610) | — | excluded | no linked fixing issue |
| middle | [#195606](https://github.com/llvm/llvm-project/pull/195606) | #195513 | ready_for_reproduction | drafts/middle/195513.json |
| middle | [#195567](https://github.com/llvm/llvm-project/pull/195567) | — | excluded | no linked fixing issue |
| middle | [#195564](https://github.com/llvm/llvm-project/pull/195564) | — | excluded | no linked fixing issue |
| middle | [#195545](https://github.com/llvm/llvm-project/pull/195545) | — | excluded | no linked fixing issue |
| middle | [#195536](https://github.com/llvm/llvm-project/pull/195536) | #195425 | ready_for_reproduction | drafts/middle/195425.json |
| middle | [#195531](https://github.com/llvm/llvm-project/pull/195531) | — | excluded | no linked fixing issue |
| middle | [#195528](https://github.com/llvm/llvm-project/pull/195528) | — | excluded | no linked fixing issue |
| middle | [#195526](https://github.com/llvm/llvm-project/pull/195526) | — | excluded | no linked fixing issue |
| middle | [#195523](https://github.com/llvm/llvm-project/pull/195523) | — | excluded | no linked fixing issue |
| middle | [#195521](https://github.com/llvm/llvm-project/pull/195521) | — | excluded | no linked fixing issue |
| middle | [#195520](https://github.com/llvm/llvm-project/pull/195520) | — | excluded | no linked fixing issue |
| middle | [#195518](https://github.com/llvm/llvm-project/pull/195518) | — | excluded | no linked fixing issue |
| middle | [#195517](https://github.com/llvm/llvm-project/pull/195517) | — | excluded | no linked fixing issue |
| middle | [#195516](https://github.com/llvm/llvm-project/pull/195516) | — | excluded | no linked fixing issue |
| middle | [#195511](https://github.com/llvm/llvm-project/pull/195511) | — | excluded | no linked fixing issue |
| middle | [#195486](https://github.com/llvm/llvm-project/pull/195486) | — | excluded | no linked fixing issue |
| middle | [#195485](https://github.com/llvm/llvm-project/pull/195485) | — | excluded | no linked fixing issue |
| middle | [#195484](https://github.com/llvm/llvm-project/pull/195484) | — | excluded | no linked fixing issue |
| middle | [#195483](https://github.com/llvm/llvm-project/pull/195483) | — | excluded | no linked fixing issue |
| middle | [#195481](https://github.com/llvm/llvm-project/pull/195481) | — | excluded | no linked fixing issue |
| middle | [#195480](https://github.com/llvm/llvm-project/pull/195480) | — | excluded | no linked fixing issue |
| middle | [#195479](https://github.com/llvm/llvm-project/pull/195479) | — | excluded | no linked fixing issue |
| middle | [#195471](https://github.com/llvm/llvm-project/pull/195471) | — | excluded | no linked fixing issue |
| middle | [#195461](https://github.com/llvm/llvm-project/pull/195461) | — | excluded | no linked fixing issue |
| middle | [#195459](https://github.com/llvm/llvm-project/pull/195459) | — | excluded | no linked fixing issue |
| middle | [#195457](https://github.com/llvm/llvm-project/pull/195457) | — | excluded | no linked fixing issue |
| middle | [#195448](https://github.com/llvm/llvm-project/pull/195448) | — | excluded | no linked fixing issue |
| middle | [#195445](https://github.com/llvm/llvm-project/pull/195445) | — | excluded | no linked fixing issue |
| middle | [#195444](https://github.com/llvm/llvm-project/pull/195444) | — | excluded | no linked fixing issue |
| middle | [#195443](https://github.com/llvm/llvm-project/pull/195443) | #194207 | ready_for_reproduction | drafts/middle/194207.json |
| middle | [#195438](https://github.com/llvm/llvm-project/pull/195438) | — | excluded | no linked fixing issue |
| middle | [#195411](https://github.com/llvm/llvm-project/pull/195411) | — | excluded | no linked fixing issue |
| middle | [#195407](https://github.com/llvm/llvm-project/pull/195407) | — | excluded | no linked fixing issue |
| middle | [#195389](https://github.com/llvm/llvm-project/pull/195389) | — | excluded | no linked fixing issue |
| middle | [#195380](https://github.com/llvm/llvm-project/pull/195380) | — | excluded | no linked fixing issue |
| middle | [#195379](https://github.com/llvm/llvm-project/pull/195379) | — | excluded | no linked fixing issue |
| middle | [#195378](https://github.com/llvm/llvm-project/pull/195378) | — | excluded | no linked fixing issue |
| middle | [#195373](https://github.com/llvm/llvm-project/pull/195373) | — | excluded | no linked fixing issue |
| middle | [#195362](https://github.com/llvm/llvm-project/pull/195362) | — | excluded | no linked fixing issue |
| middle | [#195325](https://github.com/llvm/llvm-project/pull/195325) | — | excluded | no linked fixing issue |
| middle | [#195297](https://github.com/llvm/llvm-project/pull/195297) | — | excluded | no linked fixing issue |
| middle | [#195284](https://github.com/llvm/llvm-project/pull/195284) | #194590 | ready_for_reproduction | drafts/middle/194590.json |
| middle | [#195269](https://github.com/llvm/llvm-project/pull/195269) | — | excluded | no linked fixing issue |
| middle | [#195256](https://github.com/llvm/llvm-project/pull/195256) | — | excluded | no linked fixing issue |
| middle | [#195248](https://github.com/llvm/llvm-project/pull/195248) | — | excluded | no linked fixing issue |
| middle | [#195243](https://github.com/llvm/llvm-project/pull/195243) | — | excluded | no linked fixing issue |
| middle | [#195242](https://github.com/llvm/llvm-project/pull/195242) | — | excluded | no linked fixing issue |
| middle | [#195228](https://github.com/llvm/llvm-project/pull/195228) | — | excluded | no linked fixing issue |
| middle | [#195195](https://github.com/llvm/llvm-project/pull/195195) | — | excluded | no linked fixing issue |
| middle | [#195183](https://github.com/llvm/llvm-project/pull/195183) | — | excluded | no linked fixing issue |
| middle | [#195181](https://github.com/llvm/llvm-project/pull/195181) | — | excluded | no linked fixing issue |
| middle | [#195177](https://github.com/llvm/llvm-project/pull/195177) | — | excluded | no linked fixing issue |
| middle | [#195156](https://github.com/llvm/llvm-project/pull/195156) | — | excluded | no linked fixing issue |
| middle | [#195151](https://github.com/llvm/llvm-project/pull/195151) | — | excluded | no linked fixing issue |
| middle | [#195137](https://github.com/llvm/llvm-project/pull/195137) | — | excluded | no linked fixing issue |
| middle | [#195136](https://github.com/llvm/llvm-project/pull/195136) | — | excluded | no linked fixing issue |
| middle | [#195135](https://github.com/llvm/llvm-project/pull/195135) | — | excluded | no linked fixing issue |
| middle | [#195132](https://github.com/llvm/llvm-project/pull/195132) | — | excluded | no linked fixing issue |
| middle | [#195122](https://github.com/llvm/llvm-project/pull/195122) | — | excluded | no linked fixing issue |
| middle | [#195119](https://github.com/llvm/llvm-project/pull/195119) | #194617 | ready_for_reproduction | drafts/middle/194617-a2942d472aac.json |
| middle | [#195113](https://github.com/llvm/llvm-project/pull/195113) | — | excluded | no linked fixing issue |
| middle | [#195108](https://github.com/llvm/llvm-project/pull/195108) | — | excluded | no linked fixing issue |
| middle | [#195090](https://github.com/llvm/llvm-project/pull/195090) | — | excluded | no linked fixing issue |
| middle | [#195084](https://github.com/llvm/llvm-project/pull/195084) | — | excluded | no linked fixing issue |
| middle | [#195061](https://github.com/llvm/llvm-project/pull/195061) | — | excluded | no linked fixing issue |
| middle | [#195055](https://github.com/llvm/llvm-project/pull/195055) | — | excluded | no linked fixing issue |
| middle | [#195052](https://github.com/llvm/llvm-project/pull/195052) | — | excluded | no linked fixing issue |
| middle | [#195044](https://github.com/llvm/llvm-project/pull/195044) | — | excluded | no linked fixing issue |
| middle | [#195036](https://github.com/llvm/llvm-project/pull/195036) | — | excluded | no linked fixing issue |
| middle | [#194991](https://github.com/llvm/llvm-project/pull/194991) | — | excluded | no linked fixing issue |
| middle | [#194964](https://github.com/llvm/llvm-project/pull/194964) | #194884 | excluded | no changed lit test |
| middle | [#194962](https://github.com/llvm/llvm-project/pull/194962) | — | excluded | no linked fixing issue |
| middle | [#194959](https://github.com/llvm/llvm-project/pull/194959) | — | excluded | no linked fixing issue |
| middle | [#194946](https://github.com/llvm/llvm-project/pull/194946) | — | excluded | no linked fixing issue |
| middle | [#194934](https://github.com/llvm/llvm-project/pull/194934) | — | excluded | no linked fixing issue |
| middle | [#194928](https://github.com/llvm/llvm-project/pull/194928) | — | excluded | no linked fixing issue |
| middle | [#194924](https://github.com/llvm/llvm-project/pull/194924) | — | excluded | no linked fixing issue |
| middle | [#194912](https://github.com/llvm/llvm-project/pull/194912) | — | excluded | no linked fixing issue |
| middle | [#194903](https://github.com/llvm/llvm-project/pull/194903) | — | excluded | no linked fixing issue |
| middle | [#194901](https://github.com/llvm/llvm-project/pull/194901) | — | excluded | no linked fixing issue |
| middle | [#194895](https://github.com/llvm/llvm-project/pull/194895) | — | excluded | no linked fixing issue |
| middle | [#194882](https://github.com/llvm/llvm-project/pull/194882) | — | excluded | no linked fixing issue |
| middle | [#194874](https://github.com/llvm/llvm-project/pull/194874) | — | excluded | no linked fixing issue |
| middle | [#194858](https://github.com/llvm/llvm-project/pull/194858) | — | excluded | no linked fixing issue |
| middle | [#194842](https://github.com/llvm/llvm-project/pull/194842) | — | excluded | no linked fixing issue |
| middle | [#194838](https://github.com/llvm/llvm-project/pull/194838) | — | excluded | no linked fixing issue |
| middle | [#194831](https://github.com/llvm/llvm-project/pull/194831) | — | excluded | no linked fixing issue |
| middle | [#194825](https://github.com/llvm/llvm-project/pull/194825) | — | excluded | no linked fixing issue |
| middle | [#194816](https://github.com/llvm/llvm-project/pull/194816) | — | excluded | no linked fixing issue |
| middle | [#194793](https://github.com/llvm/llvm-project/pull/194793) | — | excluded | no linked fixing issue |
| middle | [#194735](https://github.com/llvm/llvm-project/pull/194735) | — | excluded | no linked fixing issue |
| middle | [#194715](https://github.com/llvm/llvm-project/pull/194715) | — | excluded | no linked fixing issue |
| middle | [#194703](https://github.com/llvm/llvm-project/pull/194703) | — | excluded | no linked fixing issue |
| middle | [#194684](https://github.com/llvm/llvm-project/pull/194684) | — | excluded | no linked fixing issue |
| middle | [#194680](https://github.com/llvm/llvm-project/pull/194680) | — | excluded | no linked fixing issue |
| middle | [#194676](https://github.com/llvm/llvm-project/pull/194676) | — | excluded | no linked fixing issue |
| middle | [#194674](https://github.com/llvm/llvm-project/pull/194674) | — | excluded | no linked fixing issue |
| middle | [#194671](https://github.com/llvm/llvm-project/pull/194671) | #194618 | ready_for_reproduction | drafts/middle/194618.json |
| middle | [#194660](https://github.com/llvm/llvm-project/pull/194660) | #194000 | ready_for_reproduction | drafts/middle/194000.json |
| middle | [#194647](https://github.com/llvm/llvm-project/pull/194647) | — | excluded | no linked fixing issue |
| middle | [#194637](https://github.com/llvm/llvm-project/pull/194637) | — | excluded | no linked fixing issue |
| middle | [#194630](https://github.com/llvm/llvm-project/pull/194630) | — | excluded | no linked fixing issue |
| middle | [#194619](https://github.com/llvm/llvm-project/pull/194619) | — | excluded | no linked fixing issue |
| middle | [#194614](https://github.com/llvm/llvm-project/pull/194614) | #194564 | ready_for_reproduction | drafts/middle/194564.json |
| middle | [#194612](https://github.com/llvm/llvm-project/pull/194612) | — | excluded | no linked fixing issue |
| middle | [#194608](https://github.com/llvm/llvm-project/pull/194608) | — | excluded | no linked fixing issue |
| middle | [#194601](https://github.com/llvm/llvm-project/pull/194601) | — | excluded | no linked fixing issue |
| middle | [#194599](https://github.com/llvm/llvm-project/pull/194599) | — | excluded | no linked fixing issue |
| middle | [#194594](https://github.com/llvm/llvm-project/pull/194594) | — | excluded | no linked fixing issue |
| middle | [#194589](https://github.com/llvm/llvm-project/pull/194589) | — | excluded | no linked fixing issue |
| middle | [#194580](https://github.com/llvm/llvm-project/pull/194580) | — | excluded | no linked fixing issue |
| middle | [#194574](https://github.com/llvm/llvm-project/pull/194574) | #163954 | ready_for_reproduction | drafts/middle/163954.json |
| middle | [#194556](https://github.com/llvm/llvm-project/pull/194556) | — | excluded | more than 30 changed files |
| middle | [#194519](https://github.com/llvm/llvm-project/pull/194519) | — | excluded | no linked fixing issue |
| middle | [#194507](https://github.com/llvm/llvm-project/pull/194507) | — | excluded | no linked fixing issue |
| middle | [#194506](https://github.com/llvm/llvm-project/pull/194506) | — | excluded | no linked fixing issue |
| middle | [#194493](https://github.com/llvm/llvm-project/pull/194493) | — | excluded | no linked fixing issue |
| middle | [#194492](https://github.com/llvm/llvm-project/pull/194492) | — | excluded | no linked fixing issue |
| middle | [#194485](https://github.com/llvm/llvm-project/pull/194485) | — | excluded | no linked fixing issue |
| middle | [#194473](https://github.com/llvm/llvm-project/pull/194473) | #194624 | excluded | no target-family production source change; more than 1500 changed lines; no concrete reproducer signal |
| middle | [#194455](https://github.com/llvm/llvm-project/pull/194455) | — | excluded | no linked fixing issue |
| middle | [#194452](https://github.com/llvm/llvm-project/pull/194452) | — | excluded | no linked fixing issue |
| middle | [#194451](https://github.com/llvm/llvm-project/pull/194451) | — | excluded | no linked fixing issue |
| middle | [#194450](https://github.com/llvm/llvm-project/pull/194450) | — | excluded | no linked fixing issue |
| middle | [#194420](https://github.com/llvm/llvm-project/pull/194420) | #194303 | ready_for_reproduction | drafts/middle/194303.json |
| middle | [#194417](https://github.com/llvm/llvm-project/pull/194417) | — | excluded | no linked fixing issue |
| middle | [#194410](https://github.com/llvm/llvm-project/pull/194410) | — | excluded | no linked fixing issue |
| middle | [#194392](https://github.com/llvm/llvm-project/pull/194392) | #194315 | ready_for_reproduction | drafts/middle/194315.json |
| middle | [#194391](https://github.com/llvm/llvm-project/pull/194391) | — | excluded | no linked fixing issue |
| middle | [#194385](https://github.com/llvm/llvm-project/pull/194385) | — | excluded | no linked fixing issue |
| middle | [#194384](https://github.com/llvm/llvm-project/pull/194384) | — | excluded | no linked fixing issue |
| middle | [#194381](https://github.com/llvm/llvm-project/pull/194381) | #194355 | ready_for_reproduction | drafts/middle/194355.json |
| middle | [#194364](https://github.com/llvm/llvm-project/pull/194364) | #193733 | ready_for_reproduction | drafts/middle/193733.json |
| middle | [#194341](https://github.com/llvm/llvm-project/pull/194341) | #194007 | ready_for_reproduction | drafts/middle/194007.json |
| middle | [#194323](https://github.com/llvm/llvm-project/pull/194323) | #193746 | ready_for_reproduction | drafts/middle/193746.json |
| middle | [#194312](https://github.com/llvm/llvm-project/pull/194312) | — | excluded | no linked fixing issue |
| middle | [#194304](https://github.com/llvm/llvm-project/pull/194304) | — | excluded | no linked fixing issue |
| middle | [#194268](https://github.com/llvm/llvm-project/pull/194268) | — | excluded | no linked fixing issue |
| middle | [#194267](https://github.com/llvm/llvm-project/pull/194267) | — | excluded | no linked fixing issue |
| middle | [#194261](https://github.com/llvm/llvm-project/pull/194261) | — | excluded | no linked fixing issue |
| middle | [#194260](https://github.com/llvm/llvm-project/pull/194260) | — | excluded | no linked fixing issue |
| middle | [#194248](https://github.com/llvm/llvm-project/pull/194248) | — | excluded | no linked fixing issue |
| middle | [#194247](https://github.com/llvm/llvm-project/pull/194247) | #194191 | ready_for_reproduction | drafts/middle/194191.json |
| middle | [#194244](https://github.com/llvm/llvm-project/pull/194244) | — | excluded | no linked fixing issue |
| middle | [#194189](https://github.com/llvm/llvm-project/pull/194189) | — | excluded | no linked fixing issue |
| middle | [#194177](https://github.com/llvm/llvm-project/pull/194177) | — | excluded | no linked fixing issue |
| middle | [#194172](https://github.com/llvm/llvm-project/pull/194172) | — | excluded | no linked fixing issue |
| middle | [#194153](https://github.com/llvm/llvm-project/pull/194153) | — | excluded | no linked fixing issue |
| middle | [#194143](https://github.com/llvm/llvm-project/pull/194143) | — | excluded | no linked fixing issue |
| middle | [#194109](https://github.com/llvm/llvm-project/pull/194109) | — | excluded | no linked fixing issue |
| middle | [#194107](https://github.com/llvm/llvm-project/pull/194107) | #192728 | excluded | no changed lit test |
| middle | [#194090](https://github.com/llvm/llvm-project/pull/194090) | — | excluded | no linked fixing issue |
| middle | [#194086](https://github.com/llvm/llvm-project/pull/194086) | — | excluded | no linked fixing issue |
| middle | [#194074](https://github.com/llvm/llvm-project/pull/194074) | — | excluded | no linked fixing issue |
| middle | [#194061](https://github.com/llvm/llvm-project/pull/194061) | — | excluded | no linked fixing issue |
| middle | [#194038](https://github.com/llvm/llvm-project/pull/194038) | #193919 | ready_for_reproduction | drafts/middle/193919.json |
| middle | [#194025](https://github.com/llvm/llvm-project/pull/194025) | — | excluded | no linked fixing issue |
| middle | [#193990](https://github.com/llvm/llvm-project/pull/193990) | — | excluded | no linked fixing issue |
| middle | [#193979](https://github.com/llvm/llvm-project/pull/193979) | — | excluded | no linked fixing issue |
| middle | [#193978](https://github.com/llvm/llvm-project/pull/193978) | — | excluded | no linked fixing issue |
| middle | [#193970](https://github.com/llvm/llvm-project/pull/193970) | — | excluded | no linked fixing issue |
| middle | [#193960](https://github.com/llvm/llvm-project/pull/193960) | — | excluded | no linked fixing issue |
| middle | [#193950](https://github.com/llvm/llvm-project/pull/193950) | — | excluded | no linked fixing issue |
| middle | [#193939](https://github.com/llvm/llvm-project/pull/193939) | — | excluded | no linked fixing issue |
| middle | [#193938](https://github.com/llvm/llvm-project/pull/193938) | — | excluded | no linked fixing issue |
| middle | [#193935](https://github.com/llvm/llvm-project/pull/193935) | — | excluded | no linked fixing issue |
| middle | [#193922](https://github.com/llvm/llvm-project/pull/193922) | — | excluded | no linked fixing issue |
| middle | [#193921](https://github.com/llvm/llvm-project/pull/193921) | — | excluded | no linked fixing issue |
| middle | [#193915](https://github.com/llvm/llvm-project/pull/193915) | — | excluded | no linked fixing issue |
| middle | [#193910](https://github.com/llvm/llvm-project/pull/193910) | — | excluded | no linked fixing issue |
| middle | [#193901](https://github.com/llvm/llvm-project/pull/193901) | — | excluded | no linked fixing issue |
| middle | [#193874](https://github.com/llvm/llvm-project/pull/193874) | — | excluded | no linked fixing issue |
| middle | [#193833](https://github.com/llvm/llvm-project/pull/193833) | — | excluded | no linked fixing issue |
| middle | [#193807](https://github.com/llvm/llvm-project/pull/193807) | — | excluded | no linked fixing issue |
| middle | [#193777](https://github.com/llvm/llvm-project/pull/193777) | — | excluded | no linked fixing issue |
| middle | [#193764](https://github.com/llvm/llvm-project/pull/193764) | #192017 | ready_for_reproduction | drafts/middle/192017.json |
| middle | [#193760](https://github.com/llvm/llvm-project/pull/193760) | — | excluded | no linked fixing issue |
| middle | [#193755](https://github.com/llvm/llvm-project/pull/193755) | — | excluded | no linked fixing issue |
| middle | [#193725](https://github.com/llvm/llvm-project/pull/193725) | — | excluded | no linked fixing issue |
| middle | [#193722](https://github.com/llvm/llvm-project/pull/193722) | — | excluded | no linked fixing issue |
| middle | [#193697](https://github.com/llvm/llvm-project/pull/193697) | — | excluded | no linked fixing issue |
| middle | [#193686](https://github.com/llvm/llvm-project/pull/193686) | — | excluded | no linked fixing issue |
| middle | [#193670](https://github.com/llvm/llvm-project/pull/193670) | — | excluded | no linked fixing issue |
| middle | [#193663](https://github.com/llvm/llvm-project/pull/193663) | — | excluded | no linked fixing issue |
| middle | [#193655](https://github.com/llvm/llvm-project/pull/193655) | — | excluded | no linked fixing issue |
| middle | [#193641](https://github.com/llvm/llvm-project/pull/193641) | — | excluded | no linked fixing issue |
| middle | [#193635](https://github.com/llvm/llvm-project/pull/193635) | — | excluded | no linked fixing issue |
| middle | [#193616](https://github.com/llvm/llvm-project/pull/193616) | — | excluded | no linked fixing issue |
| middle | [#193599](https://github.com/llvm/llvm-project/pull/193599) | #193513 | ready_for_reproduction | drafts/middle/193513.json |
| middle | [#193593](https://github.com/llvm/llvm-project/pull/193593) | — | excluded | no linked fixing issue |
| middle | [#193587](https://github.com/llvm/llvm-project/pull/193587) | #193164 | ready_for_reproduction | drafts/middle/193164.json |
| middle | [#193586](https://github.com/llvm/llvm-project/pull/193586) | #173706 | ready_for_reproduction | drafts/middle/173706.json |
| middle | [#193582](https://github.com/llvm/llvm-project/pull/193582) | — | excluded | no linked fixing issue |
| middle | [#193580](https://github.com/llvm/llvm-project/pull/193580) | — | excluded | no linked fixing issue |
| middle | [#193566](https://github.com/llvm/llvm-project/pull/193566) | #193315 | ready_for_reproduction | drafts/middle/193315.json |
| middle | [#193565](https://github.com/llvm/llvm-project/pull/193565) | — | excluded | no linked fixing issue |
| middle | [#193552](https://github.com/llvm/llvm-project/pull/193552) | — | excluded | no linked fixing issue |
| middle | [#193545](https://github.com/llvm/llvm-project/pull/193545) | — | excluded | no linked fixing issue |
| middle | [#193537](https://github.com/llvm/llvm-project/pull/193537) | — | excluded | no linked fixing issue |
| middle | [#193521](https://github.com/llvm/llvm-project/pull/193521) | — | excluded | no linked fixing issue |
| middle | [#193514](https://github.com/llvm/llvm-project/pull/193514) | — | excluded | no linked fixing issue |
| middle | [#193511](https://github.com/llvm/llvm-project/pull/193511) | — | excluded | no linked fixing issue |
| middle | [#193502](https://github.com/llvm/llvm-project/pull/193502) | — | excluded | no linked fixing issue |
| middle | [#193478](https://github.com/llvm/llvm-project/pull/193478) | — | excluded | no linked fixing issue |
| middle | [#193477](https://github.com/llvm/llvm-project/pull/193477) | — | excluded | no linked fixing issue |
| middle | [#193476](https://github.com/llvm/llvm-project/pull/193476) | — | excluded | no linked fixing issue |
| middle | [#193463](https://github.com/llvm/llvm-project/pull/193463) | — | excluded | no linked fixing issue |
| middle | [#193447](https://github.com/llvm/llvm-project/pull/193447) | — | excluded | no linked fixing issue |
| middle | [#193421](https://github.com/llvm/llvm-project/pull/193421) | — | excluded | no linked fixing issue |
| middle | [#193415](https://github.com/llvm/llvm-project/pull/193415) | — | excluded | no linked fixing issue |
| middle | [#193404](https://github.com/llvm/llvm-project/pull/193404) | #193275 | ready_for_reproduction | drafts/middle/193275.json |
| middle | [#193402](https://github.com/llvm/llvm-project/pull/193402) | — | excluded | no linked fixing issue |
| middle | [#193358](https://github.com/llvm/llvm-project/pull/193358) | — | excluded | no linked fixing issue |
| middle | [#193354](https://github.com/llvm/llvm-project/pull/193354) | — | excluded | no linked fixing issue |
| middle | [#193303](https://github.com/llvm/llvm-project/pull/193303) | — | excluded | no linked fixing issue |
| middle | [#193297](https://github.com/llvm/llvm-project/pull/193297) | — | excluded | no linked fixing issue |
| middle | [#193292](https://github.com/llvm/llvm-project/pull/193292) | — | excluded | no linked fixing issue |
| middle | [#193272](https://github.com/llvm/llvm-project/pull/193272) | — | excluded | no linked fixing issue |
| middle | [#193269](https://github.com/llvm/llvm-project/pull/193269) | — | excluded | no linked fixing issue |
| middle | [#193268](https://github.com/llvm/llvm-project/pull/193268) | — | excluded | no linked fixing issue |
| middle | [#193265](https://github.com/llvm/llvm-project/pull/193265) | #193040 | ready_for_reproduction | drafts/middle/193040.json |
| middle | [#193264](https://github.com/llvm/llvm-project/pull/193264) | — | excluded | no linked fixing issue |
| middle | [#193254](https://github.com/llvm/llvm-project/pull/193254) | — | excluded | no linked fixing issue |
| middle | [#193230](https://github.com/llvm/llvm-project/pull/193230) | — | excluded | no linked fixing issue |
| middle | [#193229](https://github.com/llvm/llvm-project/pull/193229) | — | excluded | no linked fixing issue |
| middle | [#193226](https://github.com/llvm/llvm-project/pull/193226) | — | excluded | no linked fixing issue |
| middle | [#193223](https://github.com/llvm/llvm-project/pull/193223) | — | excluded | no linked fixing issue |
| middle | [#193220](https://github.com/llvm/llvm-project/pull/193220) | #190585 | ready_for_reproduction | drafts/middle/190585.json |
| middle | [#193216](https://github.com/llvm/llvm-project/pull/193216) | — | excluded | no linked fixing issue |
| middle | [#193211](https://github.com/llvm/llvm-project/pull/193211) | — | excluded | no linked fixing issue |
| middle | [#193206](https://github.com/llvm/llvm-project/pull/193206) | — | excluded | no linked fixing issue |
| middle | [#193201](https://github.com/llvm/llvm-project/pull/193201) | — | excluded | no linked fixing issue |
| middle | [#193192](https://github.com/llvm/llvm-project/pull/193192) | — | excluded | no linked fixing issue |
| middle | [#193190](https://github.com/llvm/llvm-project/pull/193190) | — | excluded | no linked fixing issue |
| middle | [#193186](https://github.com/llvm/llvm-project/pull/193186) | — | excluded | no linked fixing issue |
| middle | [#193172](https://github.com/llvm/llvm-project/pull/193172) | — | excluded | no linked fixing issue |
| middle | [#193162](https://github.com/llvm/llvm-project/pull/193162) | — | excluded | no linked fixing issue |
| middle | [#193159](https://github.com/llvm/llvm-project/pull/193159) | — | excluded | no linked fixing issue |
| middle | [#193155](https://github.com/llvm/llvm-project/pull/193155) | — | excluded | no linked fixing issue |
| middle | [#193154](https://github.com/llvm/llvm-project/pull/193154) | — | excluded | no linked fixing issue |
| middle | [#193150](https://github.com/llvm/llvm-project/pull/193150) | — | excluded | no linked fixing issue |
| middle | [#193142](https://github.com/llvm/llvm-project/pull/193142) | — | excluded | no linked fixing issue |
| middle | [#193094](https://github.com/llvm/llvm-project/pull/193094) | — | excluded | no linked fixing issue |
| middle | [#193090](https://github.com/llvm/llvm-project/pull/193090) | — | excluded | no linked fixing issue |
| middle | [#193085](https://github.com/llvm/llvm-project/pull/193085) | #192963 | ready_for_reproduction | drafts/middle/192963.json |
| middle | [#193083](https://github.com/llvm/llvm-project/pull/193083) | — | excluded | no linked fixing issue |
| middle | [#193077](https://github.com/llvm/llvm-project/pull/193077) | — | excluded | no linked fixing issue |
| middle | [#193067](https://github.com/llvm/llvm-project/pull/193067) | — | excluded | no linked fixing issue |
| middle | [#193037](https://github.com/llvm/llvm-project/pull/193037) | — | excluded | no linked fixing issue |
| middle | [#193018](https://github.com/llvm/llvm-project/pull/193018) | — | excluded | no linked fixing issue |
| middle | [#193017](https://github.com/llvm/llvm-project/pull/193017) | — | excluded | no linked fixing issue |
| middle | [#192992](https://github.com/llvm/llvm-project/pull/192992) | — | excluded | no linked fixing issue |
| middle | [#192990](https://github.com/llvm/llvm-project/pull/192990) | — | excluded | no linked fixing issue |
| middle | [#192987](https://github.com/llvm/llvm-project/pull/192987) | — | excluded | no linked fixing issue |
| middle | [#192985](https://github.com/llvm/llvm-project/pull/192985) | — | excluded | no linked fixing issue |
| middle | [#192982](https://github.com/llvm/llvm-project/pull/192982) | — | excluded | no linked fixing issue |
| middle | [#192970](https://github.com/llvm/llvm-project/pull/192970) | — | excluded | no linked fixing issue |
| middle | [#192954](https://github.com/llvm/llvm-project/pull/192954) | — | excluded | no linked fixing issue |
| middle | [#192935](https://github.com/llvm/llvm-project/pull/192935) | — | excluded | no linked fixing issue |
| middle | [#192925](https://github.com/llvm/llvm-project/pull/192925) | — | excluded | no linked fixing issue |
| middle | [#192900](https://github.com/llvm/llvm-project/pull/192900) | #192094 | ready_for_reproduction | drafts/middle/192094.json |
| middle | [#192887](https://github.com/llvm/llvm-project/pull/192887) | — | excluded | more than 30 changed files |
| middle | [#192877](https://github.com/llvm/llvm-project/pull/192877) | — | excluded | no linked fixing issue |
| middle | [#192875](https://github.com/llvm/llvm-project/pull/192875) | — | excluded | no linked fixing issue |
| middle | [#192868](https://github.com/llvm/llvm-project/pull/192868) | — | excluded | no linked fixing issue |
| middle | [#192840](https://github.com/llvm/llvm-project/pull/192840) | — | excluded | no linked fixing issue |
| middle | [#192819](https://github.com/llvm/llvm-project/pull/192819) | — | excluded | no linked fixing issue |
| middle | [#192813](https://github.com/llvm/llvm-project/pull/192813) | — | excluded | no linked fixing issue |
| middle | [#192811](https://github.com/llvm/llvm-project/pull/192811) | — | excluded | no linked fixing issue |
| middle | [#192809](https://github.com/llvm/llvm-project/pull/192809) | — | excluded | no linked fixing issue |
| middle | [#192808](https://github.com/llvm/llvm-project/pull/192808) | — | excluded | no linked fixing issue |
| middle | [#192801](https://github.com/llvm/llvm-project/pull/192801) | — | excluded | no linked fixing issue |
| middle | [#192787](https://github.com/llvm/llvm-project/pull/192787) | — | excluded | no linked fixing issue |
| middle | [#192775](https://github.com/llvm/llvm-project/pull/192775) | — | excluded | no linked fixing issue |
| middle | [#192765](https://github.com/llvm/llvm-project/pull/192765) | — | excluded | no linked fixing issue |
| middle | [#192746](https://github.com/llvm/llvm-project/pull/192746) | — | excluded | no linked fixing issue |
| middle | [#192736](https://github.com/llvm/llvm-project/pull/192736) | — | excluded | no linked fixing issue |
| middle | [#192734](https://github.com/llvm/llvm-project/pull/192734) | — | excluded | no linked fixing issue |
| middle | [#192726](https://github.com/llvm/llvm-project/pull/192726) | — | excluded | no linked fixing issue |
| middle | [#192725](https://github.com/llvm/llvm-project/pull/192725) | — | excluded | no linked fixing issue |
| middle | [#192709](https://github.com/llvm/llvm-project/pull/192709) | — | excluded | no linked fixing issue |
| middle | [#192689](https://github.com/llvm/llvm-project/pull/192689) | — | excluded | no linked fixing issue |
| middle | [#192682](https://github.com/llvm/llvm-project/pull/192682) | — | excluded | no linked fixing issue |
| middle | [#192635](https://github.com/llvm/llvm-project/pull/192635) | — | excluded | no linked fixing issue |
| middle | [#192624](https://github.com/llvm/llvm-project/pull/192624) | — | excluded | no linked fixing issue |
| middle | [#192578](https://github.com/llvm/llvm-project/pull/192578) | — | excluded | no linked fixing issue |
| middle | [#192564](https://github.com/llvm/llvm-project/pull/192564) | — | excluded | no linked fixing issue |
| middle | [#192556](https://github.com/llvm/llvm-project/pull/192556) | — | excluded | no linked fixing issue |
| middle | [#192543](https://github.com/llvm/llvm-project/pull/192543) | — | excluded | no linked fixing issue |
| middle | [#192540](https://github.com/llvm/llvm-project/pull/192540) | — | excluded | no linked fixing issue |
| middle | [#192514](https://github.com/llvm/llvm-project/pull/192514) | — | excluded | no linked fixing issue |
| middle | [#192509](https://github.com/llvm/llvm-project/pull/192509) | — | excluded | no linked fixing issue |
| middle | [#192505](https://github.com/llvm/llvm-project/pull/192505) | #120169 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#192477](https://github.com/llvm/llvm-project/pull/192477) | — | excluded | no linked fixing issue |
| middle | [#192473](https://github.com/llvm/llvm-project/pull/192473) | — | excluded | no linked fixing issue |
| middle | [#192464](https://github.com/llvm/llvm-project/pull/192464) | — | excluded | no linked fixing issue |
| middle | [#192428](https://github.com/llvm/llvm-project/pull/192428) | — | excluded | no linked fixing issue |
| middle | [#192426](https://github.com/llvm/llvm-project/pull/192426) | — | excluded | no linked fixing issue |
| middle | [#192422](https://github.com/llvm/llvm-project/pull/192422) | — | excluded | no linked fixing issue |
| middle | [#192419](https://github.com/llvm/llvm-project/pull/192419) | — | excluded | no linked fixing issue |
| middle | [#192352](https://github.com/llvm/llvm-project/pull/192352) | — | excluded | no linked fixing issue |
| middle | [#192345](https://github.com/llvm/llvm-project/pull/192345) | — | excluded | no linked fixing issue |
| middle | [#192296](https://github.com/llvm/llvm-project/pull/192296) | — | excluded | no linked fixing issue |
| middle | [#192294](https://github.com/llvm/llvm-project/pull/192294) | — | excluded | no linked fixing issue |
| middle | [#192280](https://github.com/llvm/llvm-project/pull/192280) | #156670 | ready_for_reproduction | drafts/middle/156670.json |
| middle | [#192275](https://github.com/llvm/llvm-project/pull/192275) | #192277 | excluded | no target-family production source change; no changed lit test |
| middle | [#192246](https://github.com/llvm/llvm-project/pull/192246) | — | excluded | no linked fixing issue |
| middle | [#192190](https://github.com/llvm/llvm-project/pull/192190) | — | excluded | no linked fixing issue |
| middle | [#192182](https://github.com/llvm/llvm-project/pull/192182) | #143649 | ready_for_reproduction | drafts/middle/143649.json |
| middle | [#192173](https://github.com/llvm/llvm-project/pull/192173) | — | excluded | no linked fixing issue |
| middle | [#192168](https://github.com/llvm/llvm-project/pull/192168) | — | excluded | no linked fixing issue |
| middle | [#192142](https://github.com/llvm/llvm-project/pull/192142) | #192126 | ready_for_reproduction | drafts/middle/192126.json |
| middle | [#192130](https://github.com/llvm/llvm-project/pull/192130) | — | excluded | no linked fixing issue |
| middle | [#192120](https://github.com/llvm/llvm-project/pull/192120) | — | excluded | no linked fixing issue |
| middle | [#192106](https://github.com/llvm/llvm-project/pull/192106) | — | excluded | no linked fixing issue |
| middle | [#192103](https://github.com/llvm/llvm-project/pull/192103) | — | excluded | no linked fixing issue |
| middle | [#192095](https://github.com/llvm/llvm-project/pull/192095) | — | excluded | no linked fixing issue |
| middle | [#192074](https://github.com/llvm/llvm-project/pull/192074) | #151497 | excluded | no target-family production source change |
| middle | [#192072](https://github.com/llvm/llvm-project/pull/192072) | — | excluded | no linked fixing issue |
| middle | [#192048](https://github.com/llvm/llvm-project/pull/192048) | — | excluded | no linked fixing issue |
| middle | [#192043](https://github.com/llvm/llvm-project/pull/192043) | — | excluded | no linked fixing issue |
| middle | [#192016](https://github.com/llvm/llvm-project/pull/192016) | — | excluded | no linked fixing issue |
| middle | [#191905](https://github.com/llvm/llvm-project/pull/191905) | — | excluded | no linked fixing issue |
| middle | [#191904](https://github.com/llvm/llvm-project/pull/191904) | — | excluded | no linked fixing issue |
| middle | [#191886](https://github.com/llvm/llvm-project/pull/191886) | — | excluded | no linked fixing issue |
| middle | [#191878](https://github.com/llvm/llvm-project/pull/191878) | — | excluded | no linked fixing issue |
| middle | [#191875](https://github.com/llvm/llvm-project/pull/191875) | — | excluded | no linked fixing issue |
| middle | [#191871](https://github.com/llvm/llvm-project/pull/191871) | — | excluded | no linked fixing issue |
| middle | [#191851](https://github.com/llvm/llvm-project/pull/191851) | — | excluded | no linked fixing issue |
| middle | [#191824](https://github.com/llvm/llvm-project/pull/191824) | — | excluded | no linked fixing issue |
| middle | [#191822](https://github.com/llvm/llvm-project/pull/191822) | #191338 | ready_for_reproduction | drafts/middle/191338.json |
| middle | [#191815](https://github.com/llvm/llvm-project/pull/191815) | — | excluded | no linked fixing issue |
| middle | [#191803](https://github.com/llvm/llvm-project/pull/191803) | — | excluded | no linked fixing issue |
| middle | [#191799](https://github.com/llvm/llvm-project/pull/191799) | — | excluded | no linked fixing issue |
| middle | [#191795](https://github.com/llvm/llvm-project/pull/191795) | — | excluded | no linked fixing issue |
| middle | [#191768](https://github.com/llvm/llvm-project/pull/191768) | — | excluded | no linked fixing issue |
| middle | [#191767](https://github.com/llvm/llvm-project/pull/191767) | — | excluded | no linked fixing issue |
| middle | [#191754](https://github.com/llvm/llvm-project/pull/191754) | — | excluded | no linked fixing issue |
| middle | [#191752](https://github.com/llvm/llvm-project/pull/191752) | — | excluded | no linked fixing issue |
| middle | [#191737](https://github.com/llvm/llvm-project/pull/191737) | — | excluded | no linked fixing issue |
| middle | [#191736](https://github.com/llvm/llvm-project/pull/191736) | — | excluded | no linked fixing issue |
| middle | [#191730](https://github.com/llvm/llvm-project/pull/191730) | — | excluded | no linked fixing issue |
| middle | [#191729](https://github.com/llvm/llvm-project/pull/191729) | — | excluded | no linked fixing issue |
| middle | [#191728](https://github.com/llvm/llvm-project/pull/191728) | — | excluded | no linked fixing issue |
| middle | [#191726](https://github.com/llvm/llvm-project/pull/191726) | — | excluded | no linked fixing issue |
| middle | [#191725](https://github.com/llvm/llvm-project/pull/191725) | — | excluded | no linked fixing issue |
| middle | [#191724](https://github.com/llvm/llvm-project/pull/191724) | #191714 | ready_for_reproduction | drafts/middle/191714.json |
| middle | [#191723](https://github.com/llvm/llvm-project/pull/191723) | — | excluded | no linked fixing issue |
| middle | [#191702](https://github.com/llvm/llvm-project/pull/191702) | — | excluded | no linked fixing issue |
| middle | [#191674](https://github.com/llvm/llvm-project/pull/191674) | — | excluded | no linked fixing issue |
| middle | [#191673](https://github.com/llvm/llvm-project/pull/191673) | — | excluded | no linked fixing issue |
| middle | [#191667](https://github.com/llvm/llvm-project/pull/191667) | — | excluded | no linked fixing issue |
| middle | [#191664](https://github.com/llvm/llvm-project/pull/191664) | — | excluded | no linked fixing issue |
| middle | [#191653](https://github.com/llvm/llvm-project/pull/191653) | #189729 | ready_for_reproduction | drafts/middle/189729.json |
| middle | [#191631](https://github.com/llvm/llvm-project/pull/191631) | — | excluded | no linked fixing issue |
| middle | [#191628](https://github.com/llvm/llvm-project/pull/191628) | #191175 | ready_for_reproduction | drafts/middle/191175.json |
| middle | [#191620](https://github.com/llvm/llvm-project/pull/191620) | — | excluded | no linked fixing issue |
| middle | [#191601](https://github.com/llvm/llvm-project/pull/191601) | — | excluded | no linked fixing issue |
| middle | [#191569](https://github.com/llvm/llvm-project/pull/191569) | — | excluded | no linked fixing issue |
| middle | [#191567](https://github.com/llvm/llvm-project/pull/191567) | — | excluded | no linked fixing issue |
| middle | [#191523](https://github.com/llvm/llvm-project/pull/191523) | — | excluded | no linked fixing issue |
| middle | [#191498](https://github.com/llvm/llvm-project/pull/191498) | #191382 | ready_for_reproduction | drafts/middle/191382.json |
| middle | [#191496](https://github.com/llvm/llvm-project/pull/191496) | — | excluded | no linked fixing issue |
| middle | [#191417](https://github.com/llvm/llvm-project/pull/191417) | — | excluded | no linked fixing issue |
| middle | [#191390](https://github.com/llvm/llvm-project/pull/191390) | — | excluded | no linked fixing issue |
| middle | [#191378](https://github.com/llvm/llvm-project/pull/191378) | #187088 | ready_for_reproduction | drafts/middle/187088.json |
| middle | [#191377](https://github.com/llvm/llvm-project/pull/191377) | — | excluded | more than 30 changed files |
| middle | [#191376](https://github.com/llvm/llvm-project/pull/191376) | — | excluded | no linked fixing issue |
| middle | [#191373](https://github.com/llvm/llvm-project/pull/191373) | — | excluded | no linked fixing issue |
| middle | [#191369](https://github.com/llvm/llvm-project/pull/191369) | — | excluded | no linked fixing issue |
| middle | [#191363](https://github.com/llvm/llvm-project/pull/191363) | — | excluded | no linked fixing issue |
| middle | [#191334](https://github.com/llvm/llvm-project/pull/191334) | #191171 | ready_for_reproduction | drafts/middle/191171.json |
| middle | [#191307](https://github.com/llvm/llvm-project/pull/191307) | — | excluded | no linked fixing issue |
| middle | [#191299](https://github.com/llvm/llvm-project/pull/191299) | — | excluded | no linked fixing issue |
| middle | [#191298](https://github.com/llvm/llvm-project/pull/191298) | — | excluded | no linked fixing issue |
| middle | [#191294](https://github.com/llvm/llvm-project/pull/191294) | #191292 | ready_for_reproduction | drafts/middle/191292.json |
| middle | [#191282](https://github.com/llvm/llvm-project/pull/191282) | — | excluded | no linked fixing issue |
| middle | [#191276](https://github.com/llvm/llvm-project/pull/191276) | — | excluded | no linked fixing issue |
| middle | [#191219](https://github.com/llvm/llvm-project/pull/191219) | — | excluded | no linked fixing issue |
| middle | [#191216](https://github.com/llvm/llvm-project/pull/191216) | — | excluded | no linked fixing issue |
| middle | [#191195](https://github.com/llvm/llvm-project/pull/191195) | — | excluded | no linked fixing issue |
| middle | [#191190](https://github.com/llvm/llvm-project/pull/191190) | — | excluded | no linked fixing issue |
| middle | [#191186](https://github.com/llvm/llvm-project/pull/191186) | — | excluded | no linked fixing issue |
| middle | [#191164](https://github.com/llvm/llvm-project/pull/191164) | — | excluded | no linked fixing issue |
| middle | [#191134](https://github.com/llvm/llvm-project/pull/191134) | — | excluded | no linked fixing issue |
| middle | [#191088](https://github.com/llvm/llvm-project/pull/191088) | — | excluded | no linked fixing issue |
| middle | [#191017](https://github.com/llvm/llvm-project/pull/191017) | — | excluded | no linked fixing issue |
| middle | [#191008](https://github.com/llvm/llvm-project/pull/191008) | — | excluded | no linked fixing issue |
| middle | [#190999](https://github.com/llvm/llvm-project/pull/190999) | — | excluded | no linked fixing issue |
| middle | [#190995](https://github.com/llvm/llvm-project/pull/190995) | #190994 | ready_for_reproduction | drafts/middle/190994.json |
| middle | [#190988](https://github.com/llvm/llvm-project/pull/190988) | — | excluded | no linked fixing issue |
| middle | [#190950](https://github.com/llvm/llvm-project/pull/190950) | — | excluded | no linked fixing issue |
| middle | [#190938](https://github.com/llvm/llvm-project/pull/190938) | — | excluded | no linked fixing issue |
| middle | [#190918](https://github.com/llvm/llvm-project/pull/190918) | — | excluded | no linked fixing issue |
| middle | [#190872](https://github.com/llvm/llvm-project/pull/190872) | — | excluded | no linked fixing issue |
| middle | [#190871](https://github.com/llvm/llvm-project/pull/190871) | — | excluded | no linked fixing issue |
| middle | [#190838](https://github.com/llvm/llvm-project/pull/190838) | #38575 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#190838](https://github.com/llvm/llvm-project/pull/190838) | #149651 | ready_for_reproduction | drafts/middle/149651.json |
| middle | [#190838](https://github.com/llvm/llvm-project/pull/190838) | #182646 | ready_for_reproduction | drafts/middle/182646.json |
| middle | [#190838](https://github.com/llvm/llvm-project/pull/190838) | #183739 | ready_for_reproduction | drafts/middle/183739.json |
| middle | [#190838](https://github.com/llvm/llvm-project/pull/190838) | #187523 | ready_for_reproduction | drafts/middle/187523.json |
| middle | [#190805](https://github.com/llvm/llvm-project/pull/190805) | — | excluded | no linked fixing issue |
| middle | [#190714](https://github.com/llvm/llvm-project/pull/190714) | — | excluded | no linked fixing issue |
| middle | [#190709](https://github.com/llvm/llvm-project/pull/190709) | — | excluded | no linked fixing issue |
| middle | [#190697](https://github.com/llvm/llvm-project/pull/190697) | — | excluded | no linked fixing issue |
| middle | [#190681](https://github.com/llvm/llvm-project/pull/190681) | — | excluded | no linked fixing issue |
| middle | [#190649](https://github.com/llvm/llvm-project/pull/190649) | — | excluded | no linked fixing issue |
| middle | [#190641](https://github.com/llvm/llvm-project/pull/190641) | — | excluded | no linked fixing issue |
| middle | [#190633](https://github.com/llvm/llvm-project/pull/190633) | — | excluded | no linked fixing issue |
| middle | [#190618](https://github.com/llvm/llvm-project/pull/190618) | — | excluded | no linked fixing issue |
| middle | [#190607](https://github.com/llvm/llvm-project/pull/190607) | #183994 | ready_for_reproduction | drafts/middle/183994.json |
| middle | [#190587](https://github.com/llvm/llvm-project/pull/190587) | — | excluded | no linked fixing issue |
| middle | [#190552](https://github.com/llvm/llvm-project/pull/190552) | — | excluded | no linked fixing issue |
| middle | [#190414](https://github.com/llvm/llvm-project/pull/190414) | — | excluded | no linked fixing issue |
| middle | [#190386](https://github.com/llvm/llvm-project/pull/190386) | — | excluded | no linked fixing issue |
| middle | [#190371](https://github.com/llvm/llvm-project/pull/190371) | — | excluded | no linked fixing issue |
| middle | [#190347](https://github.com/llvm/llvm-project/pull/190347) | — | excluded | no linked fixing issue |
| middle | [#190296](https://github.com/llvm/llvm-project/pull/190296) | — | excluded | no linked fixing issue |
| middle | [#190293](https://github.com/llvm/llvm-project/pull/190293) | — | excluded | no linked fixing issue |
| middle | [#190260](https://github.com/llvm/llvm-project/pull/190260) | — | excluded | no linked fixing issue |
| middle | [#190258](https://github.com/llvm/llvm-project/pull/190258) | — | excluded | no linked fixing issue |
| middle | [#190217](https://github.com/llvm/llvm-project/pull/190217) | — | excluded | no linked fixing issue |
| middle | [#190196](https://github.com/llvm/llvm-project/pull/190196) | #189553 | ready_for_reproduction | drafts/middle/189553.json |
| middle | [#190191](https://github.com/llvm/llvm-project/pull/190191) | — | excluded | no linked fixing issue |
| middle | [#190175](https://github.com/llvm/llvm-project/pull/190175) | #187838 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#190157](https://github.com/llvm/llvm-project/pull/190157) | — | excluded | no linked fixing issue |
| middle | [#190114](https://github.com/llvm/llvm-project/pull/190114) | — | excluded | no linked fixing issue |
| middle | [#190109](https://github.com/llvm/llvm-project/pull/190109) | — | excluded | no linked fixing issue |
| middle | [#190039](https://github.com/llvm/llvm-project/pull/190039) | — | excluded | no linked fixing issue |
| middle | [#189957](https://github.com/llvm/llvm-project/pull/189957) | — | excluded | no linked fixing issue |
| middle | [#189930](https://github.com/llvm/llvm-project/pull/189930) | — | excluded | no linked fixing issue |
| middle | [#189928](https://github.com/llvm/llvm-project/pull/189928) | — | excluded | no linked fixing issue |
| middle | [#189906](https://github.com/llvm/llvm-project/pull/189906) | — | excluded | no linked fixing issue |
| middle | [#189706](https://github.com/llvm/llvm-project/pull/189706) | — | excluded | no linked fixing issue |
| middle | [#189697](https://github.com/llvm/llvm-project/pull/189697) | — | excluded | no linked fixing issue |
| middle | [#189642](https://github.com/llvm/llvm-project/pull/189642) | — | excluded | no linked fixing issue |
| middle | [#189554](https://github.com/llvm/llvm-project/pull/189554) | — | excluded | no linked fixing issue |
| middle | [#189517](https://github.com/llvm/llvm-project/pull/189517) | — | excluded | no linked fixing issue |
| middle | [#189515](https://github.com/llvm/llvm-project/pull/189515) | — | excluded | no linked fixing issue |
| middle | [#189465](https://github.com/llvm/llvm-project/pull/189465) | — | excluded | no linked fixing issue |
| middle | [#189455](https://github.com/llvm/llvm-project/pull/189455) | — | excluded | no linked fixing issue |
| middle | [#189451](https://github.com/llvm/llvm-project/pull/189451) | — | excluded | no linked fixing issue |
| middle | [#189396](https://github.com/llvm/llvm-project/pull/189396) | #187648 | ready_for_reproduction | drafts/middle/187648.json |
| middle | [#189181](https://github.com/llvm/llvm-project/pull/189181) | — | excluded | no linked fixing issue |
| middle | [#189022](https://github.com/llvm/llvm-project/pull/189022) | — | excluded | no linked fixing issue |
| middle | [#189015](https://github.com/llvm/llvm-project/pull/189015) | — | excluded | no linked fixing issue |
| middle | [#189014](https://github.com/llvm/llvm-project/pull/189014) | — | excluded | no linked fixing issue |
| middle | [#188972](https://github.com/llvm/llvm-project/pull/188972) | — | excluded | no linked fixing issue |
| middle | [#188837](https://github.com/llvm/llvm-project/pull/188837) | — | excluded | no linked fixing issue |
| middle | [#188792](https://github.com/llvm/llvm-project/pull/188792) | — | excluded | more than 30 changed files |
| middle | [#188731](https://github.com/llvm/llvm-project/pull/188731) | — | excluded | no linked fixing issue |
| middle | [#188572](https://github.com/llvm/llvm-project/pull/188572) | — | excluded | no linked fixing issue |
| middle | [#188537](https://github.com/llvm/llvm-project/pull/188537) | — | excluded | no linked fixing issue |
| middle | [#188380](https://github.com/llvm/llvm-project/pull/188380) | — | excluded | no linked fixing issue |
| middle | [#188361](https://github.com/llvm/llvm-project/pull/188361) | — | excluded | no linked fixing issue |
| middle | [#188248](https://github.com/llvm/llvm-project/pull/188248) | — | excluded | no linked fixing issue |
| middle | [#188150](https://github.com/llvm/llvm-project/pull/188150) | #142669 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| middle | [#188074](https://github.com/llvm/llvm-project/pull/188074) | — | excluded | no linked fixing issue |
| middle | [#188043](https://github.com/llvm/llvm-project/pull/188043) | — | excluded | no linked fixing issue |
| middle | [#188030](https://github.com/llvm/llvm-project/pull/188030) | — | excluded | no linked fixing issue |
| middle | [#187898](https://github.com/llvm/llvm-project/pull/187898) | — | excluded | no linked fixing issue |
| middle | [#187589](https://github.com/llvm/llvm-project/pull/187589) | — | excluded | no linked fixing issue |
| middle | [#187529](https://github.com/llvm/llvm-project/pull/187529) | — | excluded | no linked fixing issue |
| middle | [#187527](https://github.com/llvm/llvm-project/pull/187527) | — | excluded | no linked fixing issue |
| middle | [#187443](https://github.com/llvm/llvm-project/pull/187443) | — | excluded | no linked fixing issue |
| middle | [#187228](https://github.com/llvm/llvm-project/pull/187228) | — | excluded | no linked fixing issue |
| middle | [#187056](https://github.com/llvm/llvm-project/pull/187056) | — | excluded | no linked fixing issue |
| middle | [#186895](https://github.com/llvm/llvm-project/pull/186895) | — | excluded | no linked fixing issue |
| middle | [#186342](https://github.com/llvm/llvm-project/pull/186342) | — | excluded | no linked fixing issue |
| middle | [#186087](https://github.com/llvm/llvm-project/pull/186087) | — | excluded | no linked fixing issue |
| middle | [#185961](https://github.com/llvm/llvm-project/pull/185961) | — | excluded | no linked fixing issue |
| middle | [#185844](https://github.com/llvm/llvm-project/pull/185844) | #185698 | ready_for_reproduction | drafts/middle/185698.json |
| middle | [#185696](https://github.com/llvm/llvm-project/pull/185696) | #185629 | excluded | no changed lit test |
| middle | [#184953](https://github.com/llvm/llvm-project/pull/184953) | — | excluded | no linked fixing issue |
| middle | [#184765](https://github.com/llvm/llvm-project/pull/184765) | — | excluded | no linked fixing issue |
| middle | [#184760](https://github.com/llvm/llvm-project/pull/184760) | — | excluded | no linked fixing issue |
| middle | [#184717](https://github.com/llvm/llvm-project/pull/184717) | — | excluded | no linked fixing issue |
| middle | [#184681](https://github.com/llvm/llvm-project/pull/184681) | — | excluded | no linked fixing issue |
| middle | [#184666](https://github.com/llvm/llvm-project/pull/184666) | — | excluded | no linked fixing issue |
| middle | [#184306](https://github.com/llvm/llvm-project/pull/184306) | — | excluded | no linked fixing issue |
| middle | [#184296](https://github.com/llvm/llvm-project/pull/184296) | — | excluded | no linked fixing issue |
| middle | [#184267](https://github.com/llvm/llvm-project/pull/184267) | — | excluded | no linked fixing issue |
| middle | [#183726](https://github.com/llvm/llvm-project/pull/183726) | — | excluded | no linked fixing issue |
| middle | [#183397](https://github.com/llvm/llvm-project/pull/183397) | — | excluded | no linked fixing issue |
| middle | [#183207](https://github.com/llvm/llvm-project/pull/183207) | — | excluded | no linked fixing issue |
| middle | [#182863](https://github.com/llvm/llvm-project/pull/182863) | — | excluded | no linked fixing issue |
| middle | [#182666](https://github.com/llvm/llvm-project/pull/182666) | — | excluded | no linked fixing issue |
| middle | [#182592](https://github.com/llvm/llvm-project/pull/182592) | — | excluded | no linked fixing issue |
| middle | [#182467](https://github.com/llvm/llvm-project/pull/182467) | — | excluded | no linked fixing issue |
| middle | [#182457](https://github.com/llvm/llvm-project/pull/182457) | — | excluded | more than 30 changed files |
| middle | [#182404](https://github.com/llvm/llvm-project/pull/182404) | — | excluded | no linked fixing issue |
| middle | [#182403](https://github.com/llvm/llvm-project/pull/182403) | — | excluded | no linked fixing issue |
| middle | [#181991](https://github.com/llvm/llvm-project/pull/181991) | — | excluded | no linked fixing issue |
| middle | [#181990](https://github.com/llvm/llvm-project/pull/181990) | — | excluded | no linked fixing issue |
| middle | [#181817](https://github.com/llvm/llvm-project/pull/181817) | — | excluded | no linked fixing issue |
| middle | [#181168](https://github.com/llvm/llvm-project/pull/181168) | #40801 | ready_for_reproduction | drafts/middle/40801.json |
| middle | [#180917](https://github.com/llvm/llvm-project/pull/180917) | — | excluded | no linked fixing issue |
| middle | [#180789](https://github.com/llvm/llvm-project/pull/180789) | — | excluded | no linked fixing issue |
| middle | [#180001](https://github.com/llvm/llvm-project/pull/180001) | — | excluded | no linked fixing issue |
| middle | [#179570](https://github.com/llvm/llvm-project/pull/179570) | — | excluded | no linked fixing issue |
| middle | [#179520](https://github.com/llvm/llvm-project/pull/179520) | — | excluded | no linked fixing issue |
| middle | [#179506](https://github.com/llvm/llvm-project/pull/179506) | — | excluded | no linked fixing issue |
| middle | [#178962](https://github.com/llvm/llvm-project/pull/178962) | — | excluded | no linked fixing issue |
| middle | [#177480](https://github.com/llvm/llvm-project/pull/177480) | — | excluded | no linked fixing issue |
| middle | [#177109](https://github.com/llvm/llvm-project/pull/177109) | — | excluded | no linked fixing issue |
| middle | [#176276](https://github.com/llvm/llvm-project/pull/176276) | — | excluded | no linked fixing issue |
| middle | [#176108](https://github.com/llvm/llvm-project/pull/176108) | — | excluded | no linked fixing issue |
| middle | [#175870](https://github.com/llvm/llvm-project/pull/175870) | — | excluded | no linked fixing issue |
| middle | [#174733](https://github.com/llvm/llvm-project/pull/174733) | — | excluded | no linked fixing issue |
| middle | [#174355](https://github.com/llvm/llvm-project/pull/174355) | — | excluded | no linked fixing issue |
| middle | [#169379](https://github.com/llvm/llvm-project/pull/169379) | — | excluded | no linked fixing issue |
| middle | [#168794](https://github.com/llvm/llvm-project/pull/168794) | #74368 | ready_for_reproduction | drafts/middle/74368.json |
| middle | [#157080](https://github.com/llvm/llvm-project/pull/157080) | #156571 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#156262](https://github.com/llvm/llvm-project/pull/156262) | — | excluded | no linked fixing issue |
| middle | [#154752](https://github.com/llvm/llvm-project/pull/154752) | — | excluded | no linked fixing issue |
| middle | [#154148](https://github.com/llvm/llvm-project/pull/154148) | — | excluded | no linked fixing issue |
| middle | [#151530](https://github.com/llvm/llvm-project/pull/151530) | — | excluded | no linked fixing issue |
| middle | [#150927](https://github.com/llvm/llvm-project/pull/150927) | — | excluded | no linked fixing issue |
| middle | [#150925](https://github.com/llvm/llvm-project/pull/150925) | — | excluded | no linked fixing issue |
| middle | [#150191](https://github.com/llvm/llvm-project/pull/150191) | — | excluded | no linked fixing issue |
| middle | [#149260](https://github.com/llvm/llvm-project/pull/149260) | — | excluded | no linked fixing issue |
| middle | [#148900](https://github.com/llvm/llvm-project/pull/148900) | — | excluded | no linked fixing issue |
| middle | [#147297](https://github.com/llvm/llvm-project/pull/147297) | — | excluded | no linked fixing issue |
| middle | [#142599](https://github.com/llvm/llvm-project/pull/142599) | — | excluded | no linked fixing issue |
| middle | [#141480](https://github.com/llvm/llvm-project/pull/141480) | #94909 | excluded | no target-family production source change; no changed lit test |
| middle | [#138978](https://github.com/llvm/llvm-project/pull/138978) | — | excluded | no linked fixing issue |
| middle | [#138958](https://github.com/llvm/llvm-project/pull/138958) | — | excluded | no linked fixing issue |
| middle | [#136437](https://github.com/llvm/llvm-project/pull/136437) | #97385 | excluded | no changed lit test |
| middle | [#204672](https://github.com/llvm/llvm-project/pull/204672) | — | excluded | no linked fixing issue |
| middle | [#204652](https://github.com/llvm/llvm-project/pull/204652) | — | excluded | no linked fixing issue |
| middle | [#204646](https://github.com/llvm/llvm-project/pull/204646) | — | excluded | no linked fixing issue |
| middle | [#204601](https://github.com/llvm/llvm-project/pull/204601) | — | excluded | no linked fixing issue |
| middle | [#204599](https://github.com/llvm/llvm-project/pull/204599) | — | excluded | no linked fixing issue |
| middle | [#204538](https://github.com/llvm/llvm-project/pull/204538) | — | excluded | no linked fixing issue |
| middle | [#204531](https://github.com/llvm/llvm-project/pull/204531) | — | excluded | no linked fixing issue |
| middle | [#204437](https://github.com/llvm/llvm-project/pull/204437) | — | excluded | no linked fixing issue |
| middle | [#204432](https://github.com/llvm/llvm-project/pull/204432) | — | excluded | no linked fixing issue |
| middle | [#204416](https://github.com/llvm/llvm-project/pull/204416) | — | excluded | no linked fixing issue |
| middle | [#204408](https://github.com/llvm/llvm-project/pull/204408) | — | excluded | no linked fixing issue |
| middle | [#204359](https://github.com/llvm/llvm-project/pull/204359) | — | excluded | no linked fixing issue |
| middle | [#204356](https://github.com/llvm/llvm-project/pull/204356) | — | excluded | no linked fixing issue |
| middle | [#204343](https://github.com/llvm/llvm-project/pull/204343) | — | excluded | no linked fixing issue |
| middle | [#204341](https://github.com/llvm/llvm-project/pull/204341) | — | excluded | no linked fixing issue |
| middle | [#204335](https://github.com/llvm/llvm-project/pull/204335) | — | excluded | no linked fixing issue |
| middle | [#204321](https://github.com/llvm/llvm-project/pull/204321) | — | excluded | no linked fixing issue |
| middle | [#204319](https://github.com/llvm/llvm-project/pull/204319) | — | excluded | no linked fixing issue |
| middle | [#204317](https://github.com/llvm/llvm-project/pull/204317) | — | excluded | no linked fixing issue |
| middle | [#204314](https://github.com/llvm/llvm-project/pull/204314) | — | excluded | no linked fixing issue |
| middle | [#204310](https://github.com/llvm/llvm-project/pull/204310) | — | excluded | no linked fixing issue |
| middle | [#204221](https://github.com/llvm/llvm-project/pull/204221) | — | excluded | no linked fixing issue |
| middle | [#204211](https://github.com/llvm/llvm-project/pull/204211) | #204163 | excluded | no changed lit test |
| middle | [#204197](https://github.com/llvm/llvm-project/pull/204197) | — | excluded | no linked fixing issue |
| middle | [#204179](https://github.com/llvm/llvm-project/pull/204179) | — | excluded | no linked fixing issue |
| middle | [#204138](https://github.com/llvm/llvm-project/pull/204138) | — | excluded | no linked fixing issue |
| middle | [#204131](https://github.com/llvm/llvm-project/pull/204131) | — | excluded | no linked fixing issue |
| middle | [#204129](https://github.com/llvm/llvm-project/pull/204129) | — | excluded | no linked fixing issue |
| middle | [#204128](https://github.com/llvm/llvm-project/pull/204128) | #203887 | ready_for_reproduction | drafts/middle/203887.json |
| middle | [#204121](https://github.com/llvm/llvm-project/pull/204121) | — | excluded | no linked fixing issue |
| middle | [#204120](https://github.com/llvm/llvm-project/pull/204120) | #204065 | ready_for_reproduction | drafts/middle/204065.json |
| middle | [#204113](https://github.com/llvm/llvm-project/pull/204113) | — | excluded | no linked fixing issue |
| middle | [#204107](https://github.com/llvm/llvm-project/pull/204107) | — | excluded | no linked fixing issue |
| middle | [#204083](https://github.com/llvm/llvm-project/pull/204083) | — | excluded | no linked fixing issue |
| middle | [#204068](https://github.com/llvm/llvm-project/pull/204068) | — | excluded | no linked fixing issue |
| middle | [#204051](https://github.com/llvm/llvm-project/pull/204051) | — | excluded | no linked fixing issue |
| middle | [#204048](https://github.com/llvm/llvm-project/pull/204048) | — | excluded | no linked fixing issue |
| middle | [#204012](https://github.com/llvm/llvm-project/pull/204012) | — | excluded | no linked fixing issue |
| middle | [#204004](https://github.com/llvm/llvm-project/pull/204004) | — | excluded | no linked fixing issue |
| middle | [#204003](https://github.com/llvm/llvm-project/pull/204003) | — | excluded | no linked fixing issue |
| middle | [#203996](https://github.com/llvm/llvm-project/pull/203996) | — | excluded | no linked fixing issue |
| middle | [#203994](https://github.com/llvm/llvm-project/pull/203994) | — | excluded | no linked fixing issue |
| middle | [#203976](https://github.com/llvm/llvm-project/pull/203976) | — | excluded | no linked fixing issue |
| middle | [#203954](https://github.com/llvm/llvm-project/pull/203954) | #203921 | ready_for_reproduction | drafts/middle/203921.json |
| middle | [#203945](https://github.com/llvm/llvm-project/pull/203945) | — | excluded | no linked fixing issue |
| middle | [#203943](https://github.com/llvm/llvm-project/pull/203943) | — | excluded | no linked fixing issue |
| middle | [#203937](https://github.com/llvm/llvm-project/pull/203937) | — | excluded | no linked fixing issue |
| middle | [#203933](https://github.com/llvm/llvm-project/pull/203933) | — | excluded | no linked fixing issue |
| middle | [#203932](https://github.com/llvm/llvm-project/pull/203932) | — | excluded | no linked fixing issue |
| middle | [#203918](https://github.com/llvm/llvm-project/pull/203918) | — | excluded | no linked fixing issue |
| middle | [#203912](https://github.com/llvm/llvm-project/pull/203912) | — | excluded | no linked fixing issue |
| middle | [#203905](https://github.com/llvm/llvm-project/pull/203905) | — | excluded | no linked fixing issue |
| middle | [#203903](https://github.com/llvm/llvm-project/pull/203903) | — | excluded | no linked fixing issue |
| middle | [#203893](https://github.com/llvm/llvm-project/pull/203893) | — | excluded | no linked fixing issue |
| middle | [#203892](https://github.com/llvm/llvm-project/pull/203892) | #52689 | ready_for_reproduction | drafts/middle/52689.json |
| middle | [#203882](https://github.com/llvm/llvm-project/pull/203882) | — | excluded | no linked fixing issue |
| middle | [#203867](https://github.com/llvm/llvm-project/pull/203867) | #200511 | ready_for_reproduction | drafts/middle/200511.json |
| middle | [#203843](https://github.com/llvm/llvm-project/pull/203843) | — | excluded | no linked fixing issue |
| middle | [#203842](https://github.com/llvm/llvm-project/pull/203842) | #203466 | ready_for_reproduction | drafts/middle/203466.json |
| middle | [#203840](https://github.com/llvm/llvm-project/pull/203840) | — | excluded | no linked fixing issue |
| middle | [#203836](https://github.com/llvm/llvm-project/pull/203836) | #203664 | ready_for_reproduction | drafts/middle/203664.json |
| middle | [#203816](https://github.com/llvm/llvm-project/pull/203816) | — | excluded | no linked fixing issue |
| middle | [#203789](https://github.com/llvm/llvm-project/pull/203789) | — | excluded | no linked fixing issue |
| middle | [#203786](https://github.com/llvm/llvm-project/pull/203786) | — | excluded | no linked fixing issue |
| middle | [#203778](https://github.com/llvm/llvm-project/pull/203778) | #128062 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#203777](https://github.com/llvm/llvm-project/pull/203777) | — | excluded | no linked fixing issue |
| middle | [#203765](https://github.com/llvm/llvm-project/pull/203765) | — | excluded | no linked fixing issue |
| middle | [#203741](https://github.com/llvm/llvm-project/pull/203741) | — | excluded | no linked fixing issue |
| middle | [#203738](https://github.com/llvm/llvm-project/pull/203738) | — | excluded | no linked fixing issue |
| middle | [#203728](https://github.com/llvm/llvm-project/pull/203728) | — | excluded | no linked fixing issue |
| middle | [#203727](https://github.com/llvm/llvm-project/pull/203727) | #203694 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#203726](https://github.com/llvm/llvm-project/pull/203726) | — | excluded | no linked fixing issue |
| middle | [#203720](https://github.com/llvm/llvm-project/pull/203720) | — | excluded | no linked fixing issue |
| middle | [#203707](https://github.com/llvm/llvm-project/pull/203707) | #203184 | excluded | no changed lit test |
| middle | [#203705](https://github.com/llvm/llvm-project/pull/203705) | — | excluded | no linked fixing issue |
| middle | [#203698](https://github.com/llvm/llvm-project/pull/203698) | — | excluded | no linked fixing issue |
| middle | [#203682](https://github.com/llvm/llvm-project/pull/203682) | — | excluded | no linked fixing issue |
| middle | [#203634](https://github.com/llvm/llvm-project/pull/203634) | — | excluded | no linked fixing issue |
| middle | [#203624](https://github.com/llvm/llvm-project/pull/203624) | — | excluded | no linked fixing issue |
| middle | [#203620](https://github.com/llvm/llvm-project/pull/203620) | — | excluded | no linked fixing issue |
| middle | [#203614](https://github.com/llvm/llvm-project/pull/203614) | — | excluded | no linked fixing issue |
| middle | [#203611](https://github.com/llvm/llvm-project/pull/203611) | — | excluded | no linked fixing issue |
| middle | [#203604](https://github.com/llvm/llvm-project/pull/203604) | — | excluded | no linked fixing issue |
| middle | [#203556](https://github.com/llvm/llvm-project/pull/203556) | — | excluded | no linked fixing issue |
| middle | [#203550](https://github.com/llvm/llvm-project/pull/203550) | — | excluded | no linked fixing issue |
| middle | [#203526](https://github.com/llvm/llvm-project/pull/203526) | — | excluded | no linked fixing issue |
| middle | [#203523](https://github.com/llvm/llvm-project/pull/203523) | — | excluded | no linked fixing issue |
| middle | [#203516](https://github.com/llvm/llvm-project/pull/203516) | — | excluded | no linked fixing issue |
| middle | [#203515](https://github.com/llvm/llvm-project/pull/203515) | #203375 | ready_for_reproduction | drafts/middle/203375.json |
| middle | [#203506](https://github.com/llvm/llvm-project/pull/203506) | — | excluded | no linked fixing issue |
| middle | [#203497](https://github.com/llvm/llvm-project/pull/203497) | — | excluded | no linked fixing issue |
| middle | [#203496](https://github.com/llvm/llvm-project/pull/203496) | — | excluded | no linked fixing issue |
| middle | [#203490](https://github.com/llvm/llvm-project/pull/203490) | — | excluded | no linked fixing issue |
| middle | [#203488](https://github.com/llvm/llvm-project/pull/203488) | — | excluded | no linked fixing issue |
| middle | [#203483](https://github.com/llvm/llvm-project/pull/203483) | — | excluded | no linked fixing issue |
| middle | [#203478](https://github.com/llvm/llvm-project/pull/203478) | — | excluded | no linked fixing issue |
| middle | [#203476](https://github.com/llvm/llvm-project/pull/203476) | — | excluded | no linked fixing issue |
| middle | [#203475](https://github.com/llvm/llvm-project/pull/203475) | — | excluded | no linked fixing issue |
| middle | [#203461](https://github.com/llvm/llvm-project/pull/203461) | — | excluded | no linked fixing issue |
| middle | [#203447](https://github.com/llvm/llvm-project/pull/203447) | — | excluded | no linked fixing issue |
| middle | [#203422](https://github.com/llvm/llvm-project/pull/203422) | — | excluded | no linked fixing issue |
| middle | [#203403](https://github.com/llvm/llvm-project/pull/203403) | — | excluded | no linked fixing issue |
| middle | [#203395](https://github.com/llvm/llvm-project/pull/203395) | — | excluded | no linked fixing issue |
| middle | [#203376](https://github.com/llvm/llvm-project/pull/203376) | — | excluded | no linked fixing issue |
| middle | [#203361](https://github.com/llvm/llvm-project/pull/203361) | — | excluded | no linked fixing issue |
| middle | [#203356](https://github.com/llvm/llvm-project/pull/203356) | #203695 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#203349](https://github.com/llvm/llvm-project/pull/203349) | — | excluded | no linked fixing issue |
| middle | [#203347](https://github.com/llvm/llvm-project/pull/203347) | — | excluded | no linked fixing issue |
| middle | [#203346](https://github.com/llvm/llvm-project/pull/203346) | — | excluded | no linked fixing issue |
| middle | [#203343](https://github.com/llvm/llvm-project/pull/203343) | — | excluded | no linked fixing issue |
| middle | [#203342](https://github.com/llvm/llvm-project/pull/203342) | — | excluded | no linked fixing issue |
| middle | [#203310](https://github.com/llvm/llvm-project/pull/203310) | — | excluded | no linked fixing issue |
| middle | [#203309](https://github.com/llvm/llvm-project/pull/203309) | — | excluded | no linked fixing issue |
| middle | [#203285](https://github.com/llvm/llvm-project/pull/203285) | #203193 | ready_for_reproduction | drafts/middle/203193.json |
| middle | [#203277](https://github.com/llvm/llvm-project/pull/203277) | — | excluded | no linked fixing issue |
| middle | [#203273](https://github.com/llvm/llvm-project/pull/203273) | — | excluded | no linked fixing issue |
| middle | [#203267](https://github.com/llvm/llvm-project/pull/203267) | — | excluded | no linked fixing issue |
| middle | [#203249](https://github.com/llvm/llvm-project/pull/203249) | #203035 | excluded | linked number is a pull request |
| middle | [#203244](https://github.com/llvm/llvm-project/pull/203244) | — | excluded | no linked fixing issue |
| middle | [#203241](https://github.com/llvm/llvm-project/pull/203241) | #203104 | ready_for_reproduction | drafts/middle/203104.json |
| middle | [#203240](https://github.com/llvm/llvm-project/pull/203240) | — | excluded | no linked fixing issue |
| middle | [#203233](https://github.com/llvm/llvm-project/pull/203233) | — | excluded | no linked fixing issue |
| middle | [#203212](https://github.com/llvm/llvm-project/pull/203212) | — | excluded | no linked fixing issue |
| middle | [#203197](https://github.com/llvm/llvm-project/pull/203197) | — | excluded | no linked fixing issue |
| middle | [#203173](https://github.com/llvm/llvm-project/pull/203173) | — | excluded | no linked fixing issue |
| middle | [#203147](https://github.com/llvm/llvm-project/pull/203147) | — | excluded | no linked fixing issue |
| middle | [#203143](https://github.com/llvm/llvm-project/pull/203143) | — | excluded | no linked fixing issue |
| middle | [#203140](https://github.com/llvm/llvm-project/pull/203140) | — | excluded | no linked fixing issue |
| middle | [#203103](https://github.com/llvm/llvm-project/pull/203103) | #202481 | excluded | no changed lit test |
| middle | [#203093](https://github.com/llvm/llvm-project/pull/203093) | — | excluded | no linked fixing issue |
| middle | [#203087](https://github.com/llvm/llvm-project/pull/203087) | — | excluded | no linked fixing issue |
| middle | [#203082](https://github.com/llvm/llvm-project/pull/203082) | — | excluded | no linked fixing issue |
| middle | [#203058](https://github.com/llvm/llvm-project/pull/203058) | — | excluded | no linked fixing issue |
| middle | [#203057](https://github.com/llvm/llvm-project/pull/203057) | — | excluded | no linked fixing issue |
| middle | [#203039](https://github.com/llvm/llvm-project/pull/203039) | — | excluded | no linked fixing issue |
| middle | [#203032](https://github.com/llvm/llvm-project/pull/203032) | — | excluded | no linked fixing issue |
| middle | [#203003](https://github.com/llvm/llvm-project/pull/203003) | — | excluded | no linked fixing issue |
| middle | [#203000](https://github.com/llvm/llvm-project/pull/203000) | — | excluded | no linked fixing issue |
| middle | [#202995](https://github.com/llvm/llvm-project/pull/202995) | — | excluded | no linked fixing issue |
| middle | [#202993](https://github.com/llvm/llvm-project/pull/202993) | — | excluded | no linked fixing issue |
| middle | [#202983](https://github.com/llvm/llvm-project/pull/202983) | — | excluded | no linked fixing issue |
| middle | [#202975](https://github.com/llvm/llvm-project/pull/202975) | — | excluded | no linked fixing issue |
| middle | [#202965](https://github.com/llvm/llvm-project/pull/202965) | — | excluded | no linked fixing issue |
| middle | [#202960](https://github.com/llvm/llvm-project/pull/202960) | — | excluded | no linked fixing issue |
| middle | [#202954](https://github.com/llvm/llvm-project/pull/202954) | — | excluded | no linked fixing issue |
| middle | [#202952](https://github.com/llvm/llvm-project/pull/202952) | — | excluded | no linked fixing issue |
| middle | [#202951](https://github.com/llvm/llvm-project/pull/202951) | — | excluded | no linked fixing issue |
| middle | [#202946](https://github.com/llvm/llvm-project/pull/202946) | — | excluded | no linked fixing issue |
| middle | [#202934](https://github.com/llvm/llvm-project/pull/202934) | — | excluded | no linked fixing issue |
| middle | [#202933](https://github.com/llvm/llvm-project/pull/202933) | — | excluded | no linked fixing issue |
| middle | [#202914](https://github.com/llvm/llvm-project/pull/202914) | — | excluded | no linked fixing issue |
| middle | [#202913](https://github.com/llvm/llvm-project/pull/202913) | — | excluded | no linked fixing issue |
| middle | [#202903](https://github.com/llvm/llvm-project/pull/202903) | — | excluded | no linked fixing issue |
| middle | [#202890](https://github.com/llvm/llvm-project/pull/202890) | — | excluded | no linked fixing issue |
| middle | [#202889](https://github.com/llvm/llvm-project/pull/202889) | — | excluded | no linked fixing issue |
| middle | [#202884](https://github.com/llvm/llvm-project/pull/202884) | — | excluded | no linked fixing issue |
| middle | [#202875](https://github.com/llvm/llvm-project/pull/202875) | — | excluded | no linked fixing issue |
| middle | [#202874](https://github.com/llvm/llvm-project/pull/202874) | — | excluded | no linked fixing issue |
| middle | [#202863](https://github.com/llvm/llvm-project/pull/202863) | #202027 | ready_for_reproduction | drafts/middle/202027.json |
| middle | [#202761](https://github.com/llvm/llvm-project/pull/202761) | — | excluded | no linked fixing issue |
| middle | [#202751](https://github.com/llvm/llvm-project/pull/202751) | #202383 | ready_for_reproduction | drafts/middle/202383.json |
| middle | [#202750](https://github.com/llvm/llvm-project/pull/202750) | — | excluded | no linked fixing issue |
| middle | [#202748](https://github.com/llvm/llvm-project/pull/202748) | #202576 | ready_for_reproduction | drafts/middle/202576.json |
| middle | [#202738](https://github.com/llvm/llvm-project/pull/202738) | — | excluded | no linked fixing issue |
| middle | [#202726](https://github.com/llvm/llvm-project/pull/202726) | #202220 | ready_for_reproduction | drafts/middle/202220.json |
| middle | [#202725](https://github.com/llvm/llvm-project/pull/202725) | — | excluded | no linked fixing issue |
| middle | [#202712](https://github.com/llvm/llvm-project/pull/202712) | #202463 | ready_for_reproduction | drafts/middle/202463.json |
| middle | [#202708](https://github.com/llvm/llvm-project/pull/202708) | — | excluded | no linked fixing issue |
| middle | [#202704](https://github.com/llvm/llvm-project/pull/202704) | — | excluded | no linked fixing issue |
| middle | [#202686](https://github.com/llvm/llvm-project/pull/202686) | — | excluded | no linked fixing issue |
| middle | [#202685](https://github.com/llvm/llvm-project/pull/202685) | — | excluded | no linked fixing issue |
| middle | [#202676](https://github.com/llvm/llvm-project/pull/202676) | — | excluded | no linked fixing issue |
| middle | [#202589](https://github.com/llvm/llvm-project/pull/202589) | — | excluded | no linked fixing issue |
| middle | [#202577](https://github.com/llvm/llvm-project/pull/202577) | — | excluded | no linked fixing issue |
| middle | [#202572](https://github.com/llvm/llvm-project/pull/202572) | #173148 | ready_for_reproduction | drafts/middle/173148.json |
| middle | [#202569](https://github.com/llvm/llvm-project/pull/202569) | — | excluded | no linked fixing issue |
| middle | [#202567](https://github.com/llvm/llvm-project/pull/202567) | #202043 | ready_for_reproduction | drafts/middle/202043.json |
| middle | [#202561](https://github.com/llvm/llvm-project/pull/202561) | — | excluded | no linked fixing issue |
| middle | [#202559](https://github.com/llvm/llvm-project/pull/202559) | — | excluded | no linked fixing issue |
| middle | [#202555](https://github.com/llvm/llvm-project/pull/202555) | — | excluded | no linked fixing issue |
| middle | [#202553](https://github.com/llvm/llvm-project/pull/202553) | — | excluded | no linked fixing issue |
| middle | [#202532](https://github.com/llvm/llvm-project/pull/202532) | — | excluded | no linked fixing issue |
| middle | [#202527](https://github.com/llvm/llvm-project/pull/202527) | — | excluded | no linked fixing issue |
| middle | [#202520](https://github.com/llvm/llvm-project/pull/202520) | — | excluded | no linked fixing issue |
| middle | [#202487](https://github.com/llvm/llvm-project/pull/202487) | — | excluded | no linked fixing issue |
| middle | [#202454](https://github.com/llvm/llvm-project/pull/202454) | — | excluded | no linked fixing issue |
| middle | [#202427](https://github.com/llvm/llvm-project/pull/202427) | — | excluded | no linked fixing issue |
| middle | [#202425](https://github.com/llvm/llvm-project/pull/202425) | — | excluded | no linked fixing issue |
| middle | [#202419](https://github.com/llvm/llvm-project/pull/202419) | — | excluded | no linked fixing issue |
| middle | [#202411](https://github.com/llvm/llvm-project/pull/202411) | — | excluded | no linked fixing issue |
| middle | [#202400](https://github.com/llvm/llvm-project/pull/202400) | — | excluded | no linked fixing issue |
| middle | [#202399](https://github.com/llvm/llvm-project/pull/202399) | — | excluded | no linked fixing issue |
| middle | [#202396](https://github.com/llvm/llvm-project/pull/202396) | — | excluded | no linked fixing issue |
| middle | [#202388](https://github.com/llvm/llvm-project/pull/202388) | — | excluded | no linked fixing issue |
| middle | [#202378](https://github.com/llvm/llvm-project/pull/202378) | #202028 | ready_for_reproduction | drafts/middle/202028.json |
| middle | [#202355](https://github.com/llvm/llvm-project/pull/202355) | — | excluded | no linked fixing issue |
| middle | [#202341](https://github.com/llvm/llvm-project/pull/202341) | — | excluded | no linked fixing issue |
| middle | [#202336](https://github.com/llvm/llvm-project/pull/202336) | — | excluded | no linked fixing issue |
| middle | [#202321](https://github.com/llvm/llvm-project/pull/202321) | — | excluded | no linked fixing issue |
| middle | [#202308](https://github.com/llvm/llvm-project/pull/202308) | — | excluded | no linked fixing issue |
| middle | [#202306](https://github.com/llvm/llvm-project/pull/202306) | — | excluded | no linked fixing issue |
| middle | [#202305](https://github.com/llvm/llvm-project/pull/202305) | — | excluded | no linked fixing issue |
| middle | [#202304](https://github.com/llvm/llvm-project/pull/202304) | — | excluded | no linked fixing issue |
| middle | [#202291](https://github.com/llvm/llvm-project/pull/202291) | — | excluded | no linked fixing issue |
| middle | [#202282](https://github.com/llvm/llvm-project/pull/202282) | — | excluded | no linked fixing issue |
| middle | [#202269](https://github.com/llvm/llvm-project/pull/202269) | — | excluded | no linked fixing issue |
| middle | [#202268](https://github.com/llvm/llvm-project/pull/202268) | — | excluded | no linked fixing issue |
| middle | [#202252](https://github.com/llvm/llvm-project/pull/202252) | — | excluded | no linked fixing issue |
| middle | [#202234](https://github.com/llvm/llvm-project/pull/202234) | #201582 | ready_for_reproduction | drafts/middle/201582.json |
| middle | [#202233](https://github.com/llvm/llvm-project/pull/202233) | — | excluded | no linked fixing issue |
| middle | [#202226](https://github.com/llvm/llvm-project/pull/202226) | — | excluded | no linked fixing issue |
| middle | [#202222](https://github.com/llvm/llvm-project/pull/202222) | — | excluded | no linked fixing issue |
| middle | [#202207](https://github.com/llvm/llvm-project/pull/202207) | #153375 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#202206](https://github.com/llvm/llvm-project/pull/202206) | — | excluded | no linked fixing issue |
| middle | [#202200](https://github.com/llvm/llvm-project/pull/202200) | — | excluded | no linked fixing issue |
| middle | [#202115](https://github.com/llvm/llvm-project/pull/202115) | — | excluded | no linked fixing issue |
| middle | [#202114](https://github.com/llvm/llvm-project/pull/202114) | #200654 | ready_for_reproduction | drafts/middle/200654.json |
| middle | [#202103](https://github.com/llvm/llvm-project/pull/202103) | — | excluded | no linked fixing issue |
| middle | [#202096](https://github.com/llvm/llvm-project/pull/202096) | — | excluded | no linked fixing issue |
| middle | [#202095](https://github.com/llvm/llvm-project/pull/202095) | — | excluded | no linked fixing issue |
| middle | [#202092](https://github.com/llvm/llvm-project/pull/202092) | #202089 | ready_for_reproduction | drafts/middle/202089.json |
| middle | [#202091](https://github.com/llvm/llvm-project/pull/202091) | — | excluded | no linked fixing issue |
| middle | [#202084](https://github.com/llvm/llvm-project/pull/202084) | #202003 | ready_for_reproduction | drafts/middle/202003.json |
| middle | [#202073](https://github.com/llvm/llvm-project/pull/202073) | — | excluded | no linked fixing issue |
| middle | [#202071](https://github.com/llvm/llvm-project/pull/202071) | — | excluded | no linked fixing issue |
| middle | [#202069](https://github.com/llvm/llvm-project/pull/202069) | — | excluded | no linked fixing issue |
| middle | [#202057](https://github.com/llvm/llvm-project/pull/202057) | — | excluded | no linked fixing issue |
| middle | [#202041](https://github.com/llvm/llvm-project/pull/202041) | #202003 | ready_for_reproduction | drafts/middle/202003-dee1687bdba7.json |
| middle | [#202034](https://github.com/llvm/llvm-project/pull/202034) | — | excluded | no linked fixing issue |
| middle | [#202032](https://github.com/llvm/llvm-project/pull/202032) | #201855 | ready_for_reproduction | drafts/middle/201855.json |
| middle | [#202012](https://github.com/llvm/llvm-project/pull/202012) | — | excluded | no linked fixing issue |
| middle | [#202009](https://github.com/llvm/llvm-project/pull/202009) | — | excluded | no linked fixing issue |
| middle | [#201997](https://github.com/llvm/llvm-project/pull/201997) | — | excluded | no linked fixing issue |
| middle | [#201994](https://github.com/llvm/llvm-project/pull/201994) | — | excluded | no linked fixing issue |
| middle | [#201985](https://github.com/llvm/llvm-project/pull/201985) | — | excluded | no linked fixing issue |
| middle | [#201977](https://github.com/llvm/llvm-project/pull/201977) | — | excluded | no linked fixing issue |
| middle | [#201970](https://github.com/llvm/llvm-project/pull/201970) | — | excluded | no linked fixing issue |
| middle | [#201963](https://github.com/llvm/llvm-project/pull/201963) | — | excluded | no linked fixing issue |
| middle | [#201956](https://github.com/llvm/llvm-project/pull/201956) | — | excluded | no linked fixing issue |
| middle | [#201924](https://github.com/llvm/llvm-project/pull/201924) | — | excluded | no linked fixing issue |
| middle | [#201923](https://github.com/llvm/llvm-project/pull/201923) | #201571 | ready_for_reproduction | drafts/middle/201571.json |
| middle | [#201896](https://github.com/llvm/llvm-project/pull/201896) | — | excluded | no linked fixing issue |
| middle | [#201874](https://github.com/llvm/llvm-project/pull/201874) | — | excluded | no linked fixing issue |
| middle | [#201867](https://github.com/llvm/llvm-project/pull/201867) | — | excluded | no linked fixing issue |
| middle | [#201851](https://github.com/llvm/llvm-project/pull/201851) | — | excluded | no linked fixing issue |
| middle | [#201841](https://github.com/llvm/llvm-project/pull/201841) | — | excluded | no linked fixing issue |
| middle | [#201833](https://github.com/llvm/llvm-project/pull/201833) | — | excluded | no linked fixing issue |
| middle | [#201828](https://github.com/llvm/llvm-project/pull/201828) | — | excluded | no linked fixing issue |
| middle | [#201827](https://github.com/llvm/llvm-project/pull/201827) | — | excluded | no linked fixing issue |
| middle | [#201826](https://github.com/llvm/llvm-project/pull/201826) | — | excluded | no linked fixing issue |
| middle | [#201824](https://github.com/llvm/llvm-project/pull/201824) | — | excluded | no linked fixing issue |
| middle | [#201782](https://github.com/llvm/llvm-project/pull/201782) | — | excluded | no linked fixing issue |
| middle | [#201750](https://github.com/llvm/llvm-project/pull/201750) | — | excluded | no linked fixing issue |
| middle | [#201682](https://github.com/llvm/llvm-project/pull/201682) | — | excluded | no linked fixing issue |
| middle | [#201676](https://github.com/llvm/llvm-project/pull/201676) | — | excluded | no linked fixing issue |
| middle | [#201673](https://github.com/llvm/llvm-project/pull/201673) | — | excluded | no linked fixing issue |
| middle | [#201661](https://github.com/llvm/llvm-project/pull/201661) | — | excluded | no linked fixing issue |
| middle | [#201658](https://github.com/llvm/llvm-project/pull/201658) | — | excluded | no linked fixing issue |
| middle | [#201642](https://github.com/llvm/llvm-project/pull/201642) | — | excluded | no linked fixing issue |
| middle | [#201640](https://github.com/llvm/llvm-project/pull/201640) | — | excluded | no linked fixing issue |
| middle | [#201635](https://github.com/llvm/llvm-project/pull/201635) | — | excluded | no linked fixing issue |
| middle | [#201631](https://github.com/llvm/llvm-project/pull/201631) | — | excluded | no linked fixing issue |
| middle | [#201620](https://github.com/llvm/llvm-project/pull/201620) | — | excluded | no linked fixing issue |
| middle | [#201611](https://github.com/llvm/llvm-project/pull/201611) | — | excluded | no linked fixing issue |
| middle | [#201607](https://github.com/llvm/llvm-project/pull/201607) | — | excluded | no linked fixing issue |
| middle | [#201597](https://github.com/llvm/llvm-project/pull/201597) | — | excluded | no linked fixing issue |
| middle | [#201591](https://github.com/llvm/llvm-project/pull/201591) | — | excluded | no linked fixing issue |
| middle | [#201589](https://github.com/llvm/llvm-project/pull/201589) | — | excluded | no linked fixing issue |
| middle | [#201581](https://github.com/llvm/llvm-project/pull/201581) | — | excluded | no linked fixing issue |
| middle | [#201580](https://github.com/llvm/llvm-project/pull/201580) | — | excluded | no linked fixing issue |
| middle | [#201576](https://github.com/llvm/llvm-project/pull/201576) | — | excluded | no linked fixing issue |
| middle | [#201572](https://github.com/llvm/llvm-project/pull/201572) | — | excluded | no linked fixing issue |
| middle | [#201557](https://github.com/llvm/llvm-project/pull/201557) | — | excluded | no linked fixing issue |
| middle | [#201549](https://github.com/llvm/llvm-project/pull/201549) | — | excluded | no linked fixing issue |
| middle | [#201545](https://github.com/llvm/llvm-project/pull/201545) | #199782 | ready_for_reproduction | drafts/middle/199782.json |
| middle | [#201525](https://github.com/llvm/llvm-project/pull/201525) | #193770 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#201507](https://github.com/llvm/llvm-project/pull/201507) | — | excluded | no linked fixing issue |
| middle | [#201504](https://github.com/llvm/llvm-project/pull/201504) | #201273 | ready_for_reproduction | drafts/middle/201273.json |
| middle | [#201502](https://github.com/llvm/llvm-project/pull/201502) | #195176 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#201484](https://github.com/llvm/llvm-project/pull/201484) | — | excluded | no linked fixing issue |
| middle | [#201479](https://github.com/llvm/llvm-project/pull/201479) | — | excluded | no linked fixing issue |
| middle | [#201474](https://github.com/llvm/llvm-project/pull/201474) | — | excluded | no linked fixing issue |
| middle | [#201472](https://github.com/llvm/llvm-project/pull/201472) | — | excluded | no linked fixing issue |
| middle | [#201465](https://github.com/llvm/llvm-project/pull/201465) | — | excluded | no linked fixing issue |
| middle | [#201464](https://github.com/llvm/llvm-project/pull/201464) | — | excluded | no linked fixing issue |
| middle | [#201446](https://github.com/llvm/llvm-project/pull/201446) | — | excluded | no linked fixing issue |
| middle | [#201431](https://github.com/llvm/llvm-project/pull/201431) | #190324 | ready_for_reproduction | drafts/middle/190324.json |
| middle | [#201416](https://github.com/llvm/llvm-project/pull/201416) | — | excluded | no linked fixing issue |
| middle | [#201402](https://github.com/llvm/llvm-project/pull/201402) | #200913 | ready_for_reproduction | drafts/middle/200913.json |
| middle | [#201401](https://github.com/llvm/llvm-project/pull/201401) | — | excluded | no linked fixing issue |
| middle | [#201389](https://github.com/llvm/llvm-project/pull/201389) | #200644 | excluded | more than 1500 changed lines |
| middle | [#201370](https://github.com/llvm/llvm-project/pull/201370) | — | excluded | no linked fixing issue |
| middle | [#201358](https://github.com/llvm/llvm-project/pull/201358) | — | excluded | no linked fixing issue |
| middle | [#201353](https://github.com/llvm/llvm-project/pull/201353) | — | excluded | no linked fixing issue |
| middle | [#201349](https://github.com/llvm/llvm-project/pull/201349) | — | excluded | no linked fixing issue |
| middle | [#201348](https://github.com/llvm/llvm-project/pull/201348) | — | excluded | no linked fixing issue |
| middle | [#201331](https://github.com/llvm/llvm-project/pull/201331) | — | excluded | no linked fixing issue |
| middle | [#201322](https://github.com/llvm/llvm-project/pull/201322) | #200987 | ready_for_reproduction | drafts/middle/200987.json |
| middle | [#201316](https://github.com/llvm/llvm-project/pull/201316) | — | excluded | no linked fixing issue |
| middle | [#201315](https://github.com/llvm/llvm-project/pull/201315) | #74326 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#201312](https://github.com/llvm/llvm-project/pull/201312) | — | excluded | no linked fixing issue |
| middle | [#201303](https://github.com/llvm/llvm-project/pull/201303) | — | excluded | no linked fixing issue |
| middle | [#201302](https://github.com/llvm/llvm-project/pull/201302) | #199030 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#201282](https://github.com/llvm/llvm-project/pull/201282) | — | excluded | no linked fixing issue |
| middle | [#201280](https://github.com/llvm/llvm-project/pull/201280) | — | excluded | no linked fixing issue |
| middle | [#201241](https://github.com/llvm/llvm-project/pull/201241) | — | excluded | no linked fixing issue |
| middle | [#201240](https://github.com/llvm/llvm-project/pull/201240) | — | excluded | no linked fixing issue |
| middle | [#201227](https://github.com/llvm/llvm-project/pull/201227) | #201181 | ready_for_reproduction | drafts/middle/201181.json |
| middle | [#201221](https://github.com/llvm/llvm-project/pull/201221) | — | excluded | no linked fixing issue |
| middle | [#201209](https://github.com/llvm/llvm-project/pull/201209) | — | excluded | no linked fixing issue |
| middle | [#201194](https://github.com/llvm/llvm-project/pull/201194) | — | excluded | no linked fixing issue |
| middle | [#201193](https://github.com/llvm/llvm-project/pull/201193) | — | excluded | no linked fixing issue |
| middle | [#201192](https://github.com/llvm/llvm-project/pull/201192) | — | excluded | no linked fixing issue |
| middle | [#201191](https://github.com/llvm/llvm-project/pull/201191) | — | excluded | no linked fixing issue |
| middle | [#201182](https://github.com/llvm/llvm-project/pull/201182) | #200831 | ready_for_reproduction | drafts/middle/200831.json |
| middle | [#201168](https://github.com/llvm/llvm-project/pull/201168) | — | excluded | no linked fixing issue |
| middle | [#201156](https://github.com/llvm/llvm-project/pull/201156) | — | excluded | no linked fixing issue |
| middle | [#201146](https://github.com/llvm/llvm-project/pull/201146) | — | excluded | no linked fixing issue |
| middle | [#201143](https://github.com/llvm/llvm-project/pull/201143) | — | excluded | no linked fixing issue |
| middle | [#201136](https://github.com/llvm/llvm-project/pull/201136) | — | excluded | no linked fixing issue |
| middle | [#201119](https://github.com/llvm/llvm-project/pull/201119) | — | excluded | no linked fixing issue |
| middle | [#201117](https://github.com/llvm/llvm-project/pull/201117) | — | excluded | no linked fixing issue |
| middle | [#201106](https://github.com/llvm/llvm-project/pull/201106) | — | excluded | no linked fixing issue |
| middle | [#201088](https://github.com/llvm/llvm-project/pull/201088) | — | excluded | no linked fixing issue |
| middle | [#201070](https://github.com/llvm/llvm-project/pull/201070) | #199640 | ready_for_reproduction | drafts/middle/199640.json |
| middle | [#201069](https://github.com/llvm/llvm-project/pull/201069) | — | excluded | no linked fixing issue |
| middle | [#201059](https://github.com/llvm/llvm-project/pull/201059) | — | excluded | no linked fixing issue |
| middle | [#201023](https://github.com/llvm/llvm-project/pull/201023) | #201020 | ready_for_reproduction | drafts/middle/201020.json |
| middle | [#201023](https://github.com/llvm/llvm-project/pull/201023) | #200742 | ready_for_reproduction | drafts/middle/200742.json |
| middle | [#201019](https://github.com/llvm/llvm-project/pull/201019) | — | excluded | no linked fixing issue |
| middle | [#201010](https://github.com/llvm/llvm-project/pull/201010) | — | excluded | no linked fixing issue |
| middle | [#200995](https://github.com/llvm/llvm-project/pull/200995) | — | excluded | no linked fixing issue |
| middle | [#200989](https://github.com/llvm/llvm-project/pull/200989) | — | excluded | no linked fixing issue |
| middle | [#200985](https://github.com/llvm/llvm-project/pull/200985) | #199640 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#200977](https://github.com/llvm/llvm-project/pull/200977) | — | excluded | no linked fixing issue |
| middle | [#200967](https://github.com/llvm/llvm-project/pull/200967) | — | excluded | no linked fixing issue |
| middle | [#200958](https://github.com/llvm/llvm-project/pull/200958) | — | excluded | no linked fixing issue |
| middle | [#200956](https://github.com/llvm/llvm-project/pull/200956) | — | excluded | no linked fixing issue |
| middle | [#200947](https://github.com/llvm/llvm-project/pull/200947) | — | excluded | no linked fixing issue |
| middle | [#200941](https://github.com/llvm/llvm-project/pull/200941) | — | excluded | no linked fixing issue |
| middle | [#200925](https://github.com/llvm/llvm-project/pull/200925) | — | excluded | no linked fixing issue |
| middle | [#200920](https://github.com/llvm/llvm-project/pull/200920) | — | excluded | no linked fixing issue |
| middle | [#200892](https://github.com/llvm/llvm-project/pull/200892) | — | excluded | no linked fixing issue |
| middle | [#200890](https://github.com/llvm/llvm-project/pull/200890) | — | excluded | no linked fixing issue |
| middle | [#200883](https://github.com/llvm/llvm-project/pull/200883) | — | excluded | no linked fixing issue |
| middle | [#200862](https://github.com/llvm/llvm-project/pull/200862) | — | excluded | no linked fixing issue |
| middle | [#200860](https://github.com/llvm/llvm-project/pull/200860) | #200811 | ready_for_reproduction | drafts/middle/200811.json |
| middle | [#200846](https://github.com/llvm/llvm-project/pull/200846) | — | excluded | no linked fixing issue |
| middle | [#200845](https://github.com/llvm/llvm-project/pull/200845) | — | excluded | no linked fixing issue |
| middle | [#200838](https://github.com/llvm/llvm-project/pull/200838) | — | excluded | no linked fixing issue |
| middle | [#200836](https://github.com/llvm/llvm-project/pull/200836) | #200519 | ready_for_reproduction | drafts/middle/200519.json |
| middle | [#200833](https://github.com/llvm/llvm-project/pull/200833) | — | excluded | no linked fixing issue |
| middle | [#200828](https://github.com/llvm/llvm-project/pull/200828) | #200796 | ready_for_reproduction | drafts/middle/200796.json |
| middle | [#200827](https://github.com/llvm/llvm-project/pull/200827) | — | excluded | no linked fixing issue |
| middle | [#200813](https://github.com/llvm/llvm-project/pull/200813) | — | excluded | no linked fixing issue |
| middle | [#200809](https://github.com/llvm/llvm-project/pull/200809) | — | excluded | no linked fixing issue |
| middle | [#200806](https://github.com/llvm/llvm-project/pull/200806) | — | excluded | no linked fixing issue |
| middle | [#200783](https://github.com/llvm/llvm-project/pull/200783) | — | excluded | no linked fixing issue |
| middle | [#200781](https://github.com/llvm/llvm-project/pull/200781) | #200766 | ready_for_reproduction | drafts/middle/200766.json |
| middle | [#200780](https://github.com/llvm/llvm-project/pull/200780) | — | excluded | no linked fixing issue |
| middle | [#200778](https://github.com/llvm/llvm-project/pull/200778) | — | excluded | no linked fixing issue |
| middle | [#200775](https://github.com/llvm/llvm-project/pull/200775) | — | excluded | no linked fixing issue |
| middle | [#200772](https://github.com/llvm/llvm-project/pull/200772) | — | excluded | no linked fixing issue |
| middle | [#200735](https://github.com/llvm/llvm-project/pull/200735) | — | excluded | no linked fixing issue |
| middle | [#200709](https://github.com/llvm/llvm-project/pull/200709) | — | excluded | no linked fixing issue |
| middle | [#200692](https://github.com/llvm/llvm-project/pull/200692) | — | excluded | no linked fixing issue |
| middle | [#200686](https://github.com/llvm/llvm-project/pull/200686) | — | excluded | no linked fixing issue |
| middle | [#200669](https://github.com/llvm/llvm-project/pull/200669) | #200538 | ready_for_reproduction | drafts/middle/200538.json |
| middle | [#200664](https://github.com/llvm/llvm-project/pull/200664) | — | excluded | no linked fixing issue |
| middle | [#200658](https://github.com/llvm/llvm-project/pull/200658) | — | excluded | no linked fixing issue |
| middle | [#200649](https://github.com/llvm/llvm-project/pull/200649) | — | excluded | no linked fixing issue |
| middle | [#200624](https://github.com/llvm/llvm-project/pull/200624) | — | excluded | no linked fixing issue |
| middle | [#200620](https://github.com/llvm/llvm-project/pull/200620) | — | excluded | no linked fixing issue |
| middle | [#200606](https://github.com/llvm/llvm-project/pull/200606) | #200330 | excluded | no target-family production source change |
| middle | [#200595](https://github.com/llvm/llvm-project/pull/200595) | — | excluded | no linked fixing issue |
| middle | [#200587](https://github.com/llvm/llvm-project/pull/200587) | — | excluded | no linked fixing issue |
| middle | [#200583](https://github.com/llvm/llvm-project/pull/200583) | — | excluded | no linked fixing issue |
| middle | [#200570](https://github.com/llvm/llvm-project/pull/200570) | #172857 | excluded | no changed lit test; more than 1500 changed lines |
| middle | [#200564](https://github.com/llvm/llvm-project/pull/200564) | — | excluded | no linked fixing issue |
| middle | [#200552](https://github.com/llvm/llvm-project/pull/200552) | — | excluded | no linked fixing issue |
| middle | [#200551](https://github.com/llvm/llvm-project/pull/200551) | — | excluded | no linked fixing issue |
| middle | [#200550](https://github.com/llvm/llvm-project/pull/200550) | — | excluded | no linked fixing issue |
| middle | [#200540](https://github.com/llvm/llvm-project/pull/200540) | — | excluded | no linked fixing issue |
| middle | [#200536](https://github.com/llvm/llvm-project/pull/200536) | — | excluded | no linked fixing issue |
| middle | [#200535](https://github.com/llvm/llvm-project/pull/200535) | — | excluded | no linked fixing issue |
| middle | [#200532](https://github.com/llvm/llvm-project/pull/200532) | — | excluded | no linked fixing issue |
| middle | [#200523](https://github.com/llvm/llvm-project/pull/200523) | — | excluded | no linked fixing issue |
| middle | [#200507](https://github.com/llvm/llvm-project/pull/200507) | — | excluded | no linked fixing issue |
| middle | [#200496](https://github.com/llvm/llvm-project/pull/200496) | — | excluded | no linked fixing issue |
| middle | [#200493](https://github.com/llvm/llvm-project/pull/200493) | — | excluded | no linked fixing issue |
| middle | [#200492](https://github.com/llvm/llvm-project/pull/200492) | — | excluded | no linked fixing issue |
| middle | [#200487](https://github.com/llvm/llvm-project/pull/200487) | — | excluded | no linked fixing issue |
| middle | [#200471](https://github.com/llvm/llvm-project/pull/200471) | — | excluded | no linked fixing issue |
| middle | [#200465](https://github.com/llvm/llvm-project/pull/200465) | — | excluded | no linked fixing issue |
| middle | [#200457](https://github.com/llvm/llvm-project/pull/200457) | — | excluded | no linked fixing issue |
| middle | [#200445](https://github.com/llvm/llvm-project/pull/200445) | — | excluded | no linked fixing issue |
| middle | [#200444](https://github.com/llvm/llvm-project/pull/200444) | — | excluded | no linked fixing issue |
| middle | [#200442](https://github.com/llvm/llvm-project/pull/200442) | #199418 | ready_for_reproduction | drafts/middle/199418.json |
| middle | [#200437](https://github.com/llvm/llvm-project/pull/200437) | — | excluded | no linked fixing issue |
| middle | [#200434](https://github.com/llvm/llvm-project/pull/200434) | — | excluded | no linked fixing issue |
| middle | [#200430](https://github.com/llvm/llvm-project/pull/200430) | — | excluded | no linked fixing issue |
| middle | [#200421](https://github.com/llvm/llvm-project/pull/200421) | — | excluded | no linked fixing issue |
| middle | [#200419](https://github.com/llvm/llvm-project/pull/200419) | — | excluded | no linked fixing issue |
| middle | [#200390](https://github.com/llvm/llvm-project/pull/200390) | — | excluded | no linked fixing issue |
| middle | [#200376](https://github.com/llvm/llvm-project/pull/200376) | — | excluded | no linked fixing issue |
| middle | [#200370](https://github.com/llvm/llvm-project/pull/200370) | — | excluded | no linked fixing issue |
| middle | [#200346](https://github.com/llvm/llvm-project/pull/200346) | — | excluded | no linked fixing issue |
| middle | [#200344](https://github.com/llvm/llvm-project/pull/200344) | — | excluded | no linked fixing issue |
| middle | [#200327](https://github.com/llvm/llvm-project/pull/200327) | — | excluded | no linked fixing issue |
| middle | [#200324](https://github.com/llvm/llvm-project/pull/200324) | — | excluded | no linked fixing issue |
| middle | [#200323](https://github.com/llvm/llvm-project/pull/200323) | — | excluded | no linked fixing issue |
| middle | [#200321](https://github.com/llvm/llvm-project/pull/200321) | #199896 | ready_for_reproduction | drafts/middle/199896.json |
| middle | [#200299](https://github.com/llvm/llvm-project/pull/200299) | #199715 | ready_for_reproduction | drafts/middle/199715.json |
| middle | [#200298](https://github.com/llvm/llvm-project/pull/200298) | — | excluded | no linked fixing issue |
| middle | [#200292](https://github.com/llvm/llvm-project/pull/200292) | — | excluded | no linked fixing issue |
| middle | [#200291](https://github.com/llvm/llvm-project/pull/200291) | #189054 | excluded | no target-family production source change |
| middle | [#200289](https://github.com/llvm/llvm-project/pull/200289) | — | excluded | no linked fixing issue |
| middle | [#200274](https://github.com/llvm/llvm-project/pull/200274) | #43353 | ready_for_reproduction | drafts/middle/43353-c4c30cebec28.json |
| middle | [#200265](https://github.com/llvm/llvm-project/pull/200265) | #200199 | excluded | no target-family production source change |
| middle | [#200264](https://github.com/llvm/llvm-project/pull/200264) | — | excluded | no linked fixing issue |
| middle | [#200263](https://github.com/llvm/llvm-project/pull/200263) | — | excluded | no linked fixing issue |
| middle | [#200261](https://github.com/llvm/llvm-project/pull/200261) | — | excluded | no linked fixing issue |
| middle | [#200256](https://github.com/llvm/llvm-project/pull/200256) | — | excluded | no linked fixing issue |
| middle | [#200255](https://github.com/llvm/llvm-project/pull/200255) | — | excluded | no linked fixing issue |
| middle | [#200249](https://github.com/llvm/llvm-project/pull/200249) | — | excluded | no linked fixing issue |
| middle | [#200244](https://github.com/llvm/llvm-project/pull/200244) | — | excluded | no linked fixing issue |
| middle | [#200229](https://github.com/llvm/llvm-project/pull/200229) | — | excluded | no linked fixing issue |
| middle | [#200203](https://github.com/llvm/llvm-project/pull/200203) | — | excluded | no linked fixing issue |
| middle | [#200194](https://github.com/llvm/llvm-project/pull/200194) | — | excluded | no linked fixing issue |
| middle | [#200191](https://github.com/llvm/llvm-project/pull/200191) | — | excluded | no linked fixing issue |
| middle | [#200186](https://github.com/llvm/llvm-project/pull/200186) | — | excluded | no linked fixing issue |
| middle | [#200179](https://github.com/llvm/llvm-project/pull/200179) | — | excluded | no linked fixing issue |
| middle | [#200174](https://github.com/llvm/llvm-project/pull/200174) | — | excluded | no linked fixing issue |
| middle | [#200172](https://github.com/llvm/llvm-project/pull/200172) | — | excluded | no linked fixing issue |
| middle | [#200171](https://github.com/llvm/llvm-project/pull/200171) | — | excluded | no linked fixing issue |
| middle | [#200164](https://github.com/llvm/llvm-project/pull/200164) | — | excluded | no linked fixing issue |
| middle | [#200149](https://github.com/llvm/llvm-project/pull/200149) | — | excluded | no linked fixing issue |
| middle | [#200135](https://github.com/llvm/llvm-project/pull/200135) | — | excluded | no linked fixing issue |
| middle | [#200116](https://github.com/llvm/llvm-project/pull/200116) | — | excluded | no linked fixing issue |
| middle | [#200100](https://github.com/llvm/llvm-project/pull/200100) | — | excluded | no linked fixing issue |
| middle | [#200049](https://github.com/llvm/llvm-project/pull/200049) | — | excluded | no linked fixing issue |
| middle | [#200043](https://github.com/llvm/llvm-project/pull/200043) | — | excluded | no linked fixing issue |
| middle | [#200040](https://github.com/llvm/llvm-project/pull/200040) | — | excluded | no linked fixing issue |
| middle | [#200025](https://github.com/llvm/llvm-project/pull/200025) | — | excluded | no linked fixing issue |
| middle | [#200023](https://github.com/llvm/llvm-project/pull/200023) | — | excluded | no linked fixing issue |
| middle | [#200019](https://github.com/llvm/llvm-project/pull/200019) | — | excluded | no linked fixing issue |
| middle | [#199994](https://github.com/llvm/llvm-project/pull/199994) | — | excluded | no linked fixing issue |
| middle | [#199962](https://github.com/llvm/llvm-project/pull/199962) | #199548 | ready_for_reproduction | drafts/middle/199548.json |
| middle | [#199954](https://github.com/llvm/llvm-project/pull/199954) | — | excluded | no linked fixing issue |
| middle | [#199920](https://github.com/llvm/llvm-project/pull/199920) | #199506 | ready_for_reproduction | drafts/middle/199506.json |
| middle | [#199919](https://github.com/llvm/llvm-project/pull/199919) | — | excluded | no linked fixing issue |
| middle | [#199908](https://github.com/llvm/llvm-project/pull/199908) | — | excluded | no linked fixing issue |
| middle | [#199897](https://github.com/llvm/llvm-project/pull/199897) | — | excluded | no linked fixing issue |
| middle | [#199890](https://github.com/llvm/llvm-project/pull/199890) | — | excluded | no linked fixing issue |
| middle | [#199822](https://github.com/llvm/llvm-project/pull/199822) | — | excluded | no linked fixing issue |
| middle | [#199804](https://github.com/llvm/llvm-project/pull/199804) | — | excluded | no linked fixing issue |
| middle | [#199794](https://github.com/llvm/llvm-project/pull/199794) | — | excluded | no linked fixing issue |
| middle | [#199762](https://github.com/llvm/llvm-project/pull/199762) | — | excluded | no linked fixing issue |
| middle | [#199757](https://github.com/llvm/llvm-project/pull/199757) | — | excluded | no linked fixing issue |
| middle | [#199749](https://github.com/llvm/llvm-project/pull/199749) | — | excluded | no linked fixing issue |
| middle | [#199722](https://github.com/llvm/llvm-project/pull/199722) | — | excluded | no linked fixing issue |
| middle | [#199718](https://github.com/llvm/llvm-project/pull/199718) | — | excluded | no linked fixing issue |
| middle | [#199665](https://github.com/llvm/llvm-project/pull/199665) | #194000 | ready_for_reproduction | drafts/middle/194000-6fd4b82f8985.json |
| middle | [#199664](https://github.com/llvm/llvm-project/pull/199664) | — | excluded | no linked fixing issue |
| middle | [#199651](https://github.com/llvm/llvm-project/pull/199651) | — | excluded | no linked fixing issue |
| middle | [#199647](https://github.com/llvm/llvm-project/pull/199647) | #199509 | ready_for_reproduction | drafts/middle/199509.json |
| middle | [#199643](https://github.com/llvm/llvm-project/pull/199643) | — | excluded | no linked fixing issue |
| middle | [#199621](https://github.com/llvm/llvm-project/pull/199621) | — | excluded | no linked fixing issue |
| middle | [#199615](https://github.com/llvm/llvm-project/pull/199615) | — | excluded | no linked fixing issue |
| middle | [#199572](https://github.com/llvm/llvm-project/pull/199572) | — | excluded | no linked fixing issue |
| middle | [#199551](https://github.com/llvm/llvm-project/pull/199551) | — | excluded | no linked fixing issue |
| middle | [#199520](https://github.com/llvm/llvm-project/pull/199520) | — | excluded | no linked fixing issue |
| middle | [#199514](https://github.com/llvm/llvm-project/pull/199514) | — | excluded | no linked fixing issue |
| middle | [#199510](https://github.com/llvm/llvm-project/pull/199510) | — | excluded | no linked fixing issue |
| middle | [#199440](https://github.com/llvm/llvm-project/pull/199440) | — | excluded | no linked fixing issue |
| middle | [#199410](https://github.com/llvm/llvm-project/pull/199410) | — | excluded | no linked fixing issue |
| middle | [#199379](https://github.com/llvm/llvm-project/pull/199379) | — | excluded | no linked fixing issue |
| middle | [#199359](https://github.com/llvm/llvm-project/pull/199359) | — | excluded | no linked fixing issue |
| middle | [#199356](https://github.com/llvm/llvm-project/pull/199356) | — | excluded | no linked fixing issue |
| middle | [#199352](https://github.com/llvm/llvm-project/pull/199352) | — | excluded | no linked fixing issue |
| middle | [#199346](https://github.com/llvm/llvm-project/pull/199346) | — | excluded | no linked fixing issue |
| middle | [#199329](https://github.com/llvm/llvm-project/pull/199329) | — | excluded | no linked fixing issue |
| middle | [#199304](https://github.com/llvm/llvm-project/pull/199304) | — | excluded | no linked fixing issue |
| middle | [#199293](https://github.com/llvm/llvm-project/pull/199293) | — | excluded | no linked fixing issue |
| middle | [#199274](https://github.com/llvm/llvm-project/pull/199274) | — | excluded | no linked fixing issue |
| middle | [#199251](https://github.com/llvm/llvm-project/pull/199251) | — | excluded | no linked fixing issue |
| middle | [#199217](https://github.com/llvm/llvm-project/pull/199217) | — | excluded | no linked fixing issue |
| middle | [#199174](https://github.com/llvm/llvm-project/pull/199174) | — | excluded | no linked fixing issue |
| middle | [#199155](https://github.com/llvm/llvm-project/pull/199155) | #186471 | ready_for_reproduction | drafts/middle/186471.json |
| middle | [#199057](https://github.com/llvm/llvm-project/pull/199057) | — | excluded | no linked fixing issue |
| middle | [#199019](https://github.com/llvm/llvm-project/pull/199019) | — | excluded | no linked fixing issue |
| middle | [#199004](https://github.com/llvm/llvm-project/pull/199004) | — | excluded | no linked fixing issue |
| middle | [#199002](https://github.com/llvm/llvm-project/pull/199002) | #180180 | ready_for_reproduction | drafts/middle/180180.json |
| middle | [#198954](https://github.com/llvm/llvm-project/pull/198954) | — | excluded | no linked fixing issue |
| middle | [#198943](https://github.com/llvm/llvm-project/pull/198943) | — | excluded | more than 30 changed files |
| middle | [#198843](https://github.com/llvm/llvm-project/pull/198843) | — | excluded | no linked fixing issue |
| middle | [#198765](https://github.com/llvm/llvm-project/pull/198765) | — | excluded | no linked fixing issue |
| middle | [#198470](https://github.com/llvm/llvm-project/pull/198470) | — | excluded | no linked fixing issue |
| middle | [#198445](https://github.com/llvm/llvm-project/pull/198445) | — | excluded | no linked fixing issue |
| middle | [#198404](https://github.com/llvm/llvm-project/pull/198404) | — | excluded | no linked fixing issue |
| middle | [#198366](https://github.com/llvm/llvm-project/pull/198366) | — | excluded | no linked fixing issue |
| middle | [#198317](https://github.com/llvm/llvm-project/pull/198317) | — | excluded | no linked fixing issue |
| middle | [#198291](https://github.com/llvm/llvm-project/pull/198291) | — | excluded | no linked fixing issue |
| middle | [#198252](https://github.com/llvm/llvm-project/pull/198252) | — | excluded | no linked fixing issue |
| middle | [#198226](https://github.com/llvm/llvm-project/pull/198226) | — | excluded | no linked fixing issue |
| middle | [#198224](https://github.com/llvm/llvm-project/pull/198224) | — | excluded | no linked fixing issue |
| middle | [#198131](https://github.com/llvm/llvm-project/pull/198131) | — | excluded | no linked fixing issue |
| middle | [#198037](https://github.com/llvm/llvm-project/pull/198037) | — | excluded | no linked fixing issue |
| middle | [#197875](https://github.com/llvm/llvm-project/pull/197875) | — | excluded | no linked fixing issue |
| middle | [#197665](https://github.com/llvm/llvm-project/pull/197665) | #196233 | ready_for_reproduction | drafts/middle/196233.json |
| middle | [#197643](https://github.com/llvm/llvm-project/pull/197643) | — | excluded | no linked fixing issue |
| middle | [#197607](https://github.com/llvm/llvm-project/pull/197607) | — | excluded | no linked fixing issue |
| middle | [#197478](https://github.com/llvm/llvm-project/pull/197478) | — | excluded | no linked fixing issue |
| middle | [#197292](https://github.com/llvm/llvm-project/pull/197292) | — | excluded | no linked fixing issue |
| middle | [#197276](https://github.com/llvm/llvm-project/pull/197276) | — | excluded | no linked fixing issue |
| middle | [#197246](https://github.com/llvm/llvm-project/pull/197246) | — | excluded | no linked fixing issue |
| middle | [#197126](https://github.com/llvm/llvm-project/pull/197126) | — | excluded | no linked fixing issue |
| middle | [#197007](https://github.com/llvm/llvm-project/pull/197007) | — | excluded | no linked fixing issue |
| middle | [#196998](https://github.com/llvm/llvm-project/pull/196998) | — | excluded | no linked fixing issue |
| middle | [#196915](https://github.com/llvm/llvm-project/pull/196915) | — | excluded | no linked fixing issue |
| middle | [#196887](https://github.com/llvm/llvm-project/pull/196887) | — | excluded | no linked fixing issue |
| middle | [#196872](https://github.com/llvm/llvm-project/pull/196872) | — | excluded | no linked fixing issue |
| middle | [#196632](https://github.com/llvm/llvm-project/pull/196632) | — | excluded | no linked fixing issue |
| middle | [#196545](https://github.com/llvm/llvm-project/pull/196545) | — | excluded | no linked fixing issue |
| middle | [#196266](https://github.com/llvm/llvm-project/pull/196266) | — | excluded | no linked fixing issue |
| middle | [#196125](https://github.com/llvm/llvm-project/pull/196125) | — | excluded | no linked fixing issue |
| middle | [#195964](https://github.com/llvm/llvm-project/pull/195964) | — | excluded | no linked fixing issue |
| middle | [#195937](https://github.com/llvm/llvm-project/pull/195937) | #194697 | excluded | no target-family production source change |
| middle | [#195895](https://github.com/llvm/llvm-project/pull/195895) | #191238 | ready_for_reproduction | drafts/middle/191238.json |
| middle | [#195830](https://github.com/llvm/llvm-project/pull/195830) | — | excluded | no linked fixing issue |
| middle | [#195742](https://github.com/llvm/llvm-project/pull/195742) | #99122 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#195658](https://github.com/llvm/llvm-project/pull/195658) | — | excluded | no linked fixing issue |
| middle | [#195650](https://github.com/llvm/llvm-project/pull/195650) | — | excluded | no linked fixing issue |
| middle | [#195519](https://github.com/llvm/llvm-project/pull/195519) | — | excluded | no linked fixing issue |
| middle | [#195512](https://github.com/llvm/llvm-project/pull/195512) | #195088 | ready_for_reproduction | drafts/middle/195088.json |
| middle | [#195330](https://github.com/llvm/llvm-project/pull/195330) | — | excluded | no linked fixing issue |
| middle | [#195301](https://github.com/llvm/llvm-project/pull/195301) | — | excluded | no linked fixing issue |
| middle | [#194951](https://github.com/llvm/llvm-project/pull/194951) | — | excluded | no linked fixing issue |
| middle | [#194898](https://github.com/llvm/llvm-project/pull/194898) | — | excluded | no linked fixing issue |
| middle | [#194729](https://github.com/llvm/llvm-project/pull/194729) | — | excluded | no linked fixing issue |
| middle | [#194632](https://github.com/llvm/llvm-project/pull/194632) | — | excluded | no linked fixing issue |
| middle | [#194441](https://github.com/llvm/llvm-project/pull/194441) | — | excluded | no linked fixing issue |
| middle | [#194383](https://github.com/llvm/llvm-project/pull/194383) | #194185 | ready_for_reproduction | drafts/middle/194185.json |
| middle | [#193989](https://github.com/llvm/llvm-project/pull/193989) | — | excluded | no linked fixing issue |
| middle | [#193768](https://github.com/llvm/llvm-project/pull/193768) | — | excluded | no linked fixing issue |
| middle | [#193543](https://github.com/llvm/llvm-project/pull/193543) | — | excluded | no linked fixing issue |
| middle | [#193069](https://github.com/llvm/llvm-project/pull/193069) | — | excluded | no linked fixing issue |
| middle | [#192876](https://github.com/llvm/llvm-project/pull/192876) | — | excluded | no linked fixing issue |
| middle | [#192781](https://github.com/llvm/llvm-project/pull/192781) | — | excluded | no linked fixing issue |
| middle | [#192440](https://github.com/llvm/llvm-project/pull/192440) | — | excluded | no linked fixing issue |
| middle | [#192121](https://github.com/llvm/llvm-project/pull/192121) | — | excluded | no linked fixing issue |
| middle | [#189987](https://github.com/llvm/llvm-project/pull/189987) | — | excluded | no linked fixing issue |
| middle | [#189017](https://github.com/llvm/llvm-project/pull/189017) | — | excluded | no linked fixing issue |
| middle | [#188567](https://github.com/llvm/llvm-project/pull/188567) | #99177 | excluded | no changed lit test |
| middle | [#188147](https://github.com/llvm/llvm-project/pull/188147) | #167733 | ready_for_reproduction | drafts/middle/167733.json |
| middle | [#187046](https://github.com/llvm/llvm-project/pull/187046) | — | excluded | no linked fixing issue |
| middle | [#186807](https://github.com/llvm/llvm-project/pull/186807) | — | excluded | no linked fixing issue |
| middle | [#185929](https://github.com/llvm/llvm-project/pull/185929) | — | excluded | no linked fixing issue |
| middle | [#184258](https://github.com/llvm/llvm-project/pull/184258) | — | excluded | no linked fixing issue |
| middle | [#184065](https://github.com/llvm/llvm-project/pull/184065) | — | excluded | no linked fixing issue |
| middle | [#182593](https://github.com/llvm/llvm-project/pull/182593) | — | excluded | no linked fixing issue |
| middle | [#182473](https://github.com/llvm/llvm-project/pull/182473) | — | excluded | no linked fixing issue |
| middle | [#181612](https://github.com/llvm/llvm-project/pull/181612) | — | excluded | no linked fixing issue |
| middle | [#178454](https://github.com/llvm/llvm-project/pull/178454) | — | excluded | no linked fixing issue |
| middle | [#177665](https://github.com/llvm/llvm-project/pull/177665) | — | excluded | no linked fixing issue |
| middle | [#175864](https://github.com/llvm/llvm-project/pull/175864) | #147390 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#169317](https://github.com/llvm/llvm-project/pull/169317) | — | excluded | no linked fixing issue |
| middle | [#165159](https://github.com/llvm/llvm-project/pull/165159) | — | excluded | no linked fixing issue |
| middle | [#160922](https://github.com/llvm/llvm-project/pull/160922) | — | excluded | no linked fixing issue |
| middle | [#156864](https://github.com/llvm/llvm-project/pull/156864) | — | excluded | no linked fixing issue |
| middle | [#152859](https://github.com/llvm/llvm-project/pull/152859) | — | excluded | no linked fixing issue |
| middle | [#149261](https://github.com/llvm/llvm-project/pull/149261) | — | excluded | no linked fixing issue |
| middle | [#140623](https://github.com/llvm/llvm-project/pull/140623) | — | excluded | no linked fixing issue |
| middle | [#134241](https://github.com/llvm/llvm-project/pull/134241) | — | excluded | no linked fixing issue |
| middle | [#208936](https://github.com/llvm/llvm-project/pull/208936) | — | excluded | no linked fixing issue |
| middle | [#208837](https://github.com/llvm/llvm-project/pull/208837) | — | excluded | no linked fixing issue |
| middle | [#208836](https://github.com/llvm/llvm-project/pull/208836) | — | excluded | no linked fixing issue |
| middle | [#208835](https://github.com/llvm/llvm-project/pull/208835) | — | excluded | no linked fixing issue |
| middle | [#208834](https://github.com/llvm/llvm-project/pull/208834) | — | excluded | no linked fixing issue |
| middle | [#208817](https://github.com/llvm/llvm-project/pull/208817) | #191471 | excluded | no changed lit test |
| middle | [#208812](https://github.com/llvm/llvm-project/pull/208812) | — | excluded | no linked fixing issue |
| middle | [#208811](https://github.com/llvm/llvm-project/pull/208811) | — | excluded | no linked fixing issue |
| middle | [#208810](https://github.com/llvm/llvm-project/pull/208810) | — | excluded | no linked fixing issue |
| middle | [#208809](https://github.com/llvm/llvm-project/pull/208809) | — | excluded | no linked fixing issue |
| middle | [#208784](https://github.com/llvm/llvm-project/pull/208784) | — | excluded | no linked fixing issue |
| middle | [#208774](https://github.com/llvm/llvm-project/pull/208774) | — | excluded | no linked fixing issue |
| middle | [#208668](https://github.com/llvm/llvm-project/pull/208668) | — | excluded | no linked fixing issue |
| middle | [#208638](https://github.com/llvm/llvm-project/pull/208638) | — | excluded | no linked fixing issue |
| middle | [#208619](https://github.com/llvm/llvm-project/pull/208619) | — | excluded | no linked fixing issue |
| middle | [#208602](https://github.com/llvm/llvm-project/pull/208602) | — | excluded | no linked fixing issue |
| middle | [#208550](https://github.com/llvm/llvm-project/pull/208550) | — | excluded | no linked fixing issue |
| middle | [#208536](https://github.com/llvm/llvm-project/pull/208536) | — | excluded | no linked fixing issue |
| middle | [#208535](https://github.com/llvm/llvm-project/pull/208535) | — | excluded | no linked fixing issue |
| middle | [#208532](https://github.com/llvm/llvm-project/pull/208532) | #207571 | ready_for_reproduction | drafts/middle/207571.json |
| middle | [#208518](https://github.com/llvm/llvm-project/pull/208518) | #206007 | ready_for_reproduction | drafts/middle/206007.json |
| middle | [#208505](https://github.com/llvm/llvm-project/pull/208505) | — | excluded | no linked fixing issue |
| middle | [#208504](https://github.com/llvm/llvm-project/pull/208504) | — | excluded | no linked fixing issue |
| middle | [#208494](https://github.com/llvm/llvm-project/pull/208494) | — | excluded | no linked fixing issue |
| middle | [#208407](https://github.com/llvm/llvm-project/pull/208407) | — | excluded | no linked fixing issue |
| middle | [#208404](https://github.com/llvm/llvm-project/pull/208404) | — | excluded | no linked fixing issue |
| middle | [#208389](https://github.com/llvm/llvm-project/pull/208389) | #208381 | excluded | no changed lit test |
| middle | [#208349](https://github.com/llvm/llvm-project/pull/208349) | — | excluded | no linked fixing issue |
| middle | [#208329](https://github.com/llvm/llvm-project/pull/208329) | — | excluded | no linked fixing issue |
| middle | [#208328](https://github.com/llvm/llvm-project/pull/208328) | — | excluded | no linked fixing issue |
| middle | [#208317](https://github.com/llvm/llvm-project/pull/208317) | — | excluded | no linked fixing issue |
| middle | [#208316](https://github.com/llvm/llvm-project/pull/208316) | — | excluded | no linked fixing issue |
| middle | [#208314](https://github.com/llvm/llvm-project/pull/208314) | — | excluded | no linked fixing issue |
| middle | [#208306](https://github.com/llvm/llvm-project/pull/208306) | — | excluded | no linked fixing issue |
| middle | [#208295](https://github.com/llvm/llvm-project/pull/208295) | #208192 | ready_for_reproduction | drafts/middle/208192.json |
| middle | [#208278](https://github.com/llvm/llvm-project/pull/208278) | #199191 | excluded | no changed lit test |
| middle | [#208255](https://github.com/llvm/llvm-project/pull/208255) | — | excluded | no linked fixing issue |
| middle | [#208252](https://github.com/llvm/llvm-project/pull/208252) | — | excluded | no linked fixing issue |
| middle | [#208190](https://github.com/llvm/llvm-project/pull/208190) | — | excluded | no linked fixing issue |
| middle | [#208186](https://github.com/llvm/llvm-project/pull/208186) | — | excluded | no linked fixing issue |
| middle | [#208171](https://github.com/llvm/llvm-project/pull/208171) | — | excluded | no linked fixing issue |
| middle | [#208168](https://github.com/llvm/llvm-project/pull/208168) | — | excluded | no linked fixing issue |
| middle | [#208167](https://github.com/llvm/llvm-project/pull/208167) | — | excluded | no linked fixing issue |
| middle | [#208147](https://github.com/llvm/llvm-project/pull/208147) | — | excluded | no linked fixing issue |
| middle | [#208123](https://github.com/llvm/llvm-project/pull/208123) | — | excluded | no linked fixing issue |
| middle | [#208118](https://github.com/llvm/llvm-project/pull/208118) | — | excluded | no linked fixing issue |
| middle | [#208114](https://github.com/llvm/llvm-project/pull/208114) | — | excluded | no linked fixing issue |
| middle | [#208079](https://github.com/llvm/llvm-project/pull/208079) | — | excluded | no linked fixing issue |
| middle | [#208075](https://github.com/llvm/llvm-project/pull/208075) | — | excluded | no linked fixing issue |
| middle | [#208068](https://github.com/llvm/llvm-project/pull/208068) | — | excluded | no linked fixing issue |
| middle | [#208057](https://github.com/llvm/llvm-project/pull/208057) | — | excluded | no linked fixing issue |
| middle | [#208048](https://github.com/llvm/llvm-project/pull/208048) | — | excluded | no linked fixing issue |
| middle | [#208028](https://github.com/llvm/llvm-project/pull/208028) | #207990 | ready_for_reproduction | drafts/middle/207990.json |
| middle | [#208027](https://github.com/llvm/llvm-project/pull/208027) | — | excluded | no linked fixing issue |
| middle | [#208022](https://github.com/llvm/llvm-project/pull/208022) | — | excluded | no linked fixing issue |
| middle | [#208020](https://github.com/llvm/llvm-project/pull/208020) | — | excluded | no linked fixing issue |
| middle | [#208013](https://github.com/llvm/llvm-project/pull/208013) | — | excluded | no linked fixing issue |
| middle | [#208004](https://github.com/llvm/llvm-project/pull/208004) | — | excluded | no linked fixing issue |
| middle | [#208002](https://github.com/llvm/llvm-project/pull/208002) | — | excluded | no linked fixing issue |
| middle | [#207978](https://github.com/llvm/llvm-project/pull/207978) | — | excluded | no linked fixing issue |
| middle | [#207927](https://github.com/llvm/llvm-project/pull/207927) | — | excluded | no linked fixing issue |
| middle | [#207864](https://github.com/llvm/llvm-project/pull/207864) | — | excluded | no linked fixing issue |
| middle | [#207841](https://github.com/llvm/llvm-project/pull/207841) | — | excluded | no linked fixing issue |
| middle | [#207838](https://github.com/llvm/llvm-project/pull/207838) | — | excluded | no linked fixing issue |
| middle | [#207836](https://github.com/llvm/llvm-project/pull/207836) | — | excluded | no linked fixing issue |
| middle | [#207833](https://github.com/llvm/llvm-project/pull/207833) | — | excluded | no linked fixing issue |
| middle | [#207813](https://github.com/llvm/llvm-project/pull/207813) | — | excluded | no linked fixing issue |
| middle | [#207792](https://github.com/llvm/llvm-project/pull/207792) | — | excluded | no linked fixing issue |
| middle | [#207791](https://github.com/llvm/llvm-project/pull/207791) | #206007 | ready_for_reproduction | drafts/middle/206007-e64a71f09b01.json |
| middle | [#207784](https://github.com/llvm/llvm-project/pull/207784) | — | excluded | no linked fixing issue |
| middle | [#207759](https://github.com/llvm/llvm-project/pull/207759) | — | excluded | no linked fixing issue |
| middle | [#207750](https://github.com/llvm/llvm-project/pull/207750) | — | excluded | no linked fixing issue |
| middle | [#207729](https://github.com/llvm/llvm-project/pull/207729) | #196935 | ready_for_reproduction | drafts/middle/196935.json |
| middle | [#207723](https://github.com/llvm/llvm-project/pull/207723) | — | excluded | no linked fixing issue |
| middle | [#207720](https://github.com/llvm/llvm-project/pull/207720) | — | excluded | no linked fixing issue |
| middle | [#207711](https://github.com/llvm/llvm-project/pull/207711) | #207619 | ready_for_reproduction | drafts/middle/207619.json |
| middle | [#207702](https://github.com/llvm/llvm-project/pull/207702) | — | excluded | no linked fixing issue |
| middle | [#207700](https://github.com/llvm/llvm-project/pull/207700) | — | excluded | no linked fixing issue |
| middle | [#207698](https://github.com/llvm/llvm-project/pull/207698) | — | excluded | no linked fixing issue |
| middle | [#207677](https://github.com/llvm/llvm-project/pull/207677) | — | excluded | more than 30 changed files |
| middle | [#207673](https://github.com/llvm/llvm-project/pull/207673) | — | excluded | no linked fixing issue |
| middle | [#207653](https://github.com/llvm/llvm-project/pull/207653) | — | excluded | no linked fixing issue |
| middle | [#207650](https://github.com/llvm/llvm-project/pull/207650) | — | excluded | no linked fixing issue |
| middle | [#207622](https://github.com/llvm/llvm-project/pull/207622) | — | excluded | no linked fixing issue |
| middle | [#207593](https://github.com/llvm/llvm-project/pull/207593) | — | excluded | no linked fixing issue |
| middle | [#207589](https://github.com/llvm/llvm-project/pull/207589) | — | excluded | no linked fixing issue |
| middle | [#207573](https://github.com/llvm/llvm-project/pull/207573) | — | excluded | no linked fixing issue |
| middle | [#207564](https://github.com/llvm/llvm-project/pull/207564) | #165306 | ready_for_reproduction | drafts/middle/165306.json |
| middle | [#207563](https://github.com/llvm/llvm-project/pull/207563) | — | excluded | no linked fixing issue |
| middle | [#207550](https://github.com/llvm/llvm-project/pull/207550) | — | excluded | no linked fixing issue |
| middle | [#207548](https://github.com/llvm/llvm-project/pull/207548) | — | excluded | no linked fixing issue |
| middle | [#207545](https://github.com/llvm/llvm-project/pull/207545) | — | excluded | no linked fixing issue |
| middle | [#207544](https://github.com/llvm/llvm-project/pull/207544) | — | excluded | no linked fixing issue |
| middle | [#207541](https://github.com/llvm/llvm-project/pull/207541) | — | excluded | no linked fixing issue |
| middle | [#207539](https://github.com/llvm/llvm-project/pull/207539) | — | excluded | no linked fixing issue |
| middle | [#207537](https://github.com/llvm/llvm-project/pull/207537) | — | excluded | no linked fixing issue |
| middle | [#207525](https://github.com/llvm/llvm-project/pull/207525) | — | excluded | no linked fixing issue |
| middle | [#207518](https://github.com/llvm/llvm-project/pull/207518) | — | excluded | no linked fixing issue |
| middle | [#207512](https://github.com/llvm/llvm-project/pull/207512) | — | excluded | no linked fixing issue |
| middle | [#207506](https://github.com/llvm/llvm-project/pull/207506) | — | excluded | no linked fixing issue |
| middle | [#207501](https://github.com/llvm/llvm-project/pull/207501) | — | excluded | no linked fixing issue |
| middle | [#207467](https://github.com/llvm/llvm-project/pull/207467) | — | excluded | no linked fixing issue |
| middle | [#207464](https://github.com/llvm/llvm-project/pull/207464) | — | excluded | no linked fixing issue |
| middle | [#207462](https://github.com/llvm/llvm-project/pull/207462) | #206272 | ready_for_reproduction | drafts/middle/206272.json |
| middle | [#207443](https://github.com/llvm/llvm-project/pull/207443) | — | excluded | no linked fixing issue |
| middle | [#207434](https://github.com/llvm/llvm-project/pull/207434) | — | excluded | no linked fixing issue |
| middle | [#207432](https://github.com/llvm/llvm-project/pull/207432) | — | excluded | no linked fixing issue |
| middle | [#207427](https://github.com/llvm/llvm-project/pull/207427) | — | excluded | no linked fixing issue |
| middle | [#207401](https://github.com/llvm/llvm-project/pull/207401) | — | excluded | no linked fixing issue |
| middle | [#207400](https://github.com/llvm/llvm-project/pull/207400) | — | excluded | no linked fixing issue |
| middle | [#207399](https://github.com/llvm/llvm-project/pull/207399) | — | excluded | no linked fixing issue |
| middle | [#207394](https://github.com/llvm/llvm-project/pull/207394) | — | excluded | no linked fixing issue |
| middle | [#207387](https://github.com/llvm/llvm-project/pull/207387) | — | excluded | no linked fixing issue |
| middle | [#207386](https://github.com/llvm/llvm-project/pull/207386) | — | excluded | no linked fixing issue |
| middle | [#207383](https://github.com/llvm/llvm-project/pull/207383) | — | excluded | no linked fixing issue |
| middle | [#207374](https://github.com/llvm/llvm-project/pull/207374) | — | excluded | no linked fixing issue |
| middle | [#207370](https://github.com/llvm/llvm-project/pull/207370) | — | excluded | no linked fixing issue |
| middle | [#207343](https://github.com/llvm/llvm-project/pull/207343) | — | excluded | no linked fixing issue |
| middle | [#207314](https://github.com/llvm/llvm-project/pull/207314) | — | excluded | no linked fixing issue |
| middle | [#207312](https://github.com/llvm/llvm-project/pull/207312) | — | excluded | no linked fixing issue |
| middle | [#207300](https://github.com/llvm/llvm-project/pull/207300) | — | excluded | no linked fixing issue |
| middle | [#207297](https://github.com/llvm/llvm-project/pull/207297) | #207090 | excluded | no changed lit test |
| middle | [#207280](https://github.com/llvm/llvm-project/pull/207280) | #205252 | ready_for_reproduction | drafts/middle/205252.json |
| middle | [#207275](https://github.com/llvm/llvm-project/pull/207275) | — | excluded | no linked fixing issue |
| middle | [#207242](https://github.com/llvm/llvm-project/pull/207242) | #205252 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#207233](https://github.com/llvm/llvm-project/pull/207233) | — | excluded | no linked fixing issue |
| middle | [#207231](https://github.com/llvm/llvm-project/pull/207231) | — | excluded | no linked fixing issue |
| middle | [#207229](https://github.com/llvm/llvm-project/pull/207229) | — | excluded | no linked fixing issue |
| middle | [#207226](https://github.com/llvm/llvm-project/pull/207226) | — | excluded | no linked fixing issue |
| middle | [#207224](https://github.com/llvm/llvm-project/pull/207224) | — | excluded | no linked fixing issue |
| middle | [#207223](https://github.com/llvm/llvm-project/pull/207223) | — | excluded | no linked fixing issue |
| middle | [#207211](https://github.com/llvm/llvm-project/pull/207211) | — | excluded | no linked fixing issue |
| middle | [#207195](https://github.com/llvm/llvm-project/pull/207195) | #207188 | ready_for_reproduction | drafts/middle/207188.json |
| middle | [#207193](https://github.com/llvm/llvm-project/pull/207193) | — | excluded | no linked fixing issue |
| middle | [#207192](https://github.com/llvm/llvm-project/pull/207192) | — | excluded | no linked fixing issue |
| middle | [#207191](https://github.com/llvm/llvm-project/pull/207191) | — | excluded | no linked fixing issue |
| middle | [#207184](https://github.com/llvm/llvm-project/pull/207184) | — | excluded | no linked fixing issue |
| middle | [#207163](https://github.com/llvm/llvm-project/pull/207163) | — | excluded | no linked fixing issue |
| middle | [#207162](https://github.com/llvm/llvm-project/pull/207162) | — | excluded | no linked fixing issue |
| middle | [#207143](https://github.com/llvm/llvm-project/pull/207143) | — | excluded | no linked fixing issue |
| middle | [#207138](https://github.com/llvm/llvm-project/pull/207138) | — | excluded | no linked fixing issue |
| middle | [#207110](https://github.com/llvm/llvm-project/pull/207110) | — | excluded | no linked fixing issue |
| middle | [#207099](https://github.com/llvm/llvm-project/pull/207099) | — | excluded | no linked fixing issue |
| middle | [#207094](https://github.com/llvm/llvm-project/pull/207094) | — | excluded | no linked fixing issue |
| middle | [#207076](https://github.com/llvm/llvm-project/pull/207076) | — | excluded | no linked fixing issue |
| middle | [#207056](https://github.com/llvm/llvm-project/pull/207056) | — | excluded | no linked fixing issue |
| middle | [#207054](https://github.com/llvm/llvm-project/pull/207054) | — | excluded | no linked fixing issue |
| middle | [#207047](https://github.com/llvm/llvm-project/pull/207047) | — | excluded | no linked fixing issue |
| middle | [#207046](https://github.com/llvm/llvm-project/pull/207046) | — | excluded | no linked fixing issue |
| middle | [#207007](https://github.com/llvm/llvm-project/pull/207007) | — | excluded | no linked fixing issue |
| middle | [#207001](https://github.com/llvm/llvm-project/pull/207001) | — | excluded | no linked fixing issue |
| middle | [#206991](https://github.com/llvm/llvm-project/pull/206991) | — | excluded | no linked fixing issue |
| middle | [#206982](https://github.com/llvm/llvm-project/pull/206982) | — | excluded | no linked fixing issue |
| middle | [#206970](https://github.com/llvm/llvm-project/pull/206970) | — | excluded | no linked fixing issue |
| middle | [#206958](https://github.com/llvm/llvm-project/pull/206958) | — | excluded | no linked fixing issue |
| middle | [#206941](https://github.com/llvm/llvm-project/pull/206941) | — | excluded | no linked fixing issue |
| middle | [#206927](https://github.com/llvm/llvm-project/pull/206927) | — | excluded | no linked fixing issue |
| middle | [#206926](https://github.com/llvm/llvm-project/pull/206926) | — | excluded | no linked fixing issue |
| middle | [#206890](https://github.com/llvm/llvm-project/pull/206890) | — | excluded | no linked fixing issue |
| middle | [#206862](https://github.com/llvm/llvm-project/pull/206862) | — | excluded | no linked fixing issue |
| middle | [#206774](https://github.com/llvm/llvm-project/pull/206774) | — | excluded | no linked fixing issue |
| middle | [#206769](https://github.com/llvm/llvm-project/pull/206769) | — | excluded | no linked fixing issue |
| middle | [#206754](https://github.com/llvm/llvm-project/pull/206754) | — | excluded | no linked fixing issue |
| middle | [#206688](https://github.com/llvm/llvm-project/pull/206688) | — | excluded | no linked fixing issue |
| middle | [#206651](https://github.com/llvm/llvm-project/pull/206651) | — | excluded | no linked fixing issue |
| middle | [#206646](https://github.com/llvm/llvm-project/pull/206646) | — | excluded | no linked fixing issue |
| middle | [#206640](https://github.com/llvm/llvm-project/pull/206640) | — | excluded | no linked fixing issue |
| middle | [#206622](https://github.com/llvm/llvm-project/pull/206622) | — | excluded | no linked fixing issue |
| middle | [#206611](https://github.com/llvm/llvm-project/pull/206611) | #206476 | ready_for_reproduction | drafts/middle/206476.json |
| middle | [#206608](https://github.com/llvm/llvm-project/pull/206608) | — | excluded | no linked fixing issue |
| middle | [#206595](https://github.com/llvm/llvm-project/pull/206595) | — | excluded | no linked fixing issue |
| middle | [#206583](https://github.com/llvm/llvm-project/pull/206583) | — | excluded | no linked fixing issue |
| middle | [#206580](https://github.com/llvm/llvm-project/pull/206580) | — | excluded | no linked fixing issue |
| middle | [#206566](https://github.com/llvm/llvm-project/pull/206566) | — | excluded | no linked fixing issue |
| middle | [#206558](https://github.com/llvm/llvm-project/pull/206558) | #206474 | ready_for_reproduction | drafts/middle/206474.json |
| middle | [#206549](https://github.com/llvm/llvm-project/pull/206549) | — | excluded | no linked fixing issue |
| middle | [#206548](https://github.com/llvm/llvm-project/pull/206548) | — | excluded | no linked fixing issue |
| middle | [#206540](https://github.com/llvm/llvm-project/pull/206540) | — | excluded | no linked fixing issue |
| middle | [#206539](https://github.com/llvm/llvm-project/pull/206539) | — | excluded | no linked fixing issue |
| middle | [#206532](https://github.com/llvm/llvm-project/pull/206532) | — | excluded | no linked fixing issue |
| middle | [#206518](https://github.com/llvm/llvm-project/pull/206518) | #38780 | ready_for_reproduction | drafts/middle/38780.json |
| middle | [#206503](https://github.com/llvm/llvm-project/pull/206503) | — | excluded | no linked fixing issue |
| middle | [#206499](https://github.com/llvm/llvm-project/pull/206499) | — | excluded | no linked fixing issue |
| middle | [#206494](https://github.com/llvm/llvm-project/pull/206494) | — | excluded | no linked fixing issue |
| middle | [#206489](https://github.com/llvm/llvm-project/pull/206489) | — | excluded | no linked fixing issue |
| middle | [#206480](https://github.com/llvm/llvm-project/pull/206480) | — | excluded | no linked fixing issue |
| middle | [#206470](https://github.com/llvm/llvm-project/pull/206470) | — | excluded | no linked fixing issue |
| middle | [#206467](https://github.com/llvm/llvm-project/pull/206467) | — | excluded | no linked fixing issue |
| middle | [#206464](https://github.com/llvm/llvm-project/pull/206464) | — | excluded | no linked fixing issue |
| middle | [#206452](https://github.com/llvm/llvm-project/pull/206452) | — | excluded | no linked fixing issue |
| middle | [#206451](https://github.com/llvm/llvm-project/pull/206451) | — | excluded | no linked fixing issue |
| middle | [#206417](https://github.com/llvm/llvm-project/pull/206417) | — | excluded | no linked fixing issue |
| middle | [#206416](https://github.com/llvm/llvm-project/pull/206416) | — | excluded | no linked fixing issue |
| middle | [#206371](https://github.com/llvm/llvm-project/pull/206371) | — | excluded | no linked fixing issue |
| middle | [#206366](https://github.com/llvm/llvm-project/pull/206366) | — | excluded | no linked fixing issue |
| middle | [#206361](https://github.com/llvm/llvm-project/pull/206361) | — | excluded | no linked fixing issue |
| middle | [#206354](https://github.com/llvm/llvm-project/pull/206354) | — | excluded | no linked fixing issue |
| middle | [#206352](https://github.com/llvm/llvm-project/pull/206352) | — | excluded | no linked fixing issue |
| middle | [#206351](https://github.com/llvm/llvm-project/pull/206351) | — | excluded | no linked fixing issue |
| middle | [#206344](https://github.com/llvm/llvm-project/pull/206344) | — | excluded | no linked fixing issue |
| middle | [#206343](https://github.com/llvm/llvm-project/pull/206343) | — | excluded | no linked fixing issue |
| middle | [#206333](https://github.com/llvm/llvm-project/pull/206333) | — | excluded | no linked fixing issue |
| middle | [#206332](https://github.com/llvm/llvm-project/pull/206332) | — | excluded | no linked fixing issue |
| middle | [#206288](https://github.com/llvm/llvm-project/pull/206288) | — | excluded | no linked fixing issue |
| middle | [#206286](https://github.com/llvm/llvm-project/pull/206286) | — | excluded | no linked fixing issue |
| middle | [#206285](https://github.com/llvm/llvm-project/pull/206285) | — | excluded | no linked fixing issue |
| middle | [#206283](https://github.com/llvm/llvm-project/pull/206283) | — | excluded | no linked fixing issue |
| middle | [#206275](https://github.com/llvm/llvm-project/pull/206275) | — | excluded | no linked fixing issue |
| middle | [#206244](https://github.com/llvm/llvm-project/pull/206244) | — | excluded | no linked fixing issue |
| middle | [#206243](https://github.com/llvm/llvm-project/pull/206243) | — | excluded | no linked fixing issue |
| middle | [#206220](https://github.com/llvm/llvm-project/pull/206220) | — | excluded | no linked fixing issue |
| middle | [#206211](https://github.com/llvm/llvm-project/pull/206211) | — | excluded | no linked fixing issue |
| middle | [#206193](https://github.com/llvm/llvm-project/pull/206193) | — | excluded | no linked fixing issue |
| middle | [#206184](https://github.com/llvm/llvm-project/pull/206184) | — | excluded | no linked fixing issue |
| middle | [#206177](https://github.com/llvm/llvm-project/pull/206177) | — | excluded | no linked fixing issue |
| middle | [#206128](https://github.com/llvm/llvm-project/pull/206128) | — | excluded | no linked fixing issue |
| middle | [#206124](https://github.com/llvm/llvm-project/pull/206124) | — | excluded | no linked fixing issue |
| middle | [#206102](https://github.com/llvm/llvm-project/pull/206102) | #205614 | ready_for_reproduction | drafts/middle/205614.json |
| middle | [#206101](https://github.com/llvm/llvm-project/pull/206101) | — | excluded | no linked fixing issue |
| middle | [#206087](https://github.com/llvm/llvm-project/pull/206087) | #205707 | ready_for_reproduction | drafts/middle/205707.json |
| middle | [#206059](https://github.com/llvm/llvm-project/pull/206059) | — | excluded | no linked fixing issue |
| middle | [#206057](https://github.com/llvm/llvm-project/pull/206057) | #191979 | ready_for_reproduction | drafts/middle/191979.json |
| middle | [#206045](https://github.com/llvm/llvm-project/pull/206045) | — | excluded | no linked fixing issue |
| middle | [#206026](https://github.com/llvm/llvm-project/pull/206026) | — | excluded | no linked fixing issue |
| middle | [#206015](https://github.com/llvm/llvm-project/pull/206015) | — | excluded | no linked fixing issue |
| middle | [#206004](https://github.com/llvm/llvm-project/pull/206004) | — | excluded | no linked fixing issue |
| middle | [#205952](https://github.com/llvm/llvm-project/pull/205952) | — | excluded | no linked fixing issue |
| middle | [#205948](https://github.com/llvm/llvm-project/pull/205948) | — | excluded | no linked fixing issue |
| middle | [#205942](https://github.com/llvm/llvm-project/pull/205942) | #205886 | ready_for_reproduction | drafts/middle/205886.json |
| middle | [#205916](https://github.com/llvm/llvm-project/pull/205916) | — | excluded | no linked fixing issue |
| middle | [#205912](https://github.com/llvm/llvm-project/pull/205912) | — | excluded | no linked fixing issue |
| middle | [#205896](https://github.com/llvm/llvm-project/pull/205896) | — | excluded | no linked fixing issue |
| middle | [#205894](https://github.com/llvm/llvm-project/pull/205894) | — | excluded | no linked fixing issue |
| middle | [#205870](https://github.com/llvm/llvm-project/pull/205870) | #205769 | ready_for_reproduction | drafts/middle/205769.json |
| middle | [#205853](https://github.com/llvm/llvm-project/pull/205853) | #205305 | ready_for_reproduction | drafts/middle/205305.json |
| middle | [#205851](https://github.com/llvm/llvm-project/pull/205851) | — | excluded | no linked fixing issue |
| middle | [#205848](https://github.com/llvm/llvm-project/pull/205848) | — | excluded | no linked fixing issue |
| middle | [#205844](https://github.com/llvm/llvm-project/pull/205844) | — | excluded | no linked fixing issue |
| middle | [#205831](https://github.com/llvm/llvm-project/pull/205831) | — | excluded | no linked fixing issue |
| middle | [#205829](https://github.com/llvm/llvm-project/pull/205829) | — | excluded | no linked fixing issue |
| middle | [#205806](https://github.com/llvm/llvm-project/pull/205806) | — | excluded | no linked fixing issue |
| middle | [#205805](https://github.com/llvm/llvm-project/pull/205805) | — | excluded | no linked fixing issue |
| middle | [#205796](https://github.com/llvm/llvm-project/pull/205796) | — | excluded | no linked fixing issue |
| middle | [#205793](https://github.com/llvm/llvm-project/pull/205793) | — | excluded | no linked fixing issue |
| middle | [#205787](https://github.com/llvm/llvm-project/pull/205787) | — | excluded | no linked fixing issue |
| middle | [#205773](https://github.com/llvm/llvm-project/pull/205773) | — | excluded | no linked fixing issue |
| middle | [#205763](https://github.com/llvm/llvm-project/pull/205763) | #65152 | excluded | no target-family production source change |
| middle | [#205748](https://github.com/llvm/llvm-project/pull/205748) | — | excluded | no linked fixing issue |
| middle | [#205747](https://github.com/llvm/llvm-project/pull/205747) | #204522 | ready_for_reproduction | drafts/middle/204522.json |
| middle | [#205738](https://github.com/llvm/llvm-project/pull/205738) | — | excluded | no linked fixing issue |
| middle | [#205666](https://github.com/llvm/llvm-project/pull/205666) | — | excluded | no linked fixing issue |
| middle | [#205665](https://github.com/llvm/llvm-project/pull/205665) | — | excluded | no linked fixing issue |
| middle | [#205648](https://github.com/llvm/llvm-project/pull/205648) | #205340 | excluded | no changed lit test |
| middle | [#205646](https://github.com/llvm/llvm-project/pull/205646) | — | excluded | no linked fixing issue |
| middle | [#205645](https://github.com/llvm/llvm-project/pull/205645) | — | excluded | no linked fixing issue |
| middle | [#205643](https://github.com/llvm/llvm-project/pull/205643) | — | excluded | no linked fixing issue |
| middle | [#205622](https://github.com/llvm/llvm-project/pull/205622) | #205028 | ready_for_reproduction | drafts/middle/205028.json |
| middle | [#205612](https://github.com/llvm/llvm-project/pull/205612) | — | excluded | no linked fixing issue |
| middle | [#205595](https://github.com/llvm/llvm-project/pull/205595) | — | excluded | no linked fixing issue |
| middle | [#205579](https://github.com/llvm/llvm-project/pull/205579) | — | excluded | no linked fixing issue |
| middle | [#205576](https://github.com/llvm/llvm-project/pull/205576) | — | excluded | no linked fixing issue |
| middle | [#205563](https://github.com/llvm/llvm-project/pull/205563) | — | excluded | no linked fixing issue |
| middle | [#205562](https://github.com/llvm/llvm-project/pull/205562) | — | excluded | no linked fixing issue |
| middle | [#205526](https://github.com/llvm/llvm-project/pull/205526) | — | excluded | no linked fixing issue |
| middle | [#205519](https://github.com/llvm/llvm-project/pull/205519) | — | excluded | no linked fixing issue |
| middle | [#205505](https://github.com/llvm/llvm-project/pull/205505) | — | excluded | no linked fixing issue |
| middle | [#205492](https://github.com/llvm/llvm-project/pull/205492) | — | excluded | no linked fixing issue |
| middle | [#205466](https://github.com/llvm/llvm-project/pull/205466) | — | excluded | no linked fixing issue |
| middle | [#205465](https://github.com/llvm/llvm-project/pull/205465) | — | excluded | no linked fixing issue |
| middle | [#205460](https://github.com/llvm/llvm-project/pull/205460) | — | excluded | no linked fixing issue |
| middle | [#205441](https://github.com/llvm/llvm-project/pull/205441) | #205378 | ready_for_reproduction | drafts/middle/205378.json |
| middle | [#205433](https://github.com/llvm/llvm-project/pull/205433) | #201901 | ready_for_reproduction | drafts/middle/201901.json |
| middle | [#205424](https://github.com/llvm/llvm-project/pull/205424) | — | excluded | no linked fixing issue |
| middle | [#205416](https://github.com/llvm/llvm-project/pull/205416) | — | excluded | no linked fixing issue |
| middle | [#205415](https://github.com/llvm/llvm-project/pull/205415) | — | excluded | no linked fixing issue |
| middle | [#205414](https://github.com/llvm/llvm-project/pull/205414) | — | excluded | no linked fixing issue |
| middle | [#205383](https://github.com/llvm/llvm-project/pull/205383) | — | excluded | no linked fixing issue |
| middle | [#205380](https://github.com/llvm/llvm-project/pull/205380) | — | excluded | no linked fixing issue |
| middle | [#205372](https://github.com/llvm/llvm-project/pull/205372) | #205327 | ready_for_reproduction | drafts/middle/205327.json |
| middle | [#205330](https://github.com/llvm/llvm-project/pull/205330) | — | excluded | no linked fixing issue |
| middle | [#205324](https://github.com/llvm/llvm-project/pull/205324) | — | excluded | no linked fixing issue |
| middle | [#205314](https://github.com/llvm/llvm-project/pull/205314) | — | excluded | no linked fixing issue |
| middle | [#205308](https://github.com/llvm/llvm-project/pull/205308) | — | excluded | no linked fixing issue |
| middle | [#205275](https://github.com/llvm/llvm-project/pull/205275) | — | excluded | no linked fixing issue |
| middle | [#205244](https://github.com/llvm/llvm-project/pull/205244) | #191978 | ready_for_reproduction | drafts/middle/191978.json |
| middle | [#205221](https://github.com/llvm/llvm-project/pull/205221) | — | excluded | no linked fixing issue |
| middle | [#205205](https://github.com/llvm/llvm-project/pull/205205) | — | excluded | no linked fixing issue |
| middle | [#205193](https://github.com/llvm/llvm-project/pull/205193) | — | excluded | no linked fixing issue |
| middle | [#205183](https://github.com/llvm/llvm-project/pull/205183) | — | excluded | no linked fixing issue |
| middle | [#205181](https://github.com/llvm/llvm-project/pull/205181) | — | excluded | no linked fixing issue |
| middle | [#205177](https://github.com/llvm/llvm-project/pull/205177) | — | excluded | no linked fixing issue |
| middle | [#205148](https://github.com/llvm/llvm-project/pull/205148) | — | excluded | no linked fixing issue |
| middle | [#205145](https://github.com/llvm/llvm-project/pull/205145) | — | excluded | no linked fixing issue |
| middle | [#205139](https://github.com/llvm/llvm-project/pull/205139) | — | excluded | no linked fixing issue |
| middle | [#205131](https://github.com/llvm/llvm-project/pull/205131) | — | excluded | no linked fixing issue |
| middle | [#205113](https://github.com/llvm/llvm-project/pull/205113) | — | excluded | no linked fixing issue |
| middle | [#205112](https://github.com/llvm/llvm-project/pull/205112) | — | excluded | no linked fixing issue |
| middle | [#205106](https://github.com/llvm/llvm-project/pull/205106) | — | excluded | no linked fixing issue |
| middle | [#205104](https://github.com/llvm/llvm-project/pull/205104) | — | excluded | no linked fixing issue |
| middle | [#205081](https://github.com/llvm/llvm-project/pull/205081) | — | excluded | no linked fixing issue |
| middle | [#205076](https://github.com/llvm/llvm-project/pull/205076) | #49175 | ready_for_reproduction | drafts/middle/49175.json |
| middle | [#205071](https://github.com/llvm/llvm-project/pull/205071) | — | excluded | no linked fixing issue |
| middle | [#205053](https://github.com/llvm/llvm-project/pull/205053) | #181237 | excluded | no changed lit test |
| middle | [#205052](https://github.com/llvm/llvm-project/pull/205052) | #192012 | ready_for_reproduction | drafts/middle/192012.json |
| middle | [#205014](https://github.com/llvm/llvm-project/pull/205014) | — | excluded | no linked fixing issue |
| middle | [#205013](https://github.com/llvm/llvm-project/pull/205013) | — | excluded | no linked fixing issue |
| middle | [#205010](https://github.com/llvm/llvm-project/pull/205010) | — | excluded | no linked fixing issue |
| middle | [#205008](https://github.com/llvm/llvm-project/pull/205008) | — | excluded | no linked fixing issue |
| middle | [#205004](https://github.com/llvm/llvm-project/pull/205004) | — | excluded | no linked fixing issue |
| middle | [#204983](https://github.com/llvm/llvm-project/pull/204983) | — | excluded | no linked fixing issue |
| middle | [#204982](https://github.com/llvm/llvm-project/pull/204982) | — | excluded | no linked fixing issue |
| middle | [#204967](https://github.com/llvm/llvm-project/pull/204967) | — | excluded | no linked fixing issue |
| middle | [#204962](https://github.com/llvm/llvm-project/pull/204962) | — | excluded | no linked fixing issue |
| middle | [#204953](https://github.com/llvm/llvm-project/pull/204953) | — | excluded | no linked fixing issue |
| middle | [#204952](https://github.com/llvm/llvm-project/pull/204952) | — | excluded | no linked fixing issue |
| middle | [#204949](https://github.com/llvm/llvm-project/pull/204949) | — | excluded | no linked fixing issue |
| middle | [#204948](https://github.com/llvm/llvm-project/pull/204948) | — | excluded | no linked fixing issue |
| middle | [#204947](https://github.com/llvm/llvm-project/pull/204947) | — | excluded | no linked fixing issue |
| middle | [#204941](https://github.com/llvm/llvm-project/pull/204941) | — | excluded | no linked fixing issue |
| middle | [#204934](https://github.com/llvm/llvm-project/pull/204934) | — | excluded | no linked fixing issue |
| middle | [#204928](https://github.com/llvm/llvm-project/pull/204928) | — | excluded | no linked fixing issue |
| middle | [#204927](https://github.com/llvm/llvm-project/pull/204927) | — | excluded | no linked fixing issue |
| middle | [#204925](https://github.com/llvm/llvm-project/pull/204925) | — | excluded | no linked fixing issue |
| middle | [#204922](https://github.com/llvm/llvm-project/pull/204922) | — | excluded | no linked fixing issue |
| middle | [#204921](https://github.com/llvm/llvm-project/pull/204921) | — | excluded | no linked fixing issue |
| middle | [#204918](https://github.com/llvm/llvm-project/pull/204918) | — | excluded | no linked fixing issue |
| middle | [#204914](https://github.com/llvm/llvm-project/pull/204914) | — | excluded | no linked fixing issue |
| middle | [#204893](https://github.com/llvm/llvm-project/pull/204893) | #203756 | ready_for_reproduction | drafts/middle/203756.json |
| middle | [#204886](https://github.com/llvm/llvm-project/pull/204886) | — | excluded | no linked fixing issue |
| middle | [#204847](https://github.com/llvm/llvm-project/pull/204847) | #204814 | ready_for_reproduction | drafts/middle/204814.json |
| middle | [#204828](https://github.com/llvm/llvm-project/pull/204828) | — | excluded | no linked fixing issue |
| middle | [#204822](https://github.com/llvm/llvm-project/pull/204822) | — | excluded | no linked fixing issue |
| middle | [#204810](https://github.com/llvm/llvm-project/pull/204810) | — | excluded | no linked fixing issue |
| middle | [#204807](https://github.com/llvm/llvm-project/pull/204807) | — | excluded | no linked fixing issue |
| middle | [#204796](https://github.com/llvm/llvm-project/pull/204796) | — | excluded | no linked fixing issue |
| middle | [#204795](https://github.com/llvm/llvm-project/pull/204795) | — | excluded | no linked fixing issue |
| middle | [#204786](https://github.com/llvm/llvm-project/pull/204786) | — | excluded | no linked fixing issue |
| middle | [#204783](https://github.com/llvm/llvm-project/pull/204783) | — | excluded | no linked fixing issue |
| middle | [#204770](https://github.com/llvm/llvm-project/pull/204770) | — | excluded | no linked fixing issue |
| middle | [#204769](https://github.com/llvm/llvm-project/pull/204769) | — | excluded | no linked fixing issue |
| middle | [#204768](https://github.com/llvm/llvm-project/pull/204768) | — | excluded | no linked fixing issue |
| middle | [#204767](https://github.com/llvm/llvm-project/pull/204767) | — | excluded | no linked fixing issue |
| middle | [#204765](https://github.com/llvm/llvm-project/pull/204765) | — | excluded | no linked fixing issue |
| middle | [#204734](https://github.com/llvm/llvm-project/pull/204734) | — | excluded | no linked fixing issue |
| middle | [#204719](https://github.com/llvm/llvm-project/pull/204719) | — | excluded | no linked fixing issue |
| middle | [#204675](https://github.com/llvm/llvm-project/pull/204675) | — | excluded | no linked fixing issue |
| middle | [#204669](https://github.com/llvm/llvm-project/pull/204669) | — | excluded | no linked fixing issue |
| middle | [#204664](https://github.com/llvm/llvm-project/pull/204664) | — | excluded | no linked fixing issue |
| middle | [#204627](https://github.com/llvm/llvm-project/pull/204627) | — | excluded | no linked fixing issue |
| middle | [#204602](https://github.com/llvm/llvm-project/pull/204602) | — | excluded | no linked fixing issue |
| middle | [#204553](https://github.com/llvm/llvm-project/pull/204553) | — | excluded | no linked fixing issue |
| middle | [#204548](https://github.com/llvm/llvm-project/pull/204548) | — | excluded | more than 30 changed files |
| middle | [#204542](https://github.com/llvm/llvm-project/pull/204542) | — | excluded | no linked fixing issue |
| middle | [#204540](https://github.com/llvm/llvm-project/pull/204540) | #203519 | ready_for_reproduction | drafts/middle/203519.json |
| middle | [#204478](https://github.com/llvm/llvm-project/pull/204478) | — | excluded | no linked fixing issue |
| middle | [#204350](https://github.com/llvm/llvm-project/pull/204350) | — | excluded | no linked fixing issue |
| middle | [#204333](https://github.com/llvm/llvm-project/pull/204333) | — | excluded | no linked fixing issue |
| middle | [#204284](https://github.com/llvm/llvm-project/pull/204284) | — | excluded | no linked fixing issue |
| middle | [#204278](https://github.com/llvm/llvm-project/pull/204278) | — | excluded | no linked fixing issue |
| middle | [#204266](https://github.com/llvm/llvm-project/pull/204266) | — | excluded | no linked fixing issue |
| middle | [#204256](https://github.com/llvm/llvm-project/pull/204256) | #203027 | ready_for_reproduction | drafts/middle/203027.json |
| middle | [#204223](https://github.com/llvm/llvm-project/pull/204223) | #204136 | ready_for_reproduction | drafts/middle/204136.json |
| middle | [#204192](https://github.com/llvm/llvm-project/pull/204192) | — | excluded | no linked fixing issue |
| middle | [#204145](https://github.com/llvm/llvm-project/pull/204145) | #204066 | ready_for_reproduction | drafts/middle/204066.json |
| middle | [#204144](https://github.com/llvm/llvm-project/pull/204144) | #204537 | ready_for_reproduction | drafts/middle/204537.json |
| middle | [#204089](https://github.com/llvm/llvm-project/pull/204089) | #58569 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#204069](https://github.com/llvm/llvm-project/pull/204069) | — | excluded | no linked fixing issue |
| middle | [#204013](https://github.com/llvm/llvm-project/pull/204013) | #204011 | ready_for_reproduction | drafts/middle/204011.json |
| middle | [#203936](https://github.com/llvm/llvm-project/pull/203936) | — | excluded | no linked fixing issue |
| middle | [#203927](https://github.com/llvm/llvm-project/pull/203927) | — | excluded | no linked fixing issue |
| middle | [#203907](https://github.com/llvm/llvm-project/pull/203907) | — | excluded | no linked fixing issue |
| middle | [#203863](https://github.com/llvm/llvm-project/pull/203863) | #58569 | ready_for_reproduction | drafts/middle/58569.json |
| middle | [#203863](https://github.com/llvm/llvm-project/pull/203863) | #178616 | ready_for_reproduction | drafts/middle/178616.json |
| middle | [#203787](https://github.com/llvm/llvm-project/pull/203787) | — | excluded | no linked fixing issue |
| middle | [#203785](https://github.com/llvm/llvm-project/pull/203785) | — | excluded | no linked fixing issue |
| middle | [#203518](https://github.com/llvm/llvm-project/pull/203518) | — | excluded | no linked fixing issue |
| middle | [#203477](https://github.com/llvm/llvm-project/pull/203477) | #203195 | ready_for_reproduction | drafts/middle/203195.json |
| middle | [#203473](https://github.com/llvm/llvm-project/pull/203473) | — | excluded | no linked fixing issue |
| middle | [#203386](https://github.com/llvm/llvm-project/pull/203386) | — | excluded | no linked fixing issue |
| middle | [#203304](https://github.com/llvm/llvm-project/pull/203304) | #40819 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#203271](https://github.com/llvm/llvm-project/pull/203271) | — | excluded | no linked fixing issue |
| middle | [#203237](https://github.com/llvm/llvm-project/pull/203237) | — | excluded | no linked fixing issue |
| middle | [#203189](https://github.com/llvm/llvm-project/pull/203189) | — | excluded | no linked fixing issue |
| middle | [#203165](https://github.com/llvm/llvm-project/pull/203165) | — | excluded | more than 30 changed files |
| middle | [#203092](https://github.com/llvm/llvm-project/pull/203092) | — | excluded | no linked fixing issue |
| middle | [#202974](https://github.com/llvm/llvm-project/pull/202974) | — | excluded | no linked fixing issue |
| middle | [#202964](https://github.com/llvm/llvm-project/pull/202964) | — | excluded | more than 30 changed files |
| middle | [#202742](https://github.com/llvm/llvm-project/pull/202742) | — | excluded | no linked fixing issue |
| middle | [#202502](https://github.com/llvm/llvm-project/pull/202502) | #202431 | excluded | no target-family production source change; no changed lit test |
| middle | [#202489](https://github.com/llvm/llvm-project/pull/202489) | — | excluded | no linked fixing issue |
| middle | [#202460](https://github.com/llvm/llvm-project/pull/202460) | — | excluded | no linked fixing issue |
| middle | [#202447](https://github.com/llvm/llvm-project/pull/202447) | — | excluded | no linked fixing issue |
| middle | [#202415](https://github.com/llvm/llvm-project/pull/202415) | — | excluded | no linked fixing issue |
| middle | [#202377](https://github.com/llvm/llvm-project/pull/202377) | — | excluded | no linked fixing issue |
| middle | [#202296](https://github.com/llvm/llvm-project/pull/202296) | — | excluded | no linked fixing issue |
| middle | [#202280](https://github.com/llvm/llvm-project/pull/202280) | — | excluded | no linked fixing issue |
| middle | [#202270](https://github.com/llvm/llvm-project/pull/202270) | — | excluded | no linked fixing issue |
| middle | [#202236](https://github.com/llvm/llvm-project/pull/202236) | #201756 | ready_for_reproduction | drafts/middle/201756.json |
| middle | [#202218](https://github.com/llvm/llvm-project/pull/202218) | — | excluded | no linked fixing issue |
| middle | [#202085](https://github.com/llvm/llvm-project/pull/202085) | — | excluded | no linked fixing issue |
| middle | [#201975](https://github.com/llvm/llvm-project/pull/201975) | — | excluded | no linked fixing issue |
| middle | [#201967](https://github.com/llvm/llvm-project/pull/201967) | — | excluded | no linked fixing issue |
| middle | [#201964](https://github.com/llvm/llvm-project/pull/201964) | #201559 | ready_for_reproduction | drafts/middle/201559.json |
| middle | [#201849](https://github.com/llvm/llvm-project/pull/201849) | — | excluded | no linked fixing issue |
| middle | [#201839](https://github.com/llvm/llvm-project/pull/201839) | — | excluded | no linked fixing issue |
| middle | [#201567](https://github.com/llvm/llvm-project/pull/201567) | — | excluded | no linked fixing issue |
| middle | [#201470](https://github.com/llvm/llvm-project/pull/201470) | — | excluded | no linked fixing issue |
| middle | [#201434](https://github.com/llvm/llvm-project/pull/201434) | — | excluded | no linked fixing issue |
| middle | [#201375](https://github.com/llvm/llvm-project/pull/201375) | — | excluded | no linked fixing issue |
| middle | [#201244](https://github.com/llvm/llvm-project/pull/201244) | — | excluded | no linked fixing issue |
| middle | [#201243](https://github.com/llvm/llvm-project/pull/201243) | — | excluded | no linked fixing issue |
| middle | [#200868](https://github.com/llvm/llvm-project/pull/200868) | — | excluded | no linked fixing issue |
| middle | [#200835](https://github.com/llvm/llvm-project/pull/200835) | — | excluded | no linked fixing issue |
| middle | [#200768](https://github.com/llvm/llvm-project/pull/200768) | — | excluded | no linked fixing issue |
| middle | [#200502](https://github.com/llvm/llvm-project/pull/200502) | — | excluded | no linked fixing issue |
| middle | [#200310](https://github.com/llvm/llvm-project/pull/200310) | — | excluded | no linked fixing issue |
| middle | [#200020](https://github.com/llvm/llvm-project/pull/200020) | — | excluded | no linked fixing issue |
| middle | [#199989](https://github.com/llvm/llvm-project/pull/199989) | — | excluded | no linked fixing issue |
| middle | [#199872](https://github.com/llvm/llvm-project/pull/199872) | #197919 | ready_for_reproduction | drafts/middle/197919.json |
| middle | [#199753](https://github.com/llvm/llvm-project/pull/199753) | — | excluded | no linked fixing issue |
| middle | [#199234](https://github.com/llvm/llvm-project/pull/199234) | — | excluded | no linked fixing issue |
| middle | [#198710](https://github.com/llvm/llvm-project/pull/198710) | — | excluded | no linked fixing issue |
| middle | [#198566](https://github.com/llvm/llvm-project/pull/198566) | — | excluded | no linked fixing issue |
| middle | [#198557](https://github.com/llvm/llvm-project/pull/198557) | — | excluded | no linked fixing issue |
| middle | [#198374](https://github.com/llvm/llvm-project/pull/198374) | — | excluded | no linked fixing issue |
| middle | [#197862](https://github.com/llvm/llvm-project/pull/197862) | — | excluded | no linked fixing issue |
| middle | [#196847](https://github.com/llvm/llvm-project/pull/196847) | — | excluded | no linked fixing issue |
| middle | [#196842](https://github.com/llvm/llvm-project/pull/196842) | — | excluded | no linked fixing issue |
| middle | [#196828](https://github.com/llvm/llvm-project/pull/196828) | — | excluded | no linked fixing issue |
| middle | [#196753](https://github.com/llvm/llvm-project/pull/196753) | — | excluded | no linked fixing issue |
| middle | [#196199](https://github.com/llvm/llvm-project/pull/196199) | — | excluded | no linked fixing issue |
| middle | [#195226](https://github.com/llvm/llvm-project/pull/195226) | — | excluded | no linked fixing issue |
| middle | [#195102](https://github.com/llvm/llvm-project/pull/195102) | — | excluded | no linked fixing issue |
| middle | [#195015](https://github.com/llvm/llvm-project/pull/195015) | — | excluded | no linked fixing issue |
| middle | [#194859](https://github.com/llvm/llvm-project/pull/194859) | — | excluded | no linked fixing issue |
| middle | [#193479](https://github.com/llvm/llvm-project/pull/193479) | — | excluded | no linked fixing issue |
| middle | [#192831](https://github.com/llvm/llvm-project/pull/192831) | — | excluded | no linked fixing issue |
| middle | [#192371](https://github.com/llvm/llvm-project/pull/192371) | — | excluded | no linked fixing issue |
| middle | [#191665](https://github.com/llvm/llvm-project/pull/191665) | — | excluded | no linked fixing issue |
| middle | [#191026](https://github.com/llvm/llvm-project/pull/191026) | — | excluded | no linked fixing issue |
| middle | [#190716](https://github.com/llvm/llvm-project/pull/190716) | — | excluded | no linked fixing issue |
| middle | [#190708](https://github.com/llvm/llvm-project/pull/190708) | — | excluded | no linked fixing issue |
| middle | [#190166](https://github.com/llvm/llvm-project/pull/190166) | — | excluded | no linked fixing issue |
| middle | [#188462](https://github.com/llvm/llvm-project/pull/188462) | — | excluded | no linked fixing issue |
| middle | [#187927](https://github.com/llvm/llvm-project/pull/187927) | — | excluded | no linked fixing issue |
| middle | [#187870](https://github.com/llvm/llvm-project/pull/187870) | #96884 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#187505](https://github.com/llvm/llvm-project/pull/187505) | #187503 | excluded | no target-family production source change |
| middle | [#184440](https://github.com/llvm/llvm-project/pull/184440) | — | excluded | no linked fixing issue |
| middle | [#182556](https://github.com/llvm/llvm-project/pull/182556) | — | excluded | no linked fixing issue |
| middle | [#180804](https://github.com/llvm/llvm-project/pull/180804) | #99126 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#178201](https://github.com/llvm/llvm-project/pull/178201) | #167190 | ready_for_reproduction | drafts/middle/167190.json |
| middle | [#178184](https://github.com/llvm/llvm-project/pull/178184) | — | excluded | no linked fixing issue |
| middle | [#171556](https://github.com/llvm/llvm-project/pull/171556) | — | excluded | no linked fixing issue |
| middle | [#157839](https://github.com/llvm/llvm-project/pull/157839) | — | excluded | no linked fixing issue |
| middle | [#154144](https://github.com/llvm/llvm-project/pull/154144) | — | excluded | no linked fixing issue |
| middle | [#148349](https://github.com/llvm/llvm-project/pull/148349) | — | excluded | no linked fixing issue |
| middle | [#134734](https://github.com/llvm/llvm-project/pull/134734) | — | excluded | no linked fixing issue |
| middle | [#115988](https://github.com/llvm/llvm-project/pull/115988) | #115890 | ready_for_reproduction | drafts/middle/115890.json |
| middle | [#213781](https://github.com/llvm/llvm-project/pull/213781) | — | excluded | no linked fixing issue |
| middle | [#213762](https://github.com/llvm/llvm-project/pull/213762) | — | excluded | no linked fixing issue |
| middle | [#213757](https://github.com/llvm/llvm-project/pull/213757) | — | excluded | no linked fixing issue |
| middle | [#213741](https://github.com/llvm/llvm-project/pull/213741) | — | excluded | no linked fixing issue |
| middle | [#213724](https://github.com/llvm/llvm-project/pull/213724) | #213674 | ready_for_reproduction | drafts/middle/213674.json |
| middle | [#213723](https://github.com/llvm/llvm-project/pull/213723) | — | excluded | no linked fixing issue |
| middle | [#213693](https://github.com/llvm/llvm-project/pull/213693) | — | excluded | no linked fixing issue |
| middle | [#213647](https://github.com/llvm/llvm-project/pull/213647) | — | excluded | no linked fixing issue |
| middle | [#213626](https://github.com/llvm/llvm-project/pull/213626) | — | excluded | no linked fixing issue |
| middle | [#213625](https://github.com/llvm/llvm-project/pull/213625) | — | excluded | no linked fixing issue |
| middle | [#213622](https://github.com/llvm/llvm-project/pull/213622) | — | excluded | no linked fixing issue |
| middle | [#213586](https://github.com/llvm/llvm-project/pull/213586) | — | excluded | no linked fixing issue |
| middle | [#213584](https://github.com/llvm/llvm-project/pull/213584) | — | excluded | no linked fixing issue |
| middle | [#213538](https://github.com/llvm/llvm-project/pull/213538) | — | excluded | no linked fixing issue |
| middle | [#213532](https://github.com/llvm/llvm-project/pull/213532) | — | excluded | no linked fixing issue |
| middle | [#213492](https://github.com/llvm/llvm-project/pull/213492) | — | excluded | no linked fixing issue |
| middle | [#213476](https://github.com/llvm/llvm-project/pull/213476) | — | excluded | no linked fixing issue |
| middle | [#213453](https://github.com/llvm/llvm-project/pull/213453) | — | excluded | no linked fixing issue |
| middle | [#213450](https://github.com/llvm/llvm-project/pull/213450) | #213424 | ready_for_reproduction | drafts/middle/213424.json |
| middle | [#213440](https://github.com/llvm/llvm-project/pull/213440) | — | excluded | no linked fixing issue |
| middle | [#213436](https://github.com/llvm/llvm-project/pull/213436) | — | excluded | no linked fixing issue |
| middle | [#213414](https://github.com/llvm/llvm-project/pull/213414) | — | excluded | no linked fixing issue |
| middle | [#213408](https://github.com/llvm/llvm-project/pull/213408) | — | excluded | no linked fixing issue |
| middle | [#213406](https://github.com/llvm/llvm-project/pull/213406) | — | excluded | no linked fixing issue |
| middle | [#213405](https://github.com/llvm/llvm-project/pull/213405) | — | excluded | no linked fixing issue |
| middle | [#213402](https://github.com/llvm/llvm-project/pull/213402) | — | excluded | no linked fixing issue |
| middle | [#213401](https://github.com/llvm/llvm-project/pull/213401) | — | excluded | no linked fixing issue |
| middle | [#213400](https://github.com/llvm/llvm-project/pull/213400) | — | excluded | no linked fixing issue |
| middle | [#213369](https://github.com/llvm/llvm-project/pull/213369) | — | excluded | no linked fixing issue |
| middle | [#213361](https://github.com/llvm/llvm-project/pull/213361) | — | excluded | no linked fixing issue |
| middle | [#213358](https://github.com/llvm/llvm-project/pull/213358) | — | excluded | no linked fixing issue |
| middle | [#213338](https://github.com/llvm/llvm-project/pull/213338) | — | excluded | no linked fixing issue |
| middle | [#213336](https://github.com/llvm/llvm-project/pull/213336) | — | excluded | no linked fixing issue |
| middle | [#213328](https://github.com/llvm/llvm-project/pull/213328) | — | excluded | no linked fixing issue |
| middle | [#213313](https://github.com/llvm/llvm-project/pull/213313) | #213247 | ready_for_reproduction | drafts/middle/213247.json |
| middle | [#213303](https://github.com/llvm/llvm-project/pull/213303) | #211092 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#213289](https://github.com/llvm/llvm-project/pull/213289) | — | excluded | no linked fixing issue |
| middle | [#213287](https://github.com/llvm/llvm-project/pull/213287) | — | excluded | no linked fixing issue |
| middle | [#213268](https://github.com/llvm/llvm-project/pull/213268) | — | excluded | no linked fixing issue |
| middle | [#213263](https://github.com/llvm/llvm-project/pull/213263) | — | excluded | no linked fixing issue |
| middle | [#213261](https://github.com/llvm/llvm-project/pull/213261) | — | excluded | no linked fixing issue |
| middle | [#213257](https://github.com/llvm/llvm-project/pull/213257) | — | excluded | no linked fixing issue |
| middle | [#213231](https://github.com/llvm/llvm-project/pull/213231) | — | excluded | no linked fixing issue |
| middle | [#213219](https://github.com/llvm/llvm-project/pull/213219) | — | excluded | no linked fixing issue |
| middle | [#213213](https://github.com/llvm/llvm-project/pull/213213) | — | excluded | no linked fixing issue |
| middle | [#213200](https://github.com/llvm/llvm-project/pull/213200) | — | excluded | no linked fixing issue |
| middle | [#213197](https://github.com/llvm/llvm-project/pull/213197) | — | excluded | no linked fixing issue |
| middle | [#213161](https://github.com/llvm/llvm-project/pull/213161) | — | excluded | no linked fixing issue |
| middle | [#213142](https://github.com/llvm/llvm-project/pull/213142) | — | excluded | no linked fixing issue |
| middle | [#213131](https://github.com/llvm/llvm-project/pull/213131) | — | excluded | no linked fixing issue |
| middle | [#213080](https://github.com/llvm/llvm-project/pull/213080) | — | excluded | no linked fixing issue |
| middle | [#213079](https://github.com/llvm/llvm-project/pull/213079) | — | excluded | no linked fixing issue |
| middle | [#213067](https://github.com/llvm/llvm-project/pull/213067) | — | excluded | no linked fixing issue |
| middle | [#213056](https://github.com/llvm/llvm-project/pull/213056) | — | excluded | no linked fixing issue |
| middle | [#213054](https://github.com/llvm/llvm-project/pull/213054) | — | excluded | no linked fixing issue |
| middle | [#213050](https://github.com/llvm/llvm-project/pull/213050) | #212993 | ready_for_reproduction | drafts/middle/212993.json |
| middle | [#213049](https://github.com/llvm/llvm-project/pull/213049) | — | excluded | no linked fixing issue |
| middle | [#213040](https://github.com/llvm/llvm-project/pull/213040) | — | excluded | no linked fixing issue |
| middle | [#213034](https://github.com/llvm/llvm-project/pull/213034) | #212983 | ready_for_reproduction | drafts/middle/212983.json |
| middle | [#213028](https://github.com/llvm/llvm-project/pull/213028) | — | excluded | no linked fixing issue |
| middle | [#213016](https://github.com/llvm/llvm-project/pull/213016) | — | excluded | no linked fixing issue |
| middle | [#213012](https://github.com/llvm/llvm-project/pull/213012) | — | excluded | no linked fixing issue |
| middle | [#213008](https://github.com/llvm/llvm-project/pull/213008) | — | excluded | no linked fixing issue |
| middle | [#213002](https://github.com/llvm/llvm-project/pull/213002) | — | excluded | no linked fixing issue |
| middle | [#212982](https://github.com/llvm/llvm-project/pull/212982) | — | excluded | no linked fixing issue |
| middle | [#212973](https://github.com/llvm/llvm-project/pull/212973) | #212811 | ready_for_reproduction | drafts/middle/212811.json |
| middle | [#212957](https://github.com/llvm/llvm-project/pull/212957) | — | excluded | no linked fixing issue |
| middle | [#212938](https://github.com/llvm/llvm-project/pull/212938) | — | excluded | no linked fixing issue |
| middle | [#212927](https://github.com/llvm/llvm-project/pull/212927) | — | excluded | no linked fixing issue |
| middle | [#212868](https://github.com/llvm/llvm-project/pull/212868) | — | excluded | no linked fixing issue |
| middle | [#212837](https://github.com/llvm/llvm-project/pull/212837) | — | excluded | no linked fixing issue |
| middle | [#212812](https://github.com/llvm/llvm-project/pull/212812) | — | excluded | no linked fixing issue |
| middle | [#212808](https://github.com/llvm/llvm-project/pull/212808) | — | excluded | no linked fixing issue |
| middle | [#212802](https://github.com/llvm/llvm-project/pull/212802) | — | excluded | no linked fixing issue |
| middle | [#212794](https://github.com/llvm/llvm-project/pull/212794) | — | excluded | no linked fixing issue |
| middle | [#212773](https://github.com/llvm/llvm-project/pull/212773) | — | excluded | no linked fixing issue |
| middle | [#212769](https://github.com/llvm/llvm-project/pull/212769) | — | excluded | no linked fixing issue |
| middle | [#212759](https://github.com/llvm/llvm-project/pull/212759) | — | excluded | no linked fixing issue |
| middle | [#212738](https://github.com/llvm/llvm-project/pull/212738) | — | excluded | no linked fixing issue |
| middle | [#212679](https://github.com/llvm/llvm-project/pull/212679) | — | excluded | no linked fixing issue |
| middle | [#212672](https://github.com/llvm/llvm-project/pull/212672) | — | excluded | no linked fixing issue |
| middle | [#212658](https://github.com/llvm/llvm-project/pull/212658) | — | excluded | no linked fixing issue |
| middle | [#212640](https://github.com/llvm/llvm-project/pull/212640) | — | excluded | no linked fixing issue |
| middle | [#212631](https://github.com/llvm/llvm-project/pull/212631) | — | excluded | no linked fixing issue |
| middle | [#212609](https://github.com/llvm/llvm-project/pull/212609) | — | excluded | no linked fixing issue |
| middle | [#212592](https://github.com/llvm/llvm-project/pull/212592) | — | excluded | no linked fixing issue |
| middle | [#212552](https://github.com/llvm/llvm-project/pull/212552) | #212542 | ready_for_reproduction | drafts/middle/212542.json |
| middle | [#212540](https://github.com/llvm/llvm-project/pull/212540) | — | excluded | no linked fixing issue |
| middle | [#212520](https://github.com/llvm/llvm-project/pull/212520) | — | excluded | no linked fixing issue |
| middle | [#212512](https://github.com/llvm/llvm-project/pull/212512) | — | excluded | no linked fixing issue |
| middle | [#212511](https://github.com/llvm/llvm-project/pull/212511) | — | excluded | no linked fixing issue |
| middle | [#212501](https://github.com/llvm/llvm-project/pull/212501) | — | excluded | no linked fixing issue |
| middle | [#212463](https://github.com/llvm/llvm-project/pull/212463) | — | excluded | no linked fixing issue |
| middle | [#212454](https://github.com/llvm/llvm-project/pull/212454) | — | excluded | no linked fixing issue |
| middle | [#212441](https://github.com/llvm/llvm-project/pull/212441) | — | excluded | no linked fixing issue |
| middle | [#212439](https://github.com/llvm/llvm-project/pull/212439) | — | excluded | no linked fixing issue |
| middle | [#212414](https://github.com/llvm/llvm-project/pull/212414) | — | excluded | no linked fixing issue |
| middle | [#212400](https://github.com/llvm/llvm-project/pull/212400) | — | excluded | no linked fixing issue |
| middle | [#212380](https://github.com/llvm/llvm-project/pull/212380) | #212220 | ready_for_reproduction | drafts/middle/212220.json |
| middle | [#212358](https://github.com/llvm/llvm-project/pull/212358) | — | excluded | no linked fixing issue |
| middle | [#212348](https://github.com/llvm/llvm-project/pull/212348) | — | excluded | no linked fixing issue |
| middle | [#212332](https://github.com/llvm/llvm-project/pull/212332) | — | excluded | no linked fixing issue |
| middle | [#212309](https://github.com/llvm/llvm-project/pull/212309) | #212300 | ready_for_reproduction | drafts/middle/212300.json |
| middle | [#212291](https://github.com/llvm/llvm-project/pull/212291) | — | excluded | no linked fixing issue |
| middle | [#212289](https://github.com/llvm/llvm-project/pull/212289) | — | excluded | no linked fixing issue |
| middle | [#212287](https://github.com/llvm/llvm-project/pull/212287) | — | excluded | no linked fixing issue |
| middle | [#212269](https://github.com/llvm/llvm-project/pull/212269) | — | excluded | no linked fixing issue |
| middle | [#212259](https://github.com/llvm/llvm-project/pull/212259) | — | excluded | no linked fixing issue |
| middle | [#212246](https://github.com/llvm/llvm-project/pull/212246) | — | excluded | no linked fixing issue |
| middle | [#212234](https://github.com/llvm/llvm-project/pull/212234) | #212165 | ready_for_reproduction | drafts/middle/212165.json |
| middle | [#212233](https://github.com/llvm/llvm-project/pull/212233) | — | excluded | no linked fixing issue |
| middle | [#212216](https://github.com/llvm/llvm-project/pull/212216) | #189949 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#212192](https://github.com/llvm/llvm-project/pull/212192) | — | excluded | no linked fixing issue |
| middle | [#212151](https://github.com/llvm/llvm-project/pull/212151) | — | excluded | no linked fixing issue |
| middle | [#212149](https://github.com/llvm/llvm-project/pull/212149) | — | excluded | no linked fixing issue |
| middle | [#212145](https://github.com/llvm/llvm-project/pull/212145) | — | excluded | no linked fixing issue |
| middle | [#212140](https://github.com/llvm/llvm-project/pull/212140) | — | excluded | no linked fixing issue |
| middle | [#212130](https://github.com/llvm/llvm-project/pull/212130) | — | excluded | no linked fixing issue |
| middle | [#212101](https://github.com/llvm/llvm-project/pull/212101) | — | excluded | no linked fixing issue |
| middle | [#212098](https://github.com/llvm/llvm-project/pull/212098) | — | excluded | no linked fixing issue |
| middle | [#212095](https://github.com/llvm/llvm-project/pull/212095) | — | excluded | no linked fixing issue |
| middle | [#212063](https://github.com/llvm/llvm-project/pull/212063) | — | excluded | no linked fixing issue |
| middle | [#212060](https://github.com/llvm/llvm-project/pull/212060) | — | excluded | no linked fixing issue |
| middle | [#212038](https://github.com/llvm/llvm-project/pull/212038) | — | excluded | no linked fixing issue |
| middle | [#212035](https://github.com/llvm/llvm-project/pull/212035) | — | excluded | no linked fixing issue |
| middle | [#212030](https://github.com/llvm/llvm-project/pull/212030) | — | excluded | no linked fixing issue |
| middle | [#212025](https://github.com/llvm/llvm-project/pull/212025) | — | excluded | no linked fixing issue |
| middle | [#212023](https://github.com/llvm/llvm-project/pull/212023) | — | excluded | no linked fixing issue |
| middle | [#212022](https://github.com/llvm/llvm-project/pull/212022) | — | excluded | no linked fixing issue |
| middle | [#212018](https://github.com/llvm/llvm-project/pull/212018) | — | excluded | no linked fixing issue |
| middle | [#212017](https://github.com/llvm/llvm-project/pull/212017) | — | excluded | no linked fixing issue |
| middle | [#212008](https://github.com/llvm/llvm-project/pull/212008) | — | excluded | no linked fixing issue |
| middle | [#212006](https://github.com/llvm/llvm-project/pull/212006) | — | excluded | no linked fixing issue |
| middle | [#211996](https://github.com/llvm/llvm-project/pull/211996) | — | excluded | no linked fixing issue |
| middle | [#211995](https://github.com/llvm/llvm-project/pull/211995) | — | excluded | no linked fixing issue |
| middle | [#211994](https://github.com/llvm/llvm-project/pull/211994) | — | excluded | no linked fixing issue |
| middle | [#211993](https://github.com/llvm/llvm-project/pull/211993) | #208786 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#211991](https://github.com/llvm/llvm-project/pull/211991) | — | excluded | no linked fixing issue |
| middle | [#211988](https://github.com/llvm/llvm-project/pull/211988) | — | excluded | no linked fixing issue |
| middle | [#211987](https://github.com/llvm/llvm-project/pull/211987) | — | excluded | no linked fixing issue |
| middle | [#211971](https://github.com/llvm/llvm-project/pull/211971) | — | excluded | no linked fixing issue |
| middle | [#211970](https://github.com/llvm/llvm-project/pull/211970) | — | excluded | no linked fixing issue |
| middle | [#211965](https://github.com/llvm/llvm-project/pull/211965) | #209022 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#211960](https://github.com/llvm/llvm-project/pull/211960) | #211962 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#211931](https://github.com/llvm/llvm-project/pull/211931) | — | excluded | no linked fixing issue |
| middle | [#211916](https://github.com/llvm/llvm-project/pull/211916) | — | excluded | no linked fixing issue |
| middle | [#211905](https://github.com/llvm/llvm-project/pull/211905) | — | excluded | no linked fixing issue |
| middle | [#211901](https://github.com/llvm/llvm-project/pull/211901) | — | excluded | no linked fixing issue |
| middle | [#211899](https://github.com/llvm/llvm-project/pull/211899) | — | excluded | no linked fixing issue |
| middle | [#211895](https://github.com/llvm/llvm-project/pull/211895) | — | excluded | no linked fixing issue |
| middle | [#211891](https://github.com/llvm/llvm-project/pull/211891) | — | excluded | no linked fixing issue |
| middle | [#211887](https://github.com/llvm/llvm-project/pull/211887) | — | excluded | no linked fixing issue |
| middle | [#211874](https://github.com/llvm/llvm-project/pull/211874) | — | excluded | no linked fixing issue |
| middle | [#211864](https://github.com/llvm/llvm-project/pull/211864) | — | excluded | no linked fixing issue |
| middle | [#211858](https://github.com/llvm/llvm-project/pull/211858) | — | excluded | no linked fixing issue |
| middle | [#211852](https://github.com/llvm/llvm-project/pull/211852) | — | excluded | no linked fixing issue |
| middle | [#211824](https://github.com/llvm/llvm-project/pull/211824) | — | excluded | no linked fixing issue |
| middle | [#211820](https://github.com/llvm/llvm-project/pull/211820) | — | excluded | no linked fixing issue |
| middle | [#211810](https://github.com/llvm/llvm-project/pull/211810) | — | excluded | no linked fixing issue |
| middle | [#211808](https://github.com/llvm/llvm-project/pull/211808) | — | excluded | no linked fixing issue |
| middle | [#211802](https://github.com/llvm/llvm-project/pull/211802) | — | excluded | no linked fixing issue |
| middle | [#211769](https://github.com/llvm/llvm-project/pull/211769) | — | excluded | no linked fixing issue |
| middle | [#211765](https://github.com/llvm/llvm-project/pull/211765) | — | excluded | no linked fixing issue |
| middle | [#211763](https://github.com/llvm/llvm-project/pull/211763) | — | excluded | no linked fixing issue |
| middle | [#211717](https://github.com/llvm/llvm-project/pull/211717) | — | excluded | no linked fixing issue |
| middle | [#211715](https://github.com/llvm/llvm-project/pull/211715) | — | excluded | no linked fixing issue |
| middle | [#211711](https://github.com/llvm/llvm-project/pull/211711) | — | excluded | no linked fixing issue |
| middle | [#211691](https://github.com/llvm/llvm-project/pull/211691) | #104392 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#211670](https://github.com/llvm/llvm-project/pull/211670) | — | excluded | no linked fixing issue |
| middle | [#211664](https://github.com/llvm/llvm-project/pull/211664) | — | excluded | no linked fixing issue |
| middle | [#211662](https://github.com/llvm/llvm-project/pull/211662) | — | excluded | no linked fixing issue |
| middle | [#211639](https://github.com/llvm/llvm-project/pull/211639) | #99126 | excluded | no changed lit test |
| middle | [#211635](https://github.com/llvm/llvm-project/pull/211635) | — | excluded | no linked fixing issue |
| middle | [#211600](https://github.com/llvm/llvm-project/pull/211600) | — | excluded | no linked fixing issue |
| middle | [#211594](https://github.com/llvm/llvm-project/pull/211594) | — | excluded | no linked fixing issue |
| middle | [#211588](https://github.com/llvm/llvm-project/pull/211588) | — | excluded | no linked fixing issue |
| middle | [#211584](https://github.com/llvm/llvm-project/pull/211584) | — | excluded | no linked fixing issue |
| middle | [#211573](https://github.com/llvm/llvm-project/pull/211573) | — | excluded | no linked fixing issue |
| middle | [#211550](https://github.com/llvm/llvm-project/pull/211550) | — | excluded | no linked fixing issue |
| middle | [#211530](https://github.com/llvm/llvm-project/pull/211530) | #210948 | ready_for_reproduction | drafts/middle/210948.json |
| middle | [#211524](https://github.com/llvm/llvm-project/pull/211524) | — | excluded | no linked fixing issue |
| middle | [#211516](https://github.com/llvm/llvm-project/pull/211516) | — | excluded | no linked fixing issue |
| middle | [#211508](https://github.com/llvm/llvm-project/pull/211508) | — | excluded | no linked fixing issue |
| middle | [#211507](https://github.com/llvm/llvm-project/pull/211507) | — | excluded | no linked fixing issue |
| middle | [#211485](https://github.com/llvm/llvm-project/pull/211485) | — | excluded | no linked fixing issue |
| middle | [#211478](https://github.com/llvm/llvm-project/pull/211478) | — | excluded | no linked fixing issue |
| middle | [#211471](https://github.com/llvm/llvm-project/pull/211471) | — | excluded | no linked fixing issue |
| middle | [#211461](https://github.com/llvm/llvm-project/pull/211461) | — | excluded | no linked fixing issue |
| middle | [#211446](https://github.com/llvm/llvm-project/pull/211446) | #135425 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#211427](https://github.com/llvm/llvm-project/pull/211427) | — | excluded | no linked fixing issue |
| middle | [#211425](https://github.com/llvm/llvm-project/pull/211425) | — | excluded | no linked fixing issue |
| middle | [#211414](https://github.com/llvm/llvm-project/pull/211414) | — | excluded | no linked fixing issue |
| middle | [#211413](https://github.com/llvm/llvm-project/pull/211413) | #210137 | ready_for_reproduction | drafts/middle/210137.json |
| middle | [#211373](https://github.com/llvm/llvm-project/pull/211373) | — | excluded | no linked fixing issue |
| middle | [#211367](https://github.com/llvm/llvm-project/pull/211367) | — | excluded | no linked fixing issue |
| middle | [#211360](https://github.com/llvm/llvm-project/pull/211360) | — | excluded | no linked fixing issue |
| middle | [#211341](https://github.com/llvm/llvm-project/pull/211341) | — | excluded | no linked fixing issue |
| middle | [#211315](https://github.com/llvm/llvm-project/pull/211315) | — | excluded | no linked fixing issue |
| middle | [#211291](https://github.com/llvm/llvm-project/pull/211291) | — | excluded | no linked fixing issue |
| middle | [#211287](https://github.com/llvm/llvm-project/pull/211287) | #211132 | ready_for_reproduction | drafts/middle/211132.json |
| middle | [#211280](https://github.com/llvm/llvm-project/pull/211280) | — | excluded | no linked fixing issue |
| middle | [#211274](https://github.com/llvm/llvm-project/pull/211274) | — | excluded | no linked fixing issue |
| middle | [#211259](https://github.com/llvm/llvm-project/pull/211259) | — | excluded | no linked fixing issue |
| middle | [#211251](https://github.com/llvm/llvm-project/pull/211251) | — | excluded | no linked fixing issue |
| middle | [#211249](https://github.com/llvm/llvm-project/pull/211249) | — | excluded | no linked fixing issue |
| middle | [#211246](https://github.com/llvm/llvm-project/pull/211246) | — | excluded | no linked fixing issue |
| middle | [#211245](https://github.com/llvm/llvm-project/pull/211245) | — | excluded | no linked fixing issue |
| middle | [#211244](https://github.com/llvm/llvm-project/pull/211244) | — | excluded | no linked fixing issue |
| middle | [#211239](https://github.com/llvm/llvm-project/pull/211239) | — | excluded | no linked fixing issue |
| middle | [#211236](https://github.com/llvm/llvm-project/pull/211236) | — | excluded | no linked fixing issue |
| middle | [#211226](https://github.com/llvm/llvm-project/pull/211226) | — | excluded | no linked fixing issue |
| middle | [#211211](https://github.com/llvm/llvm-project/pull/211211) | — | excluded | no linked fixing issue |
| middle | [#211210](https://github.com/llvm/llvm-project/pull/211210) | — | excluded | no linked fixing issue |
| middle | [#211202](https://github.com/llvm/llvm-project/pull/211202) | #210890 | ready_for_reproduction | drafts/middle/210890.json |
| middle | [#211193](https://github.com/llvm/llvm-project/pull/211193) | — | excluded | no linked fixing issue |
| middle | [#211189](https://github.com/llvm/llvm-project/pull/211189) | — | excluded | no linked fixing issue |
| middle | [#211184](https://github.com/llvm/llvm-project/pull/211184) | — | excluded | no linked fixing issue |
| middle | [#211169](https://github.com/llvm/llvm-project/pull/211169) | #211034 | ready_for_reproduction | drafts/middle/211034.json |
| middle | [#211167](https://github.com/llvm/llvm-project/pull/211167) | #194940 | ready_for_reproduction | drafts/middle/194940.json |
| middle | [#211163](https://github.com/llvm/llvm-project/pull/211163) | — | excluded | no linked fixing issue |
| middle | [#211115](https://github.com/llvm/llvm-project/pull/211115) | — | excluded | no linked fixing issue |
| middle | [#211113](https://github.com/llvm/llvm-project/pull/211113) | — | excluded | no linked fixing issue |
| middle | [#211096](https://github.com/llvm/llvm-project/pull/211096) | #207572 | ready_for_reproduction | drafts/middle/207572.json |
| middle | [#211091](https://github.com/llvm/llvm-project/pull/211091) | — | excluded | no linked fixing issue |
| middle | [#211089](https://github.com/llvm/llvm-project/pull/211089) | — | excluded | no linked fixing issue |
| middle | [#211087](https://github.com/llvm/llvm-project/pull/211087) | — | excluded | no linked fixing issue |
| middle | [#211086](https://github.com/llvm/llvm-project/pull/211086) | — | excluded | no linked fixing issue |
| middle | [#211083](https://github.com/llvm/llvm-project/pull/211083) | — | excluded | no linked fixing issue |
| middle | [#211081](https://github.com/llvm/llvm-project/pull/211081) | — | excluded | no linked fixing issue |
| middle | [#211080](https://github.com/llvm/llvm-project/pull/211080) | — | excluded | no linked fixing issue |
| middle | [#211057](https://github.com/llvm/llvm-project/pull/211057) | — | excluded | no linked fixing issue |
| middle | [#211046](https://github.com/llvm/llvm-project/pull/211046) | — | excluded | no linked fixing issue |
| middle | [#211040](https://github.com/llvm/llvm-project/pull/211040) | — | excluded | no linked fixing issue |
| middle | [#211016](https://github.com/llvm/llvm-project/pull/211016) | — | excluded | no linked fixing issue |
| middle | [#211013](https://github.com/llvm/llvm-project/pull/211013) | — | excluded | no linked fixing issue |
| middle | [#210994](https://github.com/llvm/llvm-project/pull/210994) | — | excluded | no linked fixing issue |
| middle | [#210986](https://github.com/llvm/llvm-project/pull/210986) | #209758 | excluded | no target-family production source change |
| middle | [#210984](https://github.com/llvm/llvm-project/pull/210984) | — | excluded | no linked fixing issue |
| middle | [#210979](https://github.com/llvm/llvm-project/pull/210979) | — | excluded | no linked fixing issue |
| middle | [#210978](https://github.com/llvm/llvm-project/pull/210978) | — | excluded | no linked fixing issue |
| middle | [#210965](https://github.com/llvm/llvm-project/pull/210965) | #210849 | ready_for_reproduction | drafts/middle/210849.json |
| middle | [#210961](https://github.com/llvm/llvm-project/pull/210961) | — | excluded | no linked fixing issue |
| middle | [#210957](https://github.com/llvm/llvm-project/pull/210957) | #201065 | ready_for_reproduction | drafts/middle/201065.json |
| middle | [#210932](https://github.com/llvm/llvm-project/pull/210932) | — | excluded | no linked fixing issue |
| middle | [#210923](https://github.com/llvm/llvm-project/pull/210923) | — | excluded | no linked fixing issue |
| middle | [#210919](https://github.com/llvm/llvm-project/pull/210919) | — | excluded | no linked fixing issue |
| middle | [#210915](https://github.com/llvm/llvm-project/pull/210915) | — | excluded | no linked fixing issue |
| middle | [#210911](https://github.com/llvm/llvm-project/pull/210911) | — | excluded | no linked fixing issue |
| middle | [#210904](https://github.com/llvm/llvm-project/pull/210904) | #210903 | ready_for_reproduction | drafts/middle/210903.json |
| middle | [#210900](https://github.com/llvm/llvm-project/pull/210900) | — | excluded | no linked fixing issue |
| middle | [#210892](https://github.com/llvm/llvm-project/pull/210892) | — | excluded | no linked fixing issue |
| middle | [#210835](https://github.com/llvm/llvm-project/pull/210835) | — | excluded | no linked fixing issue |
| middle | [#210828](https://github.com/llvm/llvm-project/pull/210828) | — | excluded | no linked fixing issue |
| middle | [#210821](https://github.com/llvm/llvm-project/pull/210821) | — | excluded | no linked fixing issue |
| middle | [#210818](https://github.com/llvm/llvm-project/pull/210818) | — | excluded | no linked fixing issue |
| middle | [#210817](https://github.com/llvm/llvm-project/pull/210817) | — | excluded | no linked fixing issue |
| middle | [#210816](https://github.com/llvm/llvm-project/pull/210816) | — | excluded | no linked fixing issue |
| middle | [#210811](https://github.com/llvm/llvm-project/pull/210811) | — | excluded | no linked fixing issue |
| middle | [#210771](https://github.com/llvm/llvm-project/pull/210771) | — | excluded | no linked fixing issue |
| middle | [#210759](https://github.com/llvm/llvm-project/pull/210759) | — | excluded | no linked fixing issue |
| middle | [#210744](https://github.com/llvm/llvm-project/pull/210744) | — | excluded | no linked fixing issue |
| middle | [#210713](https://github.com/llvm/llvm-project/pull/210713) | — | excluded | no linked fixing issue |
| middle | [#210712](https://github.com/llvm/llvm-project/pull/210712) | — | excluded | no linked fixing issue |
| middle | [#210708](https://github.com/llvm/llvm-project/pull/210708) | — | excluded | no linked fixing issue |
| middle | [#210707](https://github.com/llvm/llvm-project/pull/210707) | — | excluded | no linked fixing issue |
| middle | [#210701](https://github.com/llvm/llvm-project/pull/210701) | — | excluded | no linked fixing issue |
| middle | [#210690](https://github.com/llvm/llvm-project/pull/210690) | — | excluded | no linked fixing issue |
| middle | [#210680](https://github.com/llvm/llvm-project/pull/210680) | — | excluded | no linked fixing issue |
| middle | [#210674](https://github.com/llvm/llvm-project/pull/210674) | — | excluded | no linked fixing issue |
| middle | [#210669](https://github.com/llvm/llvm-project/pull/210669) | — | excluded | no linked fixing issue |
| middle | [#210667](https://github.com/llvm/llvm-project/pull/210667) | #208092 | ready_for_reproduction | drafts/middle/208092.json |
| middle | [#210666](https://github.com/llvm/llvm-project/pull/210666) | — | excluded | no linked fixing issue |
| middle | [#210653](https://github.com/llvm/llvm-project/pull/210653) | — | excluded | no linked fixing issue |
| middle | [#210651](https://github.com/llvm/llvm-project/pull/210651) | — | excluded | no linked fixing issue |
| middle | [#210648](https://github.com/llvm/llvm-project/pull/210648) | — | excluded | no linked fixing issue |
| middle | [#210627](https://github.com/llvm/llvm-project/pull/210627) | — | excluded | no linked fixing issue |
| middle | [#210623](https://github.com/llvm/llvm-project/pull/210623) | #207880 | ready_for_reproduction | drafts/middle/207880.json |
| middle | [#210606](https://github.com/llvm/llvm-project/pull/210606) | #210605 | ready_for_reproduction | drafts/middle/210605.json |
| middle | [#210598](https://github.com/llvm/llvm-project/pull/210598) | — | excluded | no linked fixing issue |
| middle | [#210596](https://github.com/llvm/llvm-project/pull/210596) | — | excluded | no linked fixing issue |
| middle | [#210593](https://github.com/llvm/llvm-project/pull/210593) | — | excluded | no linked fixing issue |
| middle | [#210545](https://github.com/llvm/llvm-project/pull/210545) | — | excluded | no linked fixing issue |
| middle | [#210544](https://github.com/llvm/llvm-project/pull/210544) | #207882 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#210543](https://github.com/llvm/llvm-project/pull/210543) | — | excluded | no linked fixing issue |
| middle | [#210540](https://github.com/llvm/llvm-project/pull/210540) | — | excluded | no linked fixing issue |
| middle | [#210499](https://github.com/llvm/llvm-project/pull/210499) | — | excluded | no linked fixing issue |
| middle | [#210491](https://github.com/llvm/llvm-project/pull/210491) | — | excluded | no linked fixing issue |
| middle | [#210464](https://github.com/llvm/llvm-project/pull/210464) | #210342 | ready_for_reproduction | drafts/middle/210342.json |
| middle | [#210455](https://github.com/llvm/llvm-project/pull/210455) | — | excluded | no linked fixing issue |
| middle | [#210432](https://github.com/llvm/llvm-project/pull/210432) | — | excluded | no linked fixing issue |
| middle | [#210423](https://github.com/llvm/llvm-project/pull/210423) | — | excluded | no linked fixing issue |
| middle | [#210387](https://github.com/llvm/llvm-project/pull/210387) | #208778 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#210386](https://github.com/llvm/llvm-project/pull/210386) | — | excluded | no linked fixing issue |
| middle | [#210362](https://github.com/llvm/llvm-project/pull/210362) | — | excluded | no linked fixing issue |
| middle | [#210333](https://github.com/llvm/llvm-project/pull/210333) | — | excluded | no linked fixing issue |
| middle | [#210332](https://github.com/llvm/llvm-project/pull/210332) | — | excluded | no linked fixing issue |
| middle | [#210323](https://github.com/llvm/llvm-project/pull/210323) | — | excluded | no linked fixing issue |
| middle | [#210301](https://github.com/llvm/llvm-project/pull/210301) | — | excluded | no linked fixing issue |
| middle | [#210293](https://github.com/llvm/llvm-project/pull/210293) | — | excluded | no linked fixing issue |
| middle | [#210278](https://github.com/llvm/llvm-project/pull/210278) | — | excluded | no linked fixing issue |
| middle | [#210262](https://github.com/llvm/llvm-project/pull/210262) | — | excluded | no linked fixing issue |
| middle | [#210216](https://github.com/llvm/llvm-project/pull/210216) | — | excluded | no linked fixing issue |
| middle | [#210205](https://github.com/llvm/llvm-project/pull/210205) | #210177 | ready_for_reproduction | drafts/middle/210177.json |
| middle | [#210204](https://github.com/llvm/llvm-project/pull/210204) | — | excluded | no linked fixing issue |
| middle | [#210194](https://github.com/llvm/llvm-project/pull/210194) | — | excluded | no linked fixing issue |
| middle | [#210188](https://github.com/llvm/llvm-project/pull/210188) | — | excluded | no linked fixing issue |
| middle | [#210184](https://github.com/llvm/llvm-project/pull/210184) | — | excluded | no linked fixing issue |
| middle | [#210173](https://github.com/llvm/llvm-project/pull/210173) | — | excluded | no linked fixing issue |
| middle | [#210159](https://github.com/llvm/llvm-project/pull/210159) | — | excluded | no linked fixing issue |
| middle | [#210152](https://github.com/llvm/llvm-project/pull/210152) | #210093 | ready_for_reproduction | drafts/middle/210093.json |
| middle | [#210145](https://github.com/llvm/llvm-project/pull/210145) | — | excluded | no linked fixing issue |
| middle | [#210139](https://github.com/llvm/llvm-project/pull/210139) | — | excluded | no linked fixing issue |
| middle | [#210130](https://github.com/llvm/llvm-project/pull/210130) | — | excluded | no linked fixing issue |
| middle | [#210117](https://github.com/llvm/llvm-project/pull/210117) | — | excluded | no linked fixing issue |
| middle | [#210113](https://github.com/llvm/llvm-project/pull/210113) | — | excluded | no linked fixing issue |
| middle | [#210086](https://github.com/llvm/llvm-project/pull/210086) | — | excluded | no linked fixing issue |
| middle | [#210084](https://github.com/llvm/llvm-project/pull/210084) | #154144 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#210082](https://github.com/llvm/llvm-project/pull/210082) | — | excluded | no linked fixing issue |
| middle | [#210079](https://github.com/llvm/llvm-project/pull/210079) | — | excluded | no linked fixing issue |
| middle | [#210077](https://github.com/llvm/llvm-project/pull/210077) | #93414 | ready_for_reproduction | drafts/middle/93414.json |
| middle | [#210074](https://github.com/llvm/llvm-project/pull/210074) | #207572 | ready_for_reproduction | drafts/middle/207572-3f928aec54e2.json |
| middle | [#210063](https://github.com/llvm/llvm-project/pull/210063) | — | excluded | no linked fixing issue |
| middle | [#210059](https://github.com/llvm/llvm-project/pull/210059) | — | excluded | no linked fixing issue |
| middle | [#210058](https://github.com/llvm/llvm-project/pull/210058) | — | excluded | no linked fixing issue |
| middle | [#210051](https://github.com/llvm/llvm-project/pull/210051) | — | excluded | no linked fixing issue |
| middle | [#210045](https://github.com/llvm/llvm-project/pull/210045) | — | excluded | no linked fixing issue |
| middle | [#210033](https://github.com/llvm/llvm-project/pull/210033) | — | excluded | no linked fixing issue |
| middle | [#210016](https://github.com/llvm/llvm-project/pull/210016) | — | excluded | no linked fixing issue |
| middle | [#210011](https://github.com/llvm/llvm-project/pull/210011) | — | excluded | no linked fixing issue |
| middle | [#209990](https://github.com/llvm/llvm-project/pull/209990) | — | excluded | no linked fixing issue |
| middle | [#209987](https://github.com/llvm/llvm-project/pull/209987) | — | excluded | no linked fixing issue |
| middle | [#209981](https://github.com/llvm/llvm-project/pull/209981) | — | excluded | no linked fixing issue |
| middle | [#209973](https://github.com/llvm/llvm-project/pull/209973) | — | excluded | no linked fixing issue |
| middle | [#209953](https://github.com/llvm/llvm-project/pull/209953) | — | excluded | no linked fixing issue |
| middle | [#209951](https://github.com/llvm/llvm-project/pull/209951) | — | excluded | no linked fixing issue |
| middle | [#209931](https://github.com/llvm/llvm-project/pull/209931) | — | excluded | no linked fixing issue |
| middle | [#209909](https://github.com/llvm/llvm-project/pull/209909) | — | excluded | no linked fixing issue |
| middle | [#209886](https://github.com/llvm/llvm-project/pull/209886) | — | excluded | no linked fixing issue |
| middle | [#209885](https://github.com/llvm/llvm-project/pull/209885) | — | excluded | no linked fixing issue |
| middle | [#209883](https://github.com/llvm/llvm-project/pull/209883) | — | excluded | no linked fixing issue |
| middle | [#209880](https://github.com/llvm/llvm-project/pull/209880) | — | excluded | no linked fixing issue |
| middle | [#209878](https://github.com/llvm/llvm-project/pull/209878) | — | excluded | no linked fixing issue |
| middle | [#209867](https://github.com/llvm/llvm-project/pull/209867) | — | excluded | no linked fixing issue |
| middle | [#209863](https://github.com/llvm/llvm-project/pull/209863) | — | excluded | no linked fixing issue |
| middle | [#209847](https://github.com/llvm/llvm-project/pull/209847) | — | excluded | no linked fixing issue |
| middle | [#209844](https://github.com/llvm/llvm-project/pull/209844) | — | excluded | no linked fixing issue |
| middle | [#209835](https://github.com/llvm/llvm-project/pull/209835) | — | excluded | no linked fixing issue |
| middle | [#209824](https://github.com/llvm/llvm-project/pull/209824) | — | excluded | no linked fixing issue |
| middle | [#209820](https://github.com/llvm/llvm-project/pull/209820) | #201534 | ready_for_reproduction | drafts/middle/201534.json |
| middle | [#209815](https://github.com/llvm/llvm-project/pull/209815) | — | excluded | no linked fixing issue |
| middle | [#209802](https://github.com/llvm/llvm-project/pull/209802) | — | excluded | no linked fixing issue |
| middle | [#209793](https://github.com/llvm/llvm-project/pull/209793) | — | excluded | no linked fixing issue |
| middle | [#209780](https://github.com/llvm/llvm-project/pull/209780) | — | excluded | no linked fixing issue |
| middle | [#209775](https://github.com/llvm/llvm-project/pull/209775) | — | excluded | no linked fixing issue |
| middle | [#209764](https://github.com/llvm/llvm-project/pull/209764) | — | excluded | no linked fixing issue |
| middle | [#209743](https://github.com/llvm/llvm-project/pull/209743) | — | excluded | no linked fixing issue |
| middle | [#209741](https://github.com/llvm/llvm-project/pull/209741) | — | excluded | no linked fixing issue |
| middle | [#209738](https://github.com/llvm/llvm-project/pull/209738) | #209511 | excluded | more than 1500 changed lines |
| middle | [#209684](https://github.com/llvm/llvm-project/pull/209684) | — | excluded | no linked fixing issue |
| middle | [#209665](https://github.com/llvm/llvm-project/pull/209665) | — | excluded | no linked fixing issue |
| middle | [#209659](https://github.com/llvm/llvm-project/pull/209659) | — | excluded | no linked fixing issue |
| middle | [#209654](https://github.com/llvm/llvm-project/pull/209654) | — | excluded | no linked fixing issue |
| middle | [#209652](https://github.com/llvm/llvm-project/pull/209652) | — | excluded | no linked fixing issue |
| middle | [#209642](https://github.com/llvm/llvm-project/pull/209642) | — | excluded | no linked fixing issue |
| middle | [#209623](https://github.com/llvm/llvm-project/pull/209623) | — | excluded | no linked fixing issue |
| middle | [#209615](https://github.com/llvm/llvm-project/pull/209615) | — | excluded | no linked fixing issue |
| middle | [#209612](https://github.com/llvm/llvm-project/pull/209612) | — | excluded | no linked fixing issue |
| middle | [#209594](https://github.com/llvm/llvm-project/pull/209594) | #209444 | ready_for_reproduction | drafts/middle/209444.json |
| middle | [#209583](https://github.com/llvm/llvm-project/pull/209583) | — | excluded | no linked fixing issue |
| middle | [#209572](https://github.com/llvm/llvm-project/pull/209572) | — | excluded | no linked fixing issue |
| middle | [#209502](https://github.com/llvm/llvm-project/pull/209502) | #209159 | ready_for_reproduction | drafts/middle/209159.json |
| middle | [#209465](https://github.com/llvm/llvm-project/pull/209465) | — | excluded | no linked fixing issue |
| middle | [#209460](https://github.com/llvm/llvm-project/pull/209460) | #209159 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#209453](https://github.com/llvm/llvm-project/pull/209453) | — | excluded | no linked fixing issue |
| middle | [#209441](https://github.com/llvm/llvm-project/pull/209441) | — | excluded | no linked fixing issue |
| middle | [#209425](https://github.com/llvm/llvm-project/pull/209425) | — | excluded | no linked fixing issue |
| middle | [#209424](https://github.com/llvm/llvm-project/pull/209424) | — | excluded | no linked fixing issue |
| middle | [#209414](https://github.com/llvm/llvm-project/pull/209414) | — | excluded | no linked fixing issue |
| middle | [#209387](https://github.com/llvm/llvm-project/pull/209387) | — | excluded | no linked fixing issue |
| middle | [#209360](https://github.com/llvm/llvm-project/pull/209360) | — | excluded | no linked fixing issue |
| middle | [#209345](https://github.com/llvm/llvm-project/pull/209345) | — | excluded | no linked fixing issue |
| middle | [#209344](https://github.com/llvm/llvm-project/pull/209344) | — | excluded | no linked fixing issue |
| middle | [#209326](https://github.com/llvm/llvm-project/pull/209326) | — | excluded | no linked fixing issue |
| middle | [#209322](https://github.com/llvm/llvm-project/pull/209322) | — | excluded | no linked fixing issue |
| middle | [#209314](https://github.com/llvm/llvm-project/pull/209314) | — | excluded | no linked fixing issue |
| middle | [#209305](https://github.com/llvm/llvm-project/pull/209305) | #201534 | ready_for_reproduction | drafts/middle/201534-96a53b1c5356.json |
| middle | [#209284](https://github.com/llvm/llvm-project/pull/209284) | — | excluded | no linked fixing issue |
| middle | [#209282](https://github.com/llvm/llvm-project/pull/209282) | — | excluded | no linked fixing issue |
| middle | [#209254](https://github.com/llvm/llvm-project/pull/209254) | #99127 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#209250](https://github.com/llvm/llvm-project/pull/209250) | — | excluded | no linked fixing issue |
| middle | [#209243](https://github.com/llvm/llvm-project/pull/209243) | — | excluded | no linked fixing issue |
| middle | [#209234](https://github.com/llvm/llvm-project/pull/209234) | — | excluded | no linked fixing issue |
| middle | [#209219](https://github.com/llvm/llvm-project/pull/209219) | — | excluded | no linked fixing issue |
| middle | [#209199](https://github.com/llvm/llvm-project/pull/209199) | — | excluded | no linked fixing issue |
| middle | [#209182](https://github.com/llvm/llvm-project/pull/209182) | — | excluded | no linked fixing issue |
| middle | [#209174](https://github.com/llvm/llvm-project/pull/209174) | — | excluded | no linked fixing issue |
| middle | [#209173](https://github.com/llvm/llvm-project/pull/209173) | — | excluded | no linked fixing issue |
| middle | [#209172](https://github.com/llvm/llvm-project/pull/209172) | — | excluded | no linked fixing issue |
| middle | [#209168](https://github.com/llvm/llvm-project/pull/209168) | #207171 | ready_for_reproduction | drafts/middle/207171.json |
| middle | [#209164](https://github.com/llvm/llvm-project/pull/209164) | — | excluded | no linked fixing issue |
| middle | [#209132](https://github.com/llvm/llvm-project/pull/209132) | — | excluded | no linked fixing issue |
| middle | [#209121](https://github.com/llvm/llvm-project/pull/209121) | — | excluded | no linked fixing issue |
| middle | [#209120](https://github.com/llvm/llvm-project/pull/209120) | — | excluded | no linked fixing issue |
| middle | [#209119](https://github.com/llvm/llvm-project/pull/209119) | — | excluded | no linked fixing issue |
| middle | [#209118](https://github.com/llvm/llvm-project/pull/209118) | — | excluded | no linked fixing issue |
| middle | [#209117](https://github.com/llvm/llvm-project/pull/209117) | — | excluded | no linked fixing issue |
| middle | [#209103](https://github.com/llvm/llvm-project/pull/209103) | — | excluded | no linked fixing issue |
| middle | [#209094](https://github.com/llvm/llvm-project/pull/209094) | — | excluded | no linked fixing issue |
| middle | [#209080](https://github.com/llvm/llvm-project/pull/209080) | — | excluded | no linked fixing issue |
| middle | [#209067](https://github.com/llvm/llvm-project/pull/209067) | #209005 | ready_for_reproduction | drafts/middle/209005.json |
| middle | [#209061](https://github.com/llvm/llvm-project/pull/209061) | #209010 | ready_for_reproduction | drafts/middle/209010.json |
| middle | [#209059](https://github.com/llvm/llvm-project/pull/209059) | — | excluded | no linked fixing issue |
| middle | [#209052](https://github.com/llvm/llvm-project/pull/209052) | — | excluded | no linked fixing issue |
| middle | [#209051](https://github.com/llvm/llvm-project/pull/209051) | — | excluded | no linked fixing issue |
| middle | [#209049](https://github.com/llvm/llvm-project/pull/209049) | — | excluded | no linked fixing issue |
| middle | [#209047](https://github.com/llvm/llvm-project/pull/209047) | #209023 | ready_for_reproduction | drafts/middle/209023.json |
| middle | [#209045](https://github.com/llvm/llvm-project/pull/209045) | — | excluded | no linked fixing issue |
| middle | [#209041](https://github.com/llvm/llvm-project/pull/209041) | #208944 | ready_for_reproduction | drafts/middle/208944.json |
| middle | [#209039](https://github.com/llvm/llvm-project/pull/209039) | — | excluded | no linked fixing issue |
| middle | [#209037](https://github.com/llvm/llvm-project/pull/209037) | #201760 | ready_for_reproduction | drafts/middle/201760.json |
| middle | [#209031](https://github.com/llvm/llvm-project/pull/209031) | — | excluded | no linked fixing issue |
| middle | [#209021](https://github.com/llvm/llvm-project/pull/209021) | — | excluded | no linked fixing issue |
| middle | [#209020](https://github.com/llvm/llvm-project/pull/209020) | — | excluded | no linked fixing issue |
| middle | [#209017](https://github.com/llvm/llvm-project/pull/209017) | — | excluded | no linked fixing issue |
| middle | [#209003](https://github.com/llvm/llvm-project/pull/209003) | — | excluded | no linked fixing issue |
| middle | [#208996](https://github.com/llvm/llvm-project/pull/208996) | — | excluded | no linked fixing issue |
| middle | [#208993](https://github.com/llvm/llvm-project/pull/208993) | — | excluded | no linked fixing issue |
| middle | [#208962](https://github.com/llvm/llvm-project/pull/208962) | — | excluded | no linked fixing issue |
| middle | [#208957](https://github.com/llvm/llvm-project/pull/208957) | — | excluded | no linked fixing issue |
| middle | [#208949](https://github.com/llvm/llvm-project/pull/208949) | — | excluded | no linked fixing issue |
| middle | [#208941](https://github.com/llvm/llvm-project/pull/208941) | — | excluded | no linked fixing issue |
| middle | [#208939](https://github.com/llvm/llvm-project/pull/208939) | — | excluded | no linked fixing issue |
| middle | [#208918](https://github.com/llvm/llvm-project/pull/208918) | — | excluded | no linked fixing issue |
| middle | [#208897](https://github.com/llvm/llvm-project/pull/208897) | — | excluded | no linked fixing issue |
| middle | [#208896](https://github.com/llvm/llvm-project/pull/208896) | — | excluded | no linked fixing issue |
| middle | [#208895](https://github.com/llvm/llvm-project/pull/208895) | — | excluded | no linked fixing issue |
| middle | [#208894](https://github.com/llvm/llvm-project/pull/208894) | — | excluded | no linked fixing issue |
| middle | [#208893](https://github.com/llvm/llvm-project/pull/208893) | — | excluded | no linked fixing issue |
| middle | [#208874](https://github.com/llvm/llvm-project/pull/208874) | #207744 | ready_for_reproduction | drafts/middle/207744.json |
| middle | [#208826](https://github.com/llvm/llvm-project/pull/208826) | #204799 | ready_for_reproduction | drafts/middle/204799.json |
| middle | [#208807](https://github.com/llvm/llvm-project/pull/208807) | — | excluded | no linked fixing issue |
| middle | [#208805](https://github.com/llvm/llvm-project/pull/208805) | — | excluded | no linked fixing issue |
| middle | [#208791](https://github.com/llvm/llvm-project/pull/208791) | — | excluded | no linked fixing issue |
| middle | [#208755](https://github.com/llvm/llvm-project/pull/208755) | — | excluded | no linked fixing issue |
| middle | [#208724](https://github.com/llvm/llvm-project/pull/208724) | #208761 | excluded | no target-family production source change; no changed lit test; no concrete reproducer signal |
| middle | [#208710](https://github.com/llvm/llvm-project/pull/208710) | — | excluded | no linked fixing issue |
| middle | [#208686](https://github.com/llvm/llvm-project/pull/208686) | — | excluded | no linked fixing issue |
| middle | [#208685](https://github.com/llvm/llvm-project/pull/208685) | — | excluded | no linked fixing issue |
| middle | [#208631](https://github.com/llvm/llvm-project/pull/208631) | — | excluded | no linked fixing issue |
| middle | [#208630](https://github.com/llvm/llvm-project/pull/208630) | — | excluded | no linked fixing issue |
| middle | [#208627](https://github.com/llvm/llvm-project/pull/208627) | — | excluded | no linked fixing issue |
| middle | [#208614](https://github.com/llvm/llvm-project/pull/208614) | — | excluded | no linked fixing issue |
| middle | [#208605](https://github.com/llvm/llvm-project/pull/208605) | — | excluded | no linked fixing issue |
| middle | [#208585](https://github.com/llvm/llvm-project/pull/208585) | #208437 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#208547](https://github.com/llvm/llvm-project/pull/208547) | — | excluded | no linked fixing issue |
| middle | [#208514](https://github.com/llvm/llvm-project/pull/208514) | — | excluded | no linked fixing issue |
| middle | [#208512](https://github.com/llvm/llvm-project/pull/208512) | — | excluded | no linked fixing issue |
| middle | [#208511](https://github.com/llvm/llvm-project/pull/208511) | — | excluded | no linked fixing issue |
| middle | [#208510](https://github.com/llvm/llvm-project/pull/208510) | — | excluded | no linked fixing issue |
| middle | [#208491](https://github.com/llvm/llvm-project/pull/208491) | — | excluded | no linked fixing issue |
| middle | [#208461](https://github.com/llvm/llvm-project/pull/208461) | — | excluded | no linked fixing issue |
| middle | [#208434](https://github.com/llvm/llvm-project/pull/208434) | — | excluded | no linked fixing issue |
| middle | [#208427](https://github.com/llvm/llvm-project/pull/208427) | #208401 | excluded | no changed lit test |
| middle | [#208415](https://github.com/llvm/llvm-project/pull/208415) | — | excluded | no linked fixing issue |
| middle | [#208373](https://github.com/llvm/llvm-project/pull/208373) | — | excluded | no linked fixing issue |
| middle | [#208367](https://github.com/llvm/llvm-project/pull/208367) | — | excluded | no linked fixing issue |
| middle | [#208257](https://github.com/llvm/llvm-project/pull/208257) | — | excluded | no linked fixing issue |
| middle | [#208220](https://github.com/llvm/llvm-project/pull/208220) | — | excluded | no linked fixing issue |
| middle | [#208207](https://github.com/llvm/llvm-project/pull/208207) | — | excluded | no linked fixing issue |
| middle | [#208155](https://github.com/llvm/llvm-project/pull/208155) | — | excluded | no linked fixing issue |
| middle | [#208150](https://github.com/llvm/llvm-project/pull/208150) | — | excluded | no linked fixing issue |
| middle | [#208128](https://github.com/llvm/llvm-project/pull/208128) | #99122 | excluded | no changed lit test |
| middle | [#208072](https://github.com/llvm/llvm-project/pull/208072) | — | excluded | no linked fixing issue |
| middle | [#208060](https://github.com/llvm/llvm-project/pull/208060) | — | excluded | no linked fixing issue |
| middle | [#208009](https://github.com/llvm/llvm-project/pull/208009) | — | excluded | no linked fixing issue |
| middle | [#207884](https://github.com/llvm/llvm-project/pull/207884) | — | excluded | no linked fixing issue |
| middle | [#207842](https://github.com/llvm/llvm-project/pull/207842) | — | excluded | no linked fixing issue |
| middle | [#207799](https://github.com/llvm/llvm-project/pull/207799) | #188230 | ready_for_reproduction | drafts/middle/188230.json |
| middle | [#207665](https://github.com/llvm/llvm-project/pull/207665) | — | excluded | no linked fixing issue |
| middle | [#207630](https://github.com/llvm/llvm-project/pull/207630) | — | excluded | no linked fixing issue |
| middle | [#207613](https://github.com/llvm/llvm-project/pull/207613) | — | excluded | no linked fixing issue |
| middle | [#207611](https://github.com/llvm/llvm-project/pull/207611) | — | excluded | no linked fixing issue |
| middle | [#207598](https://github.com/llvm/llvm-project/pull/207598) | — | excluded | no linked fixing issue |
| middle | [#207385](https://github.com/llvm/llvm-project/pull/207385) | — | excluded | no linked fixing issue |
| middle | [#207176](https://github.com/llvm/llvm-project/pull/207176) | — | excluded | no linked fixing issue |
| middle | [#207053](https://github.com/llvm/llvm-project/pull/207053) | — | excluded | no linked fixing issue |
| middle | [#207003](https://github.com/llvm/llvm-project/pull/207003) | — | excluded | no linked fixing issue |
| middle | [#206998](https://github.com/llvm/llvm-project/pull/206998) | — | excluded | no linked fixing issue |
| middle | [#206938](https://github.com/llvm/llvm-project/pull/206938) | — | excluded | no linked fixing issue |
| middle | [#206881](https://github.com/llvm/llvm-project/pull/206881) | — | excluded | no linked fixing issue |
| middle | [#206793](https://github.com/llvm/llvm-project/pull/206793) | — | excluded | no linked fixing issue |
| middle | [#206733](https://github.com/llvm/llvm-project/pull/206733) | — | excluded | no linked fixing issue |
| middle | [#206667](https://github.com/llvm/llvm-project/pull/206667) | — | excluded | no linked fixing issue |
| middle | [#206597](https://github.com/llvm/llvm-project/pull/206597) | — | excluded | no linked fixing issue |
| middle | [#206567](https://github.com/llvm/llvm-project/pull/206567) | — | excluded | no linked fixing issue |
| middle | [#206401](https://github.com/llvm/llvm-project/pull/206401) | #94676 | ready_for_reproduction | drafts/middle/94676.json |
| middle | [#206274](https://github.com/llvm/llvm-project/pull/206274) | — | excluded | no linked fixing issue |
| middle | [#206210](https://github.com/llvm/llvm-project/pull/206210) | — | excluded | no linked fixing issue |
| middle | [#205995](https://github.com/llvm/llvm-project/pull/205995) | — | excluded | no linked fixing issue |
| middle | [#205992](https://github.com/llvm/llvm-project/pull/205992) | — | excluded | no linked fixing issue |
| middle | [#205908](https://github.com/llvm/llvm-project/pull/205908) | — | excluded | no linked fixing issue |
| middle | [#205767](https://github.com/llvm/llvm-project/pull/205767) | — | excluded | no linked fixing issue |
| middle | [#205759](https://github.com/llvm/llvm-project/pull/205759) | — | excluded | no linked fixing issue |
| middle | [#205564](https://github.com/llvm/llvm-project/pull/205564) | — | excluded | no linked fixing issue |
| middle | [#205393](https://github.com/llvm/llvm-project/pull/205393) | — | excluded | no linked fixing issue |
| middle | [#205331](https://github.com/llvm/llvm-project/pull/205331) | #205282 | ready_for_reproduction | drafts/middle/205282.json |
| middle | [#205331](https://github.com/llvm/llvm-project/pull/205331) | #63505 | ready_for_reproduction | drafts/middle/63505.json |
| middle | [#205159](https://github.com/llvm/llvm-project/pull/205159) | #121279 | excluded | no changed lit test |
| middle | [#205061](https://github.com/llvm/llvm-project/pull/205061) | — | excluded | no linked fixing issue |
| middle | [#204951](https://github.com/llvm/llvm-project/pull/204951) | #191985 | ready_for_reproduction | drafts/middle/191985.json |
| middle | [#204859](https://github.com/llvm/llvm-project/pull/204859) | #197725 | ready_for_reproduction | drafts/middle/197725.json |
| middle | [#204859](https://github.com/llvm/llvm-project/pull/204859) | #203868 | ready_for_reproduction | drafts/middle/203868.json |
| middle | [#204827](https://github.com/llvm/llvm-project/pull/204827) | — | excluded | no linked fixing issue |
| middle | [#204595](https://github.com/llvm/llvm-project/pull/204595) | — | excluded | no linked fixing issue |
| middle | [#204556](https://github.com/llvm/llvm-project/pull/204556) | — | excluded | no linked fixing issue |
| middle | [#204329](https://github.com/llvm/llvm-project/pull/204329) | — | excluded | no linked fixing issue |
| middle | [#204146](https://github.com/llvm/llvm-project/pull/204146) | — | excluded | no linked fixing issue |
| middle | [#203956](https://github.com/llvm/llvm-project/pull/203956) | — | excluded | no linked fixing issue |
| middle | [#203822](https://github.com/llvm/llvm-project/pull/203822) | — | excluded | no linked fixing issue |
| middle | [#203790](https://github.com/llvm/llvm-project/pull/203790) | — | excluded | no linked fixing issue |
| middle | [#203631](https://github.com/llvm/llvm-project/pull/203631) | #201534 | ready_for_reproduction | drafts/middle/201534-d4c6c8623e9b.json |
| middle | [#203567](https://github.com/llvm/llvm-project/pull/203567) | — | excluded | no linked fixing issue |
| middle | [#203566](https://github.com/llvm/llvm-project/pull/203566) | — | excluded | no linked fixing issue |
| middle | [#203511](https://github.com/llvm/llvm-project/pull/203511) | — | excluded | no linked fixing issue |
| middle | [#203510](https://github.com/llvm/llvm-project/pull/203510) | — | excluded | no linked fixing issue |
| middle | [#203413](https://github.com/llvm/llvm-project/pull/203413) | — | excluded | no linked fixing issue |
| middle | [#203405](https://github.com/llvm/llvm-project/pull/203405) | — | excluded | no linked fixing issue |
| middle | [#202482](https://github.com/llvm/llvm-project/pull/202482) | — | excluded | no linked fixing issue |
| middle | [#202232](https://github.com/llvm/llvm-project/pull/202232) | — | excluded | no linked fixing issue |
| middle | [#201783](https://github.com/llvm/llvm-project/pull/201783) | — | excluded | no linked fixing issue |
| middle | [#201077](https://github.com/llvm/llvm-project/pull/201077) | — | excluded | no linked fixing issue |
| middle | [#199420](https://github.com/llvm/llvm-project/pull/199420) | — | excluded | no linked fixing issue |
| middle | [#199047](https://github.com/llvm/llvm-project/pull/199047) | — | excluded | no linked fixing issue |
| middle | [#198507](https://github.com/llvm/llvm-project/pull/198507) | — | excluded | no linked fixing issue |
| middle | [#197437](https://github.com/llvm/llvm-project/pull/197437) | — | excluded | no linked fixing issue |
| middle | [#195169](https://github.com/llvm/llvm-project/pull/195169) | #195111 | excluded | more than 1500 changed lines; no concrete reproducer signal |
| middle | [#195059](https://github.com/llvm/llvm-project/pull/195059) | — | excluded | no linked fixing issue |
| middle | [#194616](https://github.com/llvm/llvm-project/pull/194616) | — | excluded | no linked fixing issue |
| middle | [#193087](https://github.com/llvm/llvm-project/pull/193087) | — | excluded | no linked fixing issue |
| middle | [#192154](https://github.com/llvm/llvm-project/pull/192154) | — | excluded | no linked fixing issue |
| middle | [#192153](https://github.com/llvm/llvm-project/pull/192153) | — | excluded | no linked fixing issue |
| middle | [#192058](https://github.com/llvm/llvm-project/pull/192058) | — | excluded | no linked fixing issue |
| middle | [#184466](https://github.com/llvm/llvm-project/pull/184466) | — | excluded | no linked fixing issue |
| middle | [#182594](https://github.com/llvm/llvm-project/pull/182594) | — | excluded | no linked fixing issue |
| middle | [#182405](https://github.com/llvm/llvm-project/pull/182405) | — | excluded | no linked fixing issue |
| middle | [#180244](https://github.com/llvm/llvm-project/pull/180244) | — | excluded | no linked fixing issue |
| middle | [#173127](https://github.com/llvm/llvm-project/pull/173127) | #122412 | ready_for_reproduction | drafts/middle/122412.json |
| middle | [#164847](https://github.com/llvm/llvm-project/pull/164847) | — | excluded | no linked fixing issue |
| middle | [#161893](https://github.com/llvm/llvm-project/pull/161893) | — | excluded | no linked fixing issue |
| middle | [#159942](https://github.com/llvm/llvm-project/pull/159942) | — | excluded | no linked fixing issue |
| middle | [#135318](https://github.com/llvm/llvm-project/pull/135318) | #134272 | excluded | no target-family production source change |
| middle | [#218804](https://github.com/llvm/llvm-project/pull/218804) | — | excluded | no linked fixing issue |
| middle | [#218734](https://github.com/llvm/llvm-project/pull/218734) | #218709 | ready_for_reproduction | drafts/middle/218709.json |
| middle | [#218714](https://github.com/llvm/llvm-project/pull/218714) | — | excluded | no linked fixing issue |
| middle | [#218700](https://github.com/llvm/llvm-project/pull/218700) | — | excluded | no linked fixing issue |
| middle | [#218664](https://github.com/llvm/llvm-project/pull/218664) | — | excluded | no linked fixing issue |
| middle | [#218663](https://github.com/llvm/llvm-project/pull/218663) | — | excluded | no linked fixing issue |
| middle | [#218660](https://github.com/llvm/llvm-project/pull/218660) | — | excluded | no linked fixing issue |
| middle | [#218656](https://github.com/llvm/llvm-project/pull/218656) | — | excluded | no linked fixing issue |
| middle | [#218654](https://github.com/llvm/llvm-project/pull/218654) | — | excluded | no linked fixing issue |
| middle | [#218646](https://github.com/llvm/llvm-project/pull/218646) | — | excluded | no linked fixing issue |
| middle | [#218609](https://github.com/llvm/llvm-project/pull/218609) | — | excluded | no linked fixing issue |
| middle | [#218580](https://github.com/llvm/llvm-project/pull/218580) | — | excluded | no linked fixing issue |
| middle | [#218559](https://github.com/llvm/llvm-project/pull/218559) | — | excluded | no linked fixing issue |
| middle | [#218547](https://github.com/llvm/llvm-project/pull/218547) | — | excluded | no linked fixing issue |
| middle | [#218516](https://github.com/llvm/llvm-project/pull/218516) | — | excluded | no linked fixing issue |
| middle | [#218509](https://github.com/llvm/llvm-project/pull/218509) | — | excluded | no linked fixing issue |
| middle | [#218501](https://github.com/llvm/llvm-project/pull/218501) | — | excluded | no linked fixing issue |
| middle | [#218497](https://github.com/llvm/llvm-project/pull/218497) | — | excluded | no linked fixing issue |
| middle | [#218465](https://github.com/llvm/llvm-project/pull/218465) | — | excluded | no linked fixing issue |
| middle | [#218438](https://github.com/llvm/llvm-project/pull/218438) | — | excluded | no linked fixing issue |
| middle | [#218437](https://github.com/llvm/llvm-project/pull/218437) | — | excluded | no linked fixing issue |
| middle | [#218435](https://github.com/llvm/llvm-project/pull/218435) | — | excluded | no linked fixing issue |
| middle | [#218434](https://github.com/llvm/llvm-project/pull/218434) | — | excluded | no linked fixing issue |
| middle | [#218424](https://github.com/llvm/llvm-project/pull/218424) | — | excluded | no linked fixing issue |
| middle | [#218421](https://github.com/llvm/llvm-project/pull/218421) | — | excluded | no linked fixing issue |
| middle | [#218409](https://github.com/llvm/llvm-project/pull/218409) | — | excluded | no linked fixing issue |
| middle | [#218407](https://github.com/llvm/llvm-project/pull/218407) | — | excluded | no linked fixing issue |
| middle | [#218390](https://github.com/llvm/llvm-project/pull/218390) | — | excluded | no linked fixing issue |
| middle | [#218376](https://github.com/llvm/llvm-project/pull/218376) | — | excluded | no linked fixing issue |
| middle | [#218374](https://github.com/llvm/llvm-project/pull/218374) | — | excluded | no linked fixing issue |
| middle | [#218364](https://github.com/llvm/llvm-project/pull/218364) | — | excluded | no linked fixing issue |
| middle | [#218357](https://github.com/llvm/llvm-project/pull/218357) | — | excluded | no linked fixing issue |
| middle | [#218336](https://github.com/llvm/llvm-project/pull/218336) | — | excluded | no linked fixing issue |
| middle | [#218334](https://github.com/llvm/llvm-project/pull/218334) | — | excluded | no linked fixing issue |
| middle | [#218297](https://github.com/llvm/llvm-project/pull/218297) | — | excluded | no linked fixing issue |
| middle | [#218294](https://github.com/llvm/llvm-project/pull/218294) | — | excluded | no linked fixing issue |
| middle | [#218282](https://github.com/llvm/llvm-project/pull/218282) | — | excluded | no linked fixing issue |
| middle | [#218258](https://github.com/llvm/llvm-project/pull/218258) | — | excluded | no linked fixing issue |
| middle | [#218247](https://github.com/llvm/llvm-project/pull/218247) | — | excluded | no linked fixing issue |
| middle | [#218234](https://github.com/llvm/llvm-project/pull/218234) | — | excluded | no linked fixing issue |
| middle | [#218215](https://github.com/llvm/llvm-project/pull/218215) | — | excluded | no linked fixing issue |
| middle | [#218213](https://github.com/llvm/llvm-project/pull/218213) | — | excluded | no linked fixing issue |
| middle | [#218198](https://github.com/llvm/llvm-project/pull/218198) | — | excluded | no linked fixing issue |
| middle | [#218197](https://github.com/llvm/llvm-project/pull/218197) | — | excluded | no linked fixing issue |
| middle | [#218178](https://github.com/llvm/llvm-project/pull/218178) | — | excluded | no linked fixing issue |
| middle | [#218174](https://github.com/llvm/llvm-project/pull/218174) | — | excluded | no linked fixing issue |
| middle | [#218169](https://github.com/llvm/llvm-project/pull/218169) | — | excluded | no linked fixing issue |
| middle | [#218164](https://github.com/llvm/llvm-project/pull/218164) | — | excluded | no linked fixing issue |
| middle | [#218143](https://github.com/llvm/llvm-project/pull/218143) | — | excluded | no linked fixing issue |
| middle | [#218140](https://github.com/llvm/llvm-project/pull/218140) | #217740 | ready_for_reproduction | drafts/middle/217740.json |
| middle | [#218123](https://github.com/llvm/llvm-project/pull/218123) | #214555 | ready_for_reproduction | drafts/middle/214555.json |
| middle | [#218122](https://github.com/llvm/llvm-project/pull/218122) | — | excluded | no linked fixing issue |
| middle | [#218121](https://github.com/llvm/llvm-project/pull/218121) | — | excluded | no linked fixing issue |
| middle | [#218110](https://github.com/llvm/llvm-project/pull/218110) | — | excluded | no linked fixing issue |
| middle | [#218090](https://github.com/llvm/llvm-project/pull/218090) | — | excluded | no linked fixing issue |
| middle | [#218031](https://github.com/llvm/llvm-project/pull/218031) | #60860 | ready_for_reproduction | drafts/middle/60860.json |
| middle | [#218031](https://github.com/llvm/llvm-project/pull/218031) | #217052 | ready_for_reproduction | drafts/middle/217052.json |
| middle | [#217996](https://github.com/llvm/llvm-project/pull/217996) | — | excluded | no linked fixing issue |
| middle | [#217995](https://github.com/llvm/llvm-project/pull/217995) | — | excluded | no linked fixing issue |
| middle | [#217990](https://github.com/llvm/llvm-project/pull/217990) | — | excluded | no linked fixing issue |
| middle | [#217986](https://github.com/llvm/llvm-project/pull/217986) | — | excluded | no linked fixing issue |
| middle | [#217945](https://github.com/llvm/llvm-project/pull/217945) | — | excluded | no linked fixing issue |
| middle | [#217943](https://github.com/llvm/llvm-project/pull/217943) | — | excluded | no linked fixing issue |
| middle | [#217939](https://github.com/llvm/llvm-project/pull/217939) | — | excluded | no linked fixing issue |
| middle | [#217927](https://github.com/llvm/llvm-project/pull/217927) | — | excluded | no linked fixing issue |
| middle | [#217921](https://github.com/llvm/llvm-project/pull/217921) | — | excluded | no linked fixing issue |
| middle | [#217917](https://github.com/llvm/llvm-project/pull/217917) | — | excluded | no linked fixing issue |
| middle | [#217916](https://github.com/llvm/llvm-project/pull/217916) | — | excluded | no linked fixing issue |
| middle | [#217884](https://github.com/llvm/llvm-project/pull/217884) | — | excluded | no linked fixing issue |
| middle | [#217866](https://github.com/llvm/llvm-project/pull/217866) | — | excluded | no linked fixing issue |
| middle | [#217863](https://github.com/llvm/llvm-project/pull/217863) | — | excluded | no linked fixing issue |
| middle | [#217862](https://github.com/llvm/llvm-project/pull/217862) | — | excluded | no linked fixing issue |
| middle | [#217861](https://github.com/llvm/llvm-project/pull/217861) | — | excluded | no linked fixing issue |
| middle | [#217853](https://github.com/llvm/llvm-project/pull/217853) | #213833 | ready_for_reproduction | drafts/middle/213833.json |
| middle | [#217829](https://github.com/llvm/llvm-project/pull/217829) | — | excluded | no linked fixing issue |
| middle | [#217770](https://github.com/llvm/llvm-project/pull/217770) | #217547 | ready_for_reproduction | drafts/middle/217547.json |
| middle | [#217765](https://github.com/llvm/llvm-project/pull/217765) | — | excluded | no linked fixing issue |
| middle | [#217750](https://github.com/llvm/llvm-project/pull/217750) | — | excluded | no linked fixing issue |
| middle | [#217749](https://github.com/llvm/llvm-project/pull/217749) | — | excluded | no linked fixing issue |
| middle | [#217744](https://github.com/llvm/llvm-project/pull/217744) | #217537 | ready_for_reproduction | drafts/middle/217537.json |
| middle | [#217721](https://github.com/llvm/llvm-project/pull/217721) | #217537 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#217701](https://github.com/llvm/llvm-project/pull/217701) | — | excluded | no linked fixing issue |
| middle | [#217690](https://github.com/llvm/llvm-project/pull/217690) | — | excluded | no linked fixing issue |
| middle | [#217683](https://github.com/llvm/llvm-project/pull/217683) | #182306 | ready_for_reproduction | drafts/middle/182306.json |
| middle | [#217681](https://github.com/llvm/llvm-project/pull/217681) | — | excluded | no linked fixing issue |
| middle | [#217679](https://github.com/llvm/llvm-project/pull/217679) | — | excluded | no linked fixing issue |
| middle | [#217607](https://github.com/llvm/llvm-project/pull/217607) | #216566 | ready_for_reproduction | drafts/middle/216566.json |
| middle | [#217591](https://github.com/llvm/llvm-project/pull/217591) | — | excluded | no linked fixing issue |
| middle | [#217561](https://github.com/llvm/llvm-project/pull/217561) | — | excluded | no linked fixing issue |
| middle | [#217560](https://github.com/llvm/llvm-project/pull/217560) | — | excluded | no linked fixing issue |
| middle | [#217546](https://github.com/llvm/llvm-project/pull/217546) | — | excluded | no linked fixing issue |
| middle | [#217536](https://github.com/llvm/llvm-project/pull/217536) | — | excluded | no linked fixing issue |
| middle | [#217525](https://github.com/llvm/llvm-project/pull/217525) | — | excluded | no linked fixing issue |
| middle | [#217506](https://github.com/llvm/llvm-project/pull/217506) | — | excluded | no linked fixing issue |
| middle | [#217495](https://github.com/llvm/llvm-project/pull/217495) | #217408 | ready_for_reproduction | drafts/middle/217408.json |
| middle | [#217463](https://github.com/llvm/llvm-project/pull/217463) | — | excluded | no linked fixing issue |
| middle | [#217456](https://github.com/llvm/llvm-project/pull/217456) | — | excluded | no linked fixing issue |
| middle | [#217452](https://github.com/llvm/llvm-project/pull/217452) | — | excluded | no linked fixing issue |
| middle | [#217447](https://github.com/llvm/llvm-project/pull/217447) | — | excluded | no linked fixing issue |
| middle | [#217411](https://github.com/llvm/llvm-project/pull/217411) | — | excluded | no linked fixing issue |
| middle | [#217400](https://github.com/llvm/llvm-project/pull/217400) | — | excluded | no linked fixing issue |
| middle | [#217398](https://github.com/llvm/llvm-project/pull/217398) | #153376 | needs_manual_reproducer | no concrete reproducer signal |
| middle | [#217397](https://github.com/llvm/llvm-project/pull/217397) | — | excluded | no linked fixing issue |
| middle | [#217395](https://github.com/llvm/llvm-project/pull/217395) | — | excluded | no linked fixing issue |
| middle | [#217379](https://github.com/llvm/llvm-project/pull/217379) | — | excluded | no linked fixing issue |
| middle | [#217372](https://github.com/llvm/llvm-project/pull/217372) | — | excluded | no linked fixing issue |
| middle | [#217360](https://github.com/llvm/llvm-project/pull/217360) | — | excluded | no linked fixing issue |
| middle | [#217350](https://github.com/llvm/llvm-project/pull/217350) | #59679 | ready_for_reproduction | drafts/middle/59679.json |
| middle | [#217339](https://github.com/llvm/llvm-project/pull/217339) | — | excluded | no linked fixing issue |
| middle | [#217337](https://github.com/llvm/llvm-project/pull/217337) | — | excluded | no linked fixing issue |
| middle | [#217330](https://github.com/llvm/llvm-project/pull/217330) | — | excluded | no linked fixing issue |
| middle | [#217316](https://github.com/llvm/llvm-project/pull/217316) | #215071 | ready_for_reproduction | drafts/middle/215071.json |
| middle | [#217303](https://github.com/llvm/llvm-project/pull/217303) | — | excluded | no linked fixing issue |
| middle | [#217299](https://github.com/llvm/llvm-project/pull/217299) | — | excluded | no linked fixing issue |
| middle | [#217269](https://github.com/llvm/llvm-project/pull/217269) | — | excluded | no linked fixing issue |
| middle | [#217255](https://github.com/llvm/llvm-project/pull/217255) | — | excluded | no linked fixing issue |
| middle | [#217253](https://github.com/llvm/llvm-project/pull/217253) | — | excluded | no linked fixing issue |
| middle | [#217235](https://github.com/llvm/llvm-project/pull/217235) | — | excluded | no linked fixing issue |
| middle | [#217224](https://github.com/llvm/llvm-project/pull/217224) | — | excluded | no linked fixing issue |
| middle | [#217180](https://github.com/llvm/llvm-project/pull/217180) | — | excluded | no linked fixing issue |
| middle | [#217172](https://github.com/llvm/llvm-project/pull/217172) | — | excluded | no linked fixing issue |
| middle | [#217143](https://github.com/llvm/llvm-project/pull/217143) | — | excluded | no linked fixing issue |
| middle | [#217101](https://github.com/llvm/llvm-project/pull/217101) | — | excluded | no linked fixing issue |
| middle | [#217037](https://github.com/llvm/llvm-project/pull/217037) | — | excluded | no linked fixing issue |
| middle | [#216992](https://github.com/llvm/llvm-project/pull/216992) | — | excluded | no linked fixing issue |
| middle | [#216991](https://github.com/llvm/llvm-project/pull/216991) | — | excluded | no linked fixing issue |
| middle | [#216987](https://github.com/llvm/llvm-project/pull/216987) | — | excluded | no linked fixing issue |
| middle | [#216981](https://github.com/llvm/llvm-project/pull/216981) | — | excluded | no linked fixing issue |
| middle | [#216979](https://github.com/llvm/llvm-project/pull/216979) | — | excluded | no linked fixing issue |
| middle | [#216975](https://github.com/llvm/llvm-project/pull/216975) | — | excluded | no linked fixing issue |
| middle | [#216961](https://github.com/llvm/llvm-project/pull/216961) | — | excluded | no linked fixing issue |
| middle | [#216927](https://github.com/llvm/llvm-project/pull/216927) | — | excluded | no linked fixing issue |
| middle | [#216910](https://github.com/llvm/llvm-project/pull/216910) | — | excluded | no linked fixing issue |
| middle | [#216902](https://github.com/llvm/llvm-project/pull/216902) | — | excluded | no linked fixing issue |
| middle | [#216878](https://github.com/llvm/llvm-project/pull/216878) | — | excluded | no linked fixing issue |
| middle | [#216843](https://github.com/llvm/llvm-project/pull/216843) | — | excluded | no linked fixing issue |
| middle | [#216832](https://github.com/llvm/llvm-project/pull/216832) | — | excluded | no linked fixing issue |
| middle | [#216805](https://github.com/llvm/llvm-project/pull/216805) | — | excluded | no linked fixing issue |
| middle | [#216797](https://github.com/llvm/llvm-project/pull/216797) | #216715 | ready_for_reproduction | drafts/middle/216715.json |
| middle | [#216796](https://github.com/llvm/llvm-project/pull/216796) | — | excluded | no linked fixing issue |
| middle | [#216790](https://github.com/llvm/llvm-project/pull/216790) | — | excluded | no linked fixing issue |
| middle | [#216783](https://github.com/llvm/llvm-project/pull/216783) | — | excluded | no linked fixing issue |
| middle | [#216778](https://github.com/llvm/llvm-project/pull/216778) | — | excluded | no linked fixing issue |
| middle | [#216764](https://github.com/llvm/llvm-project/pull/216764) | — | excluded | no linked fixing issue |
| middle | [#216761](https://github.com/llvm/llvm-project/pull/216761) | — | excluded | no linked fixing issue |
| middle | [#216737](https://github.com/llvm/llvm-project/pull/216737) | — | excluded | no linked fixing issue |
| middle | [#216734](https://github.com/llvm/llvm-project/pull/216734) | #216544 | ready_for_reproduction | drafts/middle/216544.json |
| middle | [#216730](https://github.com/llvm/llvm-project/pull/216730) | #215453 | ready_for_reproduction | drafts/middle/215453.json |
| middle | [#216728](https://github.com/llvm/llvm-project/pull/216728) | — | excluded | no linked fixing issue |
| middle | [#216708](https://github.com/llvm/llvm-project/pull/216708) | — | excluded | no linked fixing issue |
| middle | [#216676](https://github.com/llvm/llvm-project/pull/216676) | — | excluded | no linked fixing issue |
| middle | [#216675](https://github.com/llvm/llvm-project/pull/216675) | — | excluded | no linked fixing issue |
| middle | [#216663](https://github.com/llvm/llvm-project/pull/216663) | — | excluded | no linked fixing issue |
| middle | [#216622](https://github.com/llvm/llvm-project/pull/216622) | — | excluded | no linked fixing issue |
| middle | [#216604](https://github.com/llvm/llvm-project/pull/216604) | — | excluded | no linked fixing issue |
| middle | [#216599](https://github.com/llvm/llvm-project/pull/216599) | — | excluded | no linked fixing issue |
| middle | [#216597](https://github.com/llvm/llvm-project/pull/216597) | — | excluded | no linked fixing issue |
| middle | [#216594](https://github.com/llvm/llvm-project/pull/216594) | — | excluded | no linked fixing issue |
| middle | [#216562](https://github.com/llvm/llvm-project/pull/216562) | #216557 | ready_for_reproduction | drafts/middle/216557.json |
| middle | [#216520](https://github.com/llvm/llvm-project/pull/216520) | #182306 | ready_for_reproduction | drafts/middle/182306-a0090c91e0e1.json |
| middle | [#216518](https://github.com/llvm/llvm-project/pull/216518) | — | excluded | no linked fixing issue |
| middle | [#216503](https://github.com/llvm/llvm-project/pull/216503) | #192849 | ready_for_reproduction | drafts/middle/192849.json |
| middle | [#216493](https://github.com/llvm/llvm-project/pull/216493) | #216453 | ready_for_reproduction | drafts/middle/216453.json |
| middle | [#216490](https://github.com/llvm/llvm-project/pull/216490) | — | excluded | no linked fixing issue |
| middle | [#216483](https://github.com/llvm/llvm-project/pull/216483) | #216295 | ready_for_reproduction | drafts/middle/216295.json |
| middle | [#216470](https://github.com/llvm/llvm-project/pull/216470) | — | excluded | no linked fixing issue |
| middle | [#216466](https://github.com/llvm/llvm-project/pull/216466) | — | excluded | no linked fixing issue |
| middle | [#216459](https://github.com/llvm/llvm-project/pull/216459) | #91406 | excluded | no target-family production source change; no changed lit test |
| middle | [#216454](https://github.com/llvm/llvm-project/pull/216454) | #125126 | ready_for_reproduction | drafts/middle/125126.json |
| middle | [#216448](https://github.com/llvm/llvm-project/pull/216448) | — | excluded | no linked fixing issue |
| middle | [#216444](https://github.com/llvm/llvm-project/pull/216444) | — | excluded | no linked fixing issue |
| middle | [#216442](https://github.com/llvm/llvm-project/pull/216442) | — | excluded | no linked fixing issue |
| middle | [#216436](https://github.com/llvm/llvm-project/pull/216436) | #215945 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#216436](https://github.com/llvm/llvm-project/pull/216436) | #214675 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#216428](https://github.com/llvm/llvm-project/pull/216428) | — | excluded | no linked fixing issue |
| middle | [#216425](https://github.com/llvm/llvm-project/pull/216425) | — | excluded | no linked fixing issue |
| middle | [#216416](https://github.com/llvm/llvm-project/pull/216416) | — | excluded | no linked fixing issue |
| middle | [#216415](https://github.com/llvm/llvm-project/pull/216415) | — | excluded | no linked fixing issue |
| middle | [#216413](https://github.com/llvm/llvm-project/pull/216413) | — | excluded | no linked fixing issue |
| middle | [#216410](https://github.com/llvm/llvm-project/pull/216410) | — | excluded | no linked fixing issue |
| middle | [#216392](https://github.com/llvm/llvm-project/pull/216392) | — | excluded | no linked fixing issue |
| middle | [#216387](https://github.com/llvm/llvm-project/pull/216387) | — | excluded | no linked fixing issue |
| middle | [#216376](https://github.com/llvm/llvm-project/pull/216376) | — | excluded | no linked fixing issue |
| middle | [#216363](https://github.com/llvm/llvm-project/pull/216363) | #216304 | ready_for_reproduction | drafts/middle/216304.json |
| middle | [#216340](https://github.com/llvm/llvm-project/pull/216340) | — | excluded | no linked fixing issue |
| middle | [#216312](https://github.com/llvm/llvm-project/pull/216312) | — | excluded | no linked fixing issue |
| middle | [#216298](https://github.com/llvm/llvm-project/pull/216298) | — | excluded | no linked fixing issue |
| middle | [#216296](https://github.com/llvm/llvm-project/pull/216296) | — | excluded | no linked fixing issue |
| middle | [#216266](https://github.com/llvm/llvm-project/pull/216266) | — | excluded | no linked fixing issue |
| middle | [#216257](https://github.com/llvm/llvm-project/pull/216257) | — | excluded | no linked fixing issue |
| middle | [#216256](https://github.com/llvm/llvm-project/pull/216256) | — | excluded | no linked fixing issue |
| middle | [#216227](https://github.com/llvm/llvm-project/pull/216227) | — | excluded | no linked fixing issue |
| middle | [#216186](https://github.com/llvm/llvm-project/pull/216186) | #216146 | ready_for_reproduction | drafts/middle/216146.json |
| middle | [#216174](https://github.com/llvm/llvm-project/pull/216174) | — | excluded | no linked fixing issue |
| middle | [#216171](https://github.com/llvm/llvm-project/pull/216171) | — | excluded | no linked fixing issue |
| middle | [#216160](https://github.com/llvm/llvm-project/pull/216160) | — | excluded | no linked fixing issue |
| middle | [#216142](https://github.com/llvm/llvm-project/pull/216142) | — | excluded | no linked fixing issue |
| middle | [#216128](https://github.com/llvm/llvm-project/pull/216128) | — | excluded | no linked fixing issue |
| middle | [#216123](https://github.com/llvm/llvm-project/pull/216123) | — | excluded | no linked fixing issue |
| middle | [#216119](https://github.com/llvm/llvm-project/pull/216119) | — | excluded | no linked fixing issue |
| middle | [#216086](https://github.com/llvm/llvm-project/pull/216086) | — | excluded | no linked fixing issue |
| middle | [#216082](https://github.com/llvm/llvm-project/pull/216082) | — | excluded | no linked fixing issue |
| middle | [#216079](https://github.com/llvm/llvm-project/pull/216079) | #216058 | ready_for_reproduction | drafts/middle/216058.json |
| middle | [#216072](https://github.com/llvm/llvm-project/pull/216072) | #216071 | ready_for_reproduction | drafts/middle/216071.json |
| middle | [#216062](https://github.com/llvm/llvm-project/pull/216062) | #198195 | ready_for_reproduction | drafts/middle/198195.json |
| middle | [#216047](https://github.com/llvm/llvm-project/pull/216047) | — | excluded | no linked fixing issue |
| middle | [#216046](https://github.com/llvm/llvm-project/pull/216046) | #215959 | ready_for_reproduction | drafts/middle/215959.json |
| middle | [#216019](https://github.com/llvm/llvm-project/pull/216019) | — | excluded | no linked fixing issue |
| middle | [#216016](https://github.com/llvm/llvm-project/pull/216016) | — | excluded | no linked fixing issue |
| middle | [#216014](https://github.com/llvm/llvm-project/pull/216014) | — | excluded | no linked fixing issue |
| middle | [#215993](https://github.com/llvm/llvm-project/pull/215993) | — | excluded | no linked fixing issue |
| middle | [#215978](https://github.com/llvm/llvm-project/pull/215978) | — | excluded | no linked fixing issue |
| middle | [#215976](https://github.com/llvm/llvm-project/pull/215976) | — | excluded | no linked fixing issue |
| middle | [#215971](https://github.com/llvm/llvm-project/pull/215971) | — | excluded | no linked fixing issue |
| middle | [#215951](https://github.com/llvm/llvm-project/pull/215951) | — | excluded | no linked fixing issue |
| middle | [#215917](https://github.com/llvm/llvm-project/pull/215917) | — | excluded | no linked fixing issue |
| middle | [#215907](https://github.com/llvm/llvm-project/pull/215907) | — | excluded | no linked fixing issue |
| middle | [#215903](https://github.com/llvm/llvm-project/pull/215903) | — | excluded | no linked fixing issue |
| middle | [#215896](https://github.com/llvm/llvm-project/pull/215896) | — | excluded | no linked fixing issue |
| middle | [#215880](https://github.com/llvm/llvm-project/pull/215880) | — | excluded | no linked fixing issue |
| middle | [#215875](https://github.com/llvm/llvm-project/pull/215875) | — | excluded | no linked fixing issue |
| middle | [#215873](https://github.com/llvm/llvm-project/pull/215873) | #211521 | ready_for_reproduction | drafts/middle/211521.json |
| middle | [#215844](https://github.com/llvm/llvm-project/pull/215844) | — | excluded | no linked fixing issue |
| middle | [#215842](https://github.com/llvm/llvm-project/pull/215842) | — | excluded | no linked fixing issue |
| middle | [#215796](https://github.com/llvm/llvm-project/pull/215796) | — | excluded | no linked fixing issue |
| middle | [#215784](https://github.com/llvm/llvm-project/pull/215784) | — | excluded | no linked fixing issue |
| middle | [#215779](https://github.com/llvm/llvm-project/pull/215779) | — | excluded | no linked fixing issue |
| middle | [#215774](https://github.com/llvm/llvm-project/pull/215774) | — | excluded | no linked fixing issue |
| middle | [#215769](https://github.com/llvm/llvm-project/pull/215769) | — | excluded | no linked fixing issue |
| middle | [#215750](https://github.com/llvm/llvm-project/pull/215750) | — | excluded | no linked fixing issue |
| middle | [#215742](https://github.com/llvm/llvm-project/pull/215742) | — | excluded | no linked fixing issue |
| middle | [#215735](https://github.com/llvm/llvm-project/pull/215735) | — | excluded | no linked fixing issue |
| middle | [#215700](https://github.com/llvm/llvm-project/pull/215700) | — | excluded | no linked fixing issue |
| middle | [#215692](https://github.com/llvm/llvm-project/pull/215692) | #213097 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#215685](https://github.com/llvm/llvm-project/pull/215685) | — | excluded | no linked fixing issue |
| middle | [#215682](https://github.com/llvm/llvm-project/pull/215682) | — | excluded | no linked fixing issue |
| middle | [#215678](https://github.com/llvm/llvm-project/pull/215678) | — | excluded | no linked fixing issue |
| middle | [#215675](https://github.com/llvm/llvm-project/pull/215675) | — | excluded | no linked fixing issue |
| middle | [#215660](https://github.com/llvm/llvm-project/pull/215660) | — | excluded | no linked fixing issue |
| middle | [#215647](https://github.com/llvm/llvm-project/pull/215647) | — | excluded | no linked fixing issue |
| middle | [#215642](https://github.com/llvm/llvm-project/pull/215642) | — | excluded | no linked fixing issue |
| middle | [#215640](https://github.com/llvm/llvm-project/pull/215640) | — | excluded | no linked fixing issue |
| middle | [#215624](https://github.com/llvm/llvm-project/pull/215624) | — | excluded | no linked fixing issue |
| middle | [#215604](https://github.com/llvm/llvm-project/pull/215604) | — | excluded | no linked fixing issue |
| middle | [#215573](https://github.com/llvm/llvm-project/pull/215573) | #213688 | ready_for_reproduction | drafts/middle/213688.json |
| middle | [#215571](https://github.com/llvm/llvm-project/pull/215571) | #31425 | ready_for_reproduction | drafts/middle/31425.json |
| middle | [#215565](https://github.com/llvm/llvm-project/pull/215565) | — | excluded | no linked fixing issue |
| middle | [#215559](https://github.com/llvm/llvm-project/pull/215559) | — | excluded | no linked fixing issue |
| middle | [#215552](https://github.com/llvm/llvm-project/pull/215552) | — | excluded | no linked fixing issue |
| middle | [#215534](https://github.com/llvm/llvm-project/pull/215534) | — | excluded | no linked fixing issue |
| middle | [#215525](https://github.com/llvm/llvm-project/pull/215525) | — | excluded | no linked fixing issue |
| middle | [#215517](https://github.com/llvm/llvm-project/pull/215517) | — | excluded | no linked fixing issue |
| middle | [#215503](https://github.com/llvm/llvm-project/pull/215503) | — | excluded | no linked fixing issue |
| middle | [#215487](https://github.com/llvm/llvm-project/pull/215487) | — | excluded | no linked fixing issue |
| middle | [#215484](https://github.com/llvm/llvm-project/pull/215484) | — | excluded | no linked fixing issue |
| middle | [#215436](https://github.com/llvm/llvm-project/pull/215436) | #213096 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#215379](https://github.com/llvm/llvm-project/pull/215379) | #213095 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#215367](https://github.com/llvm/llvm-project/pull/215367) | — | excluded | no linked fixing issue |
| middle | [#215364](https://github.com/llvm/llvm-project/pull/215364) | — | excluded | no linked fixing issue |
| middle | [#215341](https://github.com/llvm/llvm-project/pull/215341) | — | excluded | no linked fixing issue |
| middle | [#215300](https://github.com/llvm/llvm-project/pull/215300) | — | excluded | no linked fixing issue |
| middle | [#215258](https://github.com/llvm/llvm-project/pull/215258) | — | excluded | no linked fixing issue |
| middle | [#215253](https://github.com/llvm/llvm-project/pull/215253) | — | excluded | no linked fixing issue |
| middle | [#215252](https://github.com/llvm/llvm-project/pull/215252) | — | excluded | no linked fixing issue |
| middle | [#215237](https://github.com/llvm/llvm-project/pull/215237) | #215236 | ready_for_reproduction | drafts/middle/215236.json |
| middle | [#215218](https://github.com/llvm/llvm-project/pull/215218) | — | excluded | no linked fixing issue |
| middle | [#215179](https://github.com/llvm/llvm-project/pull/215179) | — | excluded | no linked fixing issue |
| middle | [#215170](https://github.com/llvm/llvm-project/pull/215170) | — | excluded | no linked fixing issue |
| middle | [#215159](https://github.com/llvm/llvm-project/pull/215159) | — | excluded | no linked fixing issue |
| middle | [#215152](https://github.com/llvm/llvm-project/pull/215152) | — | excluded | no linked fixing issue |
| middle | [#215143](https://github.com/llvm/llvm-project/pull/215143) | — | excluded | no linked fixing issue |
| middle | [#215137](https://github.com/llvm/llvm-project/pull/215137) | — | excluded | no linked fixing issue |
| middle | [#215135](https://github.com/llvm/llvm-project/pull/215135) | — | excluded | no linked fixing issue |
| middle | [#215130](https://github.com/llvm/llvm-project/pull/215130) | #215103 | ready_for_reproduction | drafts/middle/215103.json |
| middle | [#215122](https://github.com/llvm/llvm-project/pull/215122) | #214675 | ready_for_reproduction | drafts/middle/214675.json |
| middle | [#215121](https://github.com/llvm/llvm-project/pull/215121) | — | excluded | no linked fixing issue |
| middle | [#215120](https://github.com/llvm/llvm-project/pull/215120) | — | excluded | no linked fixing issue |
| middle | [#215115](https://github.com/llvm/llvm-project/pull/215115) | — | excluded | no linked fixing issue |
| middle | [#215098](https://github.com/llvm/llvm-project/pull/215098) | — | excluded | no linked fixing issue |
| middle | [#215093](https://github.com/llvm/llvm-project/pull/215093) | #214555 | ready_for_reproduction | drafts/middle/214555-7e0a4eedf019.json |
| middle | [#215092](https://github.com/llvm/llvm-project/pull/215092) | — | excluded | no linked fixing issue |
| middle | [#215084](https://github.com/llvm/llvm-project/pull/215084) | — | excluded | no linked fixing issue |
| middle | [#215079](https://github.com/llvm/llvm-project/pull/215079) | — | excluded | no linked fixing issue |
| middle | [#215075](https://github.com/llvm/llvm-project/pull/215075) | — | excluded | no linked fixing issue |
| middle | [#215068](https://github.com/llvm/llvm-project/pull/215068) | — | excluded | no linked fixing issue |
| middle | [#215058](https://github.com/llvm/llvm-project/pull/215058) | — | excluded | no linked fixing issue |
| middle | [#215050](https://github.com/llvm/llvm-project/pull/215050) | — | excluded | no linked fixing issue |
| middle | [#215021](https://github.com/llvm/llvm-project/pull/215021) | — | excluded | no linked fixing issue |
| middle | [#215016](https://github.com/llvm/llvm-project/pull/215016) | — | excluded | no linked fixing issue |
| middle | [#215011](https://github.com/llvm/llvm-project/pull/215011) | — | excluded | no linked fixing issue |
| middle | [#214944](https://github.com/llvm/llvm-project/pull/214944) | — | excluded | no linked fixing issue |
| middle | [#214943](https://github.com/llvm/llvm-project/pull/214943) | — | excluded | no linked fixing issue |
| middle | [#214941](https://github.com/llvm/llvm-project/pull/214941) | — | excluded | no linked fixing issue |
| middle | [#214921](https://github.com/llvm/llvm-project/pull/214921) | — | excluded | no linked fixing issue |
| middle | [#214912](https://github.com/llvm/llvm-project/pull/214912) | — | excluded | no linked fixing issue |
| middle | [#214907](https://github.com/llvm/llvm-project/pull/214907) | — | excluded | no linked fixing issue |
| middle | [#214902](https://github.com/llvm/llvm-project/pull/214902) | #214782 | ready_for_reproduction | drafts/middle/214782.json |
| middle | [#214902](https://github.com/llvm/llvm-project/pull/214902) | #215251 | ready_for_reproduction | drafts/middle/215251.json |
| middle | [#214902](https://github.com/llvm/llvm-project/pull/214902) | #114029 | ready_for_reproduction | drafts/middle/114029.json |
| middle | [#214886](https://github.com/llvm/llvm-project/pull/214886) | — | excluded | no linked fixing issue |
| middle | [#214842](https://github.com/llvm/llvm-project/pull/214842) | — | excluded | no linked fixing issue |
| middle | [#214839](https://github.com/llvm/llvm-project/pull/214839) | — | excluded | no linked fixing issue |
| middle | [#214838](https://github.com/llvm/llvm-project/pull/214838) | — | excluded | no linked fixing issue |
| middle | [#214832](https://github.com/llvm/llvm-project/pull/214832) | — | excluded | no linked fixing issue |
| middle | [#214831](https://github.com/llvm/llvm-project/pull/214831) | — | excluded | no linked fixing issue |
| middle | [#214809](https://github.com/llvm/llvm-project/pull/214809) | — | excluded | no linked fixing issue |
| middle | [#214795](https://github.com/llvm/llvm-project/pull/214795) | — | excluded | no linked fixing issue |
| middle | [#214794](https://github.com/llvm/llvm-project/pull/214794) | — | excluded | no linked fixing issue |
| middle | [#214744](https://github.com/llvm/llvm-project/pull/214744) | — | excluded | no linked fixing issue |
| middle | [#214723](https://github.com/llvm/llvm-project/pull/214723) | — | excluded | no linked fixing issue |
| middle | [#214719](https://github.com/llvm/llvm-project/pull/214719) | — | excluded | no linked fixing issue |
| middle | [#214703](https://github.com/llvm/llvm-project/pull/214703) | — | excluded | no linked fixing issue |
| middle | [#214702](https://github.com/llvm/llvm-project/pull/214702) | — | excluded | no linked fixing issue |
| middle | [#214694](https://github.com/llvm/llvm-project/pull/214694) | — | excluded | no linked fixing issue |
| middle | [#214664](https://github.com/llvm/llvm-project/pull/214664) | — | excluded | no linked fixing issue |
| middle | [#214648](https://github.com/llvm/llvm-project/pull/214648) | — | excluded | no linked fixing issue |
| middle | [#214639](https://github.com/llvm/llvm-project/pull/214639) | — | excluded | no linked fixing issue |
| middle | [#214609](https://github.com/llvm/llvm-project/pull/214609) | — | excluded | no linked fixing issue |
| middle | [#214604](https://github.com/llvm/llvm-project/pull/214604) | #213098 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#214582](https://github.com/llvm/llvm-project/pull/214582) | #214565 | ready_for_reproduction | drafts/middle/214565.json |
| middle | [#214577](https://github.com/llvm/llvm-project/pull/214577) | — | excluded | no linked fixing issue |
| middle | [#214541](https://github.com/llvm/llvm-project/pull/214541) | #132908 | ready_for_reproduction | drafts/middle/132908.json |
| middle | [#214524](https://github.com/llvm/llvm-project/pull/214524) | — | excluded | no linked fixing issue |
| middle | [#214517](https://github.com/llvm/llvm-project/pull/214517) | — | excluded | no linked fixing issue |
| middle | [#214509](https://github.com/llvm/llvm-project/pull/214509) | — | excluded | no linked fixing issue |
| middle | [#214503](https://github.com/llvm/llvm-project/pull/214503) | — | excluded | no linked fixing issue |
| middle | [#214481](https://github.com/llvm/llvm-project/pull/214481) | — | excluded | more than 30 changed files |
| middle | [#214470](https://github.com/llvm/llvm-project/pull/214470) | — | excluded | no linked fixing issue |
| middle | [#214437](https://github.com/llvm/llvm-project/pull/214437) | — | excluded | no linked fixing issue |
| middle | [#214436](https://github.com/llvm/llvm-project/pull/214436) | — | excluded | no linked fixing issue |
| middle | [#214411](https://github.com/llvm/llvm-project/pull/214411) | — | excluded | no linked fixing issue |
| middle | [#214410](https://github.com/llvm/llvm-project/pull/214410) | — | excluded | no linked fixing issue |
| middle | [#214381](https://github.com/llvm/llvm-project/pull/214381) | — | excluded | no linked fixing issue |
| middle | [#214379](https://github.com/llvm/llvm-project/pull/214379) | — | excluded | no linked fixing issue |
| middle | [#214376](https://github.com/llvm/llvm-project/pull/214376) | #213877 | ready_for_reproduction | drafts/middle/213877.json |
| middle | [#214365](https://github.com/llvm/llvm-project/pull/214365) | — | excluded | no linked fixing issue |
| middle | [#214362](https://github.com/llvm/llvm-project/pull/214362) | — | excluded | no linked fixing issue |
| middle | [#214315](https://github.com/llvm/llvm-project/pull/214315) | — | excluded | no linked fixing issue |
| middle | [#214285](https://github.com/llvm/llvm-project/pull/214285) | #205707 | ready_for_reproduction | drafts/middle/205707-95b1b6d95b0b.json |
| middle | [#214283](https://github.com/llvm/llvm-project/pull/214283) | — | excluded | no linked fixing issue |
| middle | [#214280](https://github.com/llvm/llvm-project/pull/214280) | — | excluded | no linked fixing issue |
| middle | [#214278](https://github.com/llvm/llvm-project/pull/214278) | — | excluded | no linked fixing issue |
| middle | [#214269](https://github.com/llvm/llvm-project/pull/214269) | — | excluded | no linked fixing issue |
| middle | [#214262](https://github.com/llvm/llvm-project/pull/214262) | #214181 | ready_for_reproduction | drafts/middle/214181.json |
| middle | [#214262](https://github.com/llvm/llvm-project/pull/214262) | #214163 | ready_for_reproduction | drafts/middle/214163.json |
| middle | [#214253](https://github.com/llvm/llvm-project/pull/214253) | — | excluded | no linked fixing issue |
| middle | [#214252](https://github.com/llvm/llvm-project/pull/214252) | — | excluded | no linked fixing issue |
| middle | [#214211](https://github.com/llvm/llvm-project/pull/214211) | — | excluded | no linked fixing issue |
| middle | [#214206](https://github.com/llvm/llvm-project/pull/214206) | — | excluded | no linked fixing issue |
| middle | [#214191](https://github.com/llvm/llvm-project/pull/214191) | — | excluded | no linked fixing issue |
| middle | [#214164](https://github.com/llvm/llvm-project/pull/214164) | — | excluded | no linked fixing issue |
| middle | [#214156](https://github.com/llvm/llvm-project/pull/214156) | — | excluded | no linked fixing issue |
| middle | [#214133](https://github.com/llvm/llvm-project/pull/214133) | — | excluded | no linked fixing issue |
| middle | [#214110](https://github.com/llvm/llvm-project/pull/214110) | — | excluded | no linked fixing issue |
| middle | [#214057](https://github.com/llvm/llvm-project/pull/214057) | — | excluded | no linked fixing issue |
| middle | [#214047](https://github.com/llvm/llvm-project/pull/214047) | — | excluded | no linked fixing issue |
| middle | [#214003](https://github.com/llvm/llvm-project/pull/214003) | — | excluded | no linked fixing issue |
| middle | [#213999](https://github.com/llvm/llvm-project/pull/213999) | — | excluded | no linked fixing issue |
| middle | [#213995](https://github.com/llvm/llvm-project/pull/213995) | — | excluded | no linked fixing issue |
| middle | [#213992](https://github.com/llvm/llvm-project/pull/213992) | — | excluded | no linked fixing issue |
| middle | [#213985](https://github.com/llvm/llvm-project/pull/213985) | — | excluded | no linked fixing issue |
| middle | [#213937](https://github.com/llvm/llvm-project/pull/213937) | — | excluded | no linked fixing issue |
| middle | [#213928](https://github.com/llvm/llvm-project/pull/213928) | — | excluded | no linked fixing issue |
| middle | [#213926](https://github.com/llvm/llvm-project/pull/213926) | — | excluded | no linked fixing issue |
| middle | [#213902](https://github.com/llvm/llvm-project/pull/213902) | — | excluded | no linked fixing issue |
| middle | [#213883](https://github.com/llvm/llvm-project/pull/213883) | #213881 | ready_for_reproduction | drafts/middle/213881.json |
| middle | [#213879](https://github.com/llvm/llvm-project/pull/213879) | — | excluded | no linked fixing issue |
| middle | [#213875](https://github.com/llvm/llvm-project/pull/213875) | — | excluded | no linked fixing issue |
| middle | [#213864](https://github.com/llvm/llvm-project/pull/213864) | — | excluded | no linked fixing issue |
| middle | [#213812](https://github.com/llvm/llvm-project/pull/213812) | #211686 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#213807](https://github.com/llvm/llvm-project/pull/213807) | — | excluded | no linked fixing issue |
| middle | [#213786](https://github.com/llvm/llvm-project/pull/213786) | — | excluded | no linked fixing issue |
| middle | [#213764](https://github.com/llvm/llvm-project/pull/213764) | — | excluded | no linked fixing issue |
| middle | [#213763](https://github.com/llvm/llvm-project/pull/213763) | #211686 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#213753](https://github.com/llvm/llvm-project/pull/213753) | — | excluded | no linked fixing issue |
| middle | [#213744](https://github.com/llvm/llvm-project/pull/213744) | — | excluded | no linked fixing issue |
| middle | [#213712](https://github.com/llvm/llvm-project/pull/213712) | — | excluded | no linked fixing issue |
| middle | [#213709](https://github.com/llvm/llvm-project/pull/213709) | #213708 | ready_for_reproduction | drafts/middle/213708.json |
| middle | [#213677](https://github.com/llvm/llvm-project/pull/213677) | — | excluded | no linked fixing issue |
| middle | [#213668](https://github.com/llvm/llvm-project/pull/213668) | — | excluded | no linked fixing issue |
| middle | [#213662](https://github.com/llvm/llvm-project/pull/213662) | — | excluded | no linked fixing issue |
| middle | [#213651](https://github.com/llvm/llvm-project/pull/213651) | — | excluded | no linked fixing issue |
| middle | [#213638](https://github.com/llvm/llvm-project/pull/213638) | — | excluded | no linked fixing issue |
| middle | [#213631](https://github.com/llvm/llvm-project/pull/213631) | #213232 | ready_for_reproduction | drafts/middle/213232.json |
| middle | [#213609](https://github.com/llvm/llvm-project/pull/213609) | — | excluded | no linked fixing issue |
| middle | [#213608](https://github.com/llvm/llvm-project/pull/213608) | — | excluded | no linked fixing issue |
| middle | [#213604](https://github.com/llvm/llvm-project/pull/213604) | #213206 | ready_for_reproduction | drafts/middle/213206.json |
| middle | [#213588](https://github.com/llvm/llvm-project/pull/213588) | — | excluded | no linked fixing issue |
| middle | [#213580](https://github.com/llvm/llvm-project/pull/213580) | #49843 | excluded | no target-family production source change; no changed lit test |
| middle | [#213546](https://github.com/llvm/llvm-project/pull/213546) | #212453 | excluded | no changed lit test |
| middle | [#213544](https://github.com/llvm/llvm-project/pull/213544) | — | excluded | no linked fixing issue |
| middle | [#213488](https://github.com/llvm/llvm-project/pull/213488) | — | excluded | no linked fixing issue |
| middle | [#213416](https://github.com/llvm/llvm-project/pull/213416) | — | excluded | no linked fixing issue |
| middle | [#213309](https://github.com/llvm/llvm-project/pull/213309) | — | excluded | no linked fixing issue |
| middle | [#213304](https://github.com/llvm/llvm-project/pull/213304) | — | excluded | no linked fixing issue |
| middle | [#213300](https://github.com/llvm/llvm-project/pull/213300) | — | excluded | no linked fixing issue |
| middle | [#213180](https://github.com/llvm/llvm-project/pull/213180) | — | excluded | no linked fixing issue |
| middle | [#213133](https://github.com/llvm/llvm-project/pull/213133) | — | excluded | no linked fixing issue |
| middle | [#213081](https://github.com/llvm/llvm-project/pull/213081) | — | excluded | no linked fixing issue |
| middle | [#213039](https://github.com/llvm/llvm-project/pull/213039) | — | excluded | no linked fixing issue |
| middle | [#213013](https://github.com/llvm/llvm-project/pull/213013) | — | excluded | no linked fixing issue |
| middle | [#212892](https://github.com/llvm/llvm-project/pull/212892) | #57928 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#212801](https://github.com/llvm/llvm-project/pull/212801) | — | excluded | no linked fixing issue |
| middle | [#212786](https://github.com/llvm/llvm-project/pull/212786) | — | excluded | no linked fixing issue |
| middle | [#212742](https://github.com/llvm/llvm-project/pull/212742) | #210071 | ready_for_reproduction | drafts/middle/210071.json |
| middle | [#212736](https://github.com/llvm/llvm-project/pull/212736) | — | excluded | no linked fixing issue |
| middle | [#212656](https://github.com/llvm/llvm-project/pull/212656) | #204876 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#212650](https://github.com/llvm/llvm-project/pull/212650) | — | excluded | no linked fixing issue |
| middle | [#212616](https://github.com/llvm/llvm-project/pull/212616) | — | excluded | no linked fixing issue |
| middle | [#212579](https://github.com/llvm/llvm-project/pull/212579) | — | excluded | no linked fixing issue |
| middle | [#212508](https://github.com/llvm/llvm-project/pull/212508) | — | excluded | no linked fixing issue |
| middle | [#212490](https://github.com/llvm/llvm-project/pull/212490) | — | excluded | no linked fixing issue |
| middle | [#212485](https://github.com/llvm/llvm-project/pull/212485) | #207744 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#212485](https://github.com/llvm/llvm-project/pull/212485) | #212027 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#212473](https://github.com/llvm/llvm-project/pull/212473) | #212472 | ready_for_reproduction | drafts/middle/212472.json |
| middle | [#212470](https://github.com/llvm/llvm-project/pull/212470) | #212468 | ready_for_reproduction | drafts/middle/212468.json |
| middle | [#212429](https://github.com/llvm/llvm-project/pull/212429) | — | excluded | no linked fixing issue |
| middle | [#212364](https://github.com/llvm/llvm-project/pull/212364) | #194930 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#212304](https://github.com/llvm/llvm-project/pull/212304) | — | excluded | no linked fixing issue |
| middle | [#212266](https://github.com/llvm/llvm-project/pull/212266) | — | excluded | no linked fixing issue |
| middle | [#212265](https://github.com/llvm/llvm-project/pull/212265) | — | excluded | no linked fixing issue |
| middle | [#212198](https://github.com/llvm/llvm-project/pull/212198) | — | excluded | no linked fixing issue |
| middle | [#212133](https://github.com/llvm/llvm-project/pull/212133) | — | excluded | no linked fixing issue |
| middle | [#212132](https://github.com/llvm/llvm-project/pull/212132) | #138650 | ready_for_reproduction | drafts/middle/138650.json |
| middle | [#212084](https://github.com/llvm/llvm-project/pull/212084) | #210897 | ready_for_reproduction | drafts/middle/210897.json |
| middle | [#212058](https://github.com/llvm/llvm-project/pull/212058) | — | excluded | no linked fixing issue |
| middle | [#211972](https://github.com/llvm/llvm-project/pull/211972) | #194933 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#211969](https://github.com/llvm/llvm-project/pull/211969) | — | excluded | no linked fixing issue |
| middle | [#211863](https://github.com/llvm/llvm-project/pull/211863) | #211532 | excluded | no target-family production source change; more than 1500 changed lines; no concrete reproducer signal |
| middle | [#211814](https://github.com/llvm/llvm-project/pull/211814) | — | excluded | no linked fixing issue |
| middle | [#211804](https://github.com/llvm/llvm-project/pull/211804) | — | excluded | no linked fixing issue |
| middle | [#211618](https://github.com/llvm/llvm-project/pull/211618) | — | excluded | no linked fixing issue |
| middle | [#211617](https://github.com/llvm/llvm-project/pull/211617) | — | excluded | no linked fixing issue |
| middle | [#211577](https://github.com/llvm/llvm-project/pull/211577) | — | excluded | no linked fixing issue |
| middle | [#211529](https://github.com/llvm/llvm-project/pull/211529) | — | excluded | no linked fixing issue |
| middle | [#211497](https://github.com/llvm/llvm-project/pull/211497) | — | excluded | no linked fixing issue |
| middle | [#211424](https://github.com/llvm/llvm-project/pull/211424) | — | excluded | no linked fixing issue |
| middle | [#211352](https://github.com/llvm/llvm-project/pull/211352) | — | excluded | no linked fixing issue |
| middle | [#211307](https://github.com/llvm/llvm-project/pull/211307) | — | excluded | no linked fixing issue |
| middle | [#211256](https://github.com/llvm/llvm-project/pull/211256) | #211253 | excluded | no changed lit test; no concrete reproducer signal |
| middle | [#211255](https://github.com/llvm/llvm-project/pull/211255) | — | excluded | no linked fixing issue |
| middle | [#211223](https://github.com/llvm/llvm-project/pull/211223) | — | excluded | no linked fixing issue |
| middle | [#211218](https://github.com/llvm/llvm-project/pull/211218) | — | excluded | no linked fixing issue |
| middle | [#211108](https://github.com/llvm/llvm-project/pull/211108) | — | excluded | no linked fixing issue |
| middle | [#211043](https://github.com/llvm/llvm-project/pull/211043) | — | excluded | no linked fixing issue |
| middle | [#211022](https://github.com/llvm/llvm-project/pull/211022) | — | excluded | no linked fixing issue |
| middle | [#210963](https://github.com/llvm/llvm-project/pull/210963) | — | excluded | no linked fixing issue |
| middle | [#210909](https://github.com/llvm/llvm-project/pull/210909) | — | excluded | no linked fixing issue |
| middle | [#210711](https://github.com/llvm/llvm-project/pull/210711) | #186554 | ready_for_reproduction | drafts/middle/186554.json |
| middle | [#210672](https://github.com/llvm/llvm-project/pull/210672) | — | excluded | no linked fixing issue |
| middle | [#210516](https://github.com/llvm/llvm-project/pull/210516) | #210452 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| middle | [#210399](https://github.com/llvm/llvm-project/pull/210399) | — | excluded | no linked fixing issue |
| middle | [#210322](https://github.com/llvm/llvm-project/pull/210322) | — | excluded | no linked fixing issue |
| middle | [#210138](https://github.com/llvm/llvm-project/pull/210138) | — | excluded | no linked fixing issue |
| middle | [#209786](https://github.com/llvm/llvm-project/pull/209786) | — | excluded | no linked fixing issue |
| middle | [#209675](https://github.com/llvm/llvm-project/pull/209675) | — | excluded | no linked fixing issue |
| middle | [#209484](https://github.com/llvm/llvm-project/pull/209484) | — | excluded | no linked fixing issue |
| middle | [#209097](https://github.com/llvm/llvm-project/pull/209097) | — | excluded | no linked fixing issue |
| middle | [#208952](https://github.com/llvm/llvm-project/pull/208952) | — | excluded | no linked fixing issue |
| middle | [#208906](https://github.com/llvm/llvm-project/pull/208906) | — | excluded | no linked fixing issue |
| middle | [#208871](https://github.com/llvm/llvm-project/pull/208871) | — | excluded | no linked fixing issue |
| middle | [#208500](https://github.com/llvm/llvm-project/pull/208500) | — | excluded | no linked fixing issue |
| middle | [#207662](https://github.com/llvm/llvm-project/pull/207662) | — | excluded | no linked fixing issue |
| middle | [#207527](https://github.com/llvm/llvm-project/pull/207527) | — | excluded | no linked fixing issue |
| middle | [#207522](https://github.com/llvm/llvm-project/pull/207522) | — | excluded | no linked fixing issue |
| middle | [#207146](https://github.com/llvm/llvm-project/pull/207146) | — | excluded | no linked fixing issue |
| middle | [#206896](https://github.com/llvm/llvm-project/pull/206896) | #206662 | excluded | more than 1500 changed lines; no concrete reproducer signal |
| middle | [#206445](https://github.com/llvm/llvm-project/pull/206445) | — | excluded | no linked fixing issue |
| middle | [#206259](https://github.com/llvm/llvm-project/pull/206259) | — | excluded | no linked fixing issue |
| middle | [#206017](https://github.com/llvm/llvm-project/pull/206017) | — | excluded | no linked fixing issue |
| middle | [#205525](https://github.com/llvm/llvm-project/pull/205525) | — | excluded | no linked fixing issue |
| middle | [#205102](https://github.com/llvm/llvm-project/pull/205102) | — | excluded | no linked fixing issue |
| middle | [#204958](https://github.com/llvm/llvm-project/pull/204958) | — | excluded | no linked fixing issue |
| middle | [#204957](https://github.com/llvm/llvm-project/pull/204957) | — | excluded | no linked fixing issue |
| middle | [#204725](https://github.com/llvm/llvm-project/pull/204725) | #200858 | ready_for_reproduction | drafts/middle/200858.json |
| middle | [#204029](https://github.com/llvm/llvm-project/pull/204029) | — | excluded | no linked fixing issue |
| middle | [#203171](https://github.com/llvm/llvm-project/pull/203171) | — | excluded | no linked fixing issue |
| middle | [#202582](https://github.com/llvm/llvm-project/pull/202582) | — | excluded | no linked fixing issue |
| middle | [#201821](https://github.com/llvm/llvm-project/pull/201821) | — | excluded | no linked fixing issue |
| middle | [#201076](https://github.com/llvm/llvm-project/pull/201076) | — | excluded | no linked fixing issue |
| middle | [#200424](https://github.com/llvm/llvm-project/pull/200424) | — | excluded | no linked fixing issue |
| middle | [#199544](https://github.com/llvm/llvm-project/pull/199544) | — | excluded | no linked fixing issue |
| middle | [#199437](https://github.com/llvm/llvm-project/pull/199437) | — | excluded | no linked fixing issue |
| middle | [#197180](https://github.com/llvm/llvm-project/pull/197180) | — | excluded | no linked fixing issue |
| middle | [#195268](https://github.com/llvm/llvm-project/pull/195268) | — | excluded | no linked fixing issue |
| middle | [#194860](https://github.com/llvm/llvm-project/pull/194860) | — | excluded | no linked fixing issue |
| middle | [#194854](https://github.com/llvm/llvm-project/pull/194854) | — | excluded | no linked fixing issue |
| middle | [#194852](https://github.com/llvm/llvm-project/pull/194852) | — | excluded | no linked fixing issue |
| middle | [#192802](https://github.com/llvm/llvm-project/pull/192802) | — | excluded | no linked fixing issue |
| middle | [#191909](https://github.com/llvm/llvm-project/pull/191909) | — | excluded | no linked fixing issue |
| middle | [#183158](https://github.com/llvm/llvm-project/pull/183158) | #182047 | excluded | no target-family production source change |
| middle | [#181331](https://github.com/llvm/llvm-project/pull/181331) | #178805 | ready_for_reproduction | drafts/middle/178805.json |
| middle | [#170290](https://github.com/llvm/llvm-project/pull/170290) | — | excluded | no linked fixing issue |
| middle | [#160083](https://github.com/llvm/llvm-project/pull/160083) | #159565 | ready_for_reproduction | drafts/middle/159565.json |
| middle | [#132820](https://github.com/llvm/llvm-project/pull/132820) | — | excluded | no linked fixing issue |
| middle | [#111334](https://github.com/llvm/llvm-project/pull/111334) | — | excluded | more than 30 changed files |
| bolt | [#218419](https://github.com/llvm/llvm-project/pull/218419) | — | excluded | no linked fixing issue |
| bolt | [#218408](https://github.com/llvm/llvm-project/pull/218408) | — | excluded | no linked fixing issue |
| bolt | [#218396](https://github.com/llvm/llvm-project/pull/218396) | — | excluded | no linked fixing issue |
| bolt | [#218036](https://github.com/llvm/llvm-project/pull/218036) | — | excluded | no linked fixing issue |
| bolt | [#217944](https://github.com/llvm/llvm-project/pull/217944) | — | excluded | no linked fixing issue |
| bolt | [#217732](https://github.com/llvm/llvm-project/pull/217732) | — | excluded | no linked fixing issue |
| bolt | [#217095](https://github.com/llvm/llvm-project/pull/217095) | — | excluded | no linked fixing issue |
| bolt | [#216725](https://github.com/llvm/llvm-project/pull/216725) | — | excluded | no linked fixing issue |
| bolt | [#216654](https://github.com/llvm/llvm-project/pull/216654) | — | excluded | no linked fixing issue |
| bolt | [#216207](https://github.com/llvm/llvm-project/pull/216207) | — | excluded | no linked fixing issue |
| bolt | [#215991](https://github.com/llvm/llvm-project/pull/215991) | — | excluded | no linked fixing issue |
| bolt | [#215748](https://github.com/llvm/llvm-project/pull/215748) | — | excluded | no linked fixing issue |
| bolt | [#215541](https://github.com/llvm/llvm-project/pull/215541) | — | excluded | no linked fixing issue |
| bolt | [#215531](https://github.com/llvm/llvm-project/pull/215531) | — | excluded | no linked fixing issue |
| bolt | [#215527](https://github.com/llvm/llvm-project/pull/215527) | — | excluded | no linked fixing issue |
| bolt | [#215493](https://github.com/llvm/llvm-project/pull/215493) | — | excluded | no linked fixing issue |
| bolt | [#215429](https://github.com/llvm/llvm-project/pull/215429) | — | excluded | no linked fixing issue |
| bolt | [#215426](https://github.com/llvm/llvm-project/pull/215426) | — | excluded | no linked fixing issue |
| bolt | [#215415](https://github.com/llvm/llvm-project/pull/215415) | — | excluded | no linked fixing issue |
| bolt | [#215028](https://github.com/llvm/llvm-project/pull/215028) | — | excluded | no linked fixing issue |
| bolt | [#214903](https://github.com/llvm/llvm-project/pull/214903) | — | excluded | no linked fixing issue |
| bolt | [#214900](https://github.com/llvm/llvm-project/pull/214900) | — | excluded | no linked fixing issue |
| bolt | [#214893](https://github.com/llvm/llvm-project/pull/214893) | — | excluded | no linked fixing issue |
| bolt | [#214891](https://github.com/llvm/llvm-project/pull/214891) | — | excluded | no linked fixing issue |
| bolt | [#214890](https://github.com/llvm/llvm-project/pull/214890) | — | excluded | no linked fixing issue |
| bolt | [#214784](https://github.com/llvm/llvm-project/pull/214784) | — | excluded | no linked fixing issue |
| bolt | [#214410](https://github.com/llvm/llvm-project/pull/214410) | — | excluded | no linked fixing issue |
| bolt | [#214400](https://github.com/llvm/llvm-project/pull/214400) | — | excluded | no linked fixing issue |
| bolt | [#214292](https://github.com/llvm/llvm-project/pull/214292) | — | excluded | no linked fixing issue |
| bolt | [#213700](https://github.com/llvm/llvm-project/pull/213700) | — | excluded | no linked fixing issue |
| bolt | [#213000](https://github.com/llvm/llvm-project/pull/213000) | — | excluded | no linked fixing issue |
| bolt | [#212625](https://github.com/llvm/llvm-project/pull/212625) | — | excluded | no linked fixing issue |
| bolt | [#211940](https://github.com/llvm/llvm-project/pull/211940) | — | excluded | no linked fixing issue |
| bolt | [#211935](https://github.com/llvm/llvm-project/pull/211935) | — | excluded | no linked fixing issue |
| bolt | [#211485](https://github.com/llvm/llvm-project/pull/211485) | — | excluded | no linked fixing issue |
| bolt | [#211382](https://github.com/llvm/llvm-project/pull/211382) | — | excluded | no linked fixing issue |
| bolt | [#210653](https://github.com/llvm/llvm-project/pull/210653) | — | excluded | no linked fixing issue |
| bolt | [#210217](https://github.com/llvm/llvm-project/pull/210217) | — | excluded | no linked fixing issue |
| bolt | [#210199](https://github.com/llvm/llvm-project/pull/210199) | — | excluded | no linked fixing issue |
| bolt | [#210198](https://github.com/llvm/llvm-project/pull/210198) | — | excluded | no linked fixing issue |
| bolt | [#209995](https://github.com/llvm/llvm-project/pull/209995) | — | excluded | no linked fixing issue |
| bolt | [#209949](https://github.com/llvm/llvm-project/pull/209949) | — | excluded | no linked fixing issue |
| bolt | [#209932](https://github.com/llvm/llvm-project/pull/209932) | — | excluded | no linked fixing issue |
| bolt | [#209567](https://github.com/llvm/llvm-project/pull/209567) | — | excluded | no linked fixing issue |
| bolt | [#209474](https://github.com/llvm/llvm-project/pull/209474) | — | excluded | no linked fixing issue |
| bolt | [#208634](https://github.com/llvm/llvm-project/pull/208634) | — | excluded | no linked fixing issue |
| bolt | [#208450](https://github.com/llvm/llvm-project/pull/208450) | #208440 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| bolt | [#208396](https://github.com/llvm/llvm-project/pull/208396) | #138254 | excluded | no target-family production source change |
| bolt | [#208158](https://github.com/llvm/llvm-project/pull/208158) | — | excluded | no linked fixing issue |
| bolt | [#207899](https://github.com/llvm/llvm-project/pull/207899) | — | excluded | no linked fixing issue |
| bolt | [#207724](https://github.com/llvm/llvm-project/pull/207724) | — | excluded | no linked fixing issue |
| bolt | [#207408](https://github.com/llvm/llvm-project/pull/207408) | — | excluded | no linked fixing issue |
| bolt | [#207292](https://github.com/llvm/llvm-project/pull/207292) | — | excluded | no linked fixing issue |
| bolt | [#207291](https://github.com/llvm/llvm-project/pull/207291) | — | excluded | no linked fixing issue |
| bolt | [#206999](https://github.com/llvm/llvm-project/pull/206999) | — | excluded | no linked fixing issue |
| bolt | [#206944](https://github.com/llvm/llvm-project/pull/206944) | — | excluded | no linked fixing issue |
| bolt | [#206830](https://github.com/llvm/llvm-project/pull/206830) | — | excluded | no linked fixing issue |
| bolt | [#206819](https://github.com/llvm/llvm-project/pull/206819) | — | excluded | no linked fixing issue |
| bolt | [#206753](https://github.com/llvm/llvm-project/pull/206753) | — | excluded | no linked fixing issue |
| bolt | [#206742](https://github.com/llvm/llvm-project/pull/206742) | — | excluded | no linked fixing issue |
| bolt | [#206612](https://github.com/llvm/llvm-project/pull/206612) | — | excluded | no linked fixing issue |
| bolt | [#206581](https://github.com/llvm/llvm-project/pull/206581) | — | excluded | no linked fixing issue |
| bolt | [#206554](https://github.com/llvm/llvm-project/pull/206554) | — | excluded | no linked fixing issue |
| bolt | [#206437](https://github.com/llvm/llvm-project/pull/206437) | — | excluded | no linked fixing issue |
| bolt | [#206402](https://github.com/llvm/llvm-project/pull/206402) | — | excluded | no linked fixing issue |
| bolt | [#206183](https://github.com/llvm/llvm-project/pull/206183) | — | excluded | no linked fixing issue |
| bolt | [#206068](https://github.com/llvm/llvm-project/pull/206068) | — | excluded | no linked fixing issue |
| bolt | [#205545](https://github.com/llvm/llvm-project/pull/205545) | — | excluded | no linked fixing issue |
| bolt | [#205480](https://github.com/llvm/llvm-project/pull/205480) | — | excluded | no linked fixing issue |
| bolt | [#205211](https://github.com/llvm/llvm-project/pull/205211) | #198455 | ready_for_reproduction | drafts/bolt/198455.json |
| bolt | [#205140](https://github.com/llvm/llvm-project/pull/205140) | — | excluded | no linked fixing issue |
| bolt | [#204902](https://github.com/llvm/llvm-project/pull/204902) | — | excluded | no linked fixing issue |
| bolt | [#204607](https://github.com/llvm/llvm-project/pull/204607) | — | excluded | no linked fixing issue |
| bolt | [#204553](https://github.com/llvm/llvm-project/pull/204553) | — | excluded | no linked fixing issue |
| bolt | [#204546](https://github.com/llvm/llvm-project/pull/204546) | — | excluded | no linked fixing issue |
| bolt | [#204475](https://github.com/llvm/llvm-project/pull/204475) | #201371 | ready_for_reproduction | drafts/bolt/201371.json |
| bolt | [#204262](https://github.com/llvm/llvm-project/pull/204262) | — | excluded | no linked fixing issue |
| bolt | [#204261](https://github.com/llvm/llvm-project/pull/204261) | — | excluded | no linked fixing issue |
| bolt | [#204229](https://github.com/llvm/llvm-project/pull/204229) | #198181 | ready_for_reproduction | drafts/bolt/198181.json |
| bolt | [#204203](https://github.com/llvm/llvm-project/pull/204203) | — | excluded | no linked fixing issue |
| bolt | [#203964](https://github.com/llvm/llvm-project/pull/203964) | — | excluded | no linked fixing issue |
| bolt | [#203962](https://github.com/llvm/llvm-project/pull/203962) | — | excluded | no linked fixing issue |
| bolt | [#203651](https://github.com/llvm/llvm-project/pull/203651) | — | excluded | no linked fixing issue |
| bolt | [#203628](https://github.com/llvm/llvm-project/pull/203628) | — | excluded | no linked fixing issue |
| bolt | [#203479](https://github.com/llvm/llvm-project/pull/203479) | — | excluded | no linked fixing issue |
| bolt | [#203464](https://github.com/llvm/llvm-project/pull/203464) | — | excluded | no linked fixing issue |
| bolt | [#203081](https://github.com/llvm/llvm-project/pull/203081) | — | excluded | no linked fixing issue |
| bolt | [#202998](https://github.com/llvm/llvm-project/pull/202998) | — | excluded | no linked fixing issue |
| bolt | [#202856](https://github.com/llvm/llvm-project/pull/202856) | — | excluded | no linked fixing issue |
| bolt | [#202813](https://github.com/llvm/llvm-project/pull/202813) | — | excluded | no linked fixing issue |
| bolt | [#202420](https://github.com/llvm/llvm-project/pull/202420) | — | excluded | no linked fixing issue |
| bolt | [#202412](https://github.com/llvm/llvm-project/pull/202412) | — | excluded | no linked fixing issue |
| bolt | [#202375](https://github.com/llvm/llvm-project/pull/202375) | — | excluded | no linked fixing issue |
| bolt | [#202309](https://github.com/llvm/llvm-project/pull/202309) | — | excluded | no linked fixing issue |
| bolt | [#201986](https://github.com/llvm/llvm-project/pull/201986) | — | excluded | no linked fixing issue |
| bolt | [#201917](https://github.com/llvm/llvm-project/pull/201917) | #201701 | ready_for_reproduction | drafts/bolt/201701.json |
| bolt | [#201792](https://github.com/llvm/llvm-project/pull/201792) | — | excluded | no linked fixing issue |
| bolt | [#201378](https://github.com/llvm/llvm-project/pull/201378) | — | excluded | no linked fixing issue |
| bolt | [#200725](https://github.com/llvm/llvm-project/pull/200725) | — | excluded | no linked fixing issue |
| bolt | [#200706](https://github.com/llvm/llvm-project/pull/200706) | — | excluded | no linked fixing issue |
| bolt | [#200700](https://github.com/llvm/llvm-project/pull/200700) | — | excluded | no linked fixing issue |
| bolt | [#200637](https://github.com/llvm/llvm-project/pull/200637) | — | excluded | no linked fixing issue |
| bolt | [#200476](https://github.com/llvm/llvm-project/pull/200476) | — | excluded | no linked fixing issue |
| bolt | [#199996](https://github.com/llvm/llvm-project/pull/199996) | — | excluded | no linked fixing issue |
| bolt | [#199886](https://github.com/llvm/llvm-project/pull/199886) | — | excluded | no linked fixing issue |
| bolt | [#199465](https://github.com/llvm/llvm-project/pull/199465) | — | excluded | no linked fixing issue |
| bolt | [#199324](https://github.com/llvm/llvm-project/pull/199324) | — | excluded | no linked fixing issue |
| bolt | [#199323](https://github.com/llvm/llvm-project/pull/199323) | — | excluded | no linked fixing issue |
| bolt | [#199322](https://github.com/llvm/llvm-project/pull/199322) | — | excluded | no linked fixing issue |
| bolt | [#199321](https://github.com/llvm/llvm-project/pull/199321) | — | excluded | no linked fixing issue |
| bolt | [#199320](https://github.com/llvm/llvm-project/pull/199320) | — | excluded | no linked fixing issue |
| bolt | [#198863](https://github.com/llvm/llvm-project/pull/198863) | — | excluded | no linked fixing issue |
| bolt | [#198857](https://github.com/llvm/llvm-project/pull/198857) | — | excluded | no linked fixing issue |
| bolt | [#198856](https://github.com/llvm/llvm-project/pull/198856) | — | excluded | no linked fixing issue |
| bolt | [#198569](https://github.com/llvm/llvm-project/pull/198569) | — | excluded | no linked fixing issue |
| bolt | [#198282](https://github.com/llvm/llvm-project/pull/198282) | — | excluded | no linked fixing issue |
| bolt | [#198192](https://github.com/llvm/llvm-project/pull/198192) | — | excluded | no linked fixing issue |
| bolt | [#197859](https://github.com/llvm/llvm-project/pull/197859) | — | excluded | no linked fixing issue |
| bolt | [#197702](https://github.com/llvm/llvm-project/pull/197702) | — | excluded | no linked fixing issue |
| bolt | [#197670](https://github.com/llvm/llvm-project/pull/197670) | — | excluded | no linked fixing issue |
| bolt | [#197655](https://github.com/llvm/llvm-project/pull/197655) | — | excluded | no linked fixing issue |
| bolt | [#197565](https://github.com/llvm/llvm-project/pull/197565) | #188250 | needs_manual_reproducer | no concrete reproducer signal |
| bolt | [#197464](https://github.com/llvm/llvm-project/pull/197464) | — | excluded | no linked fixing issue |
| bolt | [#197359](https://github.com/llvm/llvm-project/pull/197359) | — | excluded | no linked fixing issue |
| bolt | [#197294](https://github.com/llvm/llvm-project/pull/197294) | — | excluded | no linked fixing issue |
| bolt | [#197226](https://github.com/llvm/llvm-project/pull/197226) | — | excluded | no linked fixing issue |
| bolt | [#196854](https://github.com/llvm/llvm-project/pull/196854) | — | excluded | no linked fixing issue |
| bolt | [#196777](https://github.com/llvm/llvm-project/pull/196777) | — | excluded | no linked fixing issue |
| bolt | [#196672](https://github.com/llvm/llvm-project/pull/196672) | — | excluded | no linked fixing issue |
| bolt | [#196411](https://github.com/llvm/llvm-project/pull/196411) | — | excluded | no linked fixing issue |
| bolt | [#196383](https://github.com/llvm/llvm-project/pull/196383) | #110407 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| bolt | [#196200](https://github.com/llvm/llvm-project/pull/196200) | — | excluded | no linked fixing issue |
| bolt | [#196196](https://github.com/llvm/llvm-project/pull/196196) | — | excluded | no linked fixing issue |
| bolt | [#196179](https://github.com/llvm/llvm-project/pull/196179) | — | excluded | no linked fixing issue |
| bolt | [#196051](https://github.com/llvm/llvm-project/pull/196051) | — | excluded | no linked fixing issue |
| bolt | [#195986](https://github.com/llvm/llvm-project/pull/195986) | — | excluded | no linked fixing issue |
| bolt | [#195878](https://github.com/llvm/llvm-project/pull/195878) | — | excluded | no linked fixing issue |
| bolt | [#195691](https://github.com/llvm/llvm-project/pull/195691) | — | excluded | no linked fixing issue |
| bolt | [#195272](https://github.com/llvm/llvm-project/pull/195272) | — | excluded | no linked fixing issue |
| bolt | [#195032](https://github.com/llvm/llvm-project/pull/195032) | — | excluded | no linked fixing issue |
| bolt | [#194896](https://github.com/llvm/llvm-project/pull/194896) | — | excluded | no linked fixing issue |
| bolt | [#194866](https://github.com/llvm/llvm-project/pull/194866) | — | excluded | no linked fixing issue |
| bolt | [#194538](https://github.com/llvm/llvm-project/pull/194538) | — | excluded | no linked fixing issue |
| bolt | [#194523](https://github.com/llvm/llvm-project/pull/194523) | — | excluded | no linked fixing issue |
| bolt | [#194363](https://github.com/llvm/llvm-project/pull/194363) | — | excluded | no linked fixing issue |
| bolt | [#194280](https://github.com/llvm/llvm-project/pull/194280) | — | excluded | no linked fixing issue |
| bolt | [#194200](https://github.com/llvm/llvm-project/pull/194200) | — | excluded | no linked fixing issue |
| bolt | [#193998](https://github.com/llvm/llvm-project/pull/193998) | — | excluded | no linked fixing issue |
| bolt | [#193946](https://github.com/llvm/llvm-project/pull/193946) | — | excluded | no linked fixing issue |
| bolt | [#193913](https://github.com/llvm/llvm-project/pull/193913) | — | excluded | no linked fixing issue |
| bolt | [#193843](https://github.com/llvm/llvm-project/pull/193843) | — | excluded | no linked fixing issue |
| bolt | [#193781](https://github.com/llvm/llvm-project/pull/193781) | — | excluded | no linked fixing issue |
| bolt | [#193252](https://github.com/llvm/llvm-project/pull/193252) | — | excluded | no linked fixing issue |
| bolt | [#193126](https://github.com/llvm/llvm-project/pull/193126) | — | excluded | no linked fixing issue |
| bolt | [#192716](https://github.com/llvm/llvm-project/pull/192716) | #192552 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| bolt | [#192525](https://github.com/llvm/llvm-project/pull/192525) | — | excluded | no linked fixing issue |
| bolt | [#192391](https://github.com/llvm/llvm-project/pull/192391) | — | excluded | no linked fixing issue |
| bolt | [#192390](https://github.com/llvm/llvm-project/pull/192390) | — | excluded | no linked fixing issue |
| bolt | [#192289](https://github.com/llvm/llvm-project/pull/192289) | — | excluded | no linked fixing issue |
| bolt | [#192188](https://github.com/llvm/llvm-project/pull/192188) | — | excluded | no linked fixing issue |
| bolt | [#192166](https://github.com/llvm/llvm-project/pull/192166) | #192084 | ready_for_reproduction | drafts/bolt/192084.json |
| bolt | [#191841](https://github.com/llvm/llvm-project/pull/191841) | — | excluded | no linked fixing issue |
| bolt | [#191669](https://github.com/llvm/llvm-project/pull/191669) | — | excluded | no linked fixing issue |
| bolt | [#191666](https://github.com/llvm/llvm-project/pull/191666) | — | excluded | no linked fixing issue |
| bolt | [#191501](https://github.com/llvm/llvm-project/pull/191501) | — | excluded | no linked fixing issue |
| bolt | [#191474](https://github.com/llvm/llvm-project/pull/191474) | — | excluded | no linked fixing issue |
| bolt | [#191453](https://github.com/llvm/llvm-project/pull/191453) | — | excluded | no linked fixing issue |
| bolt | [#190978](https://github.com/llvm/llvm-project/pull/190978) | — | excluded | no linked fixing issue |
| bolt | [#190905](https://github.com/llvm/llvm-project/pull/190905) | — | excluded | no linked fixing issue |
| bolt | [#190902](https://github.com/llvm/llvm-project/pull/190902) | — | excluded | no linked fixing issue |
| bolt | [#190685](https://github.com/llvm/llvm-project/pull/190685) | — | excluded | no linked fixing issue |
| bolt | [#190675](https://github.com/llvm/llvm-project/pull/190675) | — | excluded | no linked fixing issue |
| bolt | [#190519](https://github.com/llvm/llvm-project/pull/190519) | — | excluded | no linked fixing issue |
| bolt | [#190370](https://github.com/llvm/llvm-project/pull/190370) | #190366 | needs_linkage_review | issue URL is referenced without an explicit closing relationship |
| bolt | [#190359](https://github.com/llvm/llvm-project/pull/190359) | — | excluded | no linked fixing issue |
| bolt | [#190282](https://github.com/llvm/llvm-project/pull/190282) | — | excluded | no linked fixing issue |
| bolt | [#189931](https://github.com/llvm/llvm-project/pull/189931) | — | excluded | no linked fixing issue |
| bolt | [#189715](https://github.com/llvm/llvm-project/pull/189715) | — | excluded | no linked fixing issue |
| bolt | [#189338](https://github.com/llvm/llvm-project/pull/189338) | — | excluded | no linked fixing issue |
| bolt | [#189304](https://github.com/llvm/llvm-project/pull/189304) | — | excluded | no linked fixing issue |
| bolt | [#189297](https://github.com/llvm/llvm-project/pull/189297) | — | excluded | no linked fixing issue |
| bolt | [#188184](https://github.com/llvm/llvm-project/pull/188184) | — | excluded | no linked fixing issue |
| bolt | [#187955](https://github.com/llvm/llvm-project/pull/187955) | — | excluded | no linked fixing issue |
| bolt | [#187409](https://github.com/llvm/llvm-project/pull/187409) | — | excluded | no linked fixing issue |
| bolt | [#186850](https://github.com/llvm/llvm-project/pull/186850) | — | excluded | no linked fixing issue |
| bolt | [#186685](https://github.com/llvm/llvm-project/pull/186685) | — | excluded | no linked fixing issue |
| bolt | [#186003](https://github.com/llvm/llvm-project/pull/186003) | — | excluded | no linked fixing issue |
| bolt | [#185865](https://github.com/llvm/llvm-project/pull/185865) | — | excluded | no linked fixing issue |
| bolt | [#185731](https://github.com/llvm/llvm-project/pull/185731) | — | excluded | no linked fixing issue |
| bolt | [#185662](https://github.com/llvm/llvm-project/pull/185662) | — | excluded | no linked fixing issue |
| bolt | [#185443](https://github.com/llvm/llvm-project/pull/185443) | — | excluded | no linked fixing issue |
| bolt | [#185164](https://github.com/llvm/llvm-project/pull/185164) | — | excluded | no linked fixing issue |
| bolt | [#185047](https://github.com/llvm/llvm-project/pull/185047) | — | excluded | no linked fixing issue |
| bolt | [#184742](https://github.com/llvm/llvm-project/pull/184742) | — | excluded | no linked fixing issue |
| bolt | [#184642](https://github.com/llvm/llvm-project/pull/184642) | — | excluded | no linked fixing issue |
| bolt | [#184074](https://github.com/llvm/llvm-project/pull/184074) | — | excluded | no linked fixing issue |
| bolt | [#183919](https://github.com/llvm/llvm-project/pull/183919) | — | excluded | no linked fixing issue |
| bolt | [#183880](https://github.com/llvm/llvm-project/pull/183880) | — | excluded | no linked fixing issue |
| bolt | [#183704](https://github.com/llvm/llvm-project/pull/183704) | — | excluded | no linked fixing issue |
| bolt | [#183298](https://github.com/llvm/llvm-project/pull/183298) | — | excluded | no linked fixing issue |
| bolt | [#183187](https://github.com/llvm/llvm-project/pull/183187) | — | excluded | no linked fixing issue |
| bolt | [#183186](https://github.com/llvm/llvm-project/pull/183186) | — | excluded | no linked fixing issue |
| bolt | [#183185](https://github.com/llvm/llvm-project/pull/183185) | — | excluded | no linked fixing issue |
| bolt | [#183184](https://github.com/llvm/llvm-project/pull/183184) | — | excluded | no linked fixing issue |
| bolt | [#183151](https://github.com/llvm/llvm-project/pull/183151) | — | excluded | no linked fixing issue |
| bolt | [#181177](https://github.com/llvm/llvm-project/pull/181177) | — | excluded | no linked fixing issue |
| bolt | [#180464](https://github.com/llvm/llvm-project/pull/180464) | — | excluded | no linked fixing issue |
| bolt | [#177359](https://github.com/llvm/llvm-project/pull/177359) | — | excluded | no linked fixing issue |
| bolt | [#177165](https://github.com/llvm/llvm-project/pull/177165) | — | excluded | no linked fixing issue |
| bolt | [#176859](https://github.com/llvm/llvm-project/pull/176859) | — | excluded | no linked fixing issue |
| bolt | [#176173](https://github.com/llvm/llvm-project/pull/176173) | — | excluded | no linked fixing issue |
| bolt | [#176135](https://github.com/llvm/llvm-project/pull/176135) | #170973 | needs_manual_reproducer | no concrete reproducer signal |
| bolt | [#173952](https://github.com/llvm/llvm-project/pull/173952) | — | excluded | no linked fixing issue |
| bolt | [#171144](https://github.com/llvm/llvm-project/pull/171144) | — | excluded | no linked fixing issue |
| bolt | [#165493](https://github.com/llvm/llvm-project/pull/165493) | — | excluded | no linked fixing issue |
| bolt | [#163785](https://github.com/llvm/llvm-project/pull/163785) | — | excluded | no linked fixing issue |
| bolt | [#160143](https://github.com/llvm/llvm-project/pull/160143) | — | excluded | no linked fixing issue |
| bolt | [#155776](https://github.com/llvm/llvm-project/pull/155776) | — | excluded | no linked fixing issue |

## Promotion checklist

For each `ready_for_reproduction` draft:

- [ ] Build the required LLVM projects at `base_commit`.
- [ ] Install the draft test payload and confirm the failure is task-relevant.
- [ ] Apply/check out `hints.fix_commit` and confirm the same test passes.
- [ ] Confirm the issue is a bounded bug fix, not a feature or broad refactor.
- [ ] Review bug type, hints, test isolation, and agent-visible information.
- [ ] Set `verified` to `true`, move the JSON to its family destination, and run validation.
