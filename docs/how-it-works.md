# How it works
<!-- agent-hint
covers: the order of the passes and the spelling rules of word
source: pt2barranquenho/__init__.py:word, translate
generated: no
verify: python3 -c "from pt2barranquenho import word as w; assert w('três')=='trêh' and w('espanhol')=='ehpanhó'"
see: constructions.md
-->

`translate` runs in three stages. First, passes over the Portuguese text rewrite the constructions that span several words. Then a loop converts each word, looking at its neighbours. Last, a pass elides the pronouns before a vowel. All the code is in `pt2barranquenho/__init__.py`. Each rule carries a comment that names its book section, such as `Convenção 2.1` or `Gramática III 1.2.5.4`.

## Stage 1: passes over the Portuguese text

The passes run in this order, and each one works on Portuguese, before any spelling changes:

1. **A line in capitals** is converted in lowercase and given back in capitals.
2. ***de que* + *gostar***: *De que gostas?* loses *de* (Gramática IV 1.2).
3. ***gostar***: the verb loses *de* and takes a dative pronoun (`GOSTAR_PHRASE`, `_without_de`).
4. **The compound perfect**: in a clause with *hoje* or *este ano*, a singular preterite becomes *ter* + participle (`_ongoing_perfect`, Gramática III 1.2.5.1).
5. ***faz* + time**: an impersonal *faz* before a span of time becomes *há* (Convenção 3.1).
6. **Periphrases**: *estar a* + infinitive takes the gerund, *ir* + infinitive takes *a*, and *ter de* becomes *ter que*. A pronoun on the infinitive moves before the auxiliary (Gramática IV 1.3, Convenção 3.1, Convenção 2.7).
7. ***vinte e N*** becomes one word (Gramática III 1.1.8).
8. ***ainda*** becomes *inda*, except at the end of a sentence (Convenção 1.6).

The [Constructions page](constructions.md) shows each one with examples.

## Stage 2: the word loop

The text is split into words and separators. For each word, the loop decides from the word and its neighbours:

- **Pass through**: template slots, numbers, Roman numerals, acronyms, initials, names and imported words stay as they are (see the [API page](api.md)).
- **Enclitic pronouns**: *casei-me* becomes *me casê*. A pronoun stays after an infinitive: *fazê-lo* becomes *fazê-lu* (Gramática IV 1.1).
- ***se***: the conjunction is *si*, the pronoun is *se* (Convenção 1.1). The loop decides from the word before and the word after.
- **Possessives**: before a noun *mê*, *tê*, *sê*; alone *meu*, *teu*, *seu* (Gramática III 1.1.3).
- **Plural determiners**: the plural *-h* goes on the determiner only: *todas as casas* > *toda ah casa* (Convenção 2.1).
- **Gender**: a noun whose gender follows Spanish changes the determiner before it: *as laranjeiras* > *uh laranjêru* (Gramática III 1.1.1).
- **Pseudo-reflexive verbs**: *casar*, *cair*, *morrer*, *sair*, *dormir* and *ir* take a pronoun of the same person: *já morreu* > *já se morreu* (Gramática IV 1.4).
- **2nd person singular**: after *tú* or *te*, a verb that lost its *-s* takes *-h*: *tu comes* > *tú comih* (Convenção 2.1).
- **Everything else** goes through `word`.

## Stage 3: elision

*me*, *te* and *se* lose their vowel before a vowel: *me apetece* > *m'apeteci* (Convenção 1.5).

## The spelling rules in `word`

`word` converts one word. It first finds the stressed syllable by the Portuguese accent rules (`_stressed_nucleus`), because the books state their rules by stress. Then it applies these rules in order:

