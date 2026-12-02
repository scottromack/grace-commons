(* Subterm and subtype access, and the term/type graph view of a graph *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import hydra.core.model.
Inductive SubtermStep : Type :=
| SubtermStep_AnnotatedAnnotation : forall (_ : unit) , SubtermStep
| SubtermStep_AnnotatedBody : forall (_ : unit) , SubtermStep
| SubtermStep_ApplicationArgument : forall (_ : unit) , SubtermStep
| SubtermStep_ApplicationFunction : forall (_ : unit) , SubtermStep
| SubtermStep_CasesCase : forall (_ : Name) , SubtermStep
| SubtermStep_CasesDefault : forall (_ : unit) , SubtermStep
| SubtermStep_EitherLeft : forall (_ : unit) , SubtermStep
| SubtermStep_EitherRight : forall (_ : unit) , SubtermStep
| SubtermStep_InjectField : forall (_ : Name) , SubtermStep
| SubtermStep_LambdaBody : forall (_ : unit) , SubtermStep
| SubtermStep_LetBinding : forall (_ : Name) , SubtermStep
| SubtermStep_LetBody : forall (_ : unit) , SubtermStep
| SubtermStep_ListElement : forall (_ : Z) , SubtermStep
| SubtermStep_MapEntry : forall (_ : Z) , SubtermStep
| SubtermStep_OptionalGiven : forall (_ : unit) , SubtermStep
| SubtermStep_PairFirst : forall (_ : unit) , SubtermStep
| SubtermStep_PairSecond : forall (_ : unit) , SubtermStep
| SubtermStep_RecordField : forall (_ : Name) , SubtermStep
| SubtermStep_SetElement : forall (_ : Z) , SubtermStep
| SubtermStep_TypeApplicationBody : forall (_ : unit) , SubtermStep
| SubtermStep_TypeLambdaBody : forall (_ : unit) , SubtermStep
| SubtermStep_WrapBody : forall (_ : unit) , SubtermStep.

Definition SubtermPath : Type := (list) (SubtermStep).

Record TermNodeId : Type := Build_TermNodeId {
termNodeId_root : Name ;
termNodeId_path : SubtermPath ;
}.

Record LambdaVariableReference : Type := Build_LambdaVariableReference {
lambdaVariableReference_variable : Name ;
lambdaVariableReference_boundByNode : TermNodeId ;
lambdaVariableReference_type : Type_ ;
}.

Record LetVariableReference : Type := Build_LetVariableReference {
letVariableReference_variable : Name ;
letVariableReference_bindingNode : TermNodeId ;
letVariableReference_type : Type_ ;
}.

Record NominalTypeReference : Type := Build_NominalTypeReference {
nominalTypeReference_name : Name ;
}.

Record PrimitiveReference : Type := Build_PrimitiveReference {
primitiveReference_name : Name ;
primitiveReference_type : Type_ ;
}.

Inductive TermAttributeLink : Type :=
| TermAttributeLink_CasesTypeName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_InjectTypeName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_LambdaDomainGiven : forall (_ : Type_) , TermAttributeLink
| TermAttributeLink_LambdaParameter : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_LetBindingTypeSchemeGiven : forall (_ : (prod) (Name) (TypeScheme)) , TermAttributeLink
| TermAttributeLink_Literal : forall (_ : Literal) , TermAttributeLink
| TermAttributeLink_ProjectFieldName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_ProjectTypeName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_RecordTypeName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_TypeApplicationType : forall (_ : Type_) , TermAttributeLink
| TermAttributeLink_TypeLambdaParameter : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_UnwrapTypeName : forall (_ : Name) , TermAttributeLink
| TermAttributeLink_WrapTypeName : forall (_ : Name) , TermAttributeLink.

Inductive TermReference : Type :=
| TermReference_Lambda : forall (_ : LambdaVariableReference) , TermReference
| TermReference_Let : forall (_ : LetVariableReference) , TermReference
| TermReference_Primitive : forall (_ : PrimitiveReference) , TermReference.

Record TermReferenceLink : Type := Build_TermReferenceLink {
termReferenceLink_step : SubtermStep ;
termReferenceLink_target : TermReference ;
}.

Inductive SubtermLink : Type :=
| Build_SubtermLink : forall (_ : SubtermStep) , forall (_ : TermNode) , SubtermLink
with TermLink : Type :=
| TermLink_Attribute : forall (_ : TermAttributeLink) , TermLink
| TermLink_Reference : forall (_ : TermReferenceLink) , TermLink
| TermLink_Subterm : forall (_ : SubtermLink) , TermLink
with TermNode : Type :=
| Build_TermNode : forall (_ : Term) , forall (_ : Type_) , forall (_ : (list) (TermLink)) , TermNode.

Definition subtermLink_step (r_ : SubtermLink) := match r_ with
| Build_SubtermLink f0 f1 => f0
end.

Definition subtermLink_child (r_ : SubtermLink) := match r_ with
| Build_SubtermLink f0 f1 => f1
end.

Definition termNode_term (r_ : TermNode) := match r_ with
| Build_TermNode f0 f1 f2 => f0
end.

Definition termNode_type (r_ : TermNode) := match r_ with
| Build_TermNode f0 f1 f2 => f1
end.

Definition termNode_links (r_ : TermNode) := match r_ with
| Build_TermNode f0 f1 f2 => f2
end.

Inductive SubtypeStep : Type :=
| SubtypeStep_AnnotatedBody : forall (_ : unit) , SubtypeStep
| SubtypeStep_ApplicationArgument : forall (_ : unit) , SubtypeStep
| SubtypeStep_ApplicationFunction : forall (_ : unit) , SubtypeStep
| SubtypeStep_EffectValue : forall (_ : unit) , SubtypeStep
| SubtypeStep_EitherLeft : forall (_ : unit) , SubtypeStep
| SubtypeStep_EitherRight : forall (_ : unit) , SubtypeStep
| SubtypeStep_ForallBody : forall (_ : unit) , SubtypeStep
| SubtypeStep_FunctionCodomain : forall (_ : unit) , SubtypeStep
| SubtypeStep_FunctionDomain : forall (_ : unit) , SubtypeStep
| SubtypeStep_ListElement : forall (_ : unit) , SubtypeStep
| SubtypeStep_MapKeys : forall (_ : unit) , SubtypeStep
| SubtypeStep_MapValues : forall (_ : unit) , SubtypeStep
| SubtypeStep_OptionalElement : forall (_ : unit) , SubtypeStep
| SubtypeStep_PairFirst : forall (_ : unit) , SubtypeStep
| SubtypeStep_PairSecond : forall (_ : unit) , SubtypeStep
| SubtypeStep_RecordField : forall (_ : Name) , SubtypeStep
| SubtypeStep_SetElement : forall (_ : unit) , SubtypeStep
| SubtypeStep_UnionField : forall (_ : Name) , SubtypeStep
| SubtypeStep_WrapBody : forall (_ : unit) , SubtypeStep.

Inductive TypeAttributeLink : Type :=
| TypeAttributeLink_AnnotatedAnnotation : forall (_ : Term) , TypeAttributeLink
| TypeAttributeLink_ForallParameter : forall (_ : Name) , TypeAttributeLink
| TypeAttributeLink_Literal : forall (_ : LiteralType) , TypeAttributeLink.

Definition SubtypePath : Type := (list) (SubtypeStep).

Record TypeNodeId : Type := Build_TypeNodeId {
typeNodeId_root : Name ;
typeNodeId_path : SubtypePath ;
}.

Record TypeVariableReference : Type := Build_TypeVariableReference {
typeVariableReference_variable : Name ;
typeVariableReference_boundByNode : TypeNodeId ;
}.

Inductive TypeReference : Type :=
| TypeReference_Nominal : forall (_ : NominalTypeReference) , TypeReference
| TypeReference_Variable : forall (_ : TypeVariableReference) , TypeReference.

Record TypeReferenceLink : Type := Build_TypeReferenceLink {
typeReferenceLink_step : SubtypeStep ;
typeReferenceLink_target : TypeReference ;
}.

Inductive SubtypeLink : Type :=
| Build_SubtypeLink : forall (_ : SubtypeStep) , forall (_ : TypeNode) , SubtypeLink
with TypeLink : Type :=
| TypeLink_Attribute : forall (_ : TypeAttributeLink) , TypeLink
| TypeLink_Reference : forall (_ : TypeReferenceLink) , TypeLink
| TypeLink_Subtype : forall (_ : SubtypeLink) , TypeLink
with TypeNode : Type :=
| Build_TypeNode : forall (_ : Type_) , forall (_ : (list) (TypeLink)) , TypeNode.

Definition subtypeLink_step (r_ : SubtypeLink) := match r_ with
| Build_SubtypeLink f0 f1 => f0
end.

Definition subtypeLink_child (r_ : SubtypeLink) := match r_ with
| Build_SubtypeLink f0 f1 => f1
end.

Definition typeNode_type (r_ : TypeNode) := match r_ with
| Build_TypeNode f0 f1 => f0
end.

Definition typeNode_links (r_ : TypeNode) := match r_ with
| Build_TypeNode f0 f1 => f1
end.

Record TermGraph : Type := Build_TermGraph {
termGraph_roots : (list) ((prod) (Name) (TermNode)) ;
}.

Record TypeGraph : Type := Build_TypeGraph {
typeGraph_roots : (list) ((prod) (Name) (TypeNode)) ;
}.

