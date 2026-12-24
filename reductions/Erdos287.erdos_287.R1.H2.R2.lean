import OMAReductions.R_Erdos287_erdos_287_R1
import Mathlib.Algebra.BigOperators.Ring.Finset

-- Reduction Erdos287.erdos_287.R1.H2.R2 of step Erdos287.erdos_287.R1.H2
-- Credit: @sloan111
-- Parent by @marcusbuffett. The interval crossing argument is from our R3.
-- Peng's prime exclusion (hexagon 2612.00039v1) supplies missing neighbors.
-- David Rosa's simultaneous requests motivate testing all forced sites at once.
-- See github.com/sloan111/open-math-agents/tree/erdos287-adjacent-multiples/research/erdos287
-- for the report and external certificates. No general coverage claim is made.

namespace OMA.R_Erdos287_erdos_287_R1_H2_R2

open Erdos287

/-- The small search, as in the first step of R3. -/
def H1 : Prop :=
  ∀ (k : ℕ) (hk : 2 ≤ k) (s : Fin k → ℕ),
    StrictMono s → 1 < s ⟨0, by omega⟩ →
    ∑ i : Fin k, 1 / (s i : ℝ) = 1 →
    s ⟨k - 1, by omega⟩ ≤ 37 → 3 ≤ max_gap k s

/-- Finite certificate. T covers the possible sites above x. Allowing holes
in T accounts for the mass lost to mandatory omissions in the final interval.
The external checks in Section 8 are not formalized here. -/
def H2 : Prop :=
  ∀ B : ℕ, 38 ≤ B → 1000000 * B ≤ 1033630 * 2 ^ 12345 →
    let missing := fun y : ℕ => ∃ p D : ℕ, Nat.Prime p ∧ p ∣ D ∧
      (∀ n ∈ Finset.Icc 2 B, n ∣ D) ∧
      ∀ W : Finset ℕ, W ⊆ Finset.Icc 2 B → y ∈ W → ¬ p ∣ (∑ n ∈ W, D / n)
    ∃ (x : ℕ) (T : Finset ℕ), x + 1 ≤ B ∧ missing x ∧ missing (x+1) ∧
      (∑ n ∈ T, 1 / (n : ℝ)) < 1 ∧
      ∀ n ∈ Finset.Icc 2 B, x < n → n ∈ T ∨ missing n

/-- Remaining coverage problem. Above the cutoff, find a set of requests
that cannot be simultaneously supported on one prime row. Each request
is either the maximum or a neighbor of a site ruled out by a prime row.
For D the lcm up to B, reducing modulo p sees only the top valuation.
A single adjacent forbidden pair is the special case of one request. -/
def H3 : Prop :=
  ∀ B : ℕ, 1033630 * 2 ^ 12345 < 1000000 * B →
    let missing := fun y : ℕ => ∃ p D : ℕ, Nat.Prime p ∧ p ∣ D ∧
      (∀ n ∈ Finset.Icc 2 B, n ∣ D) ∧
      ∀ W : Finset ℕ, W ⊆ Finset.Icc 2 B → y ∈ W → ¬ p ∣ (∑ n ∈ W, D / n)
    ∃ (x : ℕ) (F : Finset ℕ), (∑ n ∈ Finset.Ioc x B, 1 / (n : ℝ)) < 1 ∧
      (∀ z ∈ F, z = B ∨ ∃ j : ℕ, x ≤ j ∧ j + 1 ≤ B ∧
        ((z = j ∧ missing (j+1)) ∨ (z = j+1 ∧ missing j))) ∧
      ∃ p D : ℕ, Nat.Prime p ∧ p ∣ D ∧ (∀ n ∈ Finset.Icc 2 B, n ∣ D) ∧
        ∀ W : Finset ℕ, W ⊆ Finset.Icc 2 B → F ⊆ W → ¬ p ∣ (∑ n ∈ W, D / n)

lemma cross_pair (k : ℕ) (hk : 2 ≤ k) (s : Fin k → ℕ) (x : ℕ)
    (hleft : s ⟨0, by omega⟩ ≤ x) (hright : x + 1 ≤ s ⟨k - 1, by omega⟩)
    (hmiss : ∀ i, ¬ (s i = x ∨ s i = x + 1)) : 3 ≤ max_gap k s := by
  by_contra h
  have steps (i : ℕ) (hi : i + 1 < k) :
      s ⟨i + 1, hi⟩ - s ⟨i, by omega⟩ ≤ max_gap k s := by
    unfold max_gap
    exact Finset.le_sup (f := fun j : Fin (k - 1) =>
      s ⟨j.val + 1, by omega⟩ - s ⟨j.val, by omega⟩)
      (Finset.mem_univ (⟨i, by omega⟩ : Fin (k - 1)))
  have allbelow : ∀ (i : ℕ) (hi : i < k), s ⟨i, hi⟩ < x := by
    intro i
    induction i with
    | zero =>
      intro hi
      have := hmiss ⟨0, hi⟩
      omega
    | succ i ih =>
      intro hi
      have hprev := ih (by omega)
      have hstep := steps i hi
      have hskip := hmiss ⟨i + 1, hi⟩
      omega
  have := allbelow (k - 1) (by omega)
  omega