| Rule | Example | Source |
| --- | --- | --- |
| initial *h* is dropped | *homem* > *omen* | Convenção 2.1 |
| *v* becomes *b* | *viva* > *biba* | Convenção 2 |
| 1pl present *-amos* > *-emu*, preterite *-ámos* > *-amu* | *amamos* > *amemu*, *comprámos* > *compramu* | Gramática III 1.2.5.2, III 1.2.5.4 |
| nasal endings | *canção* > *cançãu*, *mãe* > *mãi*, *irmãos* > *irmõi*, *cantavam* > *cantabon* | Convenção 1.8.1, 1.8.2, 1.8.3 |
| [kw] and [gw] before *e*, *i* | *cinquenta* > *cincuenta* | Convenção 2.4, 2.5 |
| *s*, *z*, *x* before a consonant become *h* | *Lisboa* > *Lihboa*, *texto* > *tehtu* | Convenção 2.1 |
| *ou* and *ei* reduce | *primeira* > *primêra*, *beijo* > *bêju* | Convenção 1.4, 1.7 |
| a final *-l*, *-r*, *-z* after the stressed vowel is dropped, and the vowel takes an accent | *azul* > *azú*, *fazer* > *fazê*, *espanhol* > *ehpanhó* | Convenção 1.2, 2.6, 2.7 |
| an unstressed open vowel before a lost *-l* or *-r* takes the grave accent | *Vítor* > *Bitò* | Convenção 1.1 |
| a final *-s* is *-h* on monosyllables, dropped elsewhere | *três* > *trêh*, *os meninos* > *uh meninu* | Convenção 2.1 |
| unstressed final *-o*, *-e* become *-u*, *-i* | *tempo* > *tempu*, *sempre* > *sempri* | Convenção 1.1 |
| a stressed final *i* or *u* takes the acute | *aqui* > *aquí* | Convenção 1.2 |

A final stressed *e* or *o* before a lost *-r* keeps its Portuguese quality: closed *ê*, *ô* (*fazê*, *senhô*), and open *é*, *ó* in a short list of words that are open in pt-PT (*mulhé*, *melhó*). The spelling of Portuguese does not show the quality, so the list is lexical (Convenção 1.2).

## Summary by area

| Area | Portuguese | Barranquenho |
| --- | --- | --- |
| Spelling | `v`, initial `h` | `b`, dropped: *viva* > *biba*, *homem* > *omen* |
| Final vowels | unstressed `-o`, `-e` | `-u`, `-i`: *tempo* > *tempu*, *sempre* > *sempri* |
| Sibilants | `s`, `z`, `x` before a consonant | `h`: *Lisboa* > *Lihboa*, *texto* > *tehtu* |
| Final `-s` | on determiners and monosyllables | `h`: *os* > *uh*, *três* > *trêh* |
| Final `-s` | on nouns, adjectives and verbs | dropped: *os meninos* > *uh meninu* |
| Final `-l`, `-r`, `-z` | after the stressed vowel | dropped, vowel accented: *azul* > *azú*, *fazer* > *fazê* |
| Diphthongs | `ei`, `ou`, `-ão`, `-ães`, `-ões` | `ê`/`e`, `ô`/`o`, `-ãu`, `-ãi`, `-õi` |
| Verbs | `-ava`, `-avam`, `-amos`, `-ámos` | `-aba`, `-abon`, `-emu`, `-amu` |
| Pronouns | enclitic after a hyphen | before the verb, except after an infinitive: *casei-me* > *me casê*, *fazê-lo* > *fazê-lu*; elided before a vowel |
| Periphrases | *estar a* + infinitive; *ir* + infinitive | gerund; *í a* + infinitive |
| Pseudo-reflexives | *casar*, *cair*, *morrer*, *sair*, *dormir*, *ir* | take a pronoun of the same person: *já morreu* > *já se morreu*, *casei* > *me casê* |
| Conjunction *se* | *se* that is not an object pronoun | *si*: *como se fosse* > *comu si fossi* |
| Possessives | before a noun; tonic | *mê*, *tê*, *sê*; *meu*, *teu*, *seu*: *os meus também* > *uh meu tamén* |
| [kw], [gw] before *e*, *i* | *cinquenta*, *aguentar* | *cincuenta*, *agüentá* |
| Closed classes | articles, contractions, pronouns, possessives, demonstratives, indefinites, interrogatives, numerals | the tables of the Gramática |
| Noun gender | nouns whose gender follows Spanish | the article or demonstrative takes the other gender, singular and plural: *as laranjeiras* > *uh laranjêru*, *nos seixos* > *nah china* |
| Words | 13 nouns the books print in place of the Portuguese word, each also in the 2025 dictionary | *cócegas* > *cohquilha*, *javali* > *jabardu*, *pessegueiro* > *melacatonêru* |

---
[← API](api.md) · [Home](index.md) · [Constructions →](constructions.md)
