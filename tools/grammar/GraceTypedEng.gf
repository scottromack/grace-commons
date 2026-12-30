-- The English of GraceTyped: each tree prints as the line or the rule it parses from, token by token
-- (tools/grammar/grammar.py's tokenizer reads both sides). The page's own names are not here: they are
-- the constants of GraceTypedLex, written from the page's declarations by tools/grammar/typed.py.
concrete GraceTypedEng of GraceTyped = {
  lincat
    Wd, Gw, Nm = Str ;
    [Wd], [Gw], [Nm] = Str ;
    Line, KindV, RoleV, Snake, [Snake], Arm, [Arm], Rf, [Rf], Actr, [Actr], Cl, [Cl], FldsAnd = Str ;
    Entry, Hd, ELn, [ELn], Sig, SigC, SigA, SigR, Mem = Str ;
    Rule, Run, Chk, Hst, Hist = Str ;
    Act, Rec, Actor, Bnd = Str ;
    Fld = { sg : Str ; pl : Str } ;
    Inp, Rfs, Pay, Mode, Ref, Val, Op, Cmp, Cond, AndT, OrT = Str ;
    Hv, FA, FAA, FL = Str ;

  oper
    -- a field's two numbers: the plural is the last word with an s ("whose names differ"), and it is said here once
    mkFld : Str -> Str -> { sg : Str ; pl : Str } = \init, last -> { sg = init ++ last ; pl = init ++ (last + "s") } ;
    -- a stored field said with its owner, and the list of the fields an answer carries
    owned : Str -> Str -> Str = \r, f -> "the" ++ r ++ "'s" ++ f ;
    and2 : Str -> Str -> Str = \x, y -> x ++ "AND" ++ y ;
    and3 : Str -> Str -> Str -> Str = \x, y, z -> x ++ "," ++ y ++ "AND" ++ z ;
    and4 : Str -> Str -> Str -> Str -> Str = \w, x, y, z -> w ++ "," ++ x ++ "," ++ y ++ "AND" ++ z ;

  lin
    -- ---------------------------------------------------------------- words and names
    GwWord w = w ;
    GwComma = "," ;
    MkNm ws = ws ;
    BaseWd w = w ;
    ConsWd w ws = w ++ ws ;
    BaseGw w = w ;
    ConsGw w ws = w ++ ws ;
    BaseNm n = n ;
    ConsNm n ns = n ++ "," ++ ns ;

    -- ---------------------------------------------------------------- the lines of a fixed form
    -- the entry: the lines of one entry are told apart by the token ¶
    EntryOf h k es = h ++ "¶" ++ "Kind" ++ ":" ++ k ++ "¶" ++ es ;
    EntryKind h k = h ++ "¶" ++ "Kind" ++ ":" ++ k ;
    EntryOp h s = h ++ "¶" ++ "Kind" ++ ":" ++ "Operation" ++ "¶" ++ s ;
    H3 n = "###" ++ n ;
    H4 n = "####" ++ n ;
    KType = "Type" ;
    KField = "Field" ;
    KMember = "Member" ;
    KParameter = "Parameter" ;
    EFieldOf n = "Field" ++ "of" ++ ":" ++ n ;
    EMemberOf n = "Member" ++ "of" ++ ":" ++ n ;
    ERole r = "Role" ++ ":" ++ r ;
    ROutcome = "Outcome" ;
    RRejection = "Rejection" ;
    RScope = "Scope" ;
    EProj w = "Projection" ++ ":" ++ w ;
    BaseELn e = e ;
    ConsELn e es = e ++ "¶" ++ es ;
    SnakeOne w = w ;
    SnakeMore w s = w ++ "_" ++ s ;
    BaseSnake s = s ;
    ConsSnake s ss = s ++ "," ++ ss ;
    SigOf c a r = c ++ "¶" ++ a ++ "¶" ++ r ;
    SigNoRefuses c a = c ++ "¶" ++ a ;
    SigCall s ss = s ++ "(" ++ ss ++ ")" ;
    SigAnswers as = "answers" ++ as ;
    ArmMem m = m ;
    ArmFld r f = f.sg ;
    ArmCall m r fl = m ++ "(" ++ fl ++ ")" ;
    FLTwo r a b = a.sg ++ "," ++ b.sg ;
    FLMore r a fl = a.sg ++ "," ++ fl ;
    BaseArm a = a ;
    ConsArm a as = a ++ "|" ++ as ;
    SigRefuses rs = "refuses" ++ rs ;
    RfOf w = w ;
    BaseRf r = r ;
    ConsRf r rs = r ++ "|" ++ rs ;
    LNeed k cs = "Term" ++ "need" ++ k ++ ":" ++ cs ;
    LOffer k cs = "Term" ++ "offer" ++ k ++ ":" ++ cs ;
    ClKey ns = "key" ++ ns ;
    ClPairs ns = "pairs" ++ ns ;
    ClCarried ns = "carried" ++ "by" ++ ns ;
    ClEnds ns = "ends" ++ ns ;
    ClCalls ns = "calls" ++ ns ;
    BaseCl c = c ;
    ConsCl c cs = c ++ ";" ++ cs ;
    LActors as = "Term" ++ "actors" ++ ":" ++ as ;
    ActrOf n = n ;
    ActrAlso n m = n ++ "(" ++ "also" ++ ":" ++ m ++ ")" ;
    BaseActr a = a ;
    ConsActr a as = a ++ ";" ++ as ;
    LRecords n g fs = "Term" ++ "records" ++ ":" ++ n ++ "—" ++ g ++ "," ++ "carrying" ++ fs ;
    FldsTwo a b = a ++ "and" ++ b ;
    FldsMore a r = a ++ "," ++ r ;
    LVerbs ns = "Term" ++ "record" ++ "verbs" ++ ":" ++ ns ;
    LValueSets n rs = "Term" ++ "value" ++ "sets" ++ ":" ++ n ++ "—" ++ rs ;
    LValueSetsNote n rs g = "Term" ++ "value" ++ "sets" ++ ":" ++ n ++ "—" ++ rs ++ ";" ++ g ;
    LBounds n g = "Term" ++ "bounds" ++ ":" ++ n ++ "(" ++ g ++ ")" ;
    LCited ns src = "Term" ++ "cited" ++ ":" ++ ns ++ ":" ++ src ;

    -- ---------------------------------------------------------------- the rule, in four places
    PRun x = x ;
    PChk x = x ;
    PHst x = x ;
    PHist x = x ;

    RRefuse a m c r = "IF" ++ c ++ "THEN" ++ a ++ "MUST" ++ "answer" ++ r ;
    RAnswer a p = a ++ "MUST" ++ "answer" ++ p ;
    RAnswerIf a m c p = "IF" ++ c ++ "THEN" ++ a ++ "MUST" ++ "answer" ++ p ;
    RGive a r h = a ++ "MUST" ++ "give" ++ "the" ++ r ++ h ;
    RReplace a m r f v = a ++ "MUST" ++ "replace" ++ owned r f.sg ++ "with" ++ v ;
    RReplaceIf a m c r f v = "IF" ++ c ++ "THEN" ++ a ++ "MUST" ++ "replace" ++ owned r f.sg ++ "with" ++ v ;
    RTakeOut a r = a ++ "MUST" ++ "take" ++ "out" ++ "the" ++ r ;
    RNoWrite a = a ++ "MUST" ++ "NOT" ++ "write" ;
    RNoWriteIf a m c = "IF" ++ c ++ "THEN" ++ a ++ "MUST" ++ "NOT" ++ "write" ;
    HostGave r f = "the" ++ f.sg ++ "the" ++ "host" ++ "allocated" ++ "for" ++ "the" ++ "call" ;

    BIdentify ac r f = ac ++ "MUST" ++ "identify" ++ "a" ++ r ++ "by" ++ owned r f.sg ;
    BCarry r fa = "EVERY" ++ r ++ "MUST" ++ "carry" ++ fa ;
    BNoTake a r f ac = a ++ "MUST" ++ "NOT" ++ "take" ++ "a" ++ f.sg ++ "from" ++ ac ;

    HAllocate ac r f a = ac ++ "MUST" ++ "allocate" ++ "the" ++ f.sg ++ "for" ++ a ++ "at" ++ "the" ++ "atom" ++ "'s" ++ "seam" ;
    HNoReuse ac r f = ac ++ "MUST" ++ "NOT" ++ "reuse" ++ "a" ++ f.sg ;

    DNameOne r f = "a" ++ f.sg ++ "MUST" ++ "NOT" ++ "name" ++ "two" ++ r ++ "records" ;
    DNoRevive r f = "a" ++ f.sg ++ "a" ++ "deleted" ++ r ++ "carried" ++ "MUST" ++ "NOT" ++ "name" ++ "a" ++ r ++ "again" ;
    DNeverChange r f = "a" ++ r ++ "'s" ++ f.sg ++ "MUST" ++ "NOT" ++ "change" ++ "between" ++ "two" ++ "versions" ++ "of" ++ "the" ++ r ;
    DNoActionChange r f = "an" ++ "action" ++ "MUST" ++ "NOT" ++ "change" ++ "a" ++ r ++ "'s" ++ f.sg ;
    DAuditAll ac r fs = ac ++ "MUST" ++ "find" ++ "EVERY" ++ r ++ "carrying" ++ fs ;
    DAuditNoTwo ac r f = ac ++ "MUST" ++ "find" ++ "no" ++ "two" ++ r ++ "records" ++ "sharing" ++ "a" ++ f.sg ++ "across" ++ "the" ++ "committed" ++ "versions" ;
    DAuditSame ac r f = ac ++ "MUST" ++ "find" ++ "every" ++ r ++ "'s" ++ f.sg ++ "the" ++ "same" ++ "in" ++ "every" ++ "version" ++ "of" ++ "the" ++ r ;
    DAuditKeep ac r d f g = ac ++ "MUST" ++ "find" ++ "across" ++ "two" ++ "successive" ++ "versions" ++ "of" ++ "a" ++ r ++ "whose" ++ d.pl ++ "differ" ++ "," ++ "the" ++ f.sg ++ "and" ++ "the" ++ g.sg ++ "unchanged" ;
    DAuditNoAfter ac r = ac ++ "MUST" ++ "find" ++ "no" ++ r ++ "record" ++ "in" ++ "a" ++ "version" ++ "that" ++ "follows" ++ "a" ++ "version" ++ "that" ++ "deleted" ++ "the" ++ r ;
    DAuditNoTwoSame ac r f = ac ++ "MUST" ++ "find" ++ "no" ++ "two" ++ "successive" ++ "versions" ++ "of" ++ "a" ++ r ++ "that" ++ "carry" ++ "one" ++ f.sg ++ "," ++ "neither" ++ "of" ++ "which" ++ "deleted" ++ "the" ++ r ;

    -- ---------------------------------------------------------------- the references
    Bare = "" ;
    Carried = "" ;
    RBare a i = "the" ++ i ;
    RCarried a i = "the" ++ i ++ "the" ++ "call" ++ "carries" ;
    VRef m a x = x ;
    VStored m a r f = owned r f.sg ;
    VBlank m a = "blank" ;
    VBound m a b = "the" ++ b ;

    -- ---------------------------------------------------------------- the condition
    OEq = "EQUALS" ;
    ONeq = "DOES" ++ "NOT" ++ "EQUAL" ;
    OExc = "EXCEEDS" ;
    ONexc = "DOES" ++ "NOT" ++ "EXCEED" ;
    CmpOf m a x o y = x ++ o ++ y ;
    CCmp m a c = c ;
    CAnd m a c t = c ++ "AND" ++ t ;
    AndLast m a c = c ;
    AndMore m a c t = c ++ "AND" ++ t ;
    COr m a c t = c ++ "OR" ++ t ;
    OrLast m a c = c ;
    OrMore m a c t = c ++ "OR" ++ t ;
    CExists m a r x = "a" ++ r ++ "EXISTS" ++ "for" ++ x ;
    CNoExists m a r x = "no" ++ r ++ "EXISTS" ++ "for" ++ x ;

    -- ---------------------------------------------------------------- lists of fields
    FATwo r a b = a.sg ++ "and" ++ b.sg ;
    FAMore r a fs = a.sg ++ "," ++ fs ;
    FAATwo r a b = a.sg ++ "AND" ++ b.sg ;
    FAAMore r a fs = a.sg ++ "," ++ fs ;
}