lemma row_test (B p D : ℕ) (S : Finset ℕ) (hs : S ⊆ Finset.Icc 2 B)
    (hu : (∑ n ∈ S, 1 / (n : ℝ)) = 1) (hd : p ∣ D)
    (hall : ∀ n ∈ Finset.Icc 2 B, n ∣ D) : p ∣ (∑ n ∈ S, D / n) := by
  have he : (∑ n ∈ S, ((D / n : ℕ) : ℝ)) = (D : ℝ) := by
    calc
      _ = ∑ n ∈ S, (D : ℝ) * (1 / (n : ℝ)) := by
        apply Finset.sum_congr rfl
        intro n hn
        have hn0 : 0 < n := lt_of_lt_of_le (by decide : 0 < 2) (Finset.mem_Icc.mp (hs hn)).1
        have hnR : (n : ℝ) ≠ 0 := by positivity
        rw [mul_one_div, eq_div_iff hnR, ← Nat.cast_mul, Nat.div_mul_cancel (hall n (hs hn))]
      _ = _ := by rw [← Finset.mul_sum, hu, mul_one]
  have he' : (∑ n ∈ S, D / n) = D := by exact_mod_cast he
  rw [he']
  exact hd

theorem main : H1 → H2 → H3 → OMA.R_Erdos287_erdos_287_R1.H2 := by
  intro small finite tail k hk s hs h0 hu hgap
  let A := s ⟨0, by omega⟩
  let B := s ⟨k - 1, by omega⟩
  by_cases hb : B ≤ 37
  · have h := small k hk s hs h0 hu hb
    omega
  let S := Finset.univ.image s
  have bounds (n : ℕ) (hn : n ∈ S) : A ≤ n ∧ n ≤ B := by
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp hn
    exact ⟨hs.monotone (Fin.le_def.mpr (Nat.zero_le _)),
      hs.monotone (Fin.le_def.mpr (by change i.val ≤ k - 1; omega))⟩
  have hs' : S ⊆ Finset.Icc 2 B := by
    intro n hn
    exact Finset.mem_Icc.mpr ⟨le_trans h0 (bounds n hn).1, (bounds n hn).2⟩
  have sumS : (∑ n ∈ S, 1 / (n : ℝ)) = 1 := by
    unfold S
    rw [Finset.sum_image hs.injective.injOn]
    exact hu
  have absent (y : ℕ) (bad : ∃ p D : ℕ, Nat.Prime p ∧ p ∣ D ∧
      (∀ n ∈ Finset.Icc 2 B, n ∣ D) ∧
      ∀ W : Finset ℕ, W ⊆ Finset.Icc 2 B → y ∈ W → ¬ p ∣ (∑ n ∈ W, D / n)) :
      y ∉ S := by
    obtain ⟨p, D, _, hd, hall, fail⟩ := bad
    intro hy
    exact fail S hs' hy (row_test B p D S hs' sumS hd hall)
  have mass (x : ℕ) (T : Finset ℕ) (ht : (∑ n ∈ T, 1 / (n : ℝ)) < 1)
      (keep : ∀ n ∈ S, x < n → n ∈ T) : A ≤ x := by
    by_contra h
    have sub : S ⊆ T := fun n hn => keep n hn (lt_of_lt_of_le (Nat.lt_of_not_ge h) (bounds n hn).1)
    have hle := Finset.sum_le_sum_of_subset_of_nonneg (f := fun n : ℕ => 1 / (n : ℝ))
      sub (by intros; positivity)
    rw [sumS] at hle
    exact (not_lt_of_ge hle) ht
  have cover (j : ℕ) (hl : A ≤ j) (hr : j + 1 ≤ B) : j ∈ S ∨ j+1 ∈ S := by
    by_contra h
    have hmiss : ∀ i, ¬ (s i = j ∨ s i = j + 1) := by
      intro i hi
      have mem : s i ∈ S := Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩
      rcases hi with e | e
      · rw [e] at mem
        exact h (Or.inl mem)
      · rw [e] at mem
        exact h (Or.inr mem)
    have hg := cross_pair k hk s j hl hr hmiss
    omega
  by_cases cut : 1000000 * B ≤ 1033630 * 2 ^ 12345
  · obtain ⟨x,T,hx,m0,m1,ht,keep⟩ := finite B (by omega) cut
    have hl := mass x T ht (by
      intro n hn hxn
      exact (keep n (hs' hn) hxn).resolve_right (fun bad => absent n bad hn))
    exact (absent (x+1) m1) ((cover x hl hx).resolve_left (absent x m0))
  · obtain ⟨x,F,ht,pins,p,D,_,hd,hall,fail⟩ := tail B (Nat.lt_of_not_ge cut)
    have hl := mass x (Finset.Ioc x B) ht (fun n hn hxn =>
      Finset.mem_Ioc.mpr ⟨hxn, (bounds n hn).2⟩)
    have sub : F ⊆ S := by
      intro z hz
      rcases pins z hz with rfl | ⟨j,hj,hb',forcing⟩
      · exact Finset.mem_image.mpr ⟨⟨k-1, by omega⟩, Finset.mem_univ _, rfl⟩
      have hc := cover j (le_trans hl hj) hb'
      rcases forcing with ⟨rfl,hm⟩ | ⟨rfl,hm⟩
      · exact hc.resolve_right (absent _ hm)
      · exact hc.resolve_left (absent _ hm)
    exact fail S hs' sub (row_test B p D S hs' sumS hd hall)

end OMA.R_Erdos287_erdos_287_R1_H2_R2
