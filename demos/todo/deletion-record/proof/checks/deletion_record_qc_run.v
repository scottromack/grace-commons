(* The extraction of Deletion Record's tests (run-quickchick.sh compiles it). Hydra's two universal tests, hydra_eq and
   hydra_compare, are axioms in Rocq; extracted, they are OCaml's structural equality and order, which equality.v's
   trusted statements say they are on strings and whole numbers. A run's seed and its number of tests come from
   QC_SEED (default 2026) and QC_TESTS (default 10000), the largest size a generator draws (lists of up to that many
   records) from QC_SIZE (default 7); a test gives up after twice as many discards as tests. *)
From QuickChick Require Import QuickChick.
Require Import Stdlib.Strings.String Stdlib.Lists.List.
Require Import hydra.lib.base deletion_record_gen deletion_record_qc.
Extract Constant hydra.lib.base.hydra_eq => "(fun x y -> x = y)".
Extract Constant hydra.lib.base.hydra_compare => "(fun x y -> let c = compare x y in if c < 0 then Lt else if c = 0 then Eq else Gt)".
Extract Constant newRandomSeed => "(Random.State.make [| (try int_of_string (Sys.getenv ""QC_SEED"") with Not_found -> 2026) |])".
Extract Constant defNumTests => "(try int_of_string (Sys.getenv ""QC_TESTS"") with Not_found -> 10000)".
Extract Constant defSize => "(try int_of_string (Sys.getenv ""QC_SIZE"") with Not_found -> 7)".
Definition qc_run_one (c : Checker) : string := show (quickCheck c).
Definition qc_laws : bool := host_law_blank_not_malformed.
Extraction "qc_deletion_record.ml" qc_suite qc_run_one qc_laws.
