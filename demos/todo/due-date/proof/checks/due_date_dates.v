(* The extraction of the generated date validator, grace.due_date_service.inDateRange (date-table.sh compiles it; unit
   `proof: generated checks for Due Date`), as the QuickChick tests extract the printed code (due_date_qc_run.v):
   Hydra's universal equality and order, axioms in Rocq, are OCaml's structural equality and order, which equality.v's
   trusted statements say they are on whole numbers; a whole number is extracted as QuickChick extracts it, a big
   integer of Zarith (ExtrOcamlZBigInt), whose OCaml order is the numbers' (the default extraction, a binary positive,
   is not ordered so by OCaml's compare, and the validator compares its year, month and day with Hydra's order). *)
From Stdlib Require Extraction ExtrOcamlBasic ExtrOcamlZBigInt.
Require Import hydra.lib.base grace.due_date_seam grace.due_date_service.
Extract Constant hydra.lib.base.hydra_eq => "(fun x y -> x = y)".
Extract Constant hydra.lib.base.hydra_compare => "(fun x y -> let c = compare x y in if c < 0 then Lt else if c = 0 then Eq else Gt)".
Extraction "due_date_dates.ml" grace.due_date_service.inDateRange.
