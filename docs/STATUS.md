# Status

Measured progress for the pinned build (SHA-256
`63346490c488d2a4ef528e3c0884d823e60ac59f602fa82657b39aa040253279`, 4 024 320 bytes).
Measures are kept separate; none implies another. Method references name the tool that
produced a number; raw evidence stays in the private ledger under `.local/`.

| Measure | Status | Result | Method |
| --- | --- | --- | --- |
| Function discovery | measured | 16 027 eligible entries; function bodies cover 2 068 664 of the 2 242 233 code bytes that are not padding (92.3%) when the jump-table targets are seeded before the analysis. With the start of every undiscovered code stretch seeded as well, a third configuration: 19 720 entries and 2 177 815 of 2 243 051 such bytes (97.1%), leaving 26 006 bytes in 488 stretches. The M1 estimate, which took runs of 8 padding bytes or more as padding, gave 89% | `classify.py`, [REPORT-M1 §3](REPORT-M1.md#3-decompiler-baseline), [third configuration](#a-third-analysis-configuration) |
| Symbol attribution | measured | 5 986 of 16 027 entries named (37.3%); 415 of them carry several candidate names | [REPORT-M1 §4](REPORT-M1.md#4-symbol-attribution) |
| Symbol confidence | measured | 8 of 12 reviewed placements consistent with behavior; 2 of 60 automatic string checks corroborated | manual review, seeded sample |
| Type and structure evidence | measured for forty-four modules | the first module's two classes typed from decorated names and code: 21 signatures, member layouts (16 and 36 bytes), the base classes and the vtable slot counts (14 and 19); eight file-scope objects of that unit known by size and initializer only. The second module's class typed from its decorated names, its runtime-class record and its vtable: 24 bytes, 12 slots, on a 20-byte base class; five file-scope objects known by size and initializer only. The third module's six classes typed from decorated names, runtime-class records and code: the root of the framework's class hierarchy (4 bytes, ten slots, a writable record with schema 1), a 156-byte text view with 119 slots that adds none, two 4-byte document classes, a 12-byte decorator and a 100-byte view class with 105 slots; the three base classes of the view are 100, 136 and 152 bytes; nine file-scope objects known by size and initializer only The fourth module's sixteen classes typed the same way: an event handler of 32 bytes with 38 virtual slots, the view (100 bytes, 105 slots), the window (164, 121), the control (136, 114), the text, picture, cluster, number-text and floating-window classes (up to 164 bytes and 123 slots), a view server with 16 slots, an event of 20 bytes, three lists and two iterators; 20 vtables of 1 736 slots checked against the declarations. The fifth module's class typed the same way: the outer window (72 bytes, 48 virtual slots) on the library's window class, with its run-time record and its message table of 14 entries, and eight file-scope objects known by shape. The sixth module holds three free functions typed from their decorated names (no class, no data object). The seventh holds one 12-byte class of three handles with two functions and five file-scope objects, and no data object. The eighth holds one 4-byte class with one device-id field and twelve functions, and no data object. The ninth holds one 116-byte dialog class on its 116-byte dialog base, with six functions, eight file-scope objects known by shape and three data objects (a message map, its empty entry table and a 56-slot vtable). The tenth holds one dialog class of the same base with three virtual methods (Preheat, DoModal and WashUp) and five file-scope objects known by shape, and no data object. The eleventh holds one dialog class with a CString member at +0x5c, three named methods, one dynamic initializer, one static-destructor wrapper and one zero-initialised dialog object beyond the file. The twelfth holds one 156-byte dialog class on the library dialog base, with a CListBox member at +0x5c and an int at +0x98, eight functions (constructor, deleting destructor, AddString, DoDataExchange, GetMessageMap, OnOK, OnCancel and a static wrapper) and four data objects (a message map, its empty entry table, a 54-slot vtable and a 3-byte newline/return string). The thirteenth holds a 24-byte resource-file class derived from the 12-byte three-handle file class, a global array of 20, fourteen functions (four geometry initializers, a flag initializer, the array initializer and static wrapper, and seven named methods) and seven exception/RTTI data objects; it emits no vtable. The fourteenth holds two free stubs, a boolean function returning false and an empty void function; no class, no data object, no initializer. The fifteenth holds two serializable classes on the framework root, `TFuzzyVar` (20 bytes: four floats at +4) and `TFuzzySet` (48 bytes: a count and ten pointers at +8), with 17 functions and six data objects (two runtime-class records, two 10-slot vtables and two class-name strings). The sixteenth holds the sound-player implementation: the concrete player class's inline constructor and destructor, 14 overridden methods of the sound-player interface and two initializer/static-wrapper pairs for two file-scope player objects; no vtable and no on-disk data object. The seventeenth holds twelve free wave-file helper functions (opening, creating, reading, writing, chunk copying, loading and saving); no class, no data object, no initializer. The eighteenth holds two serializable classes on the framework's picture hierarchy, `TIconBar` (160 bytes, vtable 119 slots) and `TNumberedItem` (180 bytes, vtable 119 slots), with 18 functions and six data objects (two runtime-class records, two 119-slot vtables and two class-name strings). The nineteenth holds three serializable behavior classes on the behavior base: `THotspotBehavior` (16 bytes, 15-slot vtable), `TInfoBarBehavior` (40 bytes, 16-slot vtable) and `TDropShadowTextBehavior` (20 bytes, 14-slot vtable), with 20 functions and nine data objects (three runtime-class records, three vtables and three class-name strings). The twentieth holds two serializable window classes on the framework window base together with a keyboard helper class, 37 functions (10 initializers and 27 named) and seven data objects (two runtime-class records, two vtables of 124 and 121 slots and three strings); two further public globals lie beyond the file in zero-initialised memory. The twenty-first holds one 20-byte mask class (a pointer and four integer bounds), one 561-byte fill method and five geometry file-scope objects; no data object. The twenty-second holds one 12-byte palette class derived from the GDI palette class, 16 functions (constructor, destructor, Create, GetNumColors, Draw, SetSysPalColors, two SelectThyself overloads, four Load overloads and three Save overloads) and four data objects (a 5-slot vtable and three strings). The twenty-third holds a 184-byte serializable minister base class (14-slot vtable) and five derived minister classes, with 50 functions and 18 data objects (six runtime-class records, six 14-slot vtables and six class-name strings). The twenty-fourth holds the sound-player core class: 16 functions, a 51-slot vtable (204 bytes), a 24-byte jump table, a 64-byte priority table, one runtime-class record and two strings; three further globals are zero-initialised beyond the file. The twenty-fifth holds the concrete sound-player class with 10 methods, eight geometry/period/ticks initializers and three strings; no vtable and no runtime-class record. The twenty-sixth holds four serializable task classes on the framework root (`TTask`, `TCityTask`, `TShipBuildingTask` and `TTaskList`, vtables of 11, 16, 16 and 32 slots), 41 functions and 13 data objects (four runtime-class records, four vtables, four strings and a 1,650-byte task-name table). The twenty-seventh holds three summary-frame and item classes on the framework hierarchy (`TTurnSummaryWindow`, 164 bytes; `TTurnSummaryPicture`, 216 bytes; `TTurnSummaryItem`, 16 bytes), 16 functions and six file-backed data objects (three runtime-class records and three class-name strings), with one further integer global in zero-initialised memory. The twenty-eighth holds three serializable view, line and roster classes on the page-view, line-data and control bases (`TDevelopmentRoster`, 140 bytes; `TDevRosterLine`, 28 bytes; `TDevRosterView`, 148 bytes), 19 functions and nine data objects (three runtime-class records, three class-name strings and three vtables of 113, 13 and 115 slots). The twenty-ninth holds the DirectPlay networking wrapper class, 32 functions (callbacks, session and player management, lobby and address enumeration), three file-backed data objects (a 16-byte GUID and two strings) and four zero-initialised statics beyond the file; no vtable is emitted. The thirtieth holds the language-manager class on the framework root, 15 functions (constructors, destructor, string-table loading and parsing, localisation, gender selection and code stripping), seven data objects (a runtime-class record, a 10-slot vtable, five strings) and one zero-initialised global beyond the file. The thirty-first holds the movie-view class `TMovieView` on the picture base (156 bytes, 116-slot vtable), 16 functions (11 named methods and five file-scope initializers) and three data objects (a runtime-class record, a 464-byte vtable and a class-name string), with five initializer globals in zero-initialised memory beyond the file. The thirty-second holds 15 free functions of the Win32 CD-audio wrapper (mixer selection, volume and MCI control) and two data objects (a 4-byte integer global and an 8-byte device-type string); no class or vtable. The thirty-third holds the splash-window class `CSplashWnd` on the window base (68 bytes, 48-slot vtable), 13 named functions and eight file-scope initializers, and six data objects (a message map and its entry table, a 24-byte floating-point constant pool, the vtable and two strings), with its class statics, two quiet switches and initializer globals in zero-initialised memory beyond the file. The thirty-fourth holds the Tech effect lookup: 115 tiny Tech-id initializers, `GetEffectArray`, a 5-byte jump wrapper, a 21,983-byte aggregate table initializer and five G* initializers, with a 0x4020-byte zero-initialised 114-entry effect table and private globals in BSS beyond the file; no file-backed data object. The thirty-fifth holds three display classes (`TDisplayMgr` 36 bytes on the framework root, 23-slot vtable; `TColorFill` 12 bytes on the adorner base, 17-slot vtable; `TGWorldPeeker` 104 bytes on the view base, 105-slot vtable), 38 functions and 13 data objects (three runtime-class records, three vtables, six strings and a constant pool), with ten public BSS symbols and hidden BSS objects beyond the file The thirty-sixth holds twelve dialog classes derived directly from MFC `CDialog`, with 67 functions and 36 data objects (twelve message maps, twelve message-entry arrays and twelve 216-byte vtables); `CGameSetupDialog` carries three `CSliderCtrl` members and a `GameSetup` pointer, `CDealBookDialog`, `CClientDiplomacyDialog` and `CBuildingExpansionDialog` carry one or two `CString`s, and the other eight have no members; no runtime-class record and no BSS symbol The thirty-seventh holds six picture classes on the framework picture hierarchy (`TNoHilitePicture` on `TPicture`, 152 bytes, 117-slot vtable; `TBackgroundPicture`, 156 bytes, 118 slots; `TColorKeyPicture`, 156 bytes, 117 slots; `TMegaPicture`, 176 bytes, 119 slots; `TOffLimitsPicture`, 152 bytes, 117 slots; `TClickClosePicture`, 152 bytes, 117 slots), with 49 functions and 18 data objects (six runtime-class records, six vtables and six class-name strings); no BSS symbol The thirty-eighth holds ten dialog classes: `CSplitDialog` (a 116-byte dialog base with a 56-slot vtable), eight concrete dialogs derived from it (`CWarpToPhaseDialog`, `CConductDiplomacyDialog`, `CSwitchGPsDialog`, `CRunOffTurnsDialog`, `CPenniesFromHeavenDialog`, `CPeekAtDibDialog`, `CPeekAtGWorld1Dialog` and `CLanguageDialog`) and `CPickAPeekDialog` directly on MFC `CDialog` (54-slot vtable); 62 functions and 28 data objects (nine message maps, nine message-entry arrays and ten vtables); no BSS symbol The thirty-ninth holds eight dialog/cluster classes: seven `TDialogView`-derived test dialogs (`TGameSetupDialog`, `TMinorTradeBidsDialog`, `TRelationshipDialog`, `TMinorRelationshipDialog`, `TGPTreatyDialog`, `TMinorTreatyDialog` and `TAutomatedPlayDialog`, 100 bytes and a 105- or 106-slot vtable) and `TMapEditCluster` on `TCluster` (140 bytes, 116-slot vtable); 43 functions and 25 data objects (eight runtime-class records, eight vtables and nine strings); no BSS symbol The fortieth holds five power-proxy classes on the country hierarchy (`TProxyGreatPower`, `THostGreatPower`, `TClientGreatPower` and `TRemoteGreatPower` on `TGreatPower` with 216- or 217-slot vtables; `TRemoteMinor` on `TMinor` with a 50-slot vtable), 80 functions and 15 data objects (five runtime-class records, five vtables and five class-name strings); its file-scope initializer globals and manager pointers lie in zero-initialised memory beyond the file The forty-first holds the resource manager `CResourceMgr` (offset 4: `ResourceMapById`; offset 0x20: `ResourceMapByPtr`; four art-library handles at 0x3c; string-library handle at 0x4c) with its free helpers and MFC `CMap` template methods, 41 functions (26 public and 15 `CMap` COMDAT methods) and 8 data objects (two 24-byte `CMap` vtables and six strings); two file-static quiet flags lie beyond the file The forty-second holds the application/document/command classes `TNewGameCommand`, `TAmbitApplication` (84 bytes) and `TAmbitFileBasedDocument` (15-slot vtable) with console helpers and navigation, 52 functions and 11 data objects (three runtime-class records, two vtables and six strings/global rows); its BSS globals lie beyond the file The forty-third holds the army/civilization roster list and line views (`TGarrisonView`, `TArmyUnitLine`, `TArmyUnitView`, `TArmyCheckBox`, `TSuperArmyRoster`, `TMiniArmyLine`, `TMiniArmyView`, `TSuperCivRoster`, `TMiniCivLine` and `TMiniCivView`), with 82 functions and 36 data objects (ten runtime-class records, nine vtables and seventeen strings); no BSS symbol. The forty-fourth holds the page-view unit's classes `TLineData`, `TBook`, `TPageCorner`, `TPageView` (448-byte vtable, 112 slots), `TPictureLine` and `TTextLine` (48-byte vtables, 12 slots each), with 47 functions (all named map functions; no file-scope initializer) and 16 data objects (six runtime-class records, four vtables and six class-name strings); no BSS symbol | map names, runtime-class records, vtables, disassembly |
| Decompiler success | measured | 15 787 of 15 793 eligible functions (99.96%), 5 timeouts, 1 error | `DecompBaseline.java` |
| Compilation | measured | **1 624 of 1 624** functions of the forty-four compared modules (29, 13, 55, 333, 32, 3, 7, 12, 14, 8, 5, 8, 14, 2, 17, 20, 12, 18, 20, 37, 6, 16, 50, 16, 18, 41, 16, 19, 32, 15, 16, 15, 21, 123, 38, 67, 49, 62, 43, 80, 41, 52, 82 and 47) compile with the reference toolchain (VC 5.0 SP3, `/O2 /Ob2 /MT /GX`; the sixteenth additionally `/Oa`), each into one object with the same symbols and the same layout | `module_evidence.py`, private source |
| Exact function matches | measured, not complete | **247 of 1 624** byte-identical to their target ranges in two clean linked builds that agree (10 of 29, 2 of 13, 7 of 55, 97 of 333, 1 of 32, 0 of 3, 0 of 7, 0 of 12, 1 of 14, 0 of 8, 0 of 5, 1 of 8, 1 of 14, 2 of 2, 3 of 17, 7 of 20, 0 of 12, 2 of 18, 0 of 20, 4 of 37, 0 of 6, 0 of 16, 0 of 50, 0 of 16, 4 of 18, 8 of 41, 1 of 16, 1 of 19, 6 of 32, 1 of 15, 1 of 16, 1 of 15, 0 of 21, 1 of 123, 2 of 38, 10 of 67, 3 of 49, 3 of 62, 1 of 43, 28 of 80, 8 of 41, 7 of 52, 10 of 82 and 13 of 47). 1 353 more are identical outside their relocation sites: over all 1 600 functions that match outside relocations 103 346 of 103 346 compared bytes are equal, across 10 479 relocation sites — a diagnostic that is not exact credit; 24 functions of the fourth module differ | `module_evidence.py` |
| Unique matching bytes | measured, not complete | **13 091** contiguous code bytes of the target in 132 blocks (6 860 of authored code, 6 231 of `NOP` padding and `INT3` filler of linker origin; the largest blocks are 864, 608 and 576 bytes) and **4 421** data bytes (4 353 authored, 68 zero filler of linker origin); 116 955 of the modules' 149 549 function bytes are equal | `module_evidence.py` |
| Data coverage | measured for forty-four modules (the sixth, seventh, eighth, tenth, eleventh, fourteenth, sixteenth, seventeenth, twenty-first and thirty-fourth own no data object; the sixteenth's two public objects lie beyond the file in zero-initialised memory; the eleventh has one zero-initialised object beyond the file; the thirteenth also has zero-initialised globals beyond the file; the twenty-seventh has one zero-initialised global beyond the file; the twenty-ninth has four zero-initialised statics beyond the file; the thirtieth has one zero-initialised object beyond the file; the thirty-first has five initializer globals beyond the file; the thirty-third has class statics, two quiet switches and initializer globals beyond the file; the thirty-fourth has a 0x4020-byte effect table and private globals in zero-initialised memory beyond the file; the thirty-fifth has ten public BSS symbols and hidden BSS objects beyond the file; the thirty-sixth has no BSS symbol; the thirty-seventh has no BSS symbol; the thirty-eighth has no BSS symbol; the thirty-ninth has no BSS symbol; the fortieth has file-scope initializer globals and manager pointers in zero-initialised memory beyond the file; the forty-first has two hidden file-static quiet flags beyond the file; the forty-second has application/document globals in zero-initialised memory beyond the file; the forty-third has no BSS symbol; the forty-fourth has no BSS symbol and no file-scope initializer) | 423 of 423 data objects of the modules (8, 4, 17, 59, 7, 3, 4, 7, 6, 6, 9, 7, 4, 18, 6, 3, 13, 6, 9, 3, 7, 3, 2, 6, 13, 36, 18, 28, 25, 15, 8, 11, 36 and 16) are in the linked output with a documented origin: 4 296 authored bytes byte-exact (50, 9, 55, 192, 44, 24, 27, 20, 20, 23, 58, 56, 90, 102, 111, 51, 1 694, 56, 49, 91, 42, 11, 12, 58, 116, 240, 104, 192, 190, 82, 111, 106, 210 and 57: string literals, three floating-point constants, one initialised switch, the ninth and twelfth modules' empty message-entry tables and strings, the thirteenth's exception literal, the fifteenth's and eighteenth's class-name strings, the nineteenth's three class-name strings, the twentieth's three strings, the twenty-second's three strings, the twenty-third's six class-name strings, the twenty-fourth's priority table and two strings, the twenty-fifth's three strings, the twenty-sixth's four strings and 1,650-byte task-name table, the twenty-seventh's three strings, the twenty-eighth's three strings, the twenty-ninth's GUID and two strings, the thirtieth's five strings, the thirty-first's class-name string, the thirty-second's 4-byte integer global and 8-byte string, the thirty-third's two strings and 24-byte floating-point constant pool and the thirty-fifth's six strings and 24-byte constant pool and the thirty-sixth's ten 24-byte empty message-entry arrays and the thirty-seventh's six class-name strings and the thirty-eighth's eight empty message-entry sentinels and the thirty-ninth's nine class-name/source strings and the fortieth's five class-name strings and the forty-first's six strings and the forty-second's six strings/global rows and the forty-third's seventeen strings and the forty-fourth's six class-name strings); 95 run-time class records and seven message-map entry tables exact in their plain fields, the thirteenth's six exception RTTI/type_info descriptors exact outside seven pointer relocations (82 bytes compared); 117 vtables, one 24-byte jump table and twenty-five message maps of the expected size, every entry a link-dependent address; and 68 zero bytes that the linker places before vtables, byte-exact too but of linker origin, beside 32 more such bytes in the third module of which the first 24 are equal. The zero filler before the fourth module's vtables was not compared. Whole-program data: unknown | `module_evidence.py` |
| Whole-file classification | measured | every one of the 4 024 320 file bytes is in exactly one of 14 classes; the 70 468 bytes of zero-initialized memory are accounted apart from the file | `classify.py`, `reconcile.py` |
| Library code | measured, a lower bound | **2 984** functions of the toolchain's MFC and run-time libraries located in the code by their bytes outside the relocation sites: **182 213 bytes**, 6.0% of the code section. The image holds the RTM versions of the libraries: of 104 functions present whose bytes differ between the RTM and SP3 sets, all 104 are RTM | `libmatch.py` |
| Build inputs | audited for forty-four modules | no literal bytes in the candidate sources of any module; the stand-in bodies are all in the host files (7 in the first, 8 in the second, hand written; the third, fourth and fifth hosts are generated from their declarations and hold 122, 94 and 305 empty or constant-returning bodies besides 7, 3 and 20 functions with a body; the sixth and seventh, hand written, hold none; the eighth, hand written, holds ten marked stand-ins (two empty, eight constant-returning) and no function with a body besides the entry, its two string literals are include file names, neither in the reference; the ninth, hand written, holds four marked stand-ins for its base dialog class (two empty, two constant-returning) and no function with a body besides the entry). The shared declarations also hold 15, 16 and 17 empty inline bodies (two of them compared members) plus one in the seventh; the ninth's declarations hold two empty inline constructors (not compared members); the candidates' own hold 4, 28, 1 and 2 empty or constant-returning members plus 5 in the fourth's header unit, all compared; the sixth and seventh have no empty or constant body and no string literal, and the eighth has no empty or constant body and only the two include file names as string literals, neither in the reference; the ninth has two empty compared members and no string literal; the tenth, hand written, defines no stand-in, has no empty or constant body in its candidate and one empty inline constructor in its declarations (not compared); the eleventh, hand written, defines two stand-ins in its host (two empty, none constant-returning), has no empty or constant body in its candidate or declarations, and no string literal; the twelfth, hand written, defines one stand-in in its host (one empty, none constant-returning), has two empty bodies in its candidate and none in its declarations, and no string literal of the audited length; the thirteenth, hand written, defines five host functions besides the entry (three stand-ins: two empty, one constant-returning; two `Open` functions with a body), has two empty bodies in its candidate and one in its declarations, and one audited string literal that is in the reference; the fourteenth, hand written, defines no stand-in, has one empty body in its candidate (the void stub) and none in its declarations, and no string literal; the fifteenth, hand written, defines six stand-ins in its host (four empty, two constant-returning) and one function with a body, has four empty bodies in its candidate and three in its declarations, and no string literal; the sixteenth, hand written, defines 28 host functions besides the entry (18 stand-ins: 12 empty and 6 constant-returning; 10 with a body), has one empty and five constant-returning bodies in its candidate and two empty bodies in its declarations, and no string literal; the seventeenth, hand written, defines no stand-in, has no empty or constant body and no string literal; the eighteenth's host is generated from its declarations and holds 123 empty and 35 constant-returning bodies (158 stand-ins) besides 10 functions with a body, its declarations hold 16 empty inline bodies, its candidate one empty body, and its seven string literals are each in the reference; the nineteenth's host is generated from its declarations and holds 234 empty and 75 constant-returning stand-ins besides 23 functions with a body, its declarations hold 16 empty inline bodies, its candidate three empty bodies, and its 13 string literals are each in the reference; the twentieth's host is generated from its declarations and holds 131 empty and 40 constant-returning stand-ins besides 10 functions with a body, its declarations hold 19 empty inline bodies, its candidate four empty bodies, and its five string literals are each in the reference; the twenty-first, hand written, holds one host function with a body and no stand-in, has no empty or constant body in its candidate and one empty inline body in its declarations, and no string literal; the twenty-second, hand written, defines no stand-in, has one empty body in its candidate and none in its declarations, and its three string literals are each in the reference; the twenty-third, hand written, defines 23 host functions besides the entry (18 stand-ins: 11 empty and 7 constant-returning; 5 with a body), has one empty body in its candidate and three in its declarations, and its one string literal is in the reference; the twenty-fourth, hand written, defines 69 host functions besides the entry (45 stand-ins: 35 empty and 10 constant-returning; 24 with a body), has three empty bodies in its candidate and six in its declarations, one numeric array (the priority table), and seven string literals of which one is in the reference and six are host library pragmas; the twenty-fifth, hand written, defines six host functions besides the entry (one empty stand-in; five with a body), has no empty or constant body in its candidate and two empty inline bodies in its declarations, and three of its nine string literals are in the reference (the source path and two resource names) while six are host library pragmas, with one placeholder marker; the twenty-sixth, hand written, defines 70 host functions besides the entry (68 stand-ins: 58 empty and 10 constant-returning; 2 with a body), has eight empty bodies in its candidate and four in its declarations, and its 19 string literals are all in the reference, with one placeholder marker; the twenty-seventh, hand written, defines 245 host functions besides the entry (231 stand-ins: 184 empty and 47 constant-returning; 14 with a body), has no empty or constant body in its candidate and 34 empty inline bodies in its declarations, and its seven string literals are all in the reference, with no placeholder marker; the twenty-eighth, hand written, defines 196 host functions besides the entry (181 stand-ins: 138 empty and 43 constant-returning; 15 with a body), has one empty body (`Hilite`) in its candidate and 22 empty inline bodies in its declarations, 14 placeholder marker lines in its declarations and host and none in its candidate, and its 11 string literals are all in the reference; the twenty-ninth, hand written, defines six host functions besides the entry (five empty stand-ins; one with a body), has two constant-returning bodies in its candidate and four empty inline bodies in its declarations, and its two string literals are both in the reference; the thirtieth, hand written, defines 13 host functions besides the entry (10 stand-ins: 7 empty and 3 constant-returning; 3 with a body), has no empty or constant body in its candidate and eight empty inline bodies in its declarations, one placeholder marker in its host and none in its candidate, and its five string literals are all in the reference; the thirty-first's host is generated from its declarations and holds 163 stand-ins (117 empty and 46 constant-returning) besides eight functions with a body (its own entry has a constant-returning body), its declarations hold 17 empty inline bodies and three placeholder marker lines (eight more in the host), its candidate has one empty body (`Draw`) and no string literal, and its five string literals are all in the reference; the thirty-second, hand written, defines one host function besides the entry (one empty stand-in; its own entry has a constant-returning body), has one empty body in its candidate (`_winCdError`) and none in its declarations, no placeholder marker, and its three string literals are all in the reference; the thirty-third, hand written, defines eight host functions besides the entry (six stand-ins: three empty and three constant-returning; two with a body), has no empty or constant body in its candidate and one empty inline body in its declarations, one placeholder marker in its host and none in its candidate, and 11 string literals of which the two in its candidate are in the reference while nine are host library pragmas; the thirty-fourth, hand written, defines no host function besides the entry, has no empty or constant body in its candidate and one empty inline body in its declarations, no placeholder marker or string literal, and 114 numeric arrays (the 114 effect-table rows); the thirty-fifth's host is generated from its declarations and holds 213 stand-ins (165 empty and 48 constant-returning) besides 12 functions with a body, its declarations hold 16 empty inline bodies and three placeholder marker lines (nine more in the host), its candidate has two empty bodies (`ExamineGWorld` and `SetBitDepth`), and its 10 string literals are all in the reference; the thirty-sixth, hand written, defines one host function besides the entry (one empty stand-in; none with a body), has 17 empty bodies in its candidate and none in its declarations, no placeholder marker, no numeric array and no string literal; the thirty-seventh's host is generated from its declarations and holds 178 stand-ins (131 empty and 47 constant-returning) besides 12 functions with a body, its declarations hold 16 empty inline bodies, its candidate has no empty or constant body, and its 5 string literals are all in the reference; the thirty-eighth, hand written, defines 12 host functions besides the entry (10 stand-ins: 3 empty and 7 constant-returning; 2 with a body), has 8 empty bodies in its candidate and one empty inline constructor in its declarations, one placeholder marker line in its host and none in its candidate, no numeric array and no string literal; the thirty-ninth, hand written, defines 333 host functions besides the entry (312 stand-ins and 21 with a body), has one empty body in its candidate (`StuffValues@TGameSetupDialog`) and 16 empty inline bodies in its declarations, 79 constant-returning bodies in its host (including the entry's own), 53 placeholder marker lines in its declarations and host and none in its candidate, and its 53 string literals are all in the reference; the fortieth, hand written, defines 292 host functions besides the entry (286 stand-ins and 6 with a body), has 17 empty and 9 constant-returning bodies in its candidate and 11 empty inline bodies in its declarations, no placeholder marker and no numeric array, and its 2 string literals are both in the reference; the forty-first, hand written, defines 13 host functions besides the entry (four stand-ins and nine with a body), has three empty bodies in its candidate and five empty inline bodies in its declarations, no constant-returning body, three placeholder marker lines (one in each file), no numeric array, and its 4 string literals are all in the reference; the forty-second, hand written, defines 220 host functions besides the entry (205 stand-ins and 15 with a body), has 6 empty and 2 constant-returning bodies in its candidate and 9 empty inline bodies in its declarations, no placeholder marker and no numeric array, and its 12 string literals are all in the reference; the forty-third, hand written, defines 450 host functions besides the entry (400 stand-ins and 50 with a body), has 2 empty bodies in its candidate and 32 empty inline bodies in its declarations, 63 constant-returning bodies in its host, 10 placeholder marker lines in its declarations and host and none in its candidate, no numeric array, and 12 string literals of which 11 are in the reference; the forty-fourth, hand written, defines 255 host functions besides the entry (243 stand-ins: 199 empty and 44 constant-returning; 12 with a body), has 5 empty bodies in its candidate and 18 empty inline bodies in its declarations, 7 placeholder marker lines in its host and 3 in its declarations and none in its candidate, no numeric array, and its 9 string literals are all in the reference | `input_audit.py`, [reconciliation](#runtime-readiness) |
| Module compared, differences open | exact bytes counted above; the rest a diagnostic that is not exact credit | The framework's user-interface core, compared in two clean linked builds that agree: **97 of 333** functions byte-identical (3 009 code bytes, 3 792 with padding and filler), 309 of 333 identical outside their relocation sites, **24 differ** (tracked by four shapes) and 3 are not emitted by the candidate; 20 of 59 data objects byte-exact (192 bytes), 17 more exact outside relocations. It is not a complete module. The framework's outer window class is complete: **1 of 32** functions byte-identical (3 code bytes, 16 with its padding and the filler after it), all 32 identical outside their relocation sites; 3 of 7 data objects byte-identical (44 bytes), 2 more exact outside relocations and 2 made of link-dependent addresses only. A small CD-audio wrapper module is complete too: 0 of 12 functions byte-identical (every call is link-dependent), all 12 identical outside their relocation sites, and no data object. A dialog module is complete: 1 of 14 functions byte-identical (a 3-byte empty handler), all 14 identical outside their relocation sites; 1 of its 3 data objects byte-identical (24 zero message-entry bytes), the other two made of link-dependent addresses only. A splitter-dialog module is complete: 0 of 8 functions byte-identical, all 8 identical outside their relocation sites, and no data object. A logging-dialog module is complete too: 0 of 5 functions byte-identical, all 5 identical outside their relocation sites, and one zero-initialised object beyond the file. A second logging dialog module is complete as well: 1 of 8 functions byte-identical (`OnOK`, 1 byte), all 8 identical outside their relocation sites, and 4 data objects (2 raw exact: the empty message-entry table and a 3-byte string). A resource-file module is complete too: 1 of 14 functions byte-identical (the 16-byte constructor), all 14 identical outside their relocation sites, and 7 data objects (the exception string raw exact; six RTTI/type_info objects exact outside seven pointer relocations). A mock-battle stub module is complete as well: 2 of 2 functions byte-identical (4 bytes), no data object. A fuzzy-logic module is complete too: 3 of 17 functions byte-identical (105 bytes: `IFuzzyVar`, `IFuzzySet` and `Free`), all 17 identical outside their relocation sites, and 6 data objects (two runtime-class records exact in their plain fields, two class-name strings raw exact, two 10-slot vtables link-dependent). A sound-player module is complete as well: 7 of 20 functions byte-identical (96 bytes), all 20 identical outside their relocation sites, no data object (its two player objects lie beyond the file); 5 comparable gaps exact and 2 host-layout differences. A wave-file module is complete too: 0 of 12 functions byte-identical (every function carries a relocation-dependent call or import address), all 12 identical outside their relocation sites, and no data object. An icon-bar module is complete as well: 2 of 18 functions byte-identical (55 bytes: the two `SetNumIcons` overloads), all 18 identical outside their relocation sites, and 6 data objects (two runtime-class records exact in their plain fields, two class-name strings raw exact, two 119-slot vtables link-dependent). A behavior-class module is complete too: 0 of 20 functions byte-identical (every function carries a relocation-dependent address), all 20 identical outside their relocation sites, and 9 data objects (three runtime-class records exact in their plain fields, three class-name strings raw exact, three vtables link-dependent). A game-window module is complete as well: 4 of 37 functions byte-identical (56 bytes), all 37 identical outside their relocation sites, and 7 data objects (two runtime-class records exact in their plain fields, three strings raw exact, two vtables link-dependent). A blit-mask module is complete too: 0 of 6 functions byte-identical (all 6 carry relocation-dependent bytes), all 6 identical outside their relocation sites, and no data object. A DIB-palette module is complete as well: 0 of 16 functions byte-identical (all carry relocation-dependent bytes), all 16 identical outside their relocation sites, and 4 data objects (three strings raw exact 90 bytes, one 5-slot vtable link-dependent). A defense-minister module is complete too: 0 of 50 functions byte-identical (all carry relocation-dependent addresses), all 50 identical outside their relocation sites, and 18 data objects (six runtime-class records exact in their plain fields, six strings raw exact 102 bytes, six 14-slot vtables link-dependent). A sound-player core module is complete as well: 0 of 16 functions byte-identical (all carry relocation-dependent bytes), all 16 identical outside their relocation sites, and 6 data objects (a 64-byte priority table and two strings raw exact 111 bytes, a runtime-class record exact in plain fields, a 51-slot vtable and a 24-byte jump table link-dependent). A sound-player implementation module is complete too: 4 of 18 functions byte-identical (344 bytes), all 18 identical outside their relocation sites, and 3 strings raw exact 51 bytes; 3 gaps exact (80 bytes) with one host-layout difference. A task module is complete as well: 8 of 41 functions byte-identical (341 bytes), all 41 identical outside their relocation sites, and 13 data objects (four runtime-class records exact in their plain fields, four strings and a 1,650-byte task-name table raw exact 1,694 bytes, four vtables link-dependent); 7 gaps exact (144 bytes). A turn-summary module is complete too: 1 of 16 functions byte-identical (106 bytes: `CalculatePages`), all 16 identical outside their relocation sites, and 6 data objects (three runtime-class records exact in their plain fields, three strings raw exact 56 bytes); 1 gap exact (32 bytes). A development-views module is complete as well: 1 of 19 functions byte-identical (the 1-byte `Hilite`), all 19 identical outside their relocation sites, and 9 data objects (three runtime-class records exact in their plain fields, three strings raw exact 49 bytes, three vtables of 113, 13 and 115 slots link-dependent), with one host-layout difference after `Hilite`. A DirectPlay wrapper module is complete too: 6 of 32 functions byte-identical (157 bytes), all 32 identical outside their relocation sites, and 3 data objects all raw exact (91 bytes); 5 gaps exact (80 bytes). A language-manager module is complete as well: 1 of 15 functions byte-identical (`IsWhite`, 29 bytes), all 15 identical outside their relocation sites, and 7 data objects (one runtime-class record exact in its plain fields, five strings raw exact 42 bytes, one 10-slot vtable link-dependent); 1 gap exact (16 bytes). A movie-view module is complete too: 1 of 16 functions byte-identical (the 3-byte `Draw`), all 16 identical outside their relocation sites, and 3 data objects (one runtime-class record exact in its plain fields, one string raw exact 11 bytes, one 116-slot vtable link-dependent); 1 gap exact (16 bytes). A Windows CD-audio wrapper module is complete as well: 1 of 15 functions byte-identical (the 3-byte `_winCdError`), all 15 identical outside their relocation sites, and 2 data objects both raw exact (12 bytes); 0 gaps compared. A splash-window module is complete too: 0 of 21 functions byte-identical (every function carries relocation-dependent bytes), all 21 identical outside their relocation sites, and 6 data objects (three raw exact: two strings and a 24-byte constant pool, 58 bytes; the message-map entry table 84 plain bytes exact outside relocations; the message map and 48-slot vtable link-dependent); 0 gaps compared. A Tech-effect module is complete as well: 1 of 123 functions byte-identical (the 5-byte table-initializer jump wrapper), all 123 identical outside their relocation sites, no data object, and 1 gap exact (16 bytes). A display-manager module is complete too: 2 of 38 functions byte-identical (4 bytes: `ExamineGWorld` 1 and `SetBitDepth` 3), all 38 identical outside their relocation sites, and 13 data objects (three runtime-class records exact in their plain fields, six strings and a 24-byte constant pool raw exact 116 bytes, three vtables link-dependent); 2 gaps exact (32 bytes) | [fourth module](#fourth-module-m5-in-progress), [fifth module](#fifth-module-m5-complete), [eighth module](#eighth-complete-module-m5), [tenth module](#tenth-complete-module-m5), [eleventh module](#eleventh-complete-module-m5), [twelfth module](#twelfth-complete-module-m5), [thirteenth module](#thirteenth-complete-module-m5), [fourteenth module](#fourteenth-complete-module-m5), [fifteenth module](#fifteenth-complete-module-m5), [sixteenth module](#sixteenth-complete-module-m5), [seventeenth module](#seventeenth-complete-module-m5), [eighteenth module](#eighteenth-complete-module-m5), [nineteenth module](#nineteenth-complete-module-m5), [twentieth module](#twentieth-complete-module-m5), [twenty-first module](#twenty-first-complete-module-m5), [twenty-second module](#twenty-second-complete-module-m5), [twenty-third module](#twenty-third-complete-module-m5), [twenty-fourth module](#twenty-fourth-complete-module-m5), [twenty-fifth module](#twenty-fifth-complete-module-m5), [twenty-sixth module](#twenty-sixth-complete-module-m5), [twenty-seventh module](#twenty-seventh-complete-module-m5), [twenty-eighth module](#twenty-eighth-complete-module-m5), [twenty-ninth module](#twenty-ninth-complete-module-m5), [thirtieth module](#thirtieth-complete-module-m5), [thirty-first module](#thirty-first-complete-module-m5), [thirty-second module](#thirty-second-complete-module-m5), [thirty-third module](#thirty-third-complete-module-m5), [thirty-fourth module](#thirty-fourth-complete-module-m5), [thirty-fifth module](#thirty-fifth-complete-module-m5) |
| Whole-file identity | not attempted | open: function and jump-table order, link-dependent addresses, link timestamp. Settled: the library set (RTM) and the import libraries (VC 5 system libraries and the DirectX 6 SDK) | [BUILD.md](BUILD.md) |
| Imports | measured | 483 imports of 14 DLLs (478 by name, 5 by ordinal); 727 of 727 table slots accounted (483 imports, 14 terminators, 230 padding slots that follow one rule); 490 of 490 thunks and 1 896 of 1 896 call sites attributed to an import; `_INMM.dll` is the renamed `WINMM` (18 of 18 hints) | `imports.py` |
| Outstanding regressions | 0 | no exact byte lost coverage that was not declared (40 062 bytes compared at `m5-c1`, 826 at `m5-c2` and at `m5-mod3`, 907 at `m5-mod4`, 1 238 at `m5-mod5`, 6 726 at `m5-mod6`, 6 802 at `m5-mod7`, at `m5-mod8`, at `m5-mod9`, at `m5-mod10`, at `m5-mod11`, at `m5-mod12`, at `m5-mod13`, at `m5-mod14`, at `m5-mod15`, at `m5-mod16`, at `m5-mod17`, at `m5-mod18`, at `m5-mod19`, at `m5-mod20`, at `m5-mod21`, at `m5-mod22`, at `m5-mod23`, at `m5-mod24`, at `m5-mod25`, at `m5-mod26`, at `m5-mod27`, at `m5-mod28`, at `m5-mod29`, at `m5-mod30`, at `m5-mod31`, at `m5-mod32`, at `m5-mod33`, at `m5-mod34`, at `m5-mod35`, at `m5-mod36`, at `m5-mod37`, at `m5-mod38`, at `m5-mod39`, at `m5-mod40`, at `m5-mod41`, at `m5-mod42`, at `m5-mod43`, at `m5-mod44`, at `m5-mod45`, at `m5-mod46`, at `m5-mod47` and at `m5-mod48`). The jump table's 39 236 bytes were reclassified from exact to approximate: they had never been compared with a build | `ledger.py` |

## Runtime readiness

**Only separate module test hosts exist. No integrated application build and
no runtime result exist.** Assessment of 2026-12-27, made from the kept
artifacts for RT1 and RT2 and repeated when the fourth, fifth, sixth,
seventh, eighth, ninth, tenth, eleventh, twelfth, thirteenth, fourteenth, fifteenth, sixteenth, seventeenth, eighteenth, nineteenth, twentieth, twenty-first, twenty-second, twenty-third, twenty-fourth, twenty-fifth, twenty-sixth, twenty-seventh, twenty-eighth, twenty-ninth, thirtieth, thirty-first, thirty-second, thirty-third, thirty-fourth, thirty-fifth, thirty-sixth, thirty-seventh, thirty-eighth, thirty-ninth, fortieth, forty-first, forty-second, forty-third and forty-fourth modules' hosts were built. No executable was run.

**Inventory (RT1).** Eighty-eight hosts exist: two clean builds of each compared
module. Each links the candidate unit (the fourth also a second unit that
holds the inline members of its header), one host unit, the static class
library and the run-time; the five framework hosts import 8 DLLs, the sixth 3,
the seventh 1, the eighth 1, the ninth 8, the tenth 8, the eleventh 8, the twelfth 8, the thirteenth 8, the fourteenth 1, the fifteenth 8, the sixteenth 1, the seventeenth 2, the eighteenth 8, the nineteenth 8, the twentieth 8, the twenty-first 1, the twenty-second 9, the twenty-third 8, the twenty-fourth 8, the twenty-fifth 8, the twenty-sixth 8, the twenty-seventh 8, the twenty-eighth 8, the twenty-ninth 9, the thirtieth 8, the thirty-first 8, the thirty-second 2, the thirty-third 8, the thirty-fourth 1, the thirty-fifth 8, the thirty-sixth 8, the thirty-seventh 8, the thirty-eighth 8, the thirty-ninth 8, the fortieth 8, the forty-first 8, the forty-second 8, the forty-third 8 and the forty-fourth 8. In every image the PE entry
point is the run-time's start-up member, which calls the host's own entry
function: the host provides the entry point, the candidate nothing of it.
The candidate source is private and not under version control; a build is
identified by the evidence revision that recorded it, the commits that
published its numbers, and the digests of its object and image in the module
summary. The digests of the eighty-eight kept images equal the build digests the
summaries recorded.

| Module | Build | Evidence revision, publishing commits | Image size | Candidate / host / library members linked | Host functions besides the entry | Stand-ins the candidate's code refers to | Vtable slots of the candidate's classes holding a stand-in | Direct calls from the entry function to a stand-in |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| first | a | `m4-module`, 3aacacc 49de0be ec7c77b | 337 408 | 1 / 1 / 167 | 9 (7 stand-ins, 2 with a body) | 2 | 12 of 38 | 0 |
| first | b | `m4-module`, 3aacacc 49de0be ec7c77b | 337 408 | 1 / 1 / 167 | 9 (7, 2) | 2 | 12 of 38 | 0 |
| second | a | `m5-mod3`, 4733fa1 d3eaeac | 323 072 | 1 / 1 / 153 | 8 (8, 0) | 0 | 6 of 17 | 0 |
| second | b | `m5-mod3`, 4733fa1 d3eaeac | 323 072 | 1 / 1 / 153 | 8 (8, 0) | 0 | 6 of 17 | 0 |
| third | a | `m5-mod4`, 1e3de5b | 352 256 | 1 / 1 / 169 | 129 (122, 7) | 10 | 224 of 290 | 0 |
| third | b | `m5-mod4`, 1e3de5b | 352 256 | 1 / 1 / 169 | 129 (122, 7) | 10 | 224 of 290 | 0 |
| fourth | a | `m5-mod48`, this revision | 403 968 | 2 / 1 / 170 | 97 (94, 3) | 30 | 112 of 1 766 | 0 |
| fourth | b | `m5-mod48`, this revision | 403 968 | 2 / 1 / 170 | 97 (94, 3) | 30 | 112 of 1 766 | 0 |
| fifth | a | `m5-mod9`, this revision | 369 152 | 1 / 1 / 167 | 325 (305, 20) | 13 | 7 of 68 | 0 |
| fifth | b | `m5-mod9`, this revision | 369 152 | 1 / 1 / 167 | 325 (305, 20) | 13 | 7 of 68 | 0 |
| sixth | a | `m5-mod8`, this revision | 49 152 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| sixth | b | `m5-mod8`, this revision | 49 152 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| seventh | a | `m5-mod10`, this revision | 49 152 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| seventh | b | `m5-mod10`, this revision | 49 152 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| eighth | a | `m5-mod11`, this revision | 61 952 | 1 / 1 / 44 | 10 (10, 0) | 10 | 0 of 0 | 0 |
| eighth | b | `m5-mod11`, this revision | 61 952 | 1 / 1 / 44 | 10 (10, 0) | 10 | 0 of 0 | 0 |
| ninth | a | `m5-mod12`, this revision | 336 896 | 1 / 1 / 167 | 4 (4, 0) | 2 | 3 of 56 | 0 |
| ninth | b | `m5-mod12`, this revision | 336 896 | 1 / 1 / 167 | 4 (4, 0) | 2 | 3 of 56 | 0 |
| tenth | a | `m5-mod13`, this revision | 323 584 | 1 / 1 / 153 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| tenth | b | `m5-mod13`, this revision | 323 584 | 1 / 1 / 153 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| eleventh | a | `m5-mod14`, this revision | 328 192 | 1 / 1 / 160 | 2 (2, 0) | 2 | 0 of 0 | 0 |
| eleventh | b | `m5-mod14`, this revision | 328 192 | 1 / 1 / 160 | 2 (2, 0) | 2 | 0 of 0 | 0 |
| twelfth | a | `m5-mod15`, this revision | 338 432 | 1 / 1 / 170 | 1 (1, 0) | 1 | 0 of 108 | 1 |
| twelfth | b | `m5-mod15`, this revision | 338 432 | 1 / 1 / 170 | 1 (1, 0) | 1 | 0 of 108 | 1 |
| thirteenth | a | `m5-mod16`, this revision | 323 072 | 1 / 1 / 153 | 5 (3, 2) | 4 | 0 of 0 | 0 |
| thirteenth | b | `m5-mod16`, this revision | 323 072 | 1 / 1 / 153 | 5 (3, 2) | 4 | 0 of 0 | 0 |
| fourteenth | a | `m5-mod17`, this revision | 48 640 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| fourteenth | b | `m5-mod17`, this revision | 48 640 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| fifteenth | a | `m5-mod18`, this revision | 336 896 | 1 / 1 / 167 | 7 (6, 1) | 0 | 11 of 25 | 0 |
| fifteenth | b | `m5-mod18`, this revision | 336 896 | 1 / 1 / 167 | 7 (6, 1) | 0 | 11 of 25 | 0 |
| sixteenth | a | `m5-mod19`, this revision | 114 688 | 1 / 1 / 94 | 28 (18, 10) | 17 | 0 of 0 | 1 |
| sixteenth | b | `m5-mod19`, this revision | 114 688 | 1 / 1 / 94 | 28 (18, 10) | 17 | 0 of 0 | 1 |
| seventeenth | a | `m5-mod20`, this revision | 52 224 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| seventeenth | b | `m5-mod20`, this revision | 52 224 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| eighteenth | a | `m5-mod21`, this revision | 350 720 | 1 / 1 / 169 | 168 (158, 10) | 15 | 224 of 238 | 0 |
| eighteenth | b | `m5-mod21`, this revision | 350 720 | 1 / 1 / 169 | 168 (158, 10) | 15 | 224 of 238 | 0 |
| nineteenth | a | `m5-mod22`, this revision | 355 840 | 1 / 1 / 153 | 332 (309, 23) | 8 | 37 of 61 | 0 |
| nineteenth | b | `m5-mod22`, this revision | 355 840 | 1 / 1 / 153 | 332 (309, 23) | 8 | 37 of 61 | 0 |
| twentieth | a | `m5-mod23`, this revision | 352 256 | 1 / 1 / 167 | 181 (171, 10) | 16 | 226 of 245 | 0 |
| twentieth | b | `m5-mod23`, this revision | 352 256 | 1 / 1 / 167 | 181 (171, 10) | 16 | 226 of 245 | 0 |
| twenty-first | a | `m5-mod24`, this revision | 49 664 | 1 / 1 / 36 | 1 (0, 1) | 1 | 0 of 0 | 0 |
| twenty-first | b | `m5-mod24`, this revision | 49 664 | 1 / 1 / 36 | 1 (0, 1) | 1 | 0 of 0 | 0 |
| twenty-second | a | `m5-mod25`, this revision | 344 064 | 1 / 1 / 171 | 0 (0, 0) | 0 | 0 of 15 | 0 |
| twenty-second | b | `m5-mod25`, this revision | 344 064 | 1 / 1 / 171 | 0 (0, 0) | 0 | 0 of 15 | 0 |
| twenty-third | a | `m5-mod26`, this revision | 343 040 | 1 / 1 / 166 | 23 (18, 5) | 12 | 31 of 89 | 0 |
| twenty-third | b | `m5-mod26`, this revision | 343 040 | 1 / 1 / 166 | 23 (18, 5) | 12 | 31 of 89 | 0 |
| twenty-fourth | a | `m5-mod27`, this revision | 333 312 | 1 / 1 / 160 | 69 (45, 24) | 10 | 46 of 56 | 0 |
| twenty-fourth | b | `m5-mod27`, this revision | 333 312 | 1 / 1 / 160 | 69 (45, 24) | 10 | 46 of 56 | 0 |
| twenty-fifth | a | `m5-mod28`, this revision | 336 896 | 1 / 1 / 167 | 6 (1, 5) | 6 | 0 of 0 | 0 |
| twenty-fifth | b | `m5-mod28`, this revision | 336 896 | 1 / 1 / 167 | 6 (1, 5) | 6 | 0 of 0 | 0 |
| twenty-sixth | a | `m5-mod29`, this revision | 333 824 | 1 / 1 / 153 | 70 (68, 2) | 9 | 46 of 90 | 0 |
| twenty-sixth | b | `m5-mod29`, this revision | 333 824 | 1 / 1 / 153 | 70 (68, 2) | 9 | 46 of 90 | 0 |
| twenty-seventh | a | `m5-mod30`, this revision | 352 256 | 1 / 1 / 154 | 245 (231, 14) | 15 | 383 of 427 | 0 |
| twenty-seventh | b | `m5-mod30`, this revision | 352 256 | 1 / 1 / 154 | 245 (231, 14) | 15 | 383 of 427 | 0 |
| twenty-eighth | a | `m5-mod31`, this revision | 350 720 | 1 / 1 / 153 | 196 (181, 15) | 27 | 334 of 360 | 1 |
| twenty-eighth | b | `m5-mod31`, this revision | 350 720 | 1 / 1 / 153 | 196 (181, 15) | 27 | 334 of 360 | 1 |
| twenty-ninth | a | `m5-mod32`, this revision | 330 752 | 1 / 1 / 153 | 6 (5, 1) | 2 | 0 of 0 | 0 |
| twenty-ninth | b | `m5-mod32`, this revision | 330 752 | 1 / 1 / 153 | 6 (5, 1) | 2 | 0 of 0 | 0 |
| thirtieth | a | `m5-mod33`, this revision | 333 312 | 1 / 1 / 160 | 13 (10, 3) | 6 | 12 of 25 | 0 |
| thirtieth | b | `m5-mod33`, this revision | 333 312 | 1 / 1 / 160 | 13 (10, 3) | 6 | 12 of 25 | 0 |
| thirty-first | a | `m5-mod34`, this revision | 337 408 | 1 / 1 / 153 | 171 (163, 8) | 11 | 109 of 116 | 0 |
| thirty-first | b | `m5-mod34`, this revision | 337 408 | 1 / 1 / 153 | 171 (163, 8) | 11 | 109 of 116 | 0 |
| thirty-second | a | `m5-mod35`, this revision | 50 688 | 1 / 1 / 36 | 1 (1, 0) | 1 | 0 of 0 | 0 |
| thirty-second | b | `m5-mod35`, this revision | 50 688 | 1 / 1 / 36 | 1 (1, 0) | 1 | 0 of 0 | 0 |
| thirty-third | a | `m5-mod36`, this revision | 337 920 | 1 / 1 / 167 | 8 (6, 2) | 8 | 0 of 48 | 0 |
| thirty-third | b | `m5-mod36`, this revision | 337 920 | 1 / 1 / 167 | 8 (6, 2) | 8 | 0 of 48 | 0 |
| thirty-fourth | a | `m5-mod37`, this revision | 90 624 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| thirty-fourth | b | `m5-mod37`, this revision | 90 624 | 1 / 1 / 36 | 0 (0, 0) | 0 | 0 of 0 | 0 |
| thirty-fifth | a | `m5-mod38`, this revision | 353 792 | 1 / 1 / 167 | 225 (213, 12) | 30 | 144 of 185 | 0 |
| thirty-fifth | b | `m5-mod38`, this revision | 353 792 | 1 / 1 / 167 | 225 (213, 12) | 30 | 144 of 185 | 0 |
| thirty-sixth | a | `m5-mod39`, this revision | 337 920 | 1 / 1 / 154 | 1 (1, 0) | 1 | 0 of 696 | 0 |
| thirty-sixth | b | `m5-mod39`, this revision | 337 920 | 1 / 1 / 154 | 1 (1, 0) | 1 | 0 of 696 | 0 |
| thirty-seventh | a | `m5-mod40`, this revision | 346 624 | 1 / 1 / 153 | 190 (178, 12) | 44 | 655 of 708 | 0 |
| thirty-seventh | b | `m5-mod40`, this revision | 346 624 | 1 / 1 / 153 | 190 (178, 12) | 44 | 655 of 708 | 0 |
| thirty-eighth | a | `m5-mod41`, this revision | 341 504 | 1 / 1 / 154 | 12 (10, 2) | 10 | 27 of 724 | 0 |
| thirty-eighth | b | `m5-mod41`, this revision | 341 504 | 1 / 1 / 154 | 12 (10, 2) | 10 | 27 of 724 | 0 |
| thirty-ninth | a | `m5-mod42`, this revision | 369 152 | 1 / 1 / 153 | 333 (312, 21) | 9 | 899 of 962 | 0 |
| thirty-ninth | b | `m5-mod42`, this revision | 369 152 | 1 / 1 / 153 | 333 (312, 21) | 9 | 899 of 962 | 0 |
| fortieth | a | `m5-mod43`, this revision | 366 592 | 1 / 1 / 167 | 292 (286, 6) | 29 | 844 of 920 | 0 |
| fortieth | b | `m5-mod43`, this revision | 366 592 | 1 / 1 / 167 | 292 (286, 6) | 29 | 844 of 920 | 0 |
| forty-first | a | `m5-mod44`, this revision | 346 624 | 1 / 1 / 170 | 13 (4, 9) | 12 | 0 of 15 | 0 |
| forty-first | b | `m5-mod44`, this revision | 346 624 | 1 / 1 / 170 | 13 (4, 9) | 12 | 0 of 15 | 0 |
| forty-second | a | `m5-mod45`, this revision | 356 864 | 1 / 1 / 167 | 220 (205, 15) | 37 | 49 of 79 | 0 |
| forty-second | b | `m5-mod45`, this revision | 356 864 | 1 / 1 / 167 | 220 (205, 15) | 37 | 49 of 79 | 0 |
| forty-third | a | `m5-mod46`, this revision | 421 376 | 1 / 1 / 183 | 450 (400, 50) | 55 | 876 of 948 | 6 |
| forty-third | b | `m5-mod46`, this revision | 421 376 | 1 / 1 / 183 | 450 (400, 50) | 55 | 876 of 948 | 6 |
| forty-fourth | a | `m5-mod48`, this revision | 352 768 | 1 / 1 / 153 | 255 (243, 12) | 20 | 385 of 442 | 0 |
| forty-fourth | b | `m5-mod48`, this revision | 352 768 | 1 / 1 / 153 | 255 (243, 12) | 20 | 385 of 442 | 0 |

| Build | Image SHA-256 |
| --- | --- |
| first a | `4e2203f36901bb1d6d1cafef7787db1783520e981cb2884b399fff50dce131ea` |
| first b | `889da5a00b49c6b8caf951e010ed3002dcfcaabac63cbc8c8ffba0213334d2f6` |
| second a | `f7438ef63bc5bae87215a68cb688ba9093a796e6d59bf49a1ce6c3a22220069e` |
| second b | `2ba12bf391a242fe495b6dfca8ab55cd0dfc45ce5fa06131675b444e11141635` |
| third a | `ef0b1e68ea4841cd0efb625e6e905e661340240df830bd696dcaad9494ae7420` |
| third b | `bbaf007077a92e8b54ac2b75e388901dbca236e5201702920c3c2effcbcccdd3` |
| fourth a | `815559151a08167568deee109aeadc732d61aef32a801104822520fd83af364e` |
| fourth b | `c29bd6d30ac9e3a6f5ea2d866050d64faa7041bcb9dae44944eb3f7d29838141` |
| fifth a | `03a80c9492d9b79cfebfb0cb0506891eeeaa837f589a3fb779ed6825bec2bd88` |
| fifth b | `92191315ec3f04b3e61280b8d44980417ac48b6fefa8233c0d54d29e367058df` |
| sixth a | `e7153429e88206048bc91879f31a890889f918464867f94d81cd574c48058c29` |
| sixth b | `27b21814610168f2dbaa44c1f0b7d70eaf6cec2fbfd6037607def6c25d541474` |
| seventh a | `10d367d79eb2128a5450a22acbac56d6a1c8eecba8feba146dded4cf9c81724f` |
| seventh b | `afb9a322ab0e1c8bbe940aafd7bb95ef4af07d37065c7feda7b93cc1c1224b5f` |
| eighth a | `f70c147a9ac9314c8d26e1cc48f54fa58c8bfa12ea83fdf33d083db978daf03a` |
| eighth b | `79307e843023a1ee397abe3e3b16f154b12ea499e6fae06da2ca5410b2548688` |
| ninth a | `a9f7d07d57f5115698775478e18d735a75401162d30d493eeba8b9e5498aaf14` |
| ninth b | `6c2452bba2175d606f149eb6b492073c954a752b9d1871a48deed3a30b3cfd6b` |
| tenth a | `a10e901e5e5be0cb6011e948b0048d6488250fb9b318e16ee7883700366594fe` |
| tenth b | `5360df7178fa5b0c1fa8bb900c04c64123917c951e22b21e61595c67ca1a311e` |
| eleventh a | `cf52bd18ed99be0263dd133e7c165de465d8a11f45a36649433439e96bc46085` |
| eleventh b | `7c1e2dd5a7142ad5559b52caff421ec70f86c474bf62d8611bbc7e13b8d7d9d6` |
| twelfth a | `80cbb911730540a2fe11fc806466daada9f6f62735d60d5f40a1e1083dc79da8` |
| twelfth b | `ec9c6cbfd5d82a554851558fc5ccf135951a6cf378d3b407ea1e8de41d1c41e0` |
| thirteenth a | `6a3abba6a999148c4ca3fe57b2f9bd3ac8f305f5435e1f94f023b6b2d8331335` |
| thirteenth b | `ba3bce61e5fbb88545b23022f947ac8eefeb9c3cbdee41640742f392f0459ecd` |
| fourteenth a | `0e4d91e5a73ffb57e84e205eb354ba4633963b9ecaac37238fb43a9359c09caf` |
| fourteenth b | `10d87c2c1ac08e090ce7090be82a344d78dd61719ebff3f7bf874af962519780` |
| fifteenth a | `24a8495679f8657e452e4e2a4f528110c4a8f9bafef7c291df15261a61fdd30f` |
| fifteenth b | `2b9772e9df5ef691d40885a3262109222e4a7a22e7352ca01902018a2ea6899a` |
| sixteenth a | `bb5631b5769b204b05f7af1ea257927f5fa2633dce1a0bf177e28b918a105636` |
| sixteenth b | `1632fd67a3d63a8275c05f3c28a006548609a480ce4d6ff17c297ff7d6be670d` |
| seventeenth a | `b4720716008fe70c7c6cb797e0911822e406bdb1c2f54d8955c9d64c31f19840` |
| seventeenth b | `800a1a2b6017fab16c7f3b89b75770dbb98c6fe8e61b39160a7dc7f96a050fee` |
| eighteenth a | `e1096be45853b1f8c5209b428bab475cc66d25746ceb614624eae1adc25d89b2` |
| eighteenth b | `657fa57b951a4cdd25905281a1790969e2a2e3813b48497e554540632343b19a` |
| nineteenth a | `2aa406f7b8849c3de38025129d81a8380df0c07244bceef9cb7f21c1f0007d4c` |
| nineteenth b | `daed3a6f675e47f40e5476f3461f6ebfa5f2b2d1fa3101e3c09cded90dadd543` |
| twentieth a | `2e41094169e2d649acef9a9c606e3ba9a6b1cbac2f6c4ebd15c96f2be0809ad6` |
| twentieth b | `759c7ea844e69da8be31ad9ba948af94210b156a0aacf853f89185a844d6afce` |
| twenty-first a | `2e3b160e53446ee505b57925ec9c3a5910e8ae100f4b4d852eed549a30c62d09` |
| twenty-first b | `0e697e25f5f4e22405bf07fbb167bd9ea23665e36fea116f3f6e77dc2b5c1609` |
| twenty-second a | `5da302887fa9f227f053332754be0480ad49bada39809ad361ebe2ba98786033` |
| twenty-second b | `612fe0d606624fc43defce8f6e1a3bb5e6f4865766cef44a38797de73d649708` |
| twenty-third a | `1bf0ddcc31b0c148625ee3c8280174447964260d8f1a922b2b7b903a17066a80` |
| twenty-third b | `da17e7f9266cd743f5501ceaca380535cb58f1513814d3ebcb7077683d8e116b` |
| twenty-fourth a | `5424588a61e229271c70c2191705e320496a37c2b0c94055c6bdb87924a502ed` |
| twenty-fourth b | `7666782755dab9c35e020daf85a46c829af4922420b23cc095e8a033e083f6cd` |
| twenty-fifth a | `a8e900cd520d3b29b8842c61c53d5784dac97035e07a7ecf5e6a614e9e6d48f1` |
| twenty-fifth b | `ca072b26e11f84eab3916d646111286c70c712b3820d351937f9bbcf13c9c92b` |
| twenty-sixth a | `e9afc4d7b3b330307731d8b443c180c8213835776cf58424de1caa5c7453837d` |
| twenty-sixth b | `7bfb76299317af47cdd44ac325526fa9f6ee9a96b13c302e832e73bfb2591c00` |
| twenty-seventh a | `d7aa3032e6451dfc3b6af5f4b5d864b869277e1d9a48c08408b59f9f042ca632` |
| twenty-seventh b | `09804da0beed0168683688558d6f37feb5cb638acf30902a593577b5a8105ac7` |
| twenty-eighth a | `e2b368403c3b24899cfcb2a03031d7924647bb14b021aa5f1bd21a3973a558e6` |
| twenty-eighth b | `7d1aee93c544908801e773b8f96a4144edbf57c6db9dbe6f35e34c58e40c6668` |
| twenty-ninth a | `87908fd46f4ee984e4f7cf0806913897fc7ed64bc12b8e1fcfa279e55c23b8b5` |
| twenty-ninth b | `3328066789e48251299a26fec3e60eb07f96dd757e2d2422c22c06c35f44d46a` |
| thirtieth a | `3be6b1f2c213566d5f3aaeb2dae0fbf15e487170512a8fae2a9ddd8476e292eb` |
| thirtieth b | `665a26573ca856cd71d48fefa9428bb444918c9b81e2c0fd1ce1831408b464cf` |
| thirty-first a | `1293b8df4b03b4d39cd4ca85e1d8d3069e883ecfca04e1591b6401202af08b28` |
| thirty-first b | `b4213ee23f3b3a1f652d80a780d408c8946219e7986ac5f4cab4e0d6d16bcb64` |
| thirty-second a | `c8a943b01e6ecc5b649d48b1068b0f112fcfa4932dc3e56c0521690ea49a25b6` |
| thirty-second b | `8b591526703c8cbbfd8d77a6fc30a13572423c8c9ab1ede10e715a788fa18cd7` |
| thirty-third a | `99887f5149adae5e76c0058a44c81f3c6944d35e98b81a771fea8828ef358b0f` |
| thirty-third b | `6a130f9babc1634727c0419e4d0bddc6e799ef4ecbb8021960cb31d1f4a89ef3` |
| thirty-fourth a | `d69a4fb2d2f1df95ffe646280de5116747294c3d986ef89c0a45dfcbd831b32b` |
| thirty-fourth b | `a66fba1f30c8b555c3481fa59b5cc4f8983a1c7a8c48be79b9ef94f7e308600c` |
| thirty-fifth a | `509b1a98f5af40ed078d3b966e20a3e169fbb6d6f286afb455138ff6d4364192` |
| thirty-fifth b | `ab4aa6123f6cdddc76e6a025d846f6e6ad2b256bb8dd0be7052c34ab0fb5b6c5` |
| thirty-sixth a | `fdf61b3648d683595f7d137a6ff7e439b3d6e96736f51de3620faeac6c29896a` |
| thirty-sixth b | `70db4566089b33431eebf1669d12efc9dced9a73d3f634f8d0ef459548c51b90` |
| thirty-seventh a | `49ea8389e219ce7da7c5f11bd71fa81da2685bd3e5f5471d86a0db08412aaa58` |
| thirty-seventh b | `8093ef6af3f504137008b71a70f2fe6da797f32467f93e6a6d1c14852fc53522` |
| thirty-eighth a | `c9dc681c09662af986a1a6d0bf1f4cb98838d3f973d7f76ff02430017f669e6d` |
| thirty-eighth b | `cfdbcbb8f947d6fadd93071e6fca564239c0756b51aba94aae7a54d9b18ed8ae` |
| thirty-ninth a | `bd49f5711d5c1c9f864d162b601cbf505790d3608aba500a57e3c01896a4c1b0` |
| thirty-ninth b | `7f41f58b66466f3402e322d755c097da3dc55bca3b577e5343233ee8a70d0758` |
| fortieth a | `4523fe7aebd33279c05b5a90d0cdaa16431ecdf39d9cc63eaa7c38cafec6e501` |
| fortieth b | `684e937ed064f304267740df9618067f66bdc17eb57cbe1237353141669373bb` |
| forty-first a | `f4b1d09cc60e8a9ec4494f1324fec13e22f92eba2273419a3784271739853e9f` |
| forty-first b | `4cd961eea2e6e62ce5ffd084e3d8a19ff43ef9a4c8c4041db764378126c44fbd` |
| forty-second a | `6976aed3c3c6bcad68a71d30b080fa4db2491fb6954efa91a6f8d79ffba19d3b` |
| forty-second b | `e7107e5c3ed59201dea7aabff21a8fe1115d2ac0c42fd4df018eb71251d0ae5f` |
| forty-third a | `a20f6046607d3ae142f55698dbc758e871c84ff439bb110060380fb92dea8dcf` |
| forty-third b | `01f2f64faa5da8f1fbd8ad29664ab5a35e2660341329270a9b0923342402ad47` |
| forty-fourth a | `860b53ff7269b78ec3db8ad6c42f71cbad86d9442a1a2618029576ae3dfa889b` |
| forty-fourth b | `bc9501f23ae8fbc5b35dec3b5e56561b66c96ff468139efe2a3f21070e398ec6` |

**Most integrated artifact: none.** No host links two candidate units of
the game's own beyond the fourth's header members, so there is nothing to
rank. **Missing prerequisite for an application check:** a candidate whose
entry function is the program's own — an integrated host or a standalone
application. The program's own entry point belongs to units that are not
reconstructed.

**Placeholders (RT2).** The hosts differ in how they were made: the first
two were written by hand and define marked stand-ins for the functions of
other units; the third, fourth and fifth are generated from the declarations
and define an empty or constant-returning body for every declared member that the
unit itself does not define; the sixth and seventh are by hand and need no stand-in; the eighth is by hand and defines ten stand-ins (two empty, eight constant-returning) for the CD-audio helper functions of another unit; the ninth is by hand and defines four stand-ins (two empty, two constant-returning) for its base dialog class; the tenth is by hand and needs no stand-in; the eleventh is by hand and defines two stand-ins (both empty) for its dialog class; the twelfth is by hand and defines one stand-in (empty) for its dialog destructor (from the neighbouring logging unit); the thirteenth is by hand and defines five host functions besides the entry: three stand-ins (two empty, one constant-returning) and two methods with a body (`Open` returning false); the fourteenth is by hand and needs no stand-in; the fifteenth is by hand and defines six stand-ins for the base root class virtuals (four empty, two constant-returning) and one function with a body; the sixteenth is by hand and defines 28 host functions besides the entry: 18 stand-ins (12 empty, 6 constant-returning) and 10 with a body; the seventeenth is by hand and needs no stand-in; the eighteenth's host is generated from its declarations and holds 158 stand-ins (123 empty, 35 constant-returning) and 10 functions with a body; the nineteenth's host is generated from its declarations and holds 309 stand-ins (234 empty, 75 constant-returning) and 23 functions with a body; the twentieth's host is generated from its declarations and holds 171 stand-ins (131 empty, 40 constant-returning) and 10 functions with a body; the twenty-first is by hand, holds one host function with a body (the pixel-address method) and no stand-in; the twenty-second is by hand and needs no stand-in; the twenty-third is by hand and defines 23 host functions besides the entry: 18 stand-ins (11 empty, 7 constant-returning) and five with a body; the twenty-fourth is by hand and defines 69 host functions besides the entry: 45 stand-ins (35 empty, 10 constant-returning) and 24 with a body; the twenty-fifth is by hand and defines six host functions besides the entry: one stand-in (empty) and five with a body; the twenty-sixth is by hand and defines 70 host functions besides the entry: 68 stand-ins (58 empty, 10 constant-returning) and two with a body; the twenty-seventh is by hand and defines 245 host functions besides the entry: 231 stand-ins (184 empty, 47 constant-returning) and 14 with a body; the twenty-eighth is by hand and defines 196 host functions besides the entry: 181 stand-ins (138 empty, 43 constant-returning) and 15 with a body; the twenty-ninth is by hand and defines six host functions besides the entry: five stand-ins (all empty) and one with a body; the thirtieth is by hand and defines 13 host functions besides the entry: 10 stand-ins (7 empty, 3 constant-returning) and three with a body; the thirty-first's host is generated from its declarations and holds 163 stand-ins (117 empty, 46 constant-returning) and eight functions with a body (its own entry has a constant-returning body); the thirty-second is by hand and defines one host function besides the entry: one empty stand-in (its own entry has a constant-returning body); the thirty-third is by hand and defines eight host functions besides the entry: six stand-ins (three empty, three constant-returning) and two with a body; the thirty-fourth is by hand and needs no stand-in; the thirty-fifth's host is generated from its declarations and holds 213 stand-ins (165 empty, 48 constant-returning) and 12 functions with a body; the thirty-sixth is by hand and defines one host function besides the entry: one empty stand-in and none with a body; the thirty-seventh's host is generated from its declarations and holds 178 stand-ins (131 empty, 47 constant-returning) and 12 functions with a body; the thirty-eighth is by hand and defines 12 host functions besides the entry: 10 stand-ins (3 empty, 7 constant-returning) and two with a body; the thirty-ninth is by hand and defines 333 host functions besides the entry: 312 stand-ins and 21 with a body (its host has 234 empty and 79 constant-returning bodies, the latter including the entry's own body); the fortieth is by hand and defines 292 host functions besides the entry: 286 stand-ins (276 empty, 10 constant-returning) and six with a body; the forty-first is by hand and defines 13 host functions besides the entry: four stand-ins and nine with a body; the forty-second is by hand and defines 220 host functions besides the entry: 205 stand-ins (179 empty, 26 constant-returning) and 15 with a body; the forty-third is by hand and defines 450 host functions besides the entry: 400 stand-ins (337 empty, 63 constant-returning) and 50 with a body; the forty-fourth is by hand and defines 255 host functions besides the entry: 243 stand-ins (199 empty, 44 constant-returning) and 12 with a body.

| Module | Host written | Stand-ins in the host: empty / constant-returning | Host functions with a body | Empty inline bodies in the declarations | Candidate's own empty or constant members (compared) |
| --- | --- | --- | --- | --- | --- |
| first | by hand | 7: 4 / 3 | 2 | 1 (another unit's class, not compared) | 3 |
| second | by hand on the second site | 8: 6 / 2 (seven stand-ins and one inline member of another unit, defined in the host to keep the candidate's object clean) | 0 | 1 (not compared) | 1 |
| third | generated from the declarations | 122: 96 / 26 | 7 | 15 (2 compared members; 13 of other units' classes) | 4: 3 empty, 1 constant |
| fourth | generated from the declarations | 94: 64 / 30 | 3 | 16 (small value-type constructors and forwarders; none a compared member) | 28: 22 empty, 6 constant, plus 5 in the header unit (4, 1), all compared |
| fifth | generated from the declarations | 305: 231 / 74 | 20 | 17 (none a compared member) | 1 empty, compared |
| sixth | by hand | 0: 0 / 0 | 0 | none | 0 |
| seventh | by hand | 0: 0 / 0 | 0 | 1 (a small value-type constructor; not compared) | 0 |
| eighth | by hand | 10: 2 / 8 | 0 | none | 0 |
| ninth | by hand | 4: 2 / 2 | 0 | 2 (empty constructors; not compared) | 2 empty, compared |
| tenth | by hand | 0: 0 / 0 | 0 | 1 (a value-type constructor; not compared) | 0 |
| eleventh | by hand | 2: 2 / 0 | 0 | none | 0 |
| twelfth | by hand | 1: 1 / 0 | 0 | none | 2 empty, compared |
| thirteenth | by hand | 3: 2 / 1 | 2 | 1 (a value-type constructor; not compared) | 2 empty, compared |
| fourteenth | by hand | 0: 0 / 0 | 0 | none | 1 empty, compared |
| fifteenth | by hand | 6: 4 / 2 | 1 | 3 (the base root class's inline constructor, copy constructor and destructor; not compared) | 4 empty, compared |
| sixteenth | by hand | 18: 12 / 6 | 10 | 2 (inline constructors of value-type fields; not compared) | 6: 1 empty, 5 constant, compared |
| seventeenth | by hand | 0: 0 / 0 | 0 | none | 0 |
| eighteenth | generated from the declarations | 158: 123 / 35 | 10 | 16 (inline bodies of the base classes; none a compared member) | 1 empty, compared |
| nineteenth | generated from the declarations | 309: 234 / 75 | 23 | 16 (inline bodies of the base classes; none a compared member) | 3 empty, compared |
| twentieth | generated from the declarations | 171: 131 / 40 | 10 | 19 (inline bodies of the base classes; none a compared member) | 4 empty, compared |
| twenty-first | by hand | 0: 0 / 0 | 1 | 1 (a value-type constructor; not compared) | 0 |
| twenty-second | by hand | 0: 0 / 0 | 0 | none | 1 empty, compared |
| twenty-third | by hand | 18: 11 / 7 | 5 | 3 (inline bodies of the base classes; none a compared member) | 1 empty, compared |
| twenty-fourth | by hand | 45: 35 / 10 | 24 | 6 (inline bodies of the base classes; none a compared member) | 3 empty, compared |
| twenty-fifth | by hand | 1: 1 / 0 | 5 | 2 (inline bodies of the base classes; none a compared member) | 0 |
| twenty-sixth | by hand | 68: 58 / 10 | 2 | 4 (inline bodies of the base classes; none a compared member) | 8 empty, compared |
| twenty-seventh | by hand | 231: 184 / 47 | 14 | 34 (inline bodies of the base classes; none a compared member) | 0 |
| twenty-eighth | by hand | 181: 138 / 43 | 15 | 22 (inline bodies of the base classes; none a compared member) | 1 empty, compared |
| twenty-ninth | by hand | 5: 5 / 0 | 1 | 4 (inline bodies of the base classes; none a compared member) | 2 constant, compared |
| thirtieth | by hand | 10: 7 / 3 | 3 | 8 (inline bodies of the base classes; none a compared member) | 0 |
| thirty-first | generated from the declarations | 163: 117 / 46 | 8 | 17 (inline bodies of the base classes; none a compared member) | 1 empty, compared |
| thirty-second | by hand | 1: 1 / 0 | 0 | none | 1 empty, compared |
| thirty-third | by hand | 6: 3 / 3 | 2 | 1 (inline bodies of the base classes; none a compared member) | 0 |
| thirty-fourth | by hand | 0: 0 / 0 | 0 | 1 (an inline body of a helper; none a compared member) | 0 |
| thirty-fifth | generated from the declarations | 213: 165 / 48 | 12 | 16 (inline bodies of the base classes; none a compared member) | 2 empty, compared |
| thirty-sixth | by hand | 1: 1 / 0 | 0 | none | 17 empty, compared |
| thirty-seventh | generated from the declarations | 178: 131 / 47 | 12 | 16 (inline bodies of the base classes; none a compared member) | 0 |
| thirty-eighth | by hand | 10: 3 / 7 | 2 | 1 (an inline constructor of the base class; not a compared member) | 8 empty, compared |
| thirty-ninth | by hand | 312: 234 / 78 | 21 | 16 (inline bodies of the base classes; none a compared member) | 1 empty, compared |
| fortieth | by hand | 286: 276 / 10 | 6 | 11 (inline bodies of the base classes; none a compared member) | 17 empty, 9 constant, compared |
| forty-first | by hand | 4: 4 / 0 | 9 | 5 (inline bodies of the base classes; none a compared member) | 3 empty, compared |
| forty-second | by hand | 205: 179 / 26 | 15 | 9 (inline bodies of the base classes; none a compared member) | 6 empty, 2 constant, compared |
| forty-third | by hand | 400: 337 / 63 | 50 | 32 (inline bodies of the base classes; none a compared member) | 2 empty, compared |
| forty-fourth | by hand | 243: 199 / 44 | 12 | 5 (empty bodies; none a compared member) | 0 in the candidate; 3 in the declarations, 7 in the host |

**A correction.** Earlier text said the third host holds 114 empty bodies and
27 constant-returning ones. That was the audit's total over the host, the
declarations and the candidate together; the host itself holds 96 and 26, the
declarations 15 empty inline bodies, the candidate 3 empty and 1
constant-returning verified member. The input audit of that module is
unchanged; only its attribution was wrong.

**Reachability: unknown at run time**, because no host was run. What the kept
objects and maps establish without running them: the candidate's code refers
to 2, 0, 10, 30, 13, 0, 0, 10, 2, 0, 2, 1, 4, 0, 0, 17, 0, 15, 8, 16, 1, 0, 12, 10, 6, 9, 15, 27, 2, 6, 11, 1, 8, 0, 30, 1, 44, 10, 9, 29, 12, 37 and 55 stand-ins (relocation targets that the host defines);
12 of 38, 6 of 17, 224 of 290, 112 of 1 766, 7 of 68, 0 of 0, 0 of 0, 0 of 0, 3 of 56, 0 of 0, 0 of 0, 0 of 108, 0 of 0, 0 of 0, 11 of 25, 0 of 0, 0 of 0, 224 of 238, 37 of 61, 226 of 245, 0 of 0, 0 of 15, 31 of 89, 46 of 56, 0 of 0, 46 of 90, 383 of 427, 334 of 360, 0 of 0, 12 of 25, 109 of 116, 0 of 0, 0 of 48, 0 of 0, 144 of 185, 0 of 696, 655 of 708, 27 of 724, 899 of 962, 844 of 920, 0 of 15, 49 of 79 and 876 of 948 vtable slots of
the candidates' classes hold a stand-in (the seventh, eighth, tenth and eleventh have no vtable in the candidate object; the eighth refers to all ten stand-ins; the ninth's three are the inherited dialog virtuals; the twelfth's 108 candidate vtable slots, its dialog class and the CListBox member, hold none; the thirteenth, fourteenth, sixteenth and seventeenth emit no vtable; the fifteenth's two serializable classes have 11 of 25 candidate slots holding root-class stand-ins; the eighteenth's two 119-slot vtables hold 224 stand-ins; the nineteenth's three class vtables hold 37 of 61 stand-ins; the twentieth's two window vtables hold 226 of 245 stand-ins; the twenty-second's 15 candidate vtable slots hold none; the twenty-third's six class vtables hold 31 of 89 stand-ins; the twenty-fourth's 56 candidate vtable slots hold 46 stand-ins; the twenty-fifth has no vtable; the twenty-sixth's candidate vtable slots hold 46 of 90 stand-ins; the twenty-seventh emits eight class vtables whose slots hold 383 of 427 stand-ins; the twenty-eighth's three class vtables hold 334 of 360 stand-ins; the twenty-ninth has no vtable; the thirtieth's candidate vtables hold 12 of 25 stand-ins; the thirty-first's 116-slot vtable holds 109 stand-ins; the thirty-second has no vtable; the thirty-third's 48-slot vtable holds no stand-in; the thirty-fourth has no vtable; the thirty-fifth's three class vtables hold 144 of 185 stand-ins; the thirty-sixth's 696 candidate vtable slots hold none; the thirty-seventh's six class vtables hold 655 of 708 stand-ins, 652 of the 705 slots of the six entry-function-created classes; the thirty-eighth's ten class vtables hold 27 of 724 stand-ins; the thirty-ninth's candidate vtables hold 899 of 962 stand-ins; the fortieth's five class vtables hold 844 of 920 stand-ins, 844 of the 915 slots of the five entry-function-created classes; the forty-first's two candidate `CMap` vtables hold none of 15 slots; the forty-second's candidate vtables hold 49 of 79 stand-ins; the forty-third's candidate vtables hold 876 of 948 stand-ins; the forty-fourth's candidate vtables hold 385 of 442 stand-ins), the generated hosts filling every inherited virtual
of the classes they declare; the twelfth's, sixteenth's and twenty-eighth's entry functions each call one stand-in directly and the forty-third's entry function calls six stand-ins directly, while no other entry function calls one directly —
its calls to inherited members go through the vtables of the objects it
creates, which of those slots it invokes was not resolved. The tested
behaviors are those of the entry functions: constructing a few objects,
calling a handful of members, freeing them. They exercise the hosts' own
paths, not the application's.

| Question | Evidence | Assessment |
| --- | --- | --- |
| Is there a single candidate? | [RT1](#runtime-readiness): eighty-six module hosts, each built to exercise one unit | Integrated host unverified; no standalone candidate identified |
| Which placeholders remain? | [RT2](#runtime-readiness): counts per host and candidate above | Host inventory complete; run-time reach unknown |
| Does the application start and accept window input? | No candidate; no build-specific observation | Both unverified; blocked on a candidate (RT1) |
| Can a user interact with a menu or complete a gameplay action? | No recorded scenario with an expected and observed result | Both unverified; blocked on a candidate (RT1) |
| Does the application exit cleanly? | No recorded shutdown result | Unverified; blocked on a candidate (RT1) |
| Has another person reproduced any behavior? | No independent runtime record | Unverified |

**Next check** — RT3 stays blocked until a candidate is identified. Running a
module host would record the host's behavior only. The evidence supports
neither a playability estimate nor a runtime completion percentage. See the
[assessment rules](PLAN.md#runtime-readiness).

## Toolchain (obtained 2026-12-26, after the M1 measurements)

The owner supplied disc images: Visual C++ 5.0 Professional (the base product) and a
Microsoft Select disc carrying Visual Studio 97 Service Pack 3. They were verified
against digests published by two other decompilation projects and against the
archive's checksum list before use; every compiler and linker file matched
([BUILD.md](BUILD.md#reference-toolchain)). The tools run under Wine from a plain
folder; no installer was run. All of it stays outside the repository.

| Component | Version | Role |
| --- | --- | --- |
| `LINK.EXE` | 5.10.7303 | the linker version recorded in the game's PE header |
| `C2.EXE` | 11.00.7303 | code generator |
| `C1XX.DLL` / `C1.DLL` | 11.00.7303 / 11.00.7113 | C++ / C front ends |
| `CL.EXE` | 11.00.7022 | driver (unchanged by SP3) |
| MFC, CRT libraries | RTM and SP3 sets both kept | the game's library set is not yet established |

## First verified functions (M3, M4)

**Candidates (F1, U1).** One class module with two small classes and 23 function symbols in
the map (10 and 13); 22 are placed by the strict alignment at one shift. The unit has no
static data symbols. Five leaf members were attempted first; each is a public `__thiscall`
function whose body only moves a value between the stack and the object:

| Function (behavior) | Target address | Code bytes | Result |
| --- | --- | --- | --- |
| stores an `unsigned long` argument at object offset 4 | `0x49b130` | 10 | exact |
| stores a pointer argument at offset 8 (`virtual`) | `0x49b150` | 10 | exact |
| returns the `char` at offset 0xC (`virtual`) | `0x49b170` | 4 | exact |
| stores a `char` argument at offset 0xC (`virtual`) | `0x49b190` | 10 | exact |
| empty `virtual` method taking a constant reference | `0x49b1b0` | 3 | exact |

Boundary evidence for each: it is a target of the incremental-link table and an
analyzer-defined entry, `INT3` padding precedes it, the body ends with a return, and `NOP`
padding follows. Their decorated map names fix the signatures, and the builds produce the
same decorated names.

**With the original toolchain (F2, F3, U3).** Re-implemented from the observed behavior
(private source under `.local/m3/src/`), compiled with VC 5.0 SP3 (`/O2 /MT /GX /W3`) and
linked with LINK 5.10.7303 under Wine. Two clean builds from scratch: all five functions
exact in both; the two host executables differ in a single byte, the link timestamp.

- Linked without `/INCREMENTAL`, the five functions are exact and each is followed by the
  same six `NOP` padding bytes as in the game.
- Linked with `/INCREMENTAL:YES`, the image gains a jump table of `jmp rel32` stubs at the
  start of `.text`, and each function sits in a 32-byte slot: code, `NOP` padding to 16
  bytes, then `INT3` fill — the game's exact layout. **The five complete slots are
  byte-identical: a contiguous 160-byte region of the target reproduced from source.**
- `check_function.py --object` compares a function straight from the compiler's object file,
  masking exactly the positions the object's own relocation table marks as link-dependent.
  The constructor is identical in all 23 bytes outside its vtable address, which shows the
  original assigned its members in the constructor body rather than in an initializer list.
  This comparison is a diagnostic and never exact credit.

**Earlier result with a modern compiler.** MSVC 2026 reproduced the same five code bodies,
but padded with `INT3` instead of `NOP` and produced no jump table or slot gaps. That
difference is what identified the padding as toolchain behaviour and is now resolved.

## First complete module (M4)

The module is one translation unit of the game's user-interface framework with two classes
(23 map symbols: 21 functions and two aliases) plus eight file-scope objects whose
initializers the compiler generates. Everything the unit puts into the image is now
re-implemented and compared; the source, class names and member names stay private.

**Hierarchy, from the image itself.** Each class carries a runtime-class record that names
the class, gives its size and points to its base's record. Following them shows that both
classes derive from the game's root class, which derives from MFC's `CObject`. The root
class adds five virtual functions and overrides one; 1 618 vtables in the image share those
slots. The two module vtables have 14 and 19 slots. The constructors assign the base-class
members in the body, the deleting destructors call the destructors through the jump table,
and one helper is inlined at each of its three uses (the object has no copy of it).

**Compiled against the MFC of the reference toolchain.** The module's code calls into MFC
(`DECLARE_DYNCREATE`, a non-virtual window method that ends a modal loop, one that enables a
window), so the candidate is compiled against the MFC headers that ship with the toolchain.
They are the right version: a compiled `CDialog` vtable has the same 56 slots as the game's
and `CRuntimeClass` the same six fields.

**What a unit contains, read from the image.** The compiler emits the initializers of a
unit's global objects ahead of every other function, and the linker lists none of them. The
eight short functions directly before the module's first function are such initializers:
two 8-byte and two 16-byte objects zeroed member by member, one 4-byte object, two periods
of one sixty-fourth of a second and a `short` computed from one of them. Their constants sit
in the unit's read-only data right after the class records. The January map leaves the same
496 bytes between the preceding unit's last listed function and this unit's first, which
fits the same initializers in that build; its image is not available to confirm it. By the
same rule, the 16-byte function directly after the module's last function is the next
unit's first initializer.

**Compiler options.** `/O2` alone does not reproduce the module. The option that matters is
inlining of functions *not* marked `inline` (`/Ob2`, also part of `/Ox`): both constructors
exist as standalone functions in the object although every use in the unit is inlined, and
with the `/Ob1` that `/O2` implies the compiler emits no standalone constructor at all. With
`/O2 /Ob2` all 29 functions come out identical outside their relocation sites.

**Results.**

| Comparison | Result |
| --- | --- |
| Object file, outside the relocation sites (diagnostic) | 29 of 29 functions, 1 048 of 1 048 compared bytes; 43 relocation sites of 172 bytes |
| Linked with `/INCREMENTAL:YES`, two clean builds | 10 of 29 functions byte-identical; 768 contiguous bytes in two blocks of 160 and 608 bytes |
| Function set and order in the object | the same 29 functions in the same order as the target (21 listed symbols and 8 initializers) |
| Distances between consecutive functions | equal for all but two, where the test link places MFC inline functions that came from other objects in the real build |
| Data: two runtime-class records | present, 0x18 apart, exact in size, schema and terminator fields (24 of 24 compared bytes); pointers link-dependent |
| Data: three floating-point constants after the records | byte-identical (24 bytes), in the same order: the period, 576 and −1 |
| Data: eight zero bytes before the first vtable | byte-identical |
| Data: two vtables | present, 0x48 apart as in the target, 14 and 19 slots in the target's order; every entry a link-dependent address |
| Data: two name literals | byte-identical (26 bytes) |

**What is determined and what is not.** The bytes fix behaviour, member offsets, argument
types and calling conventions. They do not uniquely fix the source text: four spellings of
one small member compile to the same bytes, and one branch in it survives only as a dead
test. The eight file-scope objects are known by size and initializer only; their types are
modelled by shape. Four functions reached from the module are known only by shape; their
names are placeholders in the private source. The target carries eight more zero bytes
between the constants and the first vtable than the rebuild does: an unidentified
zero-valued object or linker padding. The objects' own storage is zero-initialized and
not on disk; it is tracked separately.

**Earlier correction.** An earlier note called the map's two destructor placements "stale".
That was wrong: the 7-byte functions *are* the two destructors. Their bodies are empty, the
base-class destructors are empty and inline, so each compiles to a single store of the root
base class's vtable. They reproduce like the other members.

**What does not match yet.**

- Nineteen functions contain addresses the linker fills in (vtable addresses, call targets,
  global variables, class records). They can only match inside a link that places those at
  the game's addresses.
- The order of functions inside the image and the contents of the jump table depend on
  the link history of the original build.

**Reproducible local check.**

```sh
python3 tools/module_evidence.py --target "<pinned executable>" --members <private members.json> \
    --object <module.obj> --build <incremental host.exe> --map <host.map> --pad 16 \
    --out <private report.json> --summary <public summary.json>
```

The summary holds counts, byte totals and an identity block of three digests (of the
module's scope, of the object file and of the linked image), by which `tools/build_report.py`
counts distinct modules and distinct builds. After any change to a shared declaration, a
compiler option or a link input, the module is rebuilt twice and compared again; the ledger
diff between revisions lists any exact byte that lost coverage.

## Second complete module (M5)

The second complete unit is a small one of the same framework: one class, eight functions,
five file-scope objects and four data objects. It was reconstructed on the second site and
verified here before it counted (see [the build report](#build-report-m5-c3)).

**What the unit contains, read from the image.** The class derives from the framework's
event base class, which derives from the root class. Its runtime-class record gives 24
bytes and its vtable has 12 slots: the root class's ten, of which it overrides the one that
frees an object, and two of its own, one of which is defined in another unit of the real
build and therefore not part of this module. The eight functions are a factory that
allocates and constructs, the runtime-class getter, a default constructor, a scalar deleting
destructor and a destructor, an initialiser of five arguments that stores its identifier and
its handler in four members and takes the application object as the handler when none is
given, the freeing method, and a one-line method that forwards to its handler. The five
initializers ahead of them are those of the first five file-scope objects the first module
has (two 8-byte and two 16-byte objects zeroed member by member, and one 4-byte object); this
unit has no periods and no `short`, hence no floating-point constants in its data. Its four
data objects are the class record, eight zero bytes of linker origin, the vtable and the
class-name string.

**Results.**

| Comparison | Result |
| --- | --- |
| Object file, outside the relocation sites (diagnostic) | 13 of 13 functions, 198 of 198 compared bytes; 21 relocation sites of 84 bytes |
| Linked with `/INCREMENTAL:YES`, two clean builds on each site | 2 of 13 functions byte-identical: 31 bytes of code, 64 contiguous bytes with their padding and the filler between them |
| Data | 9 bytes byte-identical of authored origin (the class-name string) and 8 zero bytes of linker origin; the class record exact in its plain fields (12 of 12 compared bytes); the vtable present with 12 slots, every entry a link-dependent address |
| Between the sites | objects differ only by the embedded source path; the linked images differ in 1 byte of 323 072, the timestamp |

## Third complete module (M5)

The third complete unit is the one that holds the root of the framework's own class
hierarchy, a text view and three small classes: 46 named functions and nine initializers (55
functions, 1 846 bytes), 13 data objects and four places where the linker put zero bytes.
It was reconstructed here; like every module it counts only through two clean linked builds
that agree.

**What the unit contains, read from the image.**

- *The root class* of the framework (4 bytes, ten virtual slots: the five of MFC's `CObject`
  and six of its own, one of them overriding `Serialize`). It is the first class whose
  runtime-class record is writable: it carries schema number 1, and the unit also holds the
  class-registration object and the extraction operator that MFC's `IMPLEMENT_SERIAL`
  generates. Its factory allocates four bytes and sets the vtable pointer. Its `Serialize`
  builds two local objects, an eight-byte file object constructed in place and a 116-byte
  stream object constructed by two functions of another unit, and dispatches to the storing
  or the loading virtual method according to the archive's mode. Two virtual methods taking a
  stream pointer are empty. A free function returns a reference to a global pointer.
- *The text view* (156 bytes) derives from a chain of three classes of another unit (100, 136
  and 152 bytes; 105, 114 and 119 virtual slots) and adds no slot. Besides its factory, which
  allocates the object and calls the base constructor, and the runtime-class getter, it has
  seven methods, none virtual: an initialiser of eleven arguments that forwards seven of them
  to the base initialiser and stores a 16-byte rectangle, a 10-byte style structure and a
  `short` in three members of its base classes; a `const` method that measures the height of
  the text with a device context (205 bytes, the unit's largest function); a one-line method
  that makes a copy of a string in its own parameter slot and forwards to the base class;
  two forwarders and an empty method.
- *Two document classes* (4 bytes each): factories, deleting destructors, destructors,
  runtime-class getters, and two empty virtual methods of the first.
- *A decorator* (12 bytes) with seven inline methods that report a place in a header of the
  framework, and *a view class* (100 bytes) whose constructor and whose drawing method do
  the same; its 105-slot vtable differs from that of its base class in one slot.
- *A free function* (109 bytes) that takes a file name and a line number, reads neither, and
  reports an error: it saves an error code, asks for the system text of error 0 and restores
  the code.
- The nine initializers: those of the eight file-scope objects the first module has (two
  8-byte, two 16-byte and one 4-byte object, two periods and a `short`), the same code at
  other addresses, and that of the class-registration object, which the run-time's
  initializer table lists.

**Results.**

| Comparison | Result |
| --- | --- |
| Object file, outside the relocation sites (diagnostic) | 55 of 55 functions, 1 266 of 1 266 compared bytes; 145 relocation sites of 580 bytes |
| Linked with `/INCREMENTAL:YES`, two clean builds | 7 of 55 functions byte-identical: 41 bytes of code, 224 contiguous bytes in three blocks of 64, 112 and 48 with their padding and the filler between them |
| Data | 55 bytes byte-identical of authored origin: three floating-point constants, the name of the root class and the file-name literal of the framework's header (24, 8 and 23 bytes). 52 zero bytes of linker origin before three of the four vtables (16, 16 and 20); before the unit's first vtable the image has 32 and the rebuild 24. Six class records exact in their plain fields (12 of 12 compared bytes each), one of them writable. Four vtables of 12, 12, 17 and 105 slots, every entry a link-dependent address |
| Vtables, a structural check | of the 146 slots, 104 are named on both sides, by the map, the library match and the candidate, and agree; nothing names a function at its place for the other 42 (eight carry a name that another unit's placement suggests; it is kept as a hint) |
| Between the builds | the objects differ in one byte, the time stamp; the linked images differ in 1 byte of 352 256, the timestamp |
| Build inputs | `tools/input_audit.py`, three source files of 1 028 lines: no byte array, no string in hex escapes, no inline assembly and no numeric table. Three string literals also occur in the reference, each for a stated reason: the file name of the framework's header, written out because the compiler cannot produce another file's `__FILE__` (it is a compared data member, 23 bytes), and the names of two base classes in the run-time records of the generated host, which are not compared. The host is generated from the declarations and holds 122 stand-ins (96 empty, 26 constant-returning) besides 7 functions with a body, none compared; the declarations hold 15 empty inline bodies, 2 of them compared members and 13 of other units' classes; the candidate itself holds 4 (3 empty, 1 constant-returning), all compared ([reconciliation](#runtime-readiness)) |

**What the unit taught about the compiler** ([BUILD.md](BUILD.md#reference-toolchain)): an
implicitly declared destructor is emitted as a jump to the base destructor without storing a
vtable pointer; a new virtual function takes the slot where its name is first declared in the
class, and overloads of one virtual name take their slots in reverse declaration order; the
optimizer puts a local object into the slot of a parameter that is no longer used; and a
function defined later in the unit is inlined into its callers under `/Ob2`. None of this was
assumed: each was first seen in the image, then reproduced by the compiler from source.

## Fourth module (M5, in progress)

The next unit is the framework's user-interface core: at its first census 326 listed
functions with 26 854 bytes of bodies, and 64 data objects by the map (16 run-time
records, 20 vtables, 18 strings); the whole-unit block at the end of this section
accounts the final population against one snapshot. It is about five times the third
module and was reconstructed class by class; it is now compared in two clean linked
builds that agree, so its exact bytes count in the measures above while the module itself
stays open (differences tracked by shape).

**First chunks (2026-12-27).** 113 functions reproduce in the object file outside their
relocation sites: the event-handler class (39 functions and the unit's first two
initializers), the view class (47 of its functions so far: constructor, copy
constructor, assignment, destructor, factory, clone, initialiser, the removal and
reordering functions, the window getters, the state functions, the locate, resize,
invalidate, validate, redraw, update and focus functions, the drawing entry points,
the draw handler and its contents function, the eight coordinate conversions and the
cursor query), the unit's list of views (7: find, two removal functions and the
destructor copies), the subview iterator (7: three constructors, the current, first
and next functions and the more test), the event class, the mouse tracker, an edit
control that passes keys on and a global switch. That is 5 420 of 5 420 compared bytes
over 181 relocation sites, in functions spanning 6 144 target bytes; 56 of the 113
hold no address and are byte-exact in the object. Twelve more members that the
original header defines inline are compared with the standalone copies other units
hold (all twelve reproduce); the unit itself calls most of them through the vtable,
so they are kept out of the unit's inline expansion by a second translation unit.
This is the diagnostic of `check_function.py --object`, not exact credit: the
functions are not in the ledger and in none of the measures above. Their code is the
private candidate; the unit's own file name enters it through `__FILE__`, so the
candidate is compiled under the original's drive letter and folder. Five of the
functions entered so far differ (in 8, 11, 11, 11 and 8 bytes): four of them share an
iteration over a view's subviews whose expanded shape keeps a result register and a
copy, the one open compiler question; the fifth copies a rectangle before offsetting
it and the image interleaves the copy with the call's argument pushes.

**What the chunks established about the compiler**
([BUILD.md](BUILD.md#reference-toolchain)): where the vtable pointer store is scheduled
and kept (initializer list against assignments in the body), the calling conventions of
the original's copy constructors and assignment operators, the block order that nested
conditions produce, the copy shape of a converting value type, the list loop idiom of the
library and the form of `delete this`; that a function defined before its caller is
inlined by the front end only when it is declared inline; and, from a compile with the
original release's back end, that the game's back end is the service pack's: the release
back end reproduces six fewer functions of this unit than the service pack's and fixes
none. The later chunks added three more: an explicit null test before a call to an inline
getter keeps the getter's conditional unmerged where the compiler would otherwise fold
it; a virtual inline member that the image only calls through the vtable must be kept out
of the unit's expansion; and the game's point type converts to a plain size as well as to the
library's point, which the compiler of the time cannot choose between in a
copy-initialisation, so such conversions are written as two-argument constructions
while function arguments resolve on their own. The drawing functions added: the game's
rectangle type derives from the library's, is constructed through the API copy and
assigned through the library's own copy-assignment; the point operators run vertical
first; a nested `if` and `while` over a list give two separate null tests where a
conditional expression gives one; and a local object is released explicitly before its
scope ends. The copy and iteration functions added three more: the unit's list of views
derives from the library's list, so that constructing it runs the library constructor's
body before the derived class's vtable pointer store; the front end expands nothing and
the back end does all of it in rounds with a budget per caller, so that a helper
defined later in the file is expanded first and its own inline calls afterwards, which
keeps a helper's return value in the return register and leaves nested library calls as
real calls in a large caller; and an iterator over a view's subviews whose first
function calls its next function. Two shared-source shapes were identified from the
image: one line number reported by two removal functions, which a single inline helper
reproduces exactly at both sites, and the subview iteration, which the back end kept
in memory in a function with many live values and in registers in a small one; the
exact source shape of its result-register copy has not been found yet.

**Later chunks (2026-12-27, evening).** 178 functions of the unit reproduce in the object
file outside their relocation sites, in functions spanning 10 321 target bytes; 74 of them
hold no address and are byte-exact. New since the first chunks: the rest of the view class
(26: the cursor query and its region, the hot text, the frame change, the two mouse
handlers, the containment test, the three erase functions, open, close, the recursive
window assignment, the part code and four empty overrides), the scroller (5), a view that
stands in for one created on demand by a view server (6), and the window class (36 of its
41): the modal-window stack (a list of windows with its two helpers and a static push
function), the list of all windows as a static member, the constructor, the factory, the
destructor, the dialog-behaviour accessors, the modality functions with their modal loop,
the event handlers, the window target, open, coordinate update, close, centre, the four
empty user operations, free and the floating-window test. Eight dynamic initializers of the
unit reproduce as well (two point constants and the two lists with their destructor
wrappers). Sixteen entries differ and four are not emitted yet: twelve by the iteration
shape above (now also the window's close, its mouse handlers and the open and close of the
view); two because the image keeps the library list's `RemoveAll` a real call inside an
expanded removal where the candidate expands it; the window's open, where the image keeps
the recursive window assignment and one iterator call real and the candidate expands them;
and two file-scope helpers whose non-inlining caller is not written yet.

The later chunks added these compiler facts ([BUILD.md](BUILD.md#reference-toolchain)):
the class-key a type is first declared with decides its decorated name for the rest of the
unit (`class` against `struct`, warning C4099), and the map's names show the game's point
type is a class; a constructor that assigns its scalar members in its body keeps immediate
stores where a member-initializer list makes the compiler hold a constant in a callee-saved
register; a static data member receives a guarded destructor wrapper and an unreferenced
guard-check stub where a plain global receives a plain wrapper; the service pack's library
list already frees its node blocks when it empties, so the removal code that looked custom
is the stock template; two calls in an `if`/`else` that differ only in one immediate merge
into one call with a conditional push; a guard whose body ends in `return` is laid out with
the body as the fall-through when written with `!=` and with the tail as the fall-through
when written with `==`; `return a == b;` in a function returning `char` is `sete cl; mov
al,cl`, a conditional there gives `xor al,al` in the null arm; the operands of a
comparison keep the order written (twice confirmed: `target != target_`, `rect.left !=
location_.x`); a pointer used for a store and a `delete` is loaded once when it is a local
and reloaded when it is the member; and the back end's inlining budget in the image is
tighter than the candidate's in three places (the list's `RemoveAll`, the window's open, and
the iterator's result-register copy), which no placement, marking, pragma or flag tried
reproduces.

**Whole unit (2026-12-27).** Every function of the unit is written, and its whole
population is accounted against one snapshot: the analyzer's listing of the unit's
extent (`0x49dfa0`–`0x4a7cd0`) and the function starts that listing has no entry for.
The map of the earlier build names 273 public code symbols for the unit and 70 inline
copies (20 of them aliases of the scalar deleting destructors); it lists no initializer.

| Population | Count | Reproduce outside relocation sites | Differ | Not emitted by the candidate |
| --- | --- | --- | --- | --- |
| Entries of the listing that are functions of the unit | 323 | 296 | 24 | 3 |
| Entry of the listing that is an inline member of the header placed in the unit's range | 1 | 1 | 0 | 0 |
| Entries of the listing that are not the unit's: another copy of a library constructor, and four helpers of another unit's header that follow the unit's tail | 5 | — | — | — |
| Initializers the listing has no entry for, found by their code | 11 | 11 | 0 | 0 |
| Five-byte jump stubs the analyzer folded into the function before them | 2 | 2 | 0 | 0 |
| Inline members of the unit's header whose standalone copies the image keeps in other units | 15 | 15 | 0 | 0 |
| **Functions of the unit (rows 1, 4, 5)** | **336** | **309** | **24** | **3** |
| **Header inline members compared (rows 2, 6)** | **16** | **16** | **0** | **0** |
| **All compared entries** | **352** | **325** | **24** | **3** |

No two entries share an address. The 325 that reproduce are identical outside
18 649 + 244 compared bytes over 998 + 7 relocation sites; 97 + 13 hold no address
and are byte-exact. The earlier figure of 326 was the analyzer's 318 entries of a
shorter range plus eight initializers; of those 326, 299 reproduce, 24 differ and 3
are not emitted, the same functions as above. The 128 that an earlier snapshot left
unclassified were functions not yet compared.

**The 24 that differ** fall into four shapes, all of the back end: 13 share the
iteration over a view's subviews, whose expanded form in the image keeps a result
register and a copy where the candidate's merges them; 5 differ in the order in which
values are loaded and stored around a call (a rectangle copied before an API call,
twice; two functions that load offsets before their compares or pushes; one that
stores a `y` before an `x`); 4 are inlining
decisions the candidate's back end takes one level further than the image's (a list
operation inside an expanded removal, twice; a recursive member and an iterator call
in one large function; a library constructor the image keeps as a real call); and 2
are register spills in two large drawing and frame functions whose source shape is
not found.

**The 3 not emitted** are written in the source and absent from the compiler's
output: two file-scope helpers whose every caller the back end expands (they have
internal linkage, so no other copy exists), and the library's size constructor that
the image calls for real where the candidate inlines it.

**Data and vtables.** 59 data objects are identified: 17 run-time records, 16
class-name strings, the unit's file-name literal, two format-string literals that
three units share (the link kept the copy that follows another unit's strings), an
initialised switch, a message map with its entries, and 20 vtables. The vtables were
checked structurally, slot by slot through the jump table: of 1 736 slots, 1 643
agree by name with the candidate's declarations, 93 lead to a copy of an inline
member that the image keeps in another unit and nothing names here, and none
disagrees. Two slots of the view base class had been declared in the other order
until this check, and four inline members of the control base class were found by it.

The table above is the candidate's private object-file diagnostic. What counts is
the module evidence of the next block.

**Compared in two clean builds (2026-12-27; re-run 2026-12-28 after the shared
declarations carried from the fifth module were brought in, ledger revision
`m5-mod7`).** The unit was linked into a host twice from scratch with
`/INCREMENTAL:YES`; the objects differ in one byte (the time stamp) and the
images in one of 403 968. Both builds give the same result, function by
function and object by object:

| Comparison | Result |
| --- | --- |
| Object file, outside the relocation sites (diagnostic) | 309 of 333 functions (322 named and 11 initializers; the 16 header members are compared by the private diagnostic above): 22 563 compared bytes, 19 591 equal, over 1 092 relocation sites |
| Linked with `/INCREMENTAL:YES`, two clean builds | **97 of 333** functions byte-identical: 3 009 bytes of code, 3 792 with their padding; 83 stretches of filler between exact functions, 1 504 bytes, exact too; 13 places where the test link puts something else between two exact functions |
| The 25 that differ | by shape: 13 iteration, 6 load and store order, 4 inlining decisions, 2 register spills; 3 042 bytes differ in all |
| The 3 not emitted | two file-scope helpers whose every caller is expanded, and the library's size constructor that the image keeps as a real call: unresolved in the ledger |
| Data | 20 of 59 objects byte-identical, 192 bytes of authored origin: 16 class-name strings (155), the unit's file-name literal (23), two format strings (10) and the initialised switch (4); 16 run-time records and one message table exact in their plain fields (12 of 12 compared bytes each); 20 vtables and the message map present, every entry a link-dependent address |
| Vtables, a structural check | of 1 736 slots in 20 vtables, 1 643 are named on both sides and agree, nothing names a function at its place for the other 93 |
| Build inputs | `tools/input_audit.py`, four source files of 3 703 lines: no byte array, no string in hex escapes, no inline assembly and no numeric table; 5 string literals, each in the reference for a stated reason (two header file names that `__FILE__` must reproduce, the name of a class of another unit in the generated host's run-time record, and a message text the unit itself shows). The host is generated from the declarations and holds 94 stand-ins (64 empty, 30 constant-returning) besides 3 functions with bodies; the declarations hold 16 empty inline bodies of small value types and forwarders; the candidate's own 28 empty or constant-returning bodies and the 5 of its header unit are compared members |

**What this does and does not say.** The fourth module is compared, not
complete: its 97 byte-identical functions, their padding and filler, and 192
data bytes are exact in the ledger (`m5-mod5`: 5 488 bytes gained, no
regression; unchanged in `m5-mod7`); its 212 other functions that are identical
outside relocation sites and its 17 data objects that are exact outside
relocations are approximate ranges; its 24 differing functions and 3 absent
ones stay unresolved, tracked by shape. The declaration sync of 2026-12-28
raised the equal object bytes by 52 (19 469 to 19 521): `TFloatWindow::Close`
from 24 to 73 of 136 and `TView::UpdateCoordinates` from 8 to 11 of 209; the
window and floating-window vtables now carry the last slot the shared
declarations were missing (121 and 122 slots), adding the 8 bytes of those two
approximate pointer fields to the ledger. The zero bytes the linker places
before its vtables were not compared. Nothing of it is in the "modules
complete" count.

## Fifth module (M5, complete)

The fifth unit is the framework's outer window class: 22 functions — a constructor of
544 bytes with a 24-byte jump table among them — two static-destructor wrappers that
the map does not name, and eight dynamic initializers of file-scope objects (two
points, two rectangles, a flag, two periods and ticks). Its candidate was compared in
two clean builds made with the reference toolchain two seconds apart
(`tools/module_evidence.py`, padding 16) and rebuilt and measured independently on the
second site: every function count agreed, and the site's data counts corrected two of
the maintainer's readings (end of this section). The unit was recorded in ledger
revision `m5-mod6`; after its one differing function was closed on 2026-12-28 both
clean builds were made again (`m5-mod7`). Its eight initializers, which the analyzer
never listed and the first comparison therefore left in the uncovered gap, were added
after the neighbouring units were read: they are the unit's own file-scope objects,
34 to 30 bytes each in the image, and were verified in `m5-mod9`. The builds of
`m5-mod9` give the same results:

| Measure | Result |
| --- | --- |
| Functions, object against target | 32 compared, 1 874 bytes compared and 1 874 equal: all 32 identical outside their relocation sites, 1 of them byte-identical (a 3-byte handler); 0 missing |
| Functions, linked against target | 32 compared, 1 byte-identical with its padding (3 and 16 bytes): every other function holds link-dependent addresses |
| Gap between two functions | 1 compared, 1 exact (16 bytes), 0 layout differences |
| Data objects | 7 compared, 360 bytes compared and 360 equal: 3 byte-identical (44 bytes: three string literals), 2 more exact outside their relocation sites (a run-time record and the message table with its 14 entries and terminator), and 2 that consist only of link-dependent addresses (the vtable of 48 slots and the message map) |
| The two builds | objects differ in 1 byte, linked images in 1 of 369 152 |
| Build inputs | `tools/input_audit.py`, three source files of 2 585 lines: no byte array, no string in hex escapes, no inline assembly, no numeric table; 14 string literals, each in the reference (two header file names that stand-ins pass to the error reporter, ten class names in the host's run-time records, and the class name the unit registers, written twice). The host is generated from the declarations: 305 empty or constant-returning bodies in 48 classes, 20 functions with a body |
| In the ledger | `m5-mod6`: 76 bytes gained, no regression (3 of code, 13 of `NOP` padding and 16 of filler after the byte-identical handler, 44 of data); `m5-mod9`: 174 approximate bytes of the eight initializers added, no exact byte, 174 bytes taken from the uncovered gap |

The paint handler (454 bytes) that differed was closed on 2026-12-28: all 374
of its compared bytes now equal the target outside its 20 relocation sites
(from 251). Its calls, frame and stores were already the same; only the
callee-saved registers of its second half differed. The source keeps the two
extents in locals with height computed before width
(`int height = rect.Height(), width = rect.Width();`) and passes them to
`BitBlt`; the compiler then computes both before the argument pushes and reuses
the registers as the image does. With width evaluated first, or the extents
read at the call, it keeps the constant-zero register to the end of the
function and computes width and height lazily from memory (251 or 360 of 374
equal; [BUILD.md](BUILD.md#reference-toolchain)).

**What this does and does not say.** The module is complete: all 32 functions
are identical outside their relocation sites, 1 is byte-identical in the link,
and 5 of its 7 data objects are exact outside relocation sites (3
byte-identical). Its exact bytes in the ledger are 76 (3 of code, 29 of padding
and filler, 44 of data), gained in `m5-mod6` with no regression; the evidence
updates in `m5-mod7` and `m5-mod9` gained no exact byte. The eight initializers
added in `m5-mod9` contribute 174 approximate bytes and take 174 bytes out of
the uncovered gap (114 764 to 114 590 undiscovered bytes), with no regression.
Its 31 other functions and 2 data objects are approximate ranges, identical
outside the link-dependent addresses.
With the ledger's boundaries the Mac-message handler's range is 25 bytes
longer than the analyzer's body, which stops before the function's jump table;
the reconciliation names that range. Labels that a `switch` sends to its
`default` body leave no trace in the code except the shape of the compare tree,
so the candidate's set of them is one of several that reproduce the same bytes
([BUILD.md](BUILD.md#reference-toolchain)).

**Two readings corrected by the second site.** Its remeasurement of the maintainer's
builds contradicted the data counts first published here (three byte-identical and four
more exact outside relocations): the tool's count is inclusive, and the message-entry
table differed in 6 bytes — two entries were written in the other order in the message
map. The map was corrected, both builds made again and every compared data byte is now
equal. The site's linked hosts also place the same 391 imports at other table slots than
the hosts linked here (its sandbox changed since the module before: an emulated guest,
a newer Wine, Windows 98 compatibility for the linker), while its unit and host objects
equal the maintainer's apart from their timestamp bytes; the objects are the measure
that travels between sites, and linked exactness is only ever claimed for the hosts
built here.

## Sixth complete module (M5)

The sixth module is a small platform unit of three free functions and no data object:
`SysBeep(short)` (9 bytes), `Delay(long, long *)` (50 bytes, with one 9-byte loop and a
call to `TickCount` expanded three times) and `TickCount()` (10 bytes, `timeGetTime() >> 4`).
It was reconstructed from the map's decorated names and the code, built twice in clean
builds two seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 3 compared, 57 bytes compared and 57 equal: all 3 identical outside their one relocation site each; 0 missing, 0 byte-identical (each calls an imported function) |
| Functions, linked against target | 3 compared, 0 byte-identical: the three import-table addresses differ |
| Data objects | none |
| The two builds | objects differ in 1 byte, linked images in 1 of 49 152 |
| Build inputs | `tools/input_audit.py`, two source files of 39 lines: no byte array, no string literal, no numeric table, no inline assembly, no empty or constant body |
| In the ledger | `m5-mod8`: 69 approximate code bytes added, no exact byte, no regression |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. Its three functions carry no exact byte in a
small link because each reaches an import through the import table, so it adds a fifth
module to the complete count without changing the exact or matching-byte totals. Its host
is the smallest of the kept hosts: no stand-ins, one candidate unit, one host unit and 36
library members. Nothing of it is in the exact byte totals until a whole image places the
import table at the game's addresses.

## Seventh complete module (M5)

The seventh module is another small platform unit: one 12-byte class `MemFile` with three
handles (`file_`, `mapping_`, `view_`) and two functions — `Open(const char *)` (206 bytes,
opening a file with `CreateFileA`, mapping it with `CreateFileMappingA` and
`MapViewOfFile`) and `Close()` (66 bytes, unmapping and closing the three handles) — after
five file-scope dynamic initializers (two points, two rectangles and a flag: 13, 13, 23,
23 and 30 bytes). It owns no data object. It was built twice in clean builds two seconds
apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 7 compared, 290 bytes compared and 290 equal: all 7 identical outside their relocation sites (21 sites in all); 0 missing, 0 byte-identical |
| Functions, linked against target | 7 compared, 0 byte-identical: every function reaches an import through the import table |
| Data objects | none |
| The two builds | objects differ in 1 byte, linked images in 1 of 49 152 |
| Build inputs | `tools/input_audit.py`, three source files of 104 lines: no byte array, no string literal, no numeric table, no inline assembly, no empty or constant-returning function body; one empty inline constructor in the declarations |
| In the ledger | `m5-mod10`: 374 approximate code bytes added (the seven functions' target bodies), no exact byte, no regression; 102 bytes leave the uncovered gap and the two public functions alias their base ranges (272 bytes) |

The module is complete by the reporting rule: every compared function is identical
outside its relocation sites and nothing is missing. Its only constant byte that had to be
corrected was the file-attribute flag of `CreateFileA` (`FILE_FLAG_SEQUENTIAL_SCAN |
FILE_ATTRIBUTE_NORMAL`, 0x08000080, where the first build had 0x08000000); the single
differing byte was at offset 63 of `Open`.

## Eighth complete module (M5)

The eighth module is a small CD-audio wrapper: one 4-byte class holding the device
identifier and twelve functions — constructor (25 bytes), destructor (23), `Open()` (22),
`Close()` (23), `PlayTrack(int)` (16), `Stop()` (9), `GetVolume()` (17), `SetVolume(int)`
(13), `IsPlaying()` (9), `IsMediaPresent()` (12), `GetCurrentTrack()` (12) and
`GetNumTracks()` (12). It owns no data object and no file-scope initializer. It was built
twice in clean builds two seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 12 compared, 193 bytes compared, 145 equal outside their relocation sites: all 12 identical outside their relocation sites (12 sites in all, 48 bytes); 0 missing, 0 byte-identical |
| Functions, linked against target | 12 compared, 0 byte-identical: each reaches a helper function of another unit through a link-dependent call |
| Data objects | none |
| The two builds | objects differ in 1 byte, linked images in 1 of 61 952 |
| Build inputs | `tools/input_audit.py`, three source files of 129 lines: no byte array, no numeric table, no inline assembly; two include-file string literals, neither in the reference; ten marked stand-ins in the host (two empty, eight constant-returning); no empty or constant-returning body in the candidate or its declarations |
| In the ledger | `m5-mod11`: 193 approximate code bytes added (the twelve functions' target bodies), no exact byte, no regression; the uncovered gap is unchanged because all twelve bodies were already listed entries |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. The call argument order and helper signatures
were recovered from the target code; with them every function matched on the first build.
It adds a seventh complete module and no exact byte until a whole image places the called
helpers at the game's addresses.

## Ninth complete module (M5)

The ninth module is a dialog derived from another dialog unit: a 116-byte class with
eight file-scope objects (GPoint ×2, GRect ×2, GFlag, GPeriod ×2 and GTicks; initializers
13, 13, 23, 23, 30, 21, 21 and 30 bytes) and six functions — constructor (41 bytes, calling
the library dialog constructor with template 0x102), deleting destructor (30), destructor
(86), `DoDataExchange` (3), `GetMessageMap` (6) and `OnInitDialog` (11). It owns three
data objects: a message map, its one empty entry table and a 56-slot vtable. It was built
twice in clean builds two seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 14 compared, 211 bytes compared and 211 equal: all 14 identical outside their relocation sites (35 sites in all, 140 bytes); 0 missing, 1 byte-identical |
| Functions, linked against target | 14 compared, 1 byte-identical (the 3-byte empty handler, 16 bytes with padding and the filler after it); 0 missing |
| Data objects | 3 compared, 0 missing: the 24-byte empty message-entry table is byte-identical; the 8-byte message map and the 224-byte vtable have all 232 bytes as link-dependent addresses |
| The two builds | objects differ in 1 byte, linked images in 1 of 336 896 |
| Build inputs | `tools/input_audit.py`, three source files of 122 lines: no byte array, no string literal, no numeric table, no inline assembly; four marked stand-ins in the host for the base dialog class (two empty, two constant-returning); two empty compared members in the candidate and two empty inline constructors in the declarations |
| In the ledger | `m5-mod12`: 56 exact bytes gained (3 code, 29 padding and filler, 24 data), 580 approximate bytes added (348 code, 232 data), no regression; the uncovered gap fell by 203 bytes (174 from initializers the analyzer never listed, 13 NOP and 16 INT3) |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. Its constructor, destructor and two overrides
match the target's dialog code through the library's MFC headers; the base dialog's own
three virtuals are stand-ins in the host, and the vtable's 56 slots agree in count and
link-dependent shape.

## Tenth complete module (M5)

The tenth module is the base splitter dialog: five file-scope objects (GPoint ×2, GRect ×2
and GFlag; initializers 13, 13, 23, 23 and 30 bytes) and three virtual methods —
`Preheat` (184 bytes, seeding a dialog template from the resource or indirect template,
creating the dialog indirectly and saving the window state), `DoModal` (144 bytes, running
the modal loop and restoring the active window) and `WashUp` (45 bytes, destroying the
window and posting the modal cleanup). It owns no data object. It was built twice in clean
builds two seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 8 compared, 347 bytes compared and 347 equal: all 8 identical outside their relocation sites (32 sites in all, 128 bytes); 0 missing, 0 byte-identical |
| Functions, linked against target | 8 compared, 0 byte-identical: every call and resource site depends on the link |
| Data objects | none |
| The two builds | objects differ in 1 byte, linked images in 1 of 323 584 |
| Build inputs | `tools/input_audit.py`, three source files of 125 lines: no byte array, no string literal, no numeric table, no inline assembly; no stand-in in the host; one empty inline constructor in the declarations (not compared) and none in the candidate |
| In the ledger | `m5-mod13`: 475 approximate code bytes added (the eight functions' target bodies), no exact byte, no regression; the uncovered gap fell by 102 bytes (the five initializers the analyzer never listed) |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. The three methods use the library's MFC dialog
methods; their entry in the object's vtable is emitted by another unit, so the candidate
object carries no vtable or data.

## Eleventh complete module (M5)

The eleventh module is a small logging dialog unit: one dynamic initializer (26 bytes,
constructing `theSiouxDialog` and registering its destructor with `atexit`), one
static-destructor wrapper (10 bytes), the dialog destructor (71 bytes, destroying a
`CString` at +0x5c and the library dialog base) and two varargs log functions — `fSioux`
(54 bytes, taking an unused `FILE *` and a format) and `Sioux` (54 bytes) — each formatting
up to 512 characters with `_vsprintf` and calling `theSiouxDialog.AddString`. It owns one
zero-initialised dialog object beyond the file and no on-disk data object. It was built
twice in clean builds two seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 5 compared, 143 bytes compared and 143 equal: all 5 identical outside their relocation sites (18 sites in all, 72 bytes); 0 missing, 0 byte-identical |
| Functions, linked against target | 5 compared, 0 byte-identical: every call and the globals depend on the link |
| Data objects | one zero-initialised dialog object beyond the file; no on-disk object |
| The two builds | objects differ in 1 byte, linked images in 1 of 328 192 |
| Build inputs | `tools/input_audit.py`, three source files of 56 lines: no byte array, no string literal, no numeric table, no inline assembly; two empty stand-ins in the host for the dialog constructor and `AddString`; no empty or constant body in the candidate or declarations |
| In the ledger | `m5-mod14`: 215 approximate code bytes added (the five functions' target bodies), no exact byte, no regression; the uncovered gap fell by 36 bytes (the 26-byte initializer and 10-byte destructor wrapper the analyzer never listed) |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. Its dialog constructor and `AddString` live in
another unit (`SiouxDialog.obj`), supplied as host stand-ins for the link.

## Twelfth complete module (M5)

The twelfth module is a small dialog unit: constructor (106 bytes, `CDialog(0xd0, parent)`,
`initialized_ = 0`, with the `CListBox` member), deleting destructor (30 bytes), `AddString`
(327 bytes, using a function-local static `CString` and a static-destructor wrapper of 10
bytes), `DoDataExchange` (22 bytes), `GetMessageMap` (6 bytes), `OnOK` (1 byte) and `OnCancel`
(8 bytes, `ShowWindow(SW_MINIMIZE)`), plus four data objects — the empty message map, its
empty entry table, a 54-slot vtable and the 3-byte `"\n\r"` string. It was built twice in
clean builds three seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 8 compared, 338 bytes compared and 338 equal: all 8 identical outside their relocation sites (43 sites in all, 172 bytes); 0 missing, 1 byte-identical (`OnOK`) |
| Functions, linked against target | 8 compared, 1 byte-identical (`OnOK`, 1 byte), 1 exact with padding (16 bytes); the rest depend on the link |
| Data objects | 4 objects, 27 bytes compared and 27 equal; 2 byte-identical (`_messageEntries` 24 bytes, the string 3 bytes), 2 exact outside their pointer relocations (`messageMap` 8 bytes, the 216-byte vtable); 0 missing |
| Gaps | 1 compared, 1 exact (16 bytes) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 338 432 |
| Build inputs | `tools/input_audit.py`, three source files of 96 lines: no byte array, no audited string literal, no numeric table, no inline assembly; one empty stand-in in the host for the dialog destructor of the neighbouring logging unit; two empty bodies in the candidate (constructor and `OnOK`), none in the declarations |
| In the ledger | `m5-mod15`: 59 exact bytes gained (1 code byte, 27 authored data bytes, 31 padding/filler bytes), 733 approximate bytes added, no regression; the uncovered gap fell by 41 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. Its destructor is defined in the neighbouring
`Sioux.obj` unit and supplied as a host stand-in for the link.

## Thirteenth complete module (M5)

The thirteenth module is a resource-file unit over the game's resource archive: five
file-scope dynamic initializers (two points 13 bytes each, two rectangles 23 bytes each, a
4-byte flag 30 bytes), the global `theResFiles` array initializer (26 bytes) and its
static-destructor wrapper (41 bytes), then `CloseResFile` (23 bytes), `OpenResFile` (123
bytes, throwing `"Too many rsrc files"` when all 20 slots are open), `GetRes` (79 bytes, one
detail that decides the optimizer's register allocation: a local `count` copied from the
array), the `array<RsrcFile>` constructor (114 bytes), `RsrcFile` constructor (16 bytes),
deleting destructor (80 bytes) and destructor (5 bytes). It owns seven data objects: four
RTTI records (two 28-byte type descriptors, a 12-byte base-class array and a 16-byte class
hierarchy descriptor), two 13-byte type_info descriptors and the 20-byte exception string.
It was built twice in clean builds six seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 14 compared, 421 bytes compared and 421 equal: all 14 identical outside their relocation sites (47 sites, 188 bytes); 1 byte-identical (the 16-byte `RsrcFile` constructor); 0 missing |
| Functions, linked against target | 14 compared, 1 byte-identical (16 bytes), 1 exact with padding (16 bytes); the rest depend on the link |
| Data objects | 7 objects, 102 bytes compared and 102 equal; all 7 exact outside their relocations (7 sites, 28 bytes), 1 byte-identical (the 20-byte string); 0 missing |
| Gaps | 1 compared, 1 exact (16 bytes) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 323 072 |
| Build inputs | `tools/input_audit.py`, three source files of 143 lines: no byte array, no numeric table, no inline assembly; one string literal, present in the reference; five empty bodies and one constant-returning stand-in across candidate, declarations and host; the host defines five functions besides the entry |
| In the ledger | `m5-mod16`: 52 exact bytes gained (16 code bytes, 16 padding/filler bytes, 20 authored data bytes), 703 approximate bytes added, no regression; the uncovered gap fell by 190 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing. The foreign QuickDraw destructor COMDAT at
`0x4acb00` is outside the member table and excluded from the unit.

## Fourteenth complete module (M5)

The fourteenth module is a mock-battle stub unit: `bool FightMockBattle(const char *)`
returning false (3 bytes, `xor al,al; ret`) and `void EndMockBattle()` (1 byte, `ret`); no
class, no data object, no initializer. The map-to-image shift `0x88f0` places them at
0x584f20 and 0x584f40; the eight initializers at 0x584f60 belong to the next unit
(`UMultiCountry.obj`). It was built twice in clean builds a minute apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 2 compared, 4 bytes compared and 4 equal: both identical outside relocation sites (no relocation sites), both byte-identical; 0 missing |
| Functions, linked against target | 2 compared, 2 byte-identical (4 bytes), 2 exact with padding (32 bytes); 0 missing |
| Gaps | 1 compared, 1 exact (16 bytes) |
| Data objects | none |
| The two builds | object 668 bytes, linked image 48 640 bytes; differ only in their timestamps |
| Build inputs | `tools/input_audit.py`, three source files of 29 lines: no byte array, no string literal, no numeric table, no inline assembly; no stand-in in the host; one empty body in the candidate (the void stub); none in the declarations |
| In the ledger | `m5-mod17`: 48 exact bytes gained (4 code bytes, 44 padding/filler bytes), no approximate byte, no regression; the uncovered gap fell by 44 bytes |

The module is complete by the reporting rule: both compared functions are byte-identical
and nothing is missing.

## Fifteenth complete module (M5)

The fifteenth module is a fuzzy-logic unit with two serializable classes on the framework
root: `TFuzzyVar` (20 bytes, four floats at +4..+0x10; `CreateObject`, `GetRuntimeClass`,
constructor, deleting destructor, destructor, `IFuzzyVar`, `Membership(long)` and
`Membership(float)`) and `TFuzzySet` (48 bytes, a count and ten pointers at +8; the same
four object methods plus `IFuzzySet`, `Free`, `AddFuzzyVar` and `GetCrispOutput`). It owns
six data objects: two 24-byte runtime-class records, two 40-byte 10-slot vtables and two
10-byte class-name strings. It was built twice in clean builds four seconds apart and
measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 17 compared, 777 bytes compared and 777 equal: all 17 identical outside their relocation sites (108 bytes over 27 sites); 3 byte-identical (`IFuzzyVar`, `IFuzzySet`, `Free`); 0 missing |
| Functions, linked against target | 17 compared, 3 byte-identical (105 bytes), 3 exact with padding (128 bytes); the rest depend on the link |
| Gaps | 3 compared, 3 exact (48 bytes) |
| Data objects | 6 objects, 44 bytes compared and 44 equal: 2 byte-identical (the class-name strings), 4 exact outside their relocations (2 runtime-class records and the 2 strings), 2 vtables entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 336 896 |
| Build inputs | `tools/input_audit.py`, three source files of 174 lines: no byte array, no string literal, no numeric table, no inline assembly; six stand-ins in the host for the root class virtuals (four empty, two constant-returning) and one host function with a body; four empty bodies in the candidate and three in the declarations |
| In the ledger | `m5-mod18`: 196 exact bytes gained (105 code bytes, 20 authored data bytes, 71 padding/filler bytes), 908 approximate bytes added, no regression; the uncovered gap fell by 71 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Sixteenth complete module (M5)

The sixteenth module is the sound-player unit: 20 functions, 697 bytes of target bodies —
the two file-scope player objects' dynamic initializers (24 bytes each) and static-destructor
wrappers (10 bytes each), the concrete player's inline constructor (45 bytes) and destructor
(87 bytes), and 14 overridden sound-player interface methods (`ISoundPlayer` 136 bytes,
`IsQuiet` 3, `SoundEnable` 22, `PriorityOverride` 5, `SoundDisable` 14, `StopAllSounds` 28,
`SetVolume` 94, `SetSndChanSndHand` 3, `PlaySound` 89, `PlaySndAsynchChannel` 30,
`PlaySndSynchChannel` 5, `PlaySndFileAsynchChannel` 5, `PlayAiffFile` 14, `Free` 49). Its two
map data symbols at 0x766e0c and 0x766e10 lie in the zero-initialised tail beyond the raw
image, so it owns no on-disk data object. It was compiled with `/O2 /Ob2 /Oa` (the
constructor's store order needs `/Oa`) in clean builds five seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 20 compared, 489 bytes compared and 489 equal: all 20 identical outside their relocation sites (208 bytes over 52 sites); 7 byte-identical (96 bytes); 0 missing |
| Functions, linked against target | 20 compared, 7 byte-identical (96 bytes), 7 exact with padding (160 bytes); the rest depend on the link |
| Gaps | 5 compared, 5 exact (80 bytes), 2 host-layout differences (the host places two short functions in the opposite order of their 16-byte slots) |
| Data objects | none on disk; the two public objects lie beyond the file in zero-initialised memory |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 114 688 |
| Build inputs | `tools/input_audit.py`, three source files of 406 lines: no byte array, no string literal, no numeric table, no inline assembly; 28 host functions besides the entry (18 stand-ins: 12 empty, 6 constant-returning; 10 with a body); one empty and five constant-returning bodies in the candidate and two empty bodies in the declarations |
| In the ledger | `m5-mod19`: 240 exact bytes gained (96 code bytes, 144 padding/filler bytes), 601 approximate bytes added, no regression; the uncovered gap fell by 212 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Seventeenth complete module (M5)

The seventeenth module is a wave-file helper unit with twelve free functions (2,316 target
body bytes): opening and closing read files, reading PCM data, creating and closing write
files, writing data, starting reads and writes, copying chunk lists, loading and saving
whole wave files. It owns no class, no data object and no initializer. It was built twice
in clean builds six seconds apart with `/O2 /Ob2` and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 12 compared, 2,068 bytes compared and 2,068 equal: all 12 identical outside their relocation sites (248 bytes over 62 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 12 compared, 0 byte-identical: every function carries a relocation-dependent call or import address |
| Gaps | none compared |
| Data objects | none |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 52 224 |
| Build inputs | `tools/input_audit.py`, three source files of 517 lines: no byte array, no string literal, no numeric table, no inline assembly; no stand-in, no empty or constant body |
| In the ledger | `m5-mod20`: no exact byte and no regression; 2,316 approximate code bytes added (12 ranges), no uncovered-gap change |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Eighteenth complete module (M5)

The eighteenth module holds two serializable classes on the framework's picture hierarchy:
`TIconBar` (160 bytes, deriving from the non-hilited picture class; `CreateObject`,
`GetRuntimeClass`, constructor, deleting destructor, implicit destructor, `IIconBar`,
`SetPictureRsrcID`, two `SetNumIcons` overloads, `Draw` and implicit `Free`) and
`TNumberedItem` (180 bytes, deriving from the larger picture class; the same runtime/object
methods, `INumberedItem` and `Draw`). Three functions are five-byte tail jumps the
analyzer listing did not include; all 18 bodies total 1,201 bytes. It owns six data objects:
two 24-byte runtime-class records, two 476-byte 119-slot vtables and two class-name strings
(14 and 9 bytes); the `TNumberedItem` runtime record uses the view record as its base, as
the target does. It was built twice in clean builds seven seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 18 compared, 977 bytes compared and 977 equal: all 18 identical outside their relocation sites (224 bytes over 56 sites); 2 byte-identical (the two `SetNumIcons` overloads, 55 bytes); 0 missing |
| Functions, linked against target | 18 compared, 2 byte-identical (55 bytes), 2 exact with padding (64 bytes); the rest depend on the link |
| Gaps | 2 compared, 2 exact (32 bytes) |
| Data objects | 6 objects, 47 bytes compared and 47 equal: 2 byte-identical (the class-name strings, 23 bytes), 4 exact outside their relocations (2 runtime-class records and the 2 strings), 2 vtables entirely link-dependent pointer dwords (119 slots each); 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 350 720 |
| Build inputs | `tools/input_audit.py`, three source files of 1,730 lines: no byte array, no numeric table, no inline assembly; seven string literals, each in the reference; 140 empty and 35 constant-return bodies across candidate, declarations and generated host (123 empty and 35 constant-returning stand-ins plus 10 functions with a body in the host) |
| In the ledger | `m5-mod21`: 119 exact bytes gained (55 code bytes, 41 padding/filler bytes, 23 authored data bytes), 2,146 approximate bytes added, no regression; the uncovered gap fell by 56 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Nineteenth complete module (M5)

The nineteenth module holds three serializable behavior classes on the framework's
behavior base: `THotspotBehavior` (16 bytes, 15-slot vtable; 7 functions, including a
cursor-handler that posts an event to the owning view), `TInfoBarBehavior` (40 bytes,
16-slot vtable; 9 functions, including the info-bar initializer and its cursor handler)
and `TDropShadowTextBehavior` (20 bytes, 14-slot vtable; 4 functions, including the
drop-shadow drawing method). It owns nine data objects: three 24-byte runtime-class
records, three vtables (60, 64 and 56 bytes) and three class-name strings (24, 17 and
17 bytes = 58 bytes). It was built twice in clean builds seven seconds apart and measured
with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 20 compared, 981 bytes compared and 981 equal: all 20 identical outside their relocation sites (320 bytes over 80 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 20 compared, 0 byte-identical: every function carries a relocation-dependent address |
| Gaps | none compared |
| Data objects | 9 objects, 94 bytes compared and 94 equal: 3 byte-identical (the class-name strings, 58 bytes), 6 exact outside their relocations (3 runtime-class records and the 3 strings), 3 vtables entirely link-dependent pointer dwords (15, 16 and 14 slots); 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 355 840 |
| Build inputs | `tools/input_audit.py`, three source files of 2,439 lines: no byte array, no numeric table, no inline assembly; 13 string literals, each in the reference; generated host holds 234 empty and 75 constant-returning stand-ins besides 23 functions with a body; 16 empty inline bodies in the declarations and three empty bodies in the candidate |
| In the ledger | `m5-mod22`: 58 exact bytes gained (authored data: the three class-name strings), 1,553 approximate bytes added, no regression; the uncovered gap did not change |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twentieth complete module (M5)

The twentieth module holds two serializable window classes on the framework window base,
`TGameWindow` and `TDlgWindow`, together with the keyboard helper class (`AddHandler`,
`RemoveHandler`, `HandleKey`): 10 file-scope initializers and 27 named functions (37
functions, 1,807 unmasked bytes) and seven on-disk data objects: two 24-byte
runtime-class records, two vtables of 124 and 121 slots (496 and 484 bytes) and three
strings (11, 12 and 33 bytes = 56 bytes); two further public globals are zero-initialised
beyond the file. It was built twice in clean builds seven seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 37 compared, 1,807 bytes compared and 1,807 equal: all 37 identical outside their relocation sites (440 bytes over 110 sites); 4 byte-identical (`HandleKey`, `Draw`, `HideMenuBar`, `ShowMenuBar`, 56 bytes); 0 missing |
| Functions, linked against target | 37 compared, 4 byte-identical (56 bytes), 4 exact with padding (112 bytes); the rest depend on the link |
| Gaps | 4 compared, 4 exact (64 bytes) |
| Data objects | 7 objects, 80 bytes compared and 80 equal: 3 byte-identical (the strings, 56 bytes), 5 exact outside their relocations (2 records and the 3 strings), 2 vtables entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 352 256 |
| Build inputs | `tools/input_audit.py`, three source files of 2,172 lines: no byte array, no numeric table, no inline assembly; five string literals, each in the reference; generated host holds 131 empty and 40 constant-returning stand-ins besides 10 functions with a body; 19 empty inline bodies in the declarations and four empty bodies in the candidate |
| In the ledger | `m5-mod23`: 232 exact bytes gained (56 code bytes, 120 padding/filler bytes, 56 authored data bytes), 3,219 approximate bytes added, no regression; the uncovered gap fell by 333 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-first complete module (M5)

The twenty-first module is a blit-mask unit: one `BlitMask` class (a pointer at +0 and
four integer bounds at +4..+0x10) with one 561-byte `Fill` method and five file-scope
geometry initializers (13, 13, 23, 23 and 30 bytes = 102 bytes), six functions and no data
object. `Fill` reproduces exactly with two preceding unused static inline helper bodies
in the source (they emit no code or symbols) that steer the compiler's register
allocation in the 16-bit colour conversion. It was built twice in clean builds four
seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 6 compared, 603 bytes compared and 603 equal: all 6 identical outside their relocation sites (60 bytes over 15 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 6 compared, 0 byte-identical: the initializers' global addresses and `Fill`'s call and palette references depend on the link |
| Gaps | none compared |
| Data objects | none |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 49 664 |
| Build inputs | `tools/input_audit.py`, three source files of 366 lines: no byte array, no string literal, no numeric table, no inline assembly; one host function with a body and no stand-in; no empty or constant body in the candidate and one empty inline body in the declarations |
| In the ledger | `m5-mod24`: no exact byte and no regression; 663 approximate code bytes added (the 561-byte `Fill` body and the five initializers' 102 bytes out of the undiscovered gap), the overlap grew by 561 bytes and one pair; the uncovered gap fell by 102 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-second complete module (M5)

The twenty-second module is the DIB palette unit: one `CDibPalette` class (12 bytes,
derived from the GDI palette class, with its `LOGPALETTE` pointer at +8) and 16 functions
(constructor, deleting destructor, destructor, `Create`, `GetNumColors`, `Draw`,
`SetSysPalColors`, two `SelectThyself` overloads, four `Load` overloads and three `Save`
overloads). It owns four data objects: a 20-byte 5-slot vtable and three strings (20, 20
and 50 bytes = 90 bytes). It was built twice in clean builds four seconds apart and
measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 16 compared, 2,150 bytes compared and 2,150 equal: all 16 identical outside their relocation sites (420 bytes over 105 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 16 compared, 0 byte-identical: every function carries a relocation-dependent address or call |
| Gaps | none compared |
| Data objects | 4 objects, 90 bytes compared and 90 equal: 3 byte-identical (the strings), 3 exact outside their relocations (the strings), the 5-slot vtable entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 344 064 |
| Build inputs | `tools/input_audit.py`, three source files of 326 lines: no byte array, no numeric table, no inline assembly; three string literals, each in the reference; no stand-in, one empty body in the candidate |
| In the ledger | `m5-mod25`: 90 exact bytes gained (authored data), 2,590 approximate bytes added, no regression; the uncovered gap did not change |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-third complete module (M5)

The twenty-third module holds the minister family: a 184-byte serializable
`TDefenseMinister` base (14-slot vtable, two 40-short arrays and its per-class fields)
and five derived ministers — Napoleon, Bismarck, Pirate, Defender and Bully — with 50
functions (object factory/runtime-class/constructor/deleting destructor/destructor,
`GetStategicEscalationMultiplier`, the per-class initializer, `WriteTo`/`ReadFrom`,
`DoArmyMovement` and `MakeNewCity`). It owns 18 data objects: six 24-byte runtime-class
records, six 56-byte 14-slot vtables and six class-name strings (15, 18, 16, 18, 18 and
17 bytes = 102 bytes). It was built twice in clean builds six seconds apart and measured
with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 50 compared, 2,728 bytes compared and 2,728 equal: all 50 identical outside their relocation sites (636 bytes over 159 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 50 compared, 0 byte-identical: all functions carry link-dependent addresses or calls |
| Gaps | none compared |
| Data objects | 18 objects, 174 bytes compared and 174 equal: 6 byte-identical (the class-name strings, 102 bytes), 12 exact outside their relocations (6 runtime-class records and the 6 strings), 6 vtables entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 343 040 |
| Build inputs | `tools/input_audit.py`, three source files of 588 lines: no byte array, no numeric table, no inline assembly; one string literal, in the reference; 23 host functions besides the entry (18 stand-ins: 11 empty, 7 constant-returning; 5 with a body); three empty inline bodies in the declarations and one in the candidate |
| In the ledger | `m5-mod26`: 102 exact bytes gained (authored data: the six class-name strings), 3,844 approximate bytes added, no regression; the uncovered gap did not change |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-fourth complete module (M5)

The twenty-fourth module is the sound-player core: one `TSoundPlayer` serializable class
with a 51-slot vtable (204 bytes), 16 functions (`ServiceCDProc`, `CreateObject`,
`GetRuntimeClass`, constructor, deleting destructor, destructor, `DoIdle`, `ServiceCD`,
`CheckMusicStatus`, `PlayCDTrack`, `PlayOneCDTrack`, `StopMusic`, `SetCDVolume`, `FadeCD`,
`EnterMusicMode` and `GetNextMusicTrack`) and six data objects: a 24-byte jump table for
`GetNextMusicTrack`, the 64-byte `musicPriority[16]` table, a 24-byte runtime-class
record, the 204-byte vtable, a 13-byte class-name string and a 34-byte source path (47
bytes of strings). Three further globals lie beyond the file in zero-initialised memory.
It was built twice in clean builds six seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 16 compared, 1,362 bytes compared and 1,362 equal: all 16 identical outside their relocation sites (360 bytes over 90 sites); 0 byte-identical; 0 missing |
| Functions, linked against target | 16 compared, 0 byte-identical: all functions carry link-dependent addresses or calls |
| Gaps | none compared |
| Data objects | 6 objects, 123 bytes compared and 123 equal: 3 byte-identical (the priority table and the two strings, 111 bytes), 4 exact outside their relocations (adding the runtime-class record), the 51-slot vtable and the 24-byte jump table entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 333 312 |
| Build inputs | `tools/input_audit.py`, three source files of 597 lines: no byte array, no inline assembly; one numeric array (the priority table); seven string literals, one in the reference (the original source path) and six host library pragmas; 44 empty bodies and 10 constant-returning stand-ins across candidate, declarations and host |
| In the ledger | `m5-mod27`: 111 exact bytes gained (authored data: the priority table and two strings), 1,974 approximate bytes added, no regression; the uncovered gap fell by 24 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-fifth complete module (M5)

The twenty-fifth module is the concrete sound-player implementation: eight geometry and
period/ticks dynamic initializers (13, 13, 23, 23, 30, 21, 21, 30 bytes = 174 bytes), ten
`CSoundPlayer` methods (`CreateBasicBuffer` 191 bytes, `Play` 54, `Load(int,int)` 97,
`Load(Loaf *, int)` 299, `SetVolume(int)` 61, `SetVolume(int,int)` 38, `StandBy` 75,
`StandTo` 5, `Arise` 384, `Die` 75) and three strings (27, 13 and 11 bytes = 51 bytes).
It was built twice in clean builds seven seconds apart and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 18 compared, 1,221 bytes compared and 1,221 equal: all 18 identical outside their relocation sites (232 bytes over 58 sites); 4 byte-identical (`CreateBasicBuffer`, `Play`, both `SetVolume` overloads, 344 bytes); 0 missing |
| Functions, linked against target | 18 compared, 4 byte-identical (344 bytes), 4 exact with padding (368 bytes); the rest depend on the link |
| Gaps | 3 compared, 3 exact (80 bytes), 1 host-layout difference |
| Data objects | 3 strings, 51 bytes compared and 51 equal, all 3 byte-identical; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 336 896 |
| Build inputs | `tools/input_audit.py`, three source files of 294 lines: no byte array, no numeric table, no inline assembly; six host functions besides the entry (one empty stand-in, five with a body); no empty or constant body in the candidate and two empty inline bodies in its declarations; nine string literals, three in the reference (the source path and two resource names) and six host library pragmas; one placeholder marker |
| In the ledger | `m5-mod28`: 499 exact bytes gained (344 code bytes, 104 padding/filler bytes, 51 authored data bytes), 1,109 approximate bytes added, no regression; the uncovered gap fell by 283 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-sixth complete module (M5)

The twenty-sixth module holds four serializable task classes on the framework root: `TTask`
(vtable 11 slots), `TCityTask` and `TShipBuildingTask` (16 slots each) and `TTaskList`
(32 slots), with 41 functions (object factories, runtime-class accessors, constructors,
deleting destructors, destructors, task execution and incompleteness methods,
serialization, list management) and 13 data objects: four 24-byte runtime-class records,
four vtables (44, 64, 64 and 128 bytes), four class-name strings (10, 18, 10 and 6 bytes =
44 bytes) and a 1,650-byte task-name table `gTaskName`. It was built twice in clean builds
seven seconds apart and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 41 compared, 2,666 bytes compared and 2,666 equal: all 41 identical outside their relocation sites (340 bytes over 85 sites); 8 byte-identical (341 bytes); 0 missing |
| Functions, linked against target | 41 compared, 8 byte-identical (341 bytes), 8 exact with padding (416 bytes); the rest depend on the link |
| Gaps | 7 compared, 7 exact (144 bytes) |
| Data objects | 13 objects, 1,742 bytes compared and 1,742 equal: 5 byte-identical (four strings and the task-name table, 1,694 bytes), 9 exact outside their relocations (adding the four runtime-class records), 4 vtables entirely link-dependent pointer dwords; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 333 824 |
| Build inputs | `tools/input_audit.py`, three source files of 678 lines: no byte array, no numeric table, no inline assembly; 19 string literals, each in the reference; 70 host functions besides the entry (68 stand-ins: 58 empty, 10 constant-returning; 2 with a body); eight empty bodies in the candidate and four in the declarations; one placeholder marker |
| In the ledger | `m5-mod29`: 2,254 exact bytes gained (341 code bytes, 219 padding/filler bytes, 1,694 authored data bytes), 3,061 approximate bytes added, no regression; the uncovered gap fell by 219 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-seventh complete module (M5)

The twenty-seventh module holds three summary classes: `TTurnSummaryWindow` on the
floating-window base, `TTurnSummaryPicture` on the picture base and `TTurnSummaryItem`
on the framework root. It has 16 functions (`CreateObject` and `GetRuntimeClass` for
the three classes, `Close`, `Free`, `DoPostCreate`, `DoEvent`, `ShowTopic`, `ShowPage`,
`CalculatePages`, `InitHeadline`, `ProcessHeadline` and `ITurnSummaryItem`) totalling
3,561 bytes, and six file-backed data objects: three 24-byte runtime-class records
(0x716308..0x716350) and three class-name strings (17, 20 and 19 bytes = 56 bytes);
a fourth, zero-initialised integer global `fSavedDate` is defined in the candidate
beyond the file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 16 compared, 3,069 bytes compared and 3,069 equal: all 16 identical outside their relocation sites (492 bytes over 123 sites); 1 byte-identical (`CalculatePages`, 106 bytes); 0 missing |
| Functions, linked against target | 16 compared, 1 byte-identical (106 bytes), 1 exact with padding (112 bytes); the rest depend on the link |
| Gaps | 1 compared, 1 exact (32 bytes), 0 layout differences |
| Data objects | 6 objects, 92 bytes compared and 92 equal: 3 byte-identical (the strings, 56 bytes), 6 exact outside relocations (adding the three runtime-class records, 12 plain bytes each and 36 masked pointer bytes); 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 352 256 |
| Build inputs | `tools/input_audit.py`, three source files of 2,577 lines: no binary input, byte array, hex literal, number array or inline assembly; no placeholder marker; 7 string literals, each in the reference; 245 host functions besides the entry (231 stand-ins: 184 empty and 47 constant-returning; 14 with a body); no empty or constant body in the candidate and 34 empty inline bodies in the declarations |
| In the ledger | `m5-mod30`: 200 exact bytes gained (106 code bytes, 38 padding/filler bytes, 56 authored data bytes), 3,527 approximate bytes added, no regression; the uncovered gap fell by 38 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-eighth complete module (M5)

The twenty-eighth module holds three serializable development-view classes:
`TDevelopmentRoster` on the page-view base (140 bytes), `TDevRosterLine` on the
line-data base (28 bytes) and `TDevRosterView` on the control base (148 bytes).
It has 19 functions (17 listed entries and two 5-byte destructor tail jumps)
totalling 3,835 bytes, and nine data objects: three 24-byte runtime-class records
(0x6ff250, 0x6ff268, 0x6ff280), vtables of 113, 13 and 115 slots (452, 52 and 460
bytes at 0x6ff2c8, 0x6ff4e8 and 0x6ff528) and three class-name strings (15, 15 and
19 bytes = 49 bytes). It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 19 compared, 3,059 bytes compared and 3,059 equal: all 19 identical outside their relocation sites (776 bytes over 194 sites); 1 byte-identical (`Hilite`, 1 byte); 0 missing |
| Functions, linked against target | 19 compared, 1 byte-identical (1 byte), 1 exact with padding (16 bytes); the rest depend on the link |
| Gaps | 0 compared, 0 exact; 1 host-layout difference after `Hilite` |
| Data objects | 9 objects, 85 bytes compared and 85 equal: 3 byte-identical (the strings, 49 bytes), 6 exact outside relocations (adding the three runtime-class records, 12 plain bytes each), 0 missing; the three vtables have all 964 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 350 720 |
| Build inputs | `tools/input_audit.py`, three source files of 2,193 lines: no binary input, byte array, hex literal, number array or inline assembly; 14 placeholder marker lines in the declarations and host and none in the candidate; 11 string literals, each in the reference; 196 host functions besides the entry (181 stand-ins: 138 empty and 43 constant-returning; 15 with a body); one empty body in the candidate (`Hilite`) and 22 empty inline bodies in the declarations |
| In the ledger | `m5-mod31`: 65 exact bytes gained (1 code byte, 15 padding/filler bytes, 49 authored data bytes), 4,870 approximate bytes added, no regression; the uncovered gap fell by 25 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Twenty-ninth complete module (M5)

The twenty-ninth module holds the DirectPlay networking wrapper class and its
callbacks: 32 functions (six raw-exact callbacks and accessors, 26 methods) over
`0x48fb90..0x4912d5`, totalling 4,401 bytes, and three file-backed data objects,
all raw exact: the 16-byte GUID `DPSPGUID_MPLAYER` (`0x747400`) and two strings of
26 and 49 bytes (`0x747414`, `0x747434`); four further statics lie in zero-initialised
memory beyond the file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 32 compared, 3,449 bytes compared and 3,449 equal: all 32 identical outside their relocation sites (952 bytes over 238 sites); 6 byte-identical (157 bytes: `EnumDPCallback`, `EnumPlayersCallback`, `EnumSessionsCallback`, `OnDPEnumerate`, `OnConfigureConnection` and `SetSessionDescData`); 0 missing |
| Functions, linked against target | 32 compared, 6 byte-identical (157 bytes), 6 exact with padding (192 bytes); the rest depend on the link |
| Gaps | 5 compared, 5 exact (80 bytes), 0 layout differences |
| Data objects | 3 objects, 91 bytes compared and 91 equal, all 3 byte-identical; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 330 752 |
| Build inputs | `tools/input_audit.py`, three source files of 902 lines: no binary input, byte array, hex literal, number array or inline assembly; no placeholder marker; 2 string literals, both in the reference; 6 host functions besides the entry (5 empty stand-ins; 1 with a body); 2 constant-returning bodies in the candidate and 4 empty inline bodies in the declarations |
| In the ledger | `m5-mod32`: 363 exact bytes gained (157 code bytes, 115 padding/filler bytes, 91 authored data bytes), 4,244 approximate bytes added, no regression; the uncovered gap fell by 115 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirtieth complete module (M5)

The thirtieth module holds the language-manager class `TLanguageMgr` on the framework
root, with 15 functions over 3,410 bytes (`CreateObject`, `GetRuntimeClass`,
constructors, destructor, `Free`, `ReadPrepLUT`, `IsWhite`, `ParseRow`, `Localize`,
`SetLanguage`, `FlushToilet`, `Allocate`, `PickGender` and `StripCodeStr`) and seven
file-backed data objects: a 24-byte runtime-class record (`0x703420`), a 40-byte
10-slot vtable (`0x703460`) and five strings of 13, 9, 9, 2 and 9 bytes (42 bytes,
`0x74be1c..0x74be48`); `gLanguageMgr` lies in zero-initialised memory beyond the
file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 15 compared, 2,838 bytes compared and 2,838 equal: all 15 identical outside their relocation sites (572 bytes over 143 sites); 1 byte-identical (`IsWhite`, 29 bytes); 0 missing |
| Functions, linked against target | 15 compared, 1 byte-identical (29 bytes), 1 exact with padding (32 bytes); the rest depend on the link |
| Gaps | 1 compared, 1 exact (16 bytes), 0 layout differences |
| Data objects | 7 objects, 54 bytes compared and 54 equal: 5 byte-identical (the strings, 42 bytes), 6 exact outside relocations (adding the runtime-class record, 12 plain bytes), 0 missing; the 10-slot vtable has all 40 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 333 312 |
| Build inputs | `tools/input_audit.py`, three source files of 684 lines: no binary input, byte array, hex literal, number array or inline assembly; one placeholder marker in the host and none in the candidate; 5 string literals, each in the reference; 13 host functions besides the entry (10 stand-ins: 7 empty and 3 constant-returning; 3 with a body); no empty or constant body in the candidate and 8 empty inline bodies in the declarations |
| In the ledger | `m5-mod33`: 90 exact bytes gained (29 code bytes, 19 padding/filler bytes, 42 authored data bytes), 3,445 approximate bytes added, no regression; the uncovered gap fell by 19 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-first complete module (M5)

The thirty-first module holds the movie-view class `TMovieView` on the picture base
(156 bytes, 116-slot vtable). It has 16 functions (11 named functions and five
file-scope G* initializers), 1,089 bytes of target code in total (987 bytes in the named
functions and 102 in the initializers), and three data objects: a 24-byte runtime-class
record (`0x7169a8`), a 464-byte 116-slot vtable (`0x7169c8`) and an 11-byte class-name
string (`0x753704`). The five initializer globals lie in zero-initialised memory beyond
the file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 16 compared, 753 bytes compared and 753 equal: all 16 identical outside their relocation sites (336 bytes over 84 sites); 1 byte-identical (`Draw`, 3 bytes); 0 missing |
| Functions, linked against target | 16 compared, 1 byte-identical (3 bytes), 1 exact with padding (16 bytes); the rest depend on the link |
| Gaps | 1 compared, 1 exact (16 bytes), 0 layout differences |
| Data objects | 3 objects, 23 bytes compared and 23 equal: 1 byte-identical (the 11-byte string), 2 exact outside relocations (adding the runtime-class record, 12 plain bytes), 0 missing; the 116-slot vtable has all 464 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 337 408 |
| Build inputs | `tools/input_audit.py`, three source files of 1,787 lines: no binary input, byte array, hex literal, number array or inline assembly; 11 placeholder marker lines in the declarations and host and none in the candidate; 5 string literals, each in the reference; 171 host functions besides the entry (164 stand-ins: 117 empty and 47 constant-returning; 7 with a body); one empty body in the candidate (`Draw`) and 17 empty inline bodies in the declarations |
| In the ledger | `m5-mod34`: 43 exact bytes gained (3 code bytes, 29 padding/filler bytes, 11 authored data bytes), 1,574 approximate bytes added, no regression; the uncovered gap fell by 131 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-second complete module (M5)

The thirty-second module holds the Win32 CD-audio wrapper's 15 free functions over
`0x67b940..0x67bf83` (1,118 bytes: mixer selection, native and wrapper volume calls,
status queries, play, open, close, stop and the empty error stub `_winCdError`) and two
file-backed data objects: the 4-byte integer global `gWinCdMixerDeviceNumber`
(`0x75369c`, value -1) and the 8-byte device-type string `"cdaudio"` (`0x7536f8`);
three compiler string literals used by assertion calls are emitted separately and are
not map data rows. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 15 compared, 978 bytes compared and 978 equal: all 15 identical outside their relocation sites (140 bytes over 35 sites); 1 byte-identical (`_winCdError`, 3 bytes); 0 missing |
| Functions, linked against target | 15 compared, 1 byte-identical (3 bytes), 1 exact with padding (16 bytes); the rest depend on the link |
| Gaps | 0 compared, 0 exact, 0 layout differences |
| Data objects | 2 objects, 12 bytes compared and 12 equal, both 2 byte-identical; 0 missing |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 50 688 |
| Build inputs | `tools/input_audit.py`, three source files of 213 lines: no binary input, byte array, hex literal, number array or inline assembly; no placeholder marker; 3 string literals, each in the reference; one host function besides the entry (one empty stand-in; the host's own entry has a constant-returning body); one empty body in the candidate (`_winCdError`) and none in the declarations |
| In the ledger | `m5-mod35`: 28 exact bytes gained (3 code bytes, 13 padding/filler bytes, 12 authored data bytes), 1,115 approximate bytes added, no regression; the uncovered gap fell by 13 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-third complete module (M5)

The thirty-third module holds the splash-window class `CSplashWnd` on the window base
(68 bytes, 48-slot vtable). It has 21 functions: 13 named functions at
`0x4b59c0..0x4b60f6` (1,358 bytes) and eight unlisted file-scope G* initializers at
`0x4b5860..0x4b599e` (174 bytes), 1,532 bytes of code in total. The six file-backed data
objects are the 8-byte message map (`0x6f69d8`), its 96-byte entry table (`0x6f69e0`),
a 24-byte local floating-point constant pool (`0x6f6a40`), the 192-byte vtable
(`0x6f6a78`) and two strings of 22 and 12 bytes (`0x747c20`, `0x747c3c`); class statics,
two quiet switches and the initializer globals lie in zero-initialised memory beyond the
file. It was built twice in clean builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 21 compared, 1,048 bytes compared and 1,048 equal: all 21 identical outside their relocation sites (484 bytes over 121 sites); 0 raw exact; 0 missing |
| Functions, linked against target | 21 compared, 0 byte-identical; every function carries a host address or call relocation |
| Gaps | 0 compared, 0 exact, 0 layout differences |
| Data objects | 6 objects, 142 bytes compared and 142 equal: 3 byte-identical (the two strings and the 24-byte constant pool, 58 bytes), 4 exact outside relocations (adding the message-map entry table, 84 plain bytes), 0 missing; the message map (8 bytes) and 48-slot vtable (192 bytes) are entirely relocation-masked, 212 relocation bytes in all |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 337 920 |
| Build inputs | `tools/input_audit.py`, three source files of 249 lines: no binary input, byte array, hex literal, number array or inline assembly; one placeholder marker in the host and none in the candidate; 11 string literals, the two in the candidate in the reference and nine host library pragmas not; 8 host functions besides the entry (6 stand-ins: 3 empty and 3 constant-returning; 2 with a body); no empty or constant body in the candidate and 1 empty inline body in the declarations |
| In the ledger | `m5-mod36`: 58 exact bytes gained (all 58 authored data bytes: 34 string bytes and the 24-byte constant pool), 1,828 approximate bytes added, no regression; the uncovered gap fell by 174 bytes (the eight initializers) |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-fourth complete module (M5)

The thirty-fourth module holds the Tech effect lookup: 115 tiny 11-byte Tech-id
initializers at `0x62b5f0..0x62c43b`, `GetEffectArray` (33 bytes at `0x62c450`), the
5-byte jump wrapper `_$E347` (`0x62c490`), the 21,983-byte aggregate table initializer
`_$E346` (`0x62c4b0`) and five G* initializers at `0x633010..0x6330ce`, 123 functions
and 23,388 code bytes in all. It has no file-backed data object: the 114-entry
`techValues` table (`0x760d50..0x764d6f`, 0x4020 bytes) and the private globals and CRT
pointer table lie in zero-initialised memory beyond the file (16,928 bytes of object
BSS). It was built twice in clean builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 123 compared, 5,992 bytes compared and 5,992 equal: all 123 identical outside their relocation sites (17,396 bytes over 4,349 sites); 0 raw exact; 0 missing |
| Functions, linked against target | 123 compared, 1 byte-identical (`_$E347`, 5 bytes), 1 exact with padding (16 bytes); the rest depend on the link |
| Gaps | 1 compared, 1 exact (16 bytes), 0 layout differences |
| Data objects | none file-backed; the 0x4020-byte effect table and private globals are BSS beyond the file |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 90 624 |
| Build inputs | `tools/input_audit.py`, three source files of 310 lines: no binary input, byte array, hex literal, inline assembly, placeholder marker or string literal; 114 numeric arrays (the 114 effect-table rows); no host function besides the entry; no empty or constant body in the candidate and one empty inline body in the declarations |
| In the ledger | `m5-mod37`: 32 exact bytes gained (5 code bytes, 27 padding/filler bytes, no data), 23,383 approximate bytes added, no regression; the uncovered gap fell by 23,382 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-fifth complete module (M5)

The thirty-fifth module holds three display classes: `TDisplayMgr` on the framework
root (36 bytes, 23-slot vtable), `TColorFill` on the adorner base (12 bytes, 17-slot
vtable) and `TGWorldPeeker` on the view base (104 bytes, 105-slot vtable). It has 38
functions (seven unlisted initializers/helpers and 31 named functions) over
`0x532880..0x5336bb`, 2,454 bytes in total, and 13 data objects: three 24-byte
runtime-class records (`0x700f38`, `0x700f50`, `0x700f68`), a 24-byte local constant
pool (`0x700f80`), three vtables of 23, 17 and 105 slots (92, 68 and 420 bytes at
`0x700fb0`, `0x701020`, `0x701078`) and six strings of 13, 11, 12, 33, 9 and 14 bytes
(92 bytes at `0x74b914..0x74b986`). Ten public BSS symbols and hidden BSS objects lie
beyond the file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 38 compared, 1,782 bytes compared and 1,782 equal: all 38 identical outside their relocation sites (672 bytes over 168 sites); 2 byte-identical (`ExamineGWorld` 1 byte and `SetBitDepth` 3 bytes, 4 bytes); 0 missing |
| Functions, linked against target | 38 compared, 2 byte-identical (4 bytes), 2 exact with padding (32 bytes); the rest depend on the link |
| Gaps | 2 compared, 2 exact (32 bytes), 0 layout differences |
| Data objects | 13 objects, 152 bytes compared and 152 equal: 7 byte-identical (six strings and the 24-byte constant pool, 116 bytes), 10 exact outside relocations (adding the three runtime-class records, 12 plain bytes each), 0 missing; the three vtables have all 580 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 353 792 |
| Build inputs | `tools/input_audit.py`, three source files of 2,284 lines: no binary input, byte array, hex literal, number array or inline assembly; 12 placeholder marker lines in the declarations and host and none in the candidate; 183 empty bodies (165 host stubs, 16 declaration inlines, 2 in the candidate: `ExamineGWorld` and `SetBitDepth`); 48 constant-returning host bodies; 10 string literals, each in the reference; 225 host functions besides the entry (213 stand-ins: 165 empty and 48 constant-returning; 12 with a body) |
| In the ledger | `m5-mod38`: 180 exact bytes gained (4 code bytes, 60 padding/filler bytes, 116 authored data bytes), 3,102 approximate bytes added, no regression; the uncovered gap fell by 255 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-sixth complete module (M5)

The thirty-sixth module holds twelve dialog classes derived directly from MFC `CDialog`:
`CGameSetupDialog`, `CDealBookDialog`, `CClientDiplomacyDialog` and
`CBuildingExpansionDialog` with member fields (three `CSliderCtrl`s and a `GameSetup`
pointer; one or two `CString`s) and eight dialogs with no members. It has 67 functions
(59 listed functions, including 8 three-byte `DoDataExchange` bodies, plus the eight
compiler destructor stubs; the 12 `??_E`/`??_G` alias pairs share 12 entries) over
`0x494b10..0x495b07`, 2,291 body bytes, and 36 data objects: twelve 8-byte message maps
(`0x6f1ed8..0x6f2058`), twelve message-entry arrays (ten empty 24-byte sentinels at
`0x6f1ee0..0x6f20b8`, `CGameSetupDialog`'s 48-byte table at `0x6f1ee0` and
`CFlagButtonDialog`'s 96-byte table at `0x6f2058`) and twelve 216-byte (54-slot) vtables
(`0x6f2138..0x6f2d68`, separated by 48-byte linker alignment padding). There is no
runtime-class record and no BSS symbol. It was built twice in clean builds and measured
with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 67 compared, 1,643 bytes compared and 1,643 equal: all 67 identical outside their relocation sites (648 bytes over 162 sites); 10 byte-identical (eight 3-byte empty `DoDataExchange` bodies, `StuffValues` 13 bytes and `OnDoubleclickedOk` 1 byte, 38 bytes); 0 missing |
| Functions, linked against target | 67 compared, 10 byte-identical (38 bytes), 10 exact with padding (160 bytes); the rest depend on the link |
| Gaps | 10 compared, 10 exact (160 bytes), 0 layout differences |
| Data objects | 36 objects, 368 bytes compared and 368 equal: 10 byte-identical (the ten 24-byte empty message-entry sentinels, 240 bytes), 12 exact outside relocations (adding the two non-empty message-entry tables, 44 and 84 plain bytes), 0 missing; the twelve 8-byte message maps and twelve 216-byte vtables are all pointer-masked (2,592 bytes) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 337 920 |
| Build inputs | `tools/input_audit.py`, three source files of 394 lines: no binary input, byte array, hex literal, number array, inline assembly, placeholder marker or string literal; 18 empty bodies (17 in the candidate, one host stand-in), no constant-returning body; one host function besides the entry (one empty stand-in) |
| In the ledger | `m5-mod39`: 560 exact bytes gained (38 code bytes, 282 padding/filler bytes, 240 authored data bytes), 5,085 approximate bytes added, no regression; the uncovered gap fell by 322 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-seventh complete module (M5)

The thirty-seventh module holds six picture classes on the framework picture hierarchy:
`TNoHilitePicture` on `TPicture` (152 bytes, 117-slot vtable),
`TBackgroundPicture` on `TNoHilitePicture` (156 bytes, 118 slots),
`TColorKeyPicture` on `TNoHilitePicture` (156 bytes, 117 slots),
`TMegaPicture` on `TNoHilitePicture` (176 bytes, 119 slots),
`TOffLimitsPicture` on `TPicture` (152 bytes, 117 slots) and
`TClickClosePicture` on `TNoHilitePicture` (152 bytes, 117 slots). It has 49 functions
(43 listed functions plus six unlisted 5-byte destructor tail jumps) over
`0x5c77f0..0x5c8a4a`, 3,154 body bytes, and 18 data objects: six 24-byte runtime-class
records (`0x70b648..0x70b6d8`), six vtables of 468, 472, 468, 476, 468 and 468 bytes
(2,820 bytes at `0x70b718..0x70c40c`) and six class-name strings of 19, 18, 13, 17, 20
and 17 bytes (104 bytes at `0x74dbb0..0x74dc2d`). There is no BSS symbol. It was built
twice in clean builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 49 compared, 2,498 bytes compared and 2,498 equal: all 49 identical outside their relocation sites (656 bytes over 164 sites); 3 byte-identical (`Hilite` 1 byte and the two `SetMode` overloads, 84 bytes; 85 bytes in all); 0 missing |
| Functions, linked against target | 49 compared, 3 byte-identical (85 bytes), 3 exact with padding (112 bytes); the rest depend on the link |
| Gaps | 3 compared, 3 exact (48 bytes), 0 layout differences |
| Data objects | 18 objects, 176 bytes compared and 176 equal: 6 byte-identical (the six class-name strings, 104 bytes), 12 exact outside relocations (adding the six 24-byte runtime-class records, 12 plain bytes each), 0 missing; the six vtables have all 2,820 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 346 624 |
| Build inputs | `tools/input_audit.py`, three source files of 2,017 lines: no binary input, byte array, hex literal, number array, inline assembly, placeholder marker or empty/constant body in the candidate; 147 empty bodies (131 host stubs, 16 declaration inlines) and 47 constant-returning host bodies; 5 string literals, each in the reference; 190 host functions besides the entry (178 stand-ins: 131 empty and 47 constant-returning; 12 with a body) |
| In the ledger | `m5-mod40`: 264 exact bytes gained (85 code bytes, 75 padding/filler bytes, 104 authored data bytes), 6,033 approximate bytes added, no regression; the uncovered gap fell by 105 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-eighth complete module (M5)

The thirty-eighth module holds ten dialog classes: `CSplitDialog` (116 bytes, 56-slot
vtable), eight concrete dialogs derived from it (`CWarpToPhaseDialog`,
`CConductDiplomacyDialog`, `CSwitchGPsDialog`, `CRunOffTurnsDialog`,
`CPenniesFromHeavenDialog`, `CPeekAtDibDialog`, `CPeekAtGWorld1Dialog` and
`CLanguageDialog`) and `CPickAPeekDialog` directly on MFC `CDialog` (54-slot vtable).
It has 62 functions (61 listed functions plus the unlisted 5-byte destructor tail jump
`??1CPickAPeekDialog`; the 76 map rows include 14 `??_E`/`??_G` alias pairs) over
`0x489040..0x48a85e`, 4,156 body bytes, and 28 data objects: nine 8-byte message maps
(`0x6f07f0..0x6f0928`), nine message-entry arrays (eight empty 24-byte sentinels raw
exact at `0x6f07f8..0x6f093f` and `CPeekAtDibDialog`'s 72-byte table at `0x6f0878`)
and ten vtables (nine 224-byte and one 216-byte, 2,232 bytes at `0x6f09a8..0x6f1410`).
There is no BSS symbol. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 62 compared, 3,032 bytes compared and 3,032 equal: all 62 identical outside their relocation sites (1,124 bytes over 281 sites); 3 byte-identical (`DoDataExchange@CPeekAtDibDialog`, `OnLButtonDblClk` and `DoDataExchange@CWnd`, 3 bytes each, 9 bytes); 0 missing |
| Functions, linked against target | 62 compared, 3 byte-identical (9 bytes), 3 exact with padding (48 bytes); the rest depend on the link |
| Gaps | 2 compared, 2 exact (32 bytes), 1 layout difference (host COMDAT ordering after `DoDataExchange@CPeekAtDibDialog`, not compared) |
| Data objects | 28 objects, 256 bytes compared and 256 equal: 8 byte-identical (the eight 24-byte empty message-entry sentinels, 192 bytes), 9 exact outside relocations (adding `CPeekAtDibDialog`'s 72-byte message-entry table, 64 plain bytes), 0 missing; the nine 8-byte message maps and ten vtables are all pointer-masked (9 maps and 9 vtable bodies 224 bytes, 1 of 216 bytes, 2,232 vtable bytes) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 341 504 |
| Build inputs | `tools/input_audit.py`, three source files of 453 lines: no binary input, byte array, hex literal, number array, inline assembly or string literal; one placeholder marker line in the host; 12 empty bodies (8 in the candidate, one base-class inline constructor in the declarations, three host stand-ins); 7 constant-returning host bodies; 12 host functions besides the entry (10 stand-ins: 3 empty and 7 constant-returning; 2 with a body) |
| In the ledger | `m5-mod41`: 272 exact bytes gained (9 code bytes, 71 padding/filler bytes, 192 authored data bytes), 6,523 approximate bytes added, no regression; the uncovered gap fell by 76 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Thirty-ninth complete module (M5)

The thirty-ninth module holds eight dialog and cluster classes: seven test dialogs
derived from `TDialogView` (`TGameSetupDialog`, `TMinorTradeBidsDialog`,
`TRelationshipDialog`, `TMinorRelationshipDialog`, `TGPTreatyDialog`,
`TMinorTreatyDialog` and `TAutomatedPlayDialog`, 100 bytes each with 105- or
106-slot vtables) and `TMapEditCluster` on `TCluster` (140 bytes, 116-slot vtable).
It has 43 functions (34 listed functions plus nine unlisted 5-byte tail-jump
stubs for the eight `??1T*` destructors and `TGameSetupDialog::Close`; the 51 map
rows include eight `??_E`/`??_G` alias pairs) over `0x641120..0x642f61`, 5,609
body bytes, and 25 data objects: eight 24-byte runtime-class records
(`0x712ce8..0x712da8`), eight vtables (six of 424 bytes, `TMapEditCluster` 464
bytes and `TAutomatedPlayDialog` 420 bytes; 3,428 bytes at `0x712e10..0x713de4`)
and nine class-name/source strings of 21, 19, 16, 25, 20, 22, 16, 17 and 34 bytes
(190 bytes at `0x7516bc..0x7517a2`). There is no BSS symbol. It was built twice in
clean builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 43 compared, 4,141 bytes compared and 4,141 equal: all 43 identical outside their relocation sites (1,468 bytes over 367 sites); 1 byte-identical (`StuffValues@TGameSetupDialog` 1 byte); 0 missing |
| Functions, linked against target | 43 compared, 1 byte-identical (1 byte), 1 exact with padding (16 bytes); the rest depend on the link |
| Gaps | 1 compared, 1 exact (16 bytes), 0 layout differences |
| Data objects | 25 objects, 286 bytes compared and 286 equal: 9 byte-identical (the nine strings, 190 bytes), 17 exact outside relocations (adding the eight runtime-class records, 12 plain bytes each), 0 missing; the eight vtables have all 3,428 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 369 152 |
| Build inputs | `tools/input_audit.py`, three source files of 2,829 lines: no binary input, byte array, hex literal, number array, inline assembly or reference sequence; 53 string literals, each in the reference; 53 placeholder marker lines in the declarations and host and none in the candidate; 251 empty bodies (234 host, 16 declaration inlines, 1 candidate: `StuffValues@TGameSetupDialog`); 79 constant-returning host bodies (including the entry's own); 333 host functions besides the entry (312 stand-ins and 21 with a body) |
| In the ledger | `m5-mod42`: 222 exact bytes gained (1 code byte, 31 padding/filler bytes, 190 authored data bytes), 9,228 approximate bytes added, no regression; the uncovered gap fell by 76 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Fortieth complete module (M5)

The fortieth module holds five power-proxy classes on the country hierarchy:
`TProxyGreatPower`, `THostGreatPower`, `TClientGreatPower` and `TRemoteGreatPower` on
`TGreatPower` (sizes `0xcd0`/`0xcd4`/`0xcd0`/`0xcd0`, vtables of 216, 216, 216 and 217
slots (864, 864, 864 and 868 bytes)) and `TRemoteMinor` on `TMinor` (size `0x3bc`,
50-slot/200-byte vtable). It has 80 functions (nine file-scope geometry/flag/period
initializers at `0x584f60..0x5850c0` and 71 unique map functions from `0x5850e0`;
the 76 map rows include five `??_E`/`??_G` alias pairs) over `0x584f60..0x58683f`,
3,773 body bytes, and 15 data objects: five 24-byte runtime-class records
(`0x705dc0..0x705e38`), five vtables of 864, 864, 864, 868 and 200 bytes (3,660 bytes
at `0x705e70..0x706f80`) and five class-name strings of 13,18,18,16 and 17 bytes
(82 bytes at `0x74cca4..0x74cd09`). File-scope initializer globals and manager
pointers lie in zero-initialised memory beyond the file. It was built twice in clean
builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 80 compared, 2,849 bytes compared and 2,849 equal: all 80 identical outside their relocation sites (924 bytes over 231 sites); 28 byte-identical (70 bytes); 0 missing |
| Functions, linked against target | 80 compared, 28 byte-identical (70 bytes), 28 exact with padding (448 bytes); the rest depend on the link |
| Gaps | 23 compared, 23 exact (368 bytes), 5 layout differences (host COMDAT ordering, not compared) |
| Data objects | 15 objects, 142 bytes compared and 142 equal: 5 byte-identical (the five strings, 82 bytes), 10 exact outside relocations (adding the five runtime-class records, 12 plain bytes each), 0 missing; the five vtables have all 3,660 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 366 592 |
| Build inputs | `tools/input_audit.py`, three source files of 1,128 lines: no binary input, byte array, hex literal, number array, inline assembly, placeholder marker or reference sequence; 2 string literals, both in the reference; 17 empty and 9 constant-returning bodies in the candidate, 11 empty inline bodies in the declarations and 304 empty and 19 constant-returning bodies over the three files; 292 host functions besides the entry (286 stand-ins and 6 with a body) |
| In the ledger | `m5-mod43`: 898 exact bytes gained (70 code bytes, 746 padding/filler bytes, 82 authored data bytes), 7,483 approximate bytes added, no regression; the uncovered gap fell by 931 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Forty-first complete module (M5)

The forty-first module holds the resource manager `CResourceMgr` (palette pointer at
+0, `ResourceMapById` at +4, `ResourceMapByPtr` at +0x20, four art-library handles at
+0x3c and the string-library handle at +0x4c) with its free helpers and the MFC `CMap`
template methods. It has 41 functions (26 named map functions plus 15 `CMap` COMDAT
methods; the 43 map rows include two `??_E`/`??_G` alias pairs) over
`0x4ae070..0x4b0a64`, 8,022 body bytes, and 8 data objects: two 24-byte `CMap` vtables
(`0x6f6838` and `0x6f6850`) and six strings of 50, 14, 7, 8, 27 and 5 bytes (111 bytes
at `0x747b48..0x747bcd`). Two file-static quiet flags lie beyond the file. It was
built twice in clean builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 41 compared, 6,950 bytes compared and 6,950 equal: all 41 identical outside their relocation sites (1,072 bytes over 268 sites); 8 byte-identical (318 bytes); 0 missing |
| Functions, linked against target | 41 compared, 8 byte-identical (318 bytes), 8 exact with padding (416 bytes); the rest depend on the link |
| Gaps | 7 compared, 7 exact (160 bytes), 0 layout differences |
| Data objects | 8 objects, 119 bytes compared and 119 equal: 6 byte-identical (the six strings, 111 bytes), 8 exact outside relocations (adding the two 24-byte `CMap` vtables, 4 plain bytes each), 0 missing; the two vtables have 40 pointer bytes masked (20 each) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 346 624 |
| Build inputs | `tools/input_audit.py`, three source files of 518 lines: no binary input, byte array, hex literal, number array, inline assembly, constant-returning body or reference sequence; 4 string literals, each in the reference; 3 placeholder marker lines (one in each file); 12 empty bodies (3 candidate, 5 declaration inlines, 4 host stand-ins); 13 host functions besides the entry (4 stand-ins and 9 with a body) |
| In the ledger | `m5-mod44`: 687 exact bytes gained (318 code bytes, 258 padding/filler bytes, 111 authored data bytes), 7,752 approximate bytes added, no regression; the uncovered gap fell by 258 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Forty-second complete module (M5)

The forty-second module holds `TNewGameCommand`, `TAmbitApplication` (84 bytes) and
`TAmbitFileBasedDocument` (15-slot vtable on `TFileBasedDocument : TDocument`) with
console helpers and the document read/write paths. It has 52 functions (18 file-scope
initializers and 34 named functions, including the unlisted `DismissAllWindows` virtual
at `0x4b6e10`) over `0x4b63d0..0x4b7bb1`, 4,213 body bytes, and 11 data objects: three
24-byte runtime-class records (`0x6f6b78`, `0x6f6b90`, `0x6f6ba8`), two vtables of 48
and 60 bytes (`0x6f6bf0`, `0x6f6c30`) and six strings/global rows (three class-name
strings, `gLoadVersion`, `Bogus Save File`, and the 28-byte source path; 106 bytes at
`0x747c4c..0x747cc8`). Application and document globals lie in zero-initialised memory
beyond the file. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 52 compared, 3,037 bytes compared and 3,037 equal: all 52 identical outside their relocation sites (1,176 bytes over 294 sites); 7 byte-identical (34 bytes); 0 missing |
| Functions, linked against target | 52 compared, 7 byte-identical (34 bytes), 7 exact with padding (112 bytes); the rest depend on the link |
| Gaps | 7 compared, 7 exact (112 bytes), 0 layout differences |
| Data objects | 11 objects, 142 bytes compared and 142 equal: 6 byte-identical (the three class-name strings, `gLoadVersion`, `Bogus Save File` and source path, 106 bytes), 9 exact outside relocations (adding the three runtime-class records, 12 plain bytes each), 0 missing; the two vtables have all 108 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 356 864 |
| Build inputs | `tools/input_audit.py`, three source files of 1,332 lines: no binary input, byte array, hex literal, number array, inline assembly, placeholder marker or reference sequence; 12 string literals, each in the reference; 194 empty bodies (179 host, 9 declaration inlines, 6 candidate) and 28 constant-returning bodies (26 host, 2 candidate); 220 host functions besides the entry (205 stand-ins and 15 with a body) |
| In the ledger | `m5-mod45`: 330 exact bytes gained (34 code bytes, 190 padding/filler bytes, 106 authored data bytes), 4,359 approximate bytes added, no regression; the uncovered gap fell by 585 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Forty-third complete module (M5)

The forty-third module holds the army and civilization roster list and line views:
`TGarrisonView`, `TArmyUnitLine`, `TArmyUnitView`, `TArmyCheckBox`, `TSuperArmyRoster`,
`TMiniArmyLine`, `TMiniArmyView`, `TSuperCivRoster`, `TMiniCivLine` and `TMiniCivView`.
It has 82 functions (75 named functions and 7 file-scope dynamic initializers) over
`0x4c2fb0..0x4c7725`, 13,397 body bytes, and 36 data objects: ten 24-byte runtime-class
records (`0x6f7308..0x6f73f8`), nine vtables of 48, 420, 480, 452, 48, 460, 452, 48 and
460 bytes (2,868 bytes at `0x6f7460..0x6f818c`) and seventeen strings (210 bytes). There
is no BSS symbol. It was built twice in clean builds and measured with
`tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 82 compared, 10,709 bytes compared and 10,709 equal: all 82 identical outside their relocation sites (2,688 bytes over 672 sites); 10 byte-identical (346 bytes); 0 missing |
| Functions, linked against target | 82 compared, 10 byte-identical (346 bytes), 10 exact with padding (346 bytes); the rest depend on the link |
| Gaps | 5 compared, 5 exact (121 bytes), 5 layout differences (host COMDAT ordering, not compared) |
| Data objects | 36 objects, 330 bytes compared and 330 equal: 17 byte-identical (strings, 210 bytes), 27 exact outside relocations (adding the ten runtime-class records, 12 plain bytes each), 0 missing; the nine vtables have all 2,868 bytes relocation-masked |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 421 376 |
| Build inputs | `tools/input_audit.py`, three source files of 3,625 lines: no binary input, byte array, hex literal, number array, inline assembly or reference sequence; 12 string literals, 11 in the reference; 10 placeholder marker lines in the declarations and host and none in the candidate; 371 empty bodies (337 host, 32 declaration inlines, 2 candidate) and 63 constant-returning bodies (host); 450 host functions besides the entry (400 stand-ins and 50 with a body) |
| In the ledger | `m5-mod46`: 677 exact bytes gained (346 code bytes, 121 padding/filler bytes, 210 authored data bytes), 16,159 approximate bytes added, no regression; the uncovered gap fell by 290 bytes |

The module is complete by the reporting rule: every compared function is identical outside
its relocation sites and nothing is missing.

## Forty-fourth complete module (M5)

The forty-fourth module holds the page-view unit's classes: `TLineData`, `TBook`,
`TPageCorner`, `TPageView` (on the framework page-view base, a 448-byte vtable of 112
slots), `TPictureLine` and `TTextLine` (48-byte vtables of 12 slots). It has 47 functions
(all named map functions; no file-scope initializer) over `0x5c4630..0x5c5877`, 3,159 body
bytes, and 16 data objects: six 24-byte runtime-class records (`0x7098b8..0x709930`), four
vtables of 48, 448, 48 and 48 bytes (`0x709988..0x709c58`) and six class-name strings
(57 bytes at `0x74da60..0x74daa9`). There is no BSS symbol. It was built twice in clean
builds and measured with `tools/module_evidence.py`:

| Measure | Result |
| --- | --- |
| Functions, object against target | 47 compared, 2,699 bytes compared and 2,699 equal: all 47 identical outside their relocation sites (460 bytes over 115 sites); 13 raw exact |
| Functions, linked against target | 47 compared, 13 byte-identical (1,073 bytes), 13 exact with padding (1,184 bytes); the rest depend on the link |
| Gaps | 13 compared, 13 exact (384 bytes), no layout difference |
| Data objects | 16 objects, 129 bytes compared and 129 equal: 6 byte-identical (the six class-name strings, 57 bytes), 6 more exact outside relocations (the six runtime-class records, 72 plain bytes), 4 made of link-dependent addresses (the vtables) |
| The two builds | objects differ in 1 byte (COFF timestamp), linked images in 1 of 352 768 |
| Build inputs | `tools/input_audit.py`, three source files of 2,158 lines: no binary input, byte array, hex literal, number array, inline assembly or reference match; 9 string literals, all in the reference; 10 placeholder marker lines in the declarations and host and none in the candidate |
| In the ledger | `m5-mod47`: 1,625 exact bytes gained (1,073 code bytes, 495 padding/filler bytes, 57 authored data bytes), 2,822 approximate bytes added, no regression; the uncovered gap fell by 500 bytes |

The sole residual, `?SetTheTextStyle@TTextLine@@QAEXFFFFFF@Z`, closed on 2026-12-30: the
candidate kept the function's local `RGBColor` in the dead incoming argument slot while the
target allocates a dedicated four-byte frame (`push ecx` ... `pop ecx`). Storing
`alpha = 0` first in `RGBColor::SetBig` gives the color object a definition that reads no
argument, so every argument slot overlaps the color's live range, the compiler's
dead-argument-slot scavenge has no eligible slot and the dedicated frame appears; the
emitted stream then matches the target byte for byte.

## Whole-file classification (M5 C1)

`tools/classify.py` partitions the pinned file from its own layout, the jump table and the
analyzer's function listing, and from the byte values of what is left in the code section.
Every byte gets exactly one class, and the tool checks that the partition covers the file
without gap or overlap. A class says what a byte is in the file, not who wrote it or whether
a build reproduces it.

| Class | Bytes | Share |
| --- | --- | --- |
| Headers: DOS stub with the Rich header, PE headers, section table | 664 | 0.02% |
| Header fill up to the file alignment | 360 | 0.01% |
| Code: jump table (7 846 stubs) | 39 230 | 1.0% |
| Code: function bodies (15 793 listed functions) | 2 068 664 | 51.4% |
| Code: `NOP` slot padding | 70 298 | 1.7% |
| Code: `INT3` filler | 732 924 | 18.2% |
| Code: undiscovered, claimed by no listed function | 134 339 | 3.3% |
| Data: read-only (`.rdata`) | 370 685 | 9.2% |
| Data: writable, on disk (`.data`) | 87 040 | 2.2% |
| Imports (`.idata`) | 15 497 | 0.4% |
| Resources | 265 745 | 6.6% |
| Relocation records | 237 152 | 5.9% |
| Section fill beyond the virtual sizes | 1 722 | 0.04% |
| Trailing bytes after the last section | 0 | 0 |
| **File** | **4 024 320** | 100% |

**The code section.** Of its 3 045 888 bytes on disk, 67.9% lie in function bodies and
26.4% are padding: `NOP` slot padding of at most 15 bytes after a function, and `INT3`
filler of 16 bytes or more between functions or at the end of a stretch of code. 4.4% are
undiscovered and 1.3% is the jump table. Five `INT3` bytes precede the table; 39 245 follow
it before three unlisted functions of 21 bytes each and the first listed function body. A
shorter `INT3` run inside a stretch of code is not counted as filler, and zero bytes are
never padding.

**Undiscovered bytes.** 134 339 bytes in 4 147 stretches. 77 404 of them lie in stretches
of 64 bytes or more, whole functions the analyzer did not define, most likely because
nothing it followed reaches them; the longest is 21 983 bytes. Seventeen stretches are three
bytes or fewer. Some of it may be data that the compiler placed in the code section.

**Overlapping bodies.** Ten pairs of listed bodies overlap, 251 bytes in all, where the
analyzer's body of one function runs into the entry of the next. Each such byte belongs to
the body that starts last.

**Memory that is not in the file.** The writable data section declares 70 468 bytes more
than it stores; the loader zero-fills them. This is where uninitialized globals live,
among them the first module's eight objects. A further 9 404 bytes of alignment fill
separate the sections in memory. Neither kind has a file offset, so no ledger range can own
them. In the other direction, 2 082 file bytes are never loaded: the header fill and the
ends of five sections, all zero. The image size in the header (4 104 192) equals the loaded
file bytes plus both kinds of fill.

**Zero bytes in the file.** Of the writable data on disk 47 355 of 87 040 bytes are zero;
of the read-only data 187 213 of 370 685; of the resources 153 750 of 265 745.

**Reconciliation with the ledger** (`tools/reconcile.py`), at the revision `m5-c1`. Every
one of the 15 867 ranges of that ledger falls into one class, and its kind agrees with
that class. The 937 092 bytes that lie in no range are, by class, 732 700 bytes of `INT3`
filler, 70 227 of `NOP` padding and 134 165 of undiscovered code. The 29 overlapping
ranges are 21 pairs with identical bounds, the analyzer's body underneath the verified
member, and 8 data objects inside their section's range. No partial overlap is left.

**What the reconciliation corrected.** In the previous revision the jump table's range was
6 bytes wider than the table, and its 39 236 bytes were recorded as exact although they had
never been compared with a build; each stub holds an address the linker fills in. They are
now `approximate` with linker origin. The change is declared in the ledger with its reason,
so the comparison with the previous revision reports it as a reclassification and not as a
regression. The section ranges included the file-alignment fill beyond their sections'
virtual sizes, 1 289 bytes in four sections; the fill is now recorded apart.

Reproducible local check:

```sh
python3 tools/classify.py --exe "<pinned executable>" --functions <baseline functions.csv> \
    --expect-sha256 <digest of the pinned executable> --out <private listing.json> --summary <public summary.json>
python3 tools/reconcile.py --classification <private listing.json> --ledger <ledger.json> \
    --out <private reconciliation.json> --summary <public summary.json>
```

### A third analysis configuration

The baseline analysis (configuration A) finds function entries by itself; configuration B
additionally defines a function at every target of the jump table before the analysis
starts. A third configuration, C, also defines one at the start of each of the 4 147
undiscovered code stretches (`tools/ghidra/run_baseline.py --seed-ilt --seed-file`). Under
this linker's layout a stretch that is not padding begins after padding or filler, so its
first byte is where a function starts. The script created 3 906 functions there (236
addresses already had one, 5 could not be disassembled).

| | A: default | B: jump table seeded | C: B and stretch starts seeded |
| --- | --- | --- | --- |
| Analyzer-defined functions | 13 581 | 15 793 | 19 720 |
| Eligible entries with the jump table | — | 16 027 | 19 954 |
| Body bytes over code bytes that are not padding | 89% (M1 estimate) | 2 068 664 of 2 242 233 (92.3%) | 2 177 815 of 2 243 051 (97.1%) |
| Undiscovered code | — | 134 339 bytes in 4 147 stretches | 26 006 bytes in 488 stretches |
| Decompiled without error or timeout | 13 580 | 15 787 | 19 708 |

**What the new entries are.** 3 939 entries are new and 12 of B disappeared inside larger
bodies. The new ones behave like code: they open with the usual first instructions of small
functions and initializers (`mov` of an address or a constant, zeroing, exception frames,
floating-point loads) and end in a return or a tail jump. Of 423 library functions known by
their bytes that B had not defined, 315 now have exactly the known size.

**Limits.** 7 new entries fail to decompile and 26 are at most two bytes long. Where the
image has no padding between functions, in library-like regions, a seeded entry covers a
whole run of functions: the largest new body is 21 983 bytes. So C finds code more
completely than it finds functions.

**Reproduced on two sites.** The pass ran on the second site and here with the same Ghidra
and JDK versions: identical entry sets and sizes; one body of 29 KB timed out on one site
and decompiled on the other. The measures of the ledger and of the build report stay on
configuration B; C is reported beside them, with its definition.

## Libraries, run-time, imports, resources and build inputs (M5 C2)

**Which libraries.** The game's MFC and C run-time code comes from the libraries of
Visual C++ 5.0 as shipped, not from the Service Pack 3 versions. `tools/libmatch.py`
searches every function of the toolchain's static libraries in the code of the image,
leaving open the positions each function's own relocations mark as link-dependent. Of
7 550 functions that exist in both library sets, 503 differ in their bytes, and 104 of
those are in the image. For every one of the 104 the image holds the RTM bytes (79 MFC,
25 CRT); the SP3 bytes of none of them occur anywhere in the image. The linker is the SP3
one (5.10.7303), so the original machine had a mixed installation, as the Rich header had
already hinted (no SP3 resource converter among its objects).

**Library code located.** 2 984 library functions, 182 213 bytes, 6.0% of the mapped
bytes of the code section: 1 099 from MFC (104 661 bytes), 397 from the C run-time
(76 813) and 96 from the C++ run-time (10 702). 160 667 of these bytes lie inside analyzed
function bodies and 18 776 in code the analyzer did not define. This is a lower bound:
4 361 library functions are too short to attribute by content (eight comparable bytes and
a run of six are required), 1 399 have bytes that occur at several places, and 406 more
were found only inside other functions, inlined or coincidental, and are not counted. A
match is outside the link-dependent bytes and is never exact credit: in the ledger these
ranges have library origin and the status approximate.

Two rules keep false attributions out. The comparable bytes of a short function can occur
inside the code of a longer one (a 16-byte character test inside a 42-byte one), so a
located function may not overlap a longer located function, and it must start where a
function body or an undiscovered stretch starts.

**Start-up.** The entry point is the multithreaded C run-time's `WinMainCRTStartup`
(432 bytes), located in both library versions. It calls MFC's `WinMain`, also located. The
run-time's initialization and exit path (`__cinit`, `_initterm`, `_exit`, `__exit`,
`_doexit`) is located as well.

**Imports.** `tools/imports.py` accounts for the whole import section: a 15 497-byte
section, 14 DLLs, 483 imports (478 by name with their hint values, 5 by ordinal), and 727
slots in the import address table (2 908 bytes): the 483 imports, 14 terminators and 230
zero slots of padding. The padding follows one rule for all 14 DLLs: after each DLL's
imports the incremental link left `10 + floor(entries / 5)` zero slots. The descriptor
table is not in memory order. In the code, 490 six-byte thunks jump through that table
(2 940 bytes) and 1 896 call sites call through it; every one resolves to an import, so
each has a DLL and a function or ordinal. The analyzer had defined only 3 of the thunks as
functions.

**Which import libraries.** Hint values and by-ordinal imports are set by the import
libraries the game was linked from, so they identify them. The ten system DLLs match the
import libraries of Visual C++ 5.0: 458 of 458 named hints and 3 of 3 ordinals. The three
DirectX DLLs match the **DirectX 6 SDK** and no other set tried: its DirectDraw library
carries the two hint values found in the image, one of the two functions does not exist in
the DirectX 5 libraries, and DirectSound is imported by ordinal there as in the image,
whereas the DirectX 5 and the VC 5 libraries import it by name. `_INMM.dll` is `WINMM`: all
18 of its hint values equal those of the VC 5 `WINMM` library, and the image holds no other
trace of the name. A matching link therefore needs the VC 5 system import libraries and
the DirectX 6 SDK import libraries. Checked here on the original packages and again, with
the same result, on the second site.

**Resources.** 303 entries in nine types: 143 cursors and 142 cursor groups, 8 icons and
3 icon groups, 1 bitmap, 1 menu, 4 dialogs, 4 string tables and the version information.

**Linker-produced regions.** Headers of 664 bytes and 360 bytes of header fill; the jump
table of 7 846 stubs; 97 705 relocation records in 202 592 bytes (the relocation section is
padded to 237 152); 1 722 bytes of section fill. None of these comes from source text: a
build reproduces them by linking the same inputs in the same order, which is the open
question of M6.

**Build inputs.** `tools/input_audit.py` scanned the three source files of each module (370
and 213 lines) and recorded the MFC library, the compiler and the linker by digest. It found
no byte array, no string written in hex escapes, no inline assembly and no numeric table:
nothing is copied from the reference. It lists 4 comment lines that mark placeholders and
11 bodies that are empty or return a constant. Seven are the host's stand-ins for
functions of other modules, which are not compared. Four are in the candidate itself,
where they are verified members with genuinely empty bodies. The class names that the
runtime-class records need enter through the toolchain's macros, not through string
literals in the candidate.

Reproducible local check:

```sh
python3 tools/libmatch.py --exe "<pinned executable>" --expect-sha256 <digest of the pinned executable> \
    --library rtm=<MFC library of the base product> --library sp3=<MFC library of the service pack> \
    --library <C run-time library> --classification <private listing.json> \
    --out <private match.json> --summary <public summary.json>
python3 tools/input_audit.py --source <candidate sources> --input <library> --target "<pinned executable>" \
    --out <private audit.json> --summary <public summary.json>
```

## Build report (M5 C3)

`tools/build_report.py` assembles the public summaries of the other tools into one public
report and states, for each measure, how its denominator was obtained. Bytes are counted
once, authored and linker-produced coverage are kept apart, and a measure without an input
is reported as unknown, never as zero. Current report, revision `m5-mod48`:

| Measure | Result | Numerator and denominator |
| --- | --- | --- |
| Exact functions over known functions | **247 of 16 027** (in the forty-four compared modules' scope 247 of 1 624; 1 600 of 1 624 identical outside their relocation sites) | functions byte-identical to their target ranges in the linked images of two clean builds, over the eligible entries (jump-table targets and analyzer-defined functions); functions the analyzer never defined are in no denominator |
| Exact code bytes over target code bytes | **6 855** authored function bytes and **6 228** bytes of linker-produced padding and filler, of 3 045 455 mapped code bytes (2 242 233 without padding) | ledger bytes with status exact, counted once, by origin; code section from the classification |
| Library code located | 182 213 of 3 045 455, approximate and never exact | functions of the libraries searched located by their bytes |
| Import thunks attributed | **490 of 490** (483 distinct import slots) | thunks in the code that jump through an import slot, over such thunks found; `imports.py` |
| Import-table slots accounted | **727 of 727**: 483 imports, 14 terminators, 230 padding slots | slots that are an import, a terminator or zero padding, over the slots of the directory; `imports.py` |
| Exact data bytes | **4 353** of 457 725 | ledger bytes with status exact and authored origin; read-only and writable data of the file |
| Modules complete | **43**, each confirmed in two clean builds that agree; one (the framework's user-interface core) is compared with open differences (333 functions: 309 identical outside relocations, 97 byte-identical; 24 differ and 3 not emitted) | one unit whose every function and data object was compared and whose every function is identical to the target outside its relocation sites; the number of the game's translation units is not established |
| Unresolved bytes | 2 886 862 of 4 024 320 | bytes in no exact or approximate ledger range: 1 907 997 in function bodies, 473 222 in data and imports, 265 745 in resources, 237 152 relocation records, 2 746 headers and fill |
| Uncovered bytes | 885 670 | bytes in no ledger range at all: 729 020 of `INT3` filler, 67 969 of `NOP` padding, 88 681 of undiscovered code |
| Regressions | **0** of 17 512 exact bytes of the previous revision; 0 reclassified, 0 gained | ledger comparison from `m5-mod47` to `m5-mod48` |
| Differing file bytes | unknown | no build of the whole image exists |

**Confirmed on two sites.** Here, the numbers of both modules were derived again from the
outputs of their clean builds with `tools/module_evidence.py`; they are identical to the
records, function by function and byte by byte. On a second site, an isolated cloud machine
with another Linux distribution and another Wine version, the procedure was repeated from
the recorded steps: the toolchain was assembled again from the original packages and checked
file by file against recorded digests (2 116 files, no difference), and the first module
gave the same results; its linked image differs from the local one in two bytes of 337 408,
both in the timestamp field. The second module was produced on that site and checked here
before it counted: its members are the unit's functions in the target (the analyzer's
entries and sizes, each ending in padding and filler, and every map symbol of the unit on a
member); its source was built here twice and gives the same results, and the linked images
of the two sites differ in one byte each, the timestamp.

**A correction to the data count.** The zero bytes before a vtable had been counted as
authored data since M4. They are in no section of any object file and appear in the linked
output only: the linker produces them. They have been recorded with linker origin from
`m5-mod3` on, in every module. Authored exact data is therefore 114 bytes (26 and 24 in the
first module, 9 in the second, 55 in the third), and 68 bytes of linker-produced filler in
the data sections are exact apart from them (8, 8 and 52). By what rule the linker chooses
their number is not established: the game's image has 24 such bytes before the first module's
first vtable where the rebuild has 16, and 32 before the third module's first vtable where
the rebuild has 24.

**What this does not say.** Forty-two modules of an unknown number are complete and one is compared with open differences; 1.46% of the eligible functions are exact. The report makes the size of the remainder visible; it does not reduce it. The residual bytes above are the work list of the module cycle, tracked by class until each range is resolved.

**Revalidated after the review of 2026-12-27.** The review found that the build report
compared the two ledgers with each other but not with the reported executable and revision
(R1), and that it took a module's label at face value: one summary under two labels doubled
a module, and one file supplied twice passed for two clean builds (R2). The three published
build reports (`m5-c2`, `m5-mod3`, `m5-mod4`) and the evidence report of `m5-mod4` were
produced again with the corrected tools from the same kept builds. **Every number is
unchanged**: the ledgers are those of the reported executable and revisions, and each module
had two distinct files under one label. What changed is what the report can show. The public
module summaries now carry an identity block (digests of the module's scope, of the object
file and of the linked image), and it confirms what the labels had asserted: the two clean
builds of each module cover one scope and have distinct objects and linked images, and the
three modules are three distinct scopes. The report records this in `module_identity` and
`build_independence`; a summary without identifiers is reported as resting on its label with
the independence of its builds unverified. The retained inputs were checked as well: the
pinned executable is byte-identical to its manifest. The manifest's free-text label is empty
and no earlier copy exists; the tool used to rewrite a stored manifest on every comparison
run, so a label may have been lost that way, which cannot be confirmed. Its identity fields
depend only on the file bytes and are unaffected. The follow-up review at `b604bb2`
reopened R2 (as R9): three files sharing one build identifier under the labels A, B, B
passed as two builds of B. The tool now registers an identifier per label and rejects the
repeat in every order; the three published reports were produced again with it and are
identical apart from the tool version. **A third correction, found while reporting the
fourth module:** the report counted every module label whose builds agree as a complete
module, so the fourth unit — whose 25 functions differ and 3 are not emitted — would have
raised the count to 4. A module is now complete only when every compared function is
identical to the target outside its relocation sites and nothing is missing; a module
that falls short is listed under `compared_with_open_differences` with its counts. The
three earlier reports were produced again with tool version 4: unchanged apart from that
empty list and the tool version.

## Ledger

The private ledger for this build (`.local/ledger/`) has three layers. The base comes from
the classification (`tools/ledger_base.py`): the jump table (`approximate`, linker origin),
one range per listed function body (`unresolved` until verified), the headers, every section
with its kind (data, import, resource, relocation) and the alignment fill (`unresolved`).
The located library functions (`approximate`, library origin) are cut out of the function
bodies they lie in, so that every byte keeps one base owner. On top are the verified ranges
of the forty-three compared modules: functions byte-identical in the linked builds (`exact`, authored
origin), their padding and filler (`exact`, linker origin), functions identical only
outside their relocation sites (`approximate`) and their data objects. Padding and
undiscovered bytes are deliberately not ranges: they are the gaps, named by class in the
section above.

Current totals (revision `m5-mod48`): 18 397 ranges; **17 512 bytes exact** (11 213 of authored origin, 6 860 of code and 4 353 of data; 6 299 of linker origin: 6 231 bytes of `NOP` padding and `INT3` filler compared raw and 68 bytes of zero filler before vtables); 396 716 bytes approximate (39 230 of jump-table stubs, 178 011 module bytes outside relocation sites, 32 bytes of zero filler the rebuild does not reproduce and 179 443 bytes of located library code); 2 886 862 bytes unresolved; 885 670 bytes in no range (729 020 of `INT3` filler, 67 969 of `NOP` padding and 88 681 of undiscovered code); 1 729 overlapping pairs of ranges (162 440 bytes) and 1 292 alias groups, all accounted for above, and five ranges of 278 bytes whose kind disagrees with the class of their bytes — the analyzer's body boundary of two functions of the fourth module runs one to three bytes short of the code, one body three bytes into the filler after it, and the analyzer's body of the fifth module's Mac-message handler and of the twenty-fourth module's `GetNextMusicTrack` stops before the 24-byte jump table that ends the function; the fourth module's 5 488 exact bytes (3 009 code, 2 287 padding and filler, 192 data) and the fifth's 76 (3 code, 29 padding and filler, 44 data) are counted with the boundaries the code shows. The comparison with `m5-mod48` lists no regression and no exact byte gained; the forty-fourth module's two improved members changed the label of their approximate ranges only — a range becomes exact in the ledger when its linked image is byte-identical, and neither member is — so every byte total is unchanged. The comparison with `m5-mod46` lists no regression and a gain of 1,625 exact bytes; 2,822 approximate bytes were added by the forty-fourth module's 47 functions and 16 data objects, the overlap grew by 3,947 bytes and 62 pairs, and the uncovered gap fell by 500 bytes (384 of `INT3`, 111 of `NOP` and 5 of undiscovered code). The comparison with `m5-mod45` lists no regression and a gain of 677 exact bytes; 16,159 approximate bytes were added by the forty-third module's 82 functions and 36 data objects, the overlap grew by 16,546 bytes and 106 pairs, and the uncovered gap fell by 290 bytes (80 of `INT3`, 41 of `NOP` and 169 of undiscovered code). The comparison with `m5-mod44` lists no regression and a gain of 330 exact bytes; 4,359 approximate bytes were added by the forty-second module's 52 functions and 11 data objects, the overlap grew by 4,104 bytes and 46 pairs, and the uncovered gap fell by 585 bytes (112 of `INT3`, 78 of `NOP` and 395 of undiscovered code). The comparison with `m5-mod43` lists no regression and a gain of 687 exact bytes; 7,752 approximate bytes were added by the forty-first module's 41 functions and 8 data objects, the overlap grew by 8,181 bytes and 49 pairs, and the uncovered gap fell by 258 bytes (160 of `INT3` and 98 of `NOP`). The comparison with `m5-mod42` lists no regression and a gain of 898 exact bytes; 7,483 approximate bytes were added by the fortieth module's 80 functions and 15 data objects, the overlap grew by 7,450 bytes and 86 pairs, and the uncovered gap fell by 931 bytes (368 of `INT3`, 378 of `NOP` and 185 of undiscovered code). The comparison with `m5-mod41` lists no regression and a gain of 222 exact bytes; 9,228 approximate bytes were added by the thirty-ninth module's 43 functions and 25 data objects, the overlap grew by 9,374 bytes and 59 pairs, and the uncovered gap fell by 76 bytes (16 of `INT3`, 15 of `NOP` and 45 of undiscovered code). The comparison with `m5-mod40` lists no regression and a gain of 272 exact bytes; 6,523 approximate bytes were added by the thirty-eighth module's 62 functions and 28 data objects, the overlap grew by 6,719 bytes and 89 pairs, and the uncovered gap fell by 76 bytes (32 of `INT3`, 39 of `NOP` and 5 of undiscovered code). The comparison with `m5-mod39` lists no regression and a gain of 264 exact bytes; 6,033 approximate bytes were added by the thirty-seventh module's 49 functions and 18 data objects, the overlap grew by 6,192 bytes and 61 pairs, and the uncovered gap fell by 105 bytes (48 of `INT3`, 27 of `NOP` and 30 of undiscovered code). The comparison with `m5-mod38` lists no regression and a gain of 560 exact bytes; 5,085 approximate bytes were added by the thirty-sixth module's 67 functions and 36 data objects, the overlap grew by 5,323 bytes and 95 pairs, and the uncovered gap fell by 322 bytes (160 of `INT3`, 122 of `NOP` and 40 of undiscovered code). The comparison with `m5-mod37` lists no regression and a gain of 180 exact bytes; 3,102 approximate bytes were added by the thirty-fifth module's 38 functions and 13 data objects, the overlap grew by 3,027 bytes and 43 pairs, and the uncovered gap fell by 255 bytes (32 of `INT3`, 28 of `NOP` and 195 of undiscovered code). The comparison with `m5-mod36` lists no regression and a gain of 32 exact bytes; 23,383 approximate bytes were added by the thirty-fourth module's 123 functions (no data object), the overlap grew by 33 bytes and one pair, and the uncovered gap fell by 23,382 bytes (16 of `INT3`, 11 of `NOP` and 23,355 of undiscovered code). The comparison with `m5-mod35` lists no regression and a gain of 58 exact bytes; 1,828 approximate bytes were added by the thirty-third module's 21 functions and six data objects, the overlap grew by 1,712 bytes and 19 pairs, and the uncovered gap fell by 174 bytes (all undiscovered code). The comparison with `m5-mod34` lists no regression and a gain of 28 exact bytes; 1,115 approximate bytes were added by the thirty-second module's 15 functions and two data objects, the overlap grew by 1,130 bytes and 17 pairs, and the uncovered gap fell by 13 bytes (all `NOP`). The comparison with `m5-mod33` lists no regression and a gain of 43 exact bytes; 1,574 approximate bytes were added by the thirty-first module's 16 functions and three data objects, the overlap grew by 1,486 bytes and 14 pairs, and the uncovered gap fell by 131 bytes (16 of `INT3`, 13 of `NOP` and 102 of undiscovered code). The comparison with `m5-mod32` lists no regression and a gain of 90 exact bytes; 3,445 approximate bytes were added by the thirtieth module's 15 functions and seven data objects, the overlap grew by 3,516 bytes and 22 pairs, and the uncovered gap fell by 19 bytes (16 of `INT3` and 3 of `NOP`). The comparison with `m5-mod31` lists no regression and a gain of 363 exact bytes; 4,244 approximate bytes were added by the twenty-ninth module's 32 functions and three data objects, the overlap grew by 4,492 bytes and 35 pairs, and the uncovered gap fell by 115 bytes (80 of `INT3` and 35 of `NOP`). The comparison with `m5-mod30` lists no regression and a gain of 65 exact bytes; 4,870 approximate bytes were added by the twenty-eighth module's 19 functions and nine data objects, the overlap grew by 4,910 bytes and 26 pairs, and the uncovered gap fell by 25 bytes (15 of `NOP` and 10 of undiscovered code). The comparison with `m5-mod29` lists no regression and a gain of 200 exact bytes; 3,527 approximate bytes were added by the twenty-seventh module's 16 functions and six data objects, the overlap grew by 3,689 bytes and 22 pairs, and the uncovered gap fell by 38 bytes (32 of `INT3` and 6 of `NOP`). The comparison with `m5-mod28` lists no regression and a gain of 2,254 exact bytes; 3,061 approximate bytes were added by the twenty-sixth module's 41 functions and 13 data objects, the overlap grew by 5,096 bytes and 54 pairs, and the uncovered gap fell by 219 bytes (144 of `INT3` and 75 of `NOP`). The comparison with `m5-mod27` lists no regression and a gain of 499 exact bytes; 1,109 approximate bytes were added by the twenty-fifth module's 18 functions and three data objects, the overlap grew by 1,325 bytes and 12 pairs, and the uncovered gap fell by 283 bytes (80 of `INT3`, 24 of `NOP` and 179 of undiscovered code). The comparison with `m5-mod26` lists no regression and a gain of 111 exact bytes; 1,974 approximate bytes were added by the twenty-fourth module's 16 functions and six data objects, the overlap grew by 2,061 bytes and 21 pairs, and the uncovered gap fell by 24 bytes. The comparison with `m5-mod25` lists no regression and a gain of 102 exact bytes; 3,844 approximate bytes were added by the twenty-third module's 50 functions and 18 data objects, the overlap grew by 3,946 bytes and 68 pairs, and the uncovered gap did not change. The comparison with `m5-mod24` lists no regression and a gain of 90 exact bytes; 2,590 approximate bytes were added by the twenty-second module's 16 functions and four data objects, the overlap grew by 2,680 bytes and 20 pairs, and the uncovered gap did not change. The comparison with `m5-mod23` lists no regression and no exact byte gained; 663 approximate code bytes were added by the twenty-first module's six functions, the overlap grew by 561 bytes and one pair, and the uncovered gap fell by 102 bytes (the five initializers). The comparison with `m5-mod22` lists no regression and a gain of 232 exact bytes; 3,219 approximate bytes were added by the twentieth module's 37 functions and seven data objects, the overlap grew by 3,118 bytes and 31 pairs, and the uncovered gap fell by 333 bytes (64 of `INT3`, 56 of `NOP` and 213 of undiscovered code). The comparison with `m5-mod21` lists no regression and a gain of 58 exact bytes; 1,553 approximate bytes were added by the nineteenth module's 20 functions and nine data objects, the overlap grew by 1,611 bytes and 29 pairs, and the uncovered gap did not change. The comparison with `m5-mod20` lists no regression and a gain of 119 exact bytes; 2,146 approximate bytes were added by the eighteenth module's 18 functions and six data objects, the overlap grew by 2,209 bytes and 21 pairs, and the uncovered gap fell by 56 bytes (32 of `INT3`, 9 of `NOP` and 15 of undiscovered code). The comparison with `m5-mod19` lists no regression and no exact byte gained; 2,316 approximate code bytes were added by the seventeenth module's twelve functions, the overlap grew by 2,316 bytes and 12 pairs, and the uncovered gap did not change. The comparison with `m5-mod18` lists no regression and a gain of 240 exact bytes; 601 approximate bytes were added by the sixteenth module's 20 functions, the overlap grew by 629 bytes and 16 pairs, and the uncovered gap fell by 212 bytes (80 of `INT3`, 64 of `NOP` and 68 of undiscovered code). The comparison with `m5-mod17` lists no regression and a gain of 196 exact bytes; 908 approximate bytes were added by the fifteenth module's 17 functions and six data objects, the overlap grew by 1 033 bytes and 23 pairs, and the uncovered gap fell by 71 bytes (48 of `INT3` and 23 of `NOP`). The comparison with `m5-mod16` lists no regression and a gain of 48 exact bytes; no approximate byte was added by the fourteenth module's two functions, the overlap grew by 4 bytes and 2 pairs, and the uncovered gap fell by 44 bytes (16 of `INT3` and 28 of `NOP`). The comparison with `m5-mod15` lists no regression and a gain of 52 exact bytes; 703 approximate bytes were added by the thirteenth module's fourteen functions and seven data objects, the overlap grew by 565 bytes and 13 pairs, and the uncovered gap fell by 190 bytes (16 of `INT3` and 174 of undiscovered code). The comparison with `m5-mod14` lists no regression and a gain of 59 exact bytes; 733 approximate bytes were added by the twelfth module's eight functions and four data objects, the overlap grew by 751 bytes and 11 pairs, and the uncovered gap fell by 41 bytes (16 of `INT3`, 15 of `NOP` and 10 of undiscovered code). The comparison with `m5-mod13` lists no regression and no exact byte gained; 215 approximate bytes were added by the eleventh module's five functions (the three listed functions alias their base ranges, the 26-byte initializer and 10-byte destructor wrapper take 36 bytes out of the uncovered gap), the overlap grew by 179 bytes and 3 pairs. The comparison with `m5-mod12` lists no regression and no exact byte gained; 475 approximate bytes were added by the tenth module's eight functions (the three listed methods alias their base ranges, the five initializers take 102 bytes out of the uncovered gap), the overlap grew by 373 bytes and 3 pairs. The comparison with `m5-mod11` lists no regression and a gain of 56 exact bytes; 580 approximate bytes were added by the ninth module (14 functions, including eight initializers the analyzer never listed), and the uncovered gap fell by 203 bytes (174 of those initializers, 13 of `NOP` and 16 of `INT3` filler); the overlap grew by 433 bytes and 9 pairs. The comparison with `m5-mod10` lists no regression and no exact byte gained; 193 approximate bytes were added by the eighth module's twelve functions (each aliases a listed base body range, so the uncovered gap is unchanged and the overlap grows by 193 bytes and 12 pairs). The comparison with `m5-mod9` listed no regression and no exact byte gained; 374 approximate bytes were added by the seventh module's seven functions (the two public functions alias their base body ranges, the five initializers take 102 bytes out of the uncovered gap). The comparison with `m5-mod8` listed no regression and no exact byte gained; 174 approximate bytes were added (the eight dynamic initializers of the fifth module, 13 to 30 bytes each, which the analyzer never listed) and the uncovered gap fell by the same 174 bytes. The comparison with `m5-mod7` listed no regression and no exact byte gained; 69 approximate bytes were added by the sixth module's three functions (no exact byte: each reaches an import through the import table). The comparison with `m5-mod6` listed no regression and no exact byte gained; 8 approximate bytes were added (the last 4-byte pointer field of the fourth module's window and floating-window vtables, which the corrected declarations now emit) and the overlap of those ranges with their section grew by the same 8 bytes. The comparison with `m5-mod5` listed no regression and a gain of 76 bytes; the ones before it listed no regression and gains of 5 488, 331 and 81 bytes; 39 236 bytes were reclassified on declaration at `m5-c1`.
