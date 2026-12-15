import json
from collections import Counter
from pathlib import Path

checks = json.loads(Path('blueprint/platform-uses-check.json').read_text())
exp = {
 ('spine-window','spine-polar'): 'The generic window lemma takes arbitrary IsPolar inputs at OneSidedCriterion.lean:73-75. Its body calls eventually_moment_le, not isPolar_primeError. The concrete prime error is supplied later by Main.lean:151-154.',
 ('ch2-short-span','ch2-root'): 'ChainValuation.lean:251-257 calls ramifyingOp_finrank_comap_and_short and span_isShort_eq_top. Neither these proof bodies nor TwistingData.root_lemma occurrences at Counting.lean:109 and ElementaryDivisors.lean:128 give a path from root_lemma to the target.',
 ('spine-A','ch2-seesaw'): 'ShortAndEnough.lean:146-151 uses Data.seesaw and weylNormSq_Bmu_le. The compact seesaw_periods declaration occurs only at CrudeRows.lean:74 and :92. Data.seesaw at SeesawTheorem.lean:135-158 uses a different unfolding chain, so there is no named call path from Theorem A to seesaw_periods.',
 ('ch3-twist','ch3-ribet'): 'TwistForRows.lean:20-44 uses IsRow.eventually_isBalanced and exists_anticyclotomic_twist. ribet_first_order is used at RibetElement.lean:171, not by either declaration.',
 ('ch3-twist','ch3-low-jumps'): 'The target uses IsRow.eventually_isBalanced at RowBalanced.lean:124-168. few_low_jumps occurs only at ExponentTheorems.lean:69 and CrystallineBound.lean:65; that lemma is not called by the balancing proof.',
 ('ch3-twist','ch3-sparse-cups'): 'As for low jumps, no call path exists from the balancing or twisting declarations to scaledCupBounds_sparse_thick. Its call is in CrystallineBound.lean:52.',
 ('ch3-sparse-cups','ch3-low-jumps'): 'SparseThickLetters.lean:253-271 calls scaledCupBounds_of_cut_windows. few_low_jumps is called only at ExponentTheorems.lean and CrystallineBound.lean:65, so it is background, not a direct prerequisite of this proof body.',
 ('spine-fit','ch3-ribet'): 'FitTwistsExist.lean:24-65 calls exists_mFoldTwist_selmerLengthLe, representation-row constructions and budget lemmas. No call to ribet_first_order or RibetElement occurs.',
 ('spine-fit','ch3-low-jumps'): 'The same proof gives no named path to few_low_jumps. The import-level background must not be mistaken for a proof dependency.',
 ('spine-fit','ch3-sparse-cups'): 'The same proof gives no named path to scaledCupBounds_sparse_thick.',
 ('ch3-lift-ratio','spine-fit'): 'LiftVolumeHeight.lean:103-104 takes O : D.IsFitFamily θ as a premise. It does not call exists_isFitFamily. The fit predicate is defined at FitTwists.lean:256-263.',
 ('spine-ratio-sq','spine-fit'): 'LongForms.lean:19 takes o : D.IsFitFamily θ as a premise. The existence theorem is used separately in integral_forms_long at LongForms.lean:66, not inside heightLe_volume_ratio_sq.',
 ('spine-grh-line','spine-grh'): 'New.zeros_on_line at Main.lean:194-197 takes h : DirichletLNonvanishingRightOfHalf as an argument. It contains no call to New.grh. The application to New.grh is a separate explanatory use.',
 ('spine-rh-transfer','spine-grh'): 'New.zeta_zeros_on_line at Main.lean:200-204 likewise takes the half-plane nonvanishing assertion as a premise rather than using New.grh in its proof body.',
}
trans = {
 ('spine-B','ch2-poisson'): ['Data.enough_forms -> Data.ramifiedColumns_fill_rows (ShortAndEnough.lean:176-177; FillingTheorem.lean:22-25)', 'Fits.exists_translate_finrank_comap_le (Moments.lean:301)', 'sum_le_of_positive_type (Moments.lean:226; used at :333)', 'energy_fixingSet_le (Moments.lean:105; used at :234)', 'Filling.sieve (GlobalSieve.lean:172; used at Moments.lean:149)', 'Filling.one_sided_poisson (GlobalSieve.lean:92; used at :184)'],
 ('spine-B','ch2-sieve'): ['Data.enough_forms -> Data.ramifiedColumns_fill_rows (ShortAndEnough.lean:176-177; FillingTheorem.lean:22-25)', 'Fits.exists_translate_finrank_comap_le -> sum_le_of_positive_type (Moments.lean:301, :333)', 'energy_fixingSet_le (Moments.lean:105; used at :234)', 'Filling.sieve (GlobalSieve.lean:172; used at Moments.lean:149)'],
 ('spine-B','ch2-energy'): ['Data.enough_forms -> Data.ramifiedColumns_fill_rows (ShortAndEnough.lean:176-177; FillingTheorem.lean:22-25)', 'Fits.exists_translate_finrank_comap_le (Moments.lean:301)', 'sum_le_of_positive_type (Moments.lean:226; used at :333)', 'energy_fixingSet_le (Moments.lean:105; used at :234)'],
 ('spine-A','ch2-jet-exponent'): ['Data.short_forms uses exists_indexDvd_Bmu_divisible (ShortAndEnough.lean:156)', 'the local valuation chain uses Data.IsGoodDatum.gaugeLe_Bmu_of_isMarked / gaugeLe_collisionSum (LocalStatement.lean:251-267)', 'those lemmas use Data.le_jetExponent (LocalStatement.lean:258 and :267)'],
 ('spine-A','ch2-jet-size'): ['Data.short_forms uses Data.weylNormSq_Bmu_le (ShortAndEnough.lean:149)', 'its proof uses jetSize_le_add (LocalStatement.lean:201-224, especially :218)'],
 ('spine-volume','ch3-exchange'): ['Data.volume_iota_eq_prod_liftVolume uses (exists_isTriangle ...).inner_weightedChain_eq (RowVolume.lean:44)', 'exists_isTriangle applies one_square twice (TriangleArrows.lean:113, :141-143)', 'one_square calls exchange_theorem (OneSquare.lean:71-72)'],
 ('spine-volume','ch3-one-square'): ['Data.volume_iota_eq_prod_liftVolume uses (exists_isTriangle ...).inner_weightedChain_eq (RowVolume.lean:44)', 'exists_isTriangle applies one_square twice (TriangleArrows.lean:113, :141-143)'],
 ('spine-crude-rows','ch3-one-square'): ['Data.crude_rows uses Data.gridPeriod_climb (CrudeRows.lean:194)', 'gridPeriod_climb uses hasRoute_succ (CrudeRows.lean:109-115)', 'hasRoute_succ uses exists_squareLaw_grid (CrudeRows.lean:52-54)', 'exists_squareLaw_grid calls one_square (RowLadder.lean:16-24)'],
 ('spine-crude-rows','ch3-exchange'): ['Data.crude_rows -> Data.gridPeriod_climb -> hasRoute_succ -> exists_squareLaw_grid -> one_square (CrudeRows.lean:52-54, :109-115, :194; RowLadder.lean:16-24)', 'one_square calls exchange_theorem (OneSquare.lean:71-72)'],
}
internal = {
 ('ch3-height-nonneg','spine-product-formula'): 'HeightLe.nonneg calls log_product_formula at Heights.lean:77, in the same module.',
 ('spine-rh-full','spine-grh'): 'Main.lean:4 is theorem riemannHypothesis := New.zeta_zeros_on_line New.grh. New.grh occurs explicitly in the root-module proof body.',
}
assert len(exp)==14 and len(trans)==9 and len(internal)==2
assert set(exp)|set(trans)|set(internal) == {(x['from'],x['uses']) for x in checks if not x['any_accepted_route']}
out=[]
for x in checks:
    k=(x['from'],x['uses'])
    y={'from':x['from'],'uses':x['uses'],'from_id':x['from_id'],'uses_id':x['uses_id'],
       'platform_chosen_route':x['chosen_route'],'platform_any_accepted_route':x['any_accepted_route']}
    if k in exp:
        y.update(kind='expository-only', source=exp[k], display='dashed gray; explanatory, not a Lean dependency', retained=True)
    elif k in trans:
        y.update(kind='transitive', source='; '.join(trans[k]), proof_path=trans[k], display='dotted')
    elif k in internal:
        y.update(kind='module-internal', source=internal[k], display='solid gray')
    elif x['chosen_route']:
        y.update(kind='platform-import', source='Reachable in the selected accepted Prove2Me proof source; raw witness is blueprint/platform-uses-check.json and the selected-proofs archive.', display='solid green')
    else:
        y.update(kind='platform-decomposition', source='Reachable through some accepted Prove2Me decomposition, not necessarily the selected source; raw witness is blueprint/platform-uses-check.json and the saved decomposition records.', display='solid orange')
    out.append(y)
summary={'total_edges':len(out),'kind_counts':dict(Counter(x['kind'] for x in out)),
 'original_platform_audit':{'chosen_route_count':sum(x['platform_chosen_route'] for x in out),'any_accepted_route_count':sum(x['platform_any_accepted_route'] for x in out)},
 'scope':'The original reachability counts are retained. The two graph models are different. Only expository-only edges are dashed semantics; their statements are explanatory, not proof calls.'}
Path('blueprint/edge-kinds.json').write_text(json.dumps({'summary':summary,'edges':out},indent=2,ensure_ascii=False)+'\n')
print(json.dumps(summary,indent=2))
