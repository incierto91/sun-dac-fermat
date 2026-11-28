import Mathlib

/-!
# Sun's D(c,n) (OEIS A392732): reduction to multiplicative orders, and exact certificates

`T k = k(k-1)/2`. For `gcd(c,m) = 1`:  `c^{T i} ≡ c^{T j} (mod m)  ↔  T i ≡ T j (mod ord_m c)`.
The `decide +kernel` certificates state `D(c,n) = m` with `D` defined literally
(least `m` such that `c^{T_1},…,c^{T_n}` are pairwise distinct mod `m`):
D(5,33) = 97, D(5,65) = 193, D(7,33) = 97, D(3,16) = 17, D(5,256) = 257.
-/

namespace SunD

/-- Triangular number `T k = k(k-1)/2`. -/
def T (k : ℕ) : ℕ := k * (k - 1) / 2

/-- Reduction to orders. -/
theorem reduccion (m c : ℕ) (h : Nat.Coprime c m) (i j : ℕ) :
    c ^ T i ≡ c ^ T j [MOD m] ↔ T i ≡ T j [MOD orderOf (ZMod.unitOfCoprime c h)] := by
  rw [← pow_eq_pow_iff_modEq, ← ZMod.natCast_eq_natCast_iff, Units.ext_iff]
  simp [ZMod.coe_unitOfCoprime]

/-- The values `c^{T k} % m`, `k = 1..n`. -/
def vals (c m n : ℕ) : List ℕ := (List.range n).map (fun k => c ^ T (k + 1) % m)

/-- `EsD c n m`: `m = D(c,n)`, i.e. the values are distinct mod `m` and collide mod every `0 < m' < m`. -/
def EsD (c n m : ℕ) : Prop := (vals c m n).Nodup ∧ ∀ m' < m, 0 < m' → ¬ (vals c m' n).Nodup

instance (c n m : ℕ) : Decidable (EsD c n m) := by unfold EsD; infer_instance

theorem D_5_33 : EsD 5 33 97 := by decide +kernel
theorem D_5_65 : EsD 5 65 193 := by decide +kernel
/-- Fermat prime 17: 3 is a non-residue, `D(3,16) = 17`. -/
theorem D_3_16 : EsD 3 16 17 := by decide +kernel
theorem D_7_33 : EsD 7 33 97 := by decide +kernel
theorem D_5_256 : EsD 5 256 257 := by decide +kernel

end SunD
