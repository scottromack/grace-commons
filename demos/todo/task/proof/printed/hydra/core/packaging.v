(* A model for Hydra module names, modules, and packages *)

(* Standard library imports *)
Require Import Stdlib.Strings.String Stdlib.Lists.List Stdlib.ZArith.ZArith Stdlib.QArith.QArith hydra.lib.base.

(* Module dependencies *)
Require Import hydra.core.model hydra.core.typing.
Inductive DefinitionReference : Type :=
| DefinitionReference_Primitive : forall (_ : Name) , DefinitionReference
| DefinitionReference_Term : forall (_ : Name) , DefinitionReference
| DefinitionReference_Type : forall (_ : Name) , DefinitionReference.

Definition ModuleName : Type := string.

Definition PackageName : Type := string.

Inductive EntityReference : Type :=
| EntityReference_Definition : forall (_ : DefinitionReference) , EntityReference
| EntityReference_Module : forall (_ : ModuleName) , EntityReference
| EntityReference_Package : forall (_ : PackageName) , EntityReference
| EntityReference_TermExpr : forall (_ : string) , EntityReference
| EntityReference_TypeExpr : forall (_ : string) , EntityReference.

Definition Version : Type := string.

Record LifecycleInfo : Type := Build_LifecycleInfo {
lifecycleInfo_availableSince : (option) (Version) ;
lifecycleInfo_deprecatedSince : (option) (Version) ;
}.

Inductive ProvisionKind : Type :=
| ProvisionKind_Requirement : forall (_ : unit) , ProvisionKind
| ProvisionKind_Recommendation : forall (_ : unit) , ProvisionKind.

Record Provision : Type := Build_Provision {
provision_name : Name ;
provision_kind : ProvisionKind ;
provision_statement : string ;
}.

Record EntityMetadata : Type := Build_EntityMetadata {
entityMetadata_description : (option) (string) ;
entityMetadata_comments : (list) (string) ;
entityMetadata_seeAlso : (list) (EntityReference) ;
entityMetadata_lifecycle : (option) (LifecycleInfo) ;
entityMetadata_provisions : (list) (Provision) ;
}.

Record PrimitiveDefinition : Type := Build_PrimitiveDefinition {
primitiveDefinition_name : Name ;
primitiveDefinition_metadata : (option) (EntityMetadata) ;
primitiveDefinition_signature : TermSignature ;
primitiveDefinition_isPure : bool ;
primitiveDefinition_isTotal : bool ;
primitiveDefinition_defaultImplementation : (option) (Term) ;
}.

Record TermDefinition : Type := Build_TermDefinition {
termDefinition_name : Name ;
termDefinition_metadata : (option) (EntityMetadata) ;
termDefinition_signature : (option) (TermSignature) ;
termDefinition_body : Term ;
}.

Record TypeDefinition : Type := Build_TypeDefinition {
typeDefinition_name : Name ;
typeDefinition_metadata : (option) (EntityMetadata) ;
typeDefinition_body : TypeScheme ;
}.

Inductive Definition_ : Type :=
| Definition__Primitive : forall (_ : PrimitiveDefinition) , Definition_
| Definition__Term : forall (_ : TermDefinition) , Definition_
| Definition__Type : forall (_ : TypeDefinition) , Definition_.

Inductive DependencyScope : Type :=
| DependencyScope_Api : forall (_ : unit) , DependencyScope
| DependencyScope_Runtime : forall (_ : unit) , DependencyScope
| DependencyScope_Test : forall (_ : unit) , DependencyScope
| DependencyScope_Tool : forall (_ : unit) , DependencyScope.

Record ModuleDependency : Type := Build_ModuleDependency {
moduleDependency_module : ModuleName ;
moduleDependency_package : (option) (PackageName) ;
}.

Record Module_ : Type := Build_Module_ {
module__name : ModuleName ;
module__metadata : (option) (EntityMetadata) ;
module__dependencies : (list) (ModuleDependency) ;
module__definitions : (list) (Definition_) ;
}.

Record VersionRange : Type := Build_VersionRange {
versionRange_lowerInclusive : (option) (Version) ;
versionRange_upperExclusive : (option) (Version) ;
}.

Inductive VersionSpecifier : Type :=
| VersionSpecifier_Any : forall (_ : unit) , VersionSpecifier
| VersionSpecifier_Exact : forall (_ : Version) , VersionSpecifier
| VersionSpecifier_AtLeast : forall (_ : Version) , VersionSpecifier
| VersionSpecifier_Range : forall (_ : VersionRange) , VersionSpecifier.

Record PackageDependency : Type := Build_PackageDependency {
packageDependency_name : PackageName ;
packageDependency_version : VersionSpecifier ;
packageDependency_scope : (option) (DependencyScope) ;
}.

Record Package : Type := Build_Package {
package_name : PackageName ;
package_metadata : (option) (EntityMetadata) ;
package_dependencies : (list) (PackageDependency) ;
package_modules : (list) (Module_) ;
}.

