import json
from pathlib import Path

p=Path('paper/citation-audit.json')
a=json.loads(p.read_text())
by={x['key']:x for x in a}
updates={
'behrend': {
 'status':'differs',
 'edition':'Asaf Shapira, Behrend-type constructions for sets of linear equations, Acta Arithmetica 122 (2006), 17-33, author PDF dated 2006.',
 'location':'Theorem 1, pages 1-2 of the three-page author PDF.',
 'primary_urls':['https://www.cs.tau.ac.il/~asafico/behrend.pdf','https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/122','https://doi.org/10.4064/aa122-1-2'],
 'source_statement':'For every h there is c(h)>0 such that for every pair a1,a2 in [-h,h] and every sufficiently large n, some X subset [n] of size n^(1-o(1)) avoids every nontrivial solution of a1*x1+a2*x2-(a1+a2)*x3=0.',
 'comparison':'DIFFERS from the Lean formulation. Shapira is an asymptotic integer-set statement for bounded families of ternary equations. DataExist.lean:20-36 gives a fully quantified construction in a coset of a cyclic group through an arbitrary commutative-group homomorphism, with exact size M^n/(nM^2), order condition (LM)^n <= order phi(g), and ratio exponents 0<i<j<=L. The same sphere method is used, but Shapira Theorem 1 is not a literal statement match.',
 'access_limit':'The Behrend 1946 PDF was not read. PubMed Central presented a proof-of-work challenge, and the publisher and Europe PMC PDF endpoints returned 403. No challenge was worked around. The Shapira full text was read instead.'},
'davenport': {
 'status':'could-not-access',
 'edition':'Third edition, revised by Hugh L. Montgomery, Springer GTM 74, 2000, DOI 10.1007/978-1-4757-5927-3. The bibliography also mentions the 1980 edition.',
 'location':'No theorem or page verified.',
 'primary_urls':['https://doi.org/10.1007/978-1-4757-5927-3'],
 'comparison':'The full text and an exact theorem-level attribution were not obtained. PrimeError.lean:60-64 proves primeError_eq_sum by a finite interval calculation, floor bounds, field normalization and rify/grind; re_logDerivMean_one at lines 52-54 is a simplification of logDerivMean using the entire zeta function. These are not identifications with named Davenport theorems. The prime-window and progression citations elsewhere in DataExist remain bibliographically unverified.',
 'access_limit':'No open full text was found through the publisher metadata or OpenAlex locations.'},
'mv': {
 'status':'could-not-access',
 'edition':'H. L. Montgomery and R. C. Vaughan, Multiplicative Number Theory I: Classical Theory, Cambridge University Press, first published 2007.',
 'location':'Section 15.1 Applications of Landau theorem begins on page 463; Section 15.2 The error term in the Prime Number Theorem begins on page 475. Lemma 15.1 is on page 463.',
 'primary_urls':['https://assets.cambridge.org/97805218/49036/frontmatter/9780521849036_frontmatter.pdf','https://doi.org/10.1017/CBO9780511618314'],
 'comparison':'Only the publisher front matter was accessible. It confirms first publication in 2007 and the section pages, not the statement, hypotheses or normalization of Lemma 15.1. IsPolar.landau at PolarLandau.lean:88-141 was inspected directly: it assumes IsPolar, nonnegative real residues beyond beta, and an eventual upper one-sided exponential bound, and concludes zero residue beyond beta. A source comparison to the book remains outstanding.',
 'access_limit':'Exact theorem text not verified; no theorem number beyond the source pointer Lemma 15.1 is asserted.'},
'jutila': {
 'status':'differs',
 'edition':'Matti Jutila, Acta Arithmetica 27 (1975), 191-198.',
 'location':'Theorem 1 and Corollary on pages 192-193; zero-density Theorem 2 on page 193, formula (6).',
 'primary_urls':['https://eudml.org/doc/205338','https://matwbn.icm.edu.pl/ksiazki/aa/aa27/aa27116.pdf'],
 'source_statement':'Theorem 2 estimates the sum over real primitive Kronecker characters of zero counts N(alpha,T,chi_D) by O_epsilon((X*T)^((7-6*alpha)/(6-4*alpha)+epsilon)) for 1/2 <= alpha < 1, T >= 1 and epsilon > 0.',
 'comparison':'DIFFERS from zero_density_quadTwist at ZeroFreeTwist.lean:147-188. The Lean target counts only d = 7 mod 8 primes coprime to N with a zero of entireL(quadTwist xi d) in a bounded imaginary strip beyond 1/2+9*eta, and gives O(x^(1-eta/2)), for every fixed Dirichlet character xi mod N. The paper theorem sums zero counts over real primitive Kronecker characters chi_D, has a different character family, no fixed base character xi, and a different bound and normalization. The Lean proof constructs its own smoothed Gaussian/Jacobi mean-square and three-lines argument; it is not a direct application of Jutila Theorem 2.',
 'access_limit':'The paper is a scanned PDF with no text layer. Pages 191-195, including all cited theorem statements, were read as page images. This was statement verification, not a complete verification of the paper proof.'},
'landau': {
 'status':'differs',
 'edition':'E. Landau, Ueber einen Satz von Tschebyschef, Mathematische Annalen 61 (1906), 527-550.',
 'location':'The general Dirichlet-series argument is developed on pages 534-537. The integral version is on page 548; the function psi notation and further consequences occupy pages 549-550.',
 'primary_urls':['https://archive.org/download/crossref-pre-1909-scholarly-works/10.1007%252Fbf01446680.zip/10.1007%252Fbf01449495.pdf','https://doi.org/10.1007/BF01449495'],
 'source_statement':'For a Dirichlet series whose coefficients are eventually positive, the real point on the abscissa of convergence is singular. The integral formulation gives the corresponding singularity at the real convergence boundary.',
 'comparison':'DIFFERS in packaging from IsPolar.landau. Landau 1906 supplies the classical eventual-sign Dirichlet-series and integral criterion. The Lean theorem instead takes an IsPolar Laplace transform with specified meromorphic data and residue function, assumes nonnegative real residues to the right of beta and an eventual E(v) <= exp((beta-1)v) bound, and proves r rho = 0 for Re rho > beta. This is a generalized one-sided criterion, not a verbatim instantiation of one displayed theorem in the article.',
 'access_limit':'The complete article was downloaded and the relevant statements inspected. It is bibliographically 1906, not 1905.'},
'gross': {
 'status':'could-not-access',
 'edition':'Benedict H. Gross, Algebraic modular forms, Israel Journal of Mathematics 113 (1999), 61-93.',
 'location':'No theorem or page verified.',
 'primary_urls':['https://link.springer.com/article/10.1007/BF02780173','https://celebratio.org/Gross_BH/article/1029/'],
 'comparison':'Only bibliographic metadata and secondary descriptions were obtained. No exact statement is claimed for the Lean finite-coset sums, levels or Hecke operators. The relevant Lean declarations were instead inspected locally: classSum in Lib/General/LinearAlgebra/PartialDerivComm.lean:135-136, and HeckeBasic.lean:13-61, where HasFiniteCosets and isBiInvariant_doubleCoset explicitly control finite support.',
 'access_limit':'The author bibliography offered no full-text URL for this item, and OpenAlex records no open full-text copy.'},
'gqt': {
 'status':'differs',
 'edition':'Gan, Qiu and Takeda, arXiv:1207.4709v3, 21 January 2014; journal version Inventiones Mathematicae 198 (2014), 739-831, DOI 10.1007/s00222-014-0509-0.',
 'location':'Theorem 1.2(ii), arXiv pages 5-6. Measure conventions are in Section 2.5, page 11, and kappa_{r,r prime} is defined in Section 3.4, page 17.',
 'primary_urls':['https://arxiv.org/abs/1207.4709','https://arxiv.org/pdf/1207.4709','https://doi.org/10.1007/s00222-014-0509-0'],
 'source_statement':'In the second term range 0<r<=n and n+epsilon0<m<=n+epsilon0+r, A^{n,r}_0(phi) equals B^{n,r}_{-1}(phi) - kappa_{r,r prime}*B^{n,r prime}_0(Ik(...)) modulo Im A^{n,r}_{-1}, with special zero conventions for anisotropic or split binary spaces.',
 'comparison':'DIFFERS from the custom exchange theorem and one_square normalizations. The cited paper fixes global unitary dual pairs, complementary Witt spaces, Tamagawa measures, regularization, and a quotient by Im A_{-1}. EqualRankValue.lean:97-145 formalizes rapid data and a custom theta-integral identity with C*|c|^2=lValueProdInt*equalRankThetaRatio. OneSquare.lean:69-70 later permits its sequential kappa to vanish; that is not the positive kappa_{r,r prime} in the paper. The source is relevant second-term background, not an exact drop-in proof of exchange_of_partners.',
 'access_limit':'The complete arXiv v3 text was read for the cited statements. No comparison to the journal pagination is claimed.'},
'bost': {
 'status':'differs',
 'edition':'Jean-Benoit Bost, Algebraic leaves of algebraic foliations over number fields, Publications Mathematiques de l IHES 93 (2001), 161-221.',
 'location':'Section 4.1.1 from page 194, height of linear maps and Proposition 4.5 on page 199, and slope framework through Section 4.3.',
 'primary_urls':['https://numdam.org/item/10.1007/s10240-001-8191-3.pdf','https://doi.org/10.1007/s10240-001-8191-3'],
 'source_statement':'For an injective linear map phi between hermitian vector bundles E and F over Spec O_K, Proposition 4.5 gives a normalized Arakelov-degree upper bound in terms of the rank of E, maximal slope of F, and h(E,F,phi). h is defined with a factor 1/[K:Q] multiplying finite-place and archimedean log norms.',
 'comparison':'DIFFERS from HeightLe in New/Heights/Heights.lean:21-24 and the determinant lemma in OneDeterminant.lean:124-148. Bost has fixed hermitian vector bundles, slope bounds and a normalized sum over finite and archimedean norms. Lean has a family indexed by prime p-adic isomorphisms, an auxiliary nonzero H, individual real exponents e_l, and an eventual bound on every finite initial set of primes. The determinant proof uses Gram determinants and algebraic matrix norms, not Bost Proposition 4.5 verbatim.',
 'access_limit':'The complete paper was downloaded. The relevant definitions and Proposition 4.5 were inspected; the full foliation argument was not replayed.'},
'gaudron': {
 'status':'differs',
 'edition':'Eric Gaudron, arXiv:math/0605408v2, 27 October 2008; publication Pentes des fibres vectoriels adeliques sur un corps global, Rendiconti del Seminario Matematico della Universita di Padova 119 (2008), 21-95.',
 'location':'Product formula in Section 2.1, arXiv page 5; adelic degree in Section 4, beginning page 18; slopes in Section 5 and inequalities in Section 6.',
 'primary_urls':['https://arxiv.org/abs/math/0605408v2','https://arxiv.org/pdf/math/0605408v2','https://ems.press/journals/rsmup/articles/11714'],
 'source_statement':'With local exponents n_v normalized to describe Haar modules, the product over all places of |x|_v^{n_v} is 1 for nonzero x in a global field, with finitely many factors differing from 1. The rest of the work develops adelic degree, successive minima and slope inequalities.',
 'comparison':'DIFFERS from the elementary rational log_product_formula and the more general HeightLe convention. Gaudron works with all places of a global field and normalized Haar exponents, whereas Lean first proves a finite rational identity from numerator/denominator factorization and then introduces finite-prime partial sums with an archimedean auxiliary bound. Gaudron supplies correct background for the product formula and slope framework, not a literal proof of HeightLe.nonneg or the determinant statement.',
 'access_limit':'The complete arXiv v2 text was downloaded. Page references are to its 51-page arXiv PDF, not inferred journal pagination.'}
}
for key,u in updates.items():
    by[key]['metadata_status']=by[key].get('status','')
    by[key].update(u)
by['schoenfeld']['note']='Orientation only, outside the eight W4 background comparisons. No new theorem/page verification was performed here.'
a.append({
 'key':'upstream_references_audit',
 'status':'differs',
 'title':'Upstream REFERENCES.md self-audit, not an independent verification',
 'scope':'The pinned compact REFERENCES.md:1-10 reports 57 compared places confirmed, 30 places confirmed at second hand, 102 works found without a place, and 7 not compared. It also says citations of 76 other files were outside that check, 43 of which give places. These are upstream self-reported counts, not a fresh independent audit of all 196 citations.',
 'primary_urls':['https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/REFERENCES.md']
})
p.write_text(json.dumps(a,indent=2,ensure_ascii=False)+'\n')
print('updated',p,'entries',len(a))
for x in a:
 if x['key'] in updates: print(x['key'],x['status'])
