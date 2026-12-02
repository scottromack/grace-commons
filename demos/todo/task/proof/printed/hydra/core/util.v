(* General-purpose utility types used across Hydra. *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import hydra.core.packaging.
Inductive CaseConvention : Type :=
| CaseConvention_Camel : forall (_ : unit) , CaseConvention
| CaseConvention_Pascal : forall (_ : unit) , CaseConvention
| CaseConvention_LowerSnake : forall (_ : unit) , CaseConvention
| CaseConvention_UpperSnake : forall (_ : unit) , CaseConvention
| CaseConvention_UpperDashed : forall (_ : unit) , CaseConvention.

Inductive Comparison : Type :=
| Comparison_LessThan : forall (_ : unit) , Comparison
| Comparison_EqualTo : forall (_ : unit) , Comparison
| Comparison_GreaterThan : forall (_ : unit) , Comparison.

Record ModuleNames (n : Type) : Type := Build_ModuleNames {
moduleNames_focus : (prod) (ModuleName) (n) ;
moduleNames_mapping : (list) ((prod) (ModuleName) (n)) ;
}.

Inductive Precision : Type :=
| Precision_Arbitrary : forall (_ : unit) , Precision
| Precision_Bits : forall (_ : Z) , Precision.

Record QualifiedName : Type := Build_QualifiedName {
qualifiedName_moduleName : (option) (ModuleName) ;
qualifiedName_local : string ;
}.

Arguments Build_ModuleNames {n}.
Arguments moduleNames_focus {n}.
Arguments moduleNames_mapping {n}.

