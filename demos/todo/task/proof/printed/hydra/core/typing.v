(* Types supporting type inference and type reconstruction. *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import hydra.core.model hydra.core.paths.
Record FunctionStructure (env : Type) : Type := Build_FunctionStructure {
functionStructure_typeParams : (list) (Name) ;
functionStructure_params : (list) (Name) ;
functionStructure_bindings : (list) (Binding) ;
functionStructure_body : Term ;
functionStructure_domains : (list) (Type_) ;
functionStructure_codomain : (option) (Type_) ;
functionStructure_environment : env ;
}.

Record InferenceContext : Type := Build_InferenceContext {
inferenceContext_freshTypeVariableCount : Z ;
inferenceContext_trace : (list) (SubtermStep) ;
}.

Definition TypeSubst : Type := (list) ((prod) (Name) (Type_)).

Record InferenceResult : Type := Build_InferenceResult {
inferenceResult_term : Term ;
inferenceResult_type : Type_ ;
inferenceResult_subst : TypeSubst ;
inferenceResult_classConstraints : (list) ((prod) (Name) (TypeVariableConstraints)) ;
inferenceResult_context : InferenceContext ;
}.

Record Parameter_ : Type := Build_Parameter_ {
parameter__name : (option) (Name) ;
parameter__description : (option) (string) ;
parameter__type : Type_ ;
parameter__isLazy : bool ;
parameter__annotations : (option) ((list) ((prod) (Name) (Term))) ;
}.

Record Result : Type := Build_Result {
result_description : (option) (string) ;
result_type : Type_ ;
result_annotations : (option) ((list) ((prod) (Name) (Term))) ;
}.

Record TermConstraint : Type := Build_TermConstraint {
termConstraint_left : Term ;
termConstraint_right : Term ;
termConstraint_comment : string ;
}.

Record TypeParameter : Type := Build_TypeParameter {
typeParameter_name : Name ;
typeParameter_constraints : (list) (TypeClassConstraint) ;
}.

Record TermSignature : Type := Build_TermSignature {
termSignature_typeParameters : (list) (TypeParameter) ;
termSignature_parameters : (list) (Parameter_) ;
termSignature_result : Result ;
}.

Definition TermSubst : Type := (list) ((prod) (Name) (Term)).

Record TypeClass : Type := Build_TypeClass {
typeClass_description : string ;
}.

Record TypeConstraint : Type := Build_TypeConstraint {
typeConstraint_left : Type_ ;
typeConstraint_right : Type_ ;
typeConstraint_comment : string ;
}.

Arguments Build_FunctionStructure {env}.
Arguments functionStructure_typeParams {env}.
Arguments functionStructure_params {env}.
Arguments functionStructure_bindings {env}.
Arguments functionStructure_body {env}.
Arguments functionStructure_domains {env}.
Arguments functionStructure_codomain {env}.
Arguments functionStructure_environment {env}.

