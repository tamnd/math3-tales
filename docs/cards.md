# The true cards

A reader who has watched Oliver lose a bet wants to know if somebody thought of this in earnest, who it was and what went wrong. So each tale has one to three cards with true history. In the tale, Professor Abel takes them out of a drawer.

The reader has one rule: **everything on a card is true, and everything else is a tale.** So no real person walks through a tale, and no card has an invented sentence.

## Nine kinds of card

| Kind | It answers | Example |
| --- | --- | --- |
| Who was it? | Who was this person, with a life and not only a date? | Hilda Geiringer and the power method |
| How it happened | Who had the idea first, and who had it too? | The rug rule of Alexandroff and Urysohn |
| Where the word comes from | Why is it called that? | Why "eigen" |
| Go and see | Where can I see it? | The notched bone from Ishango, in Brussels |
| At work today | Who needs this, and for what? | The first ranking of web pages |
| Somebody was wrong | What was the error? | The young Abel and his formula |
| In their own words | What did they write, letter by letter? | Sylvester on "latent" roots |
| Nobody knows yet | What is still open, on which date? | One in each research tale |
| Read on | Which book or article is next? | At the end of a chapter |

A chapter has at least four kinds.

## The form

A card has 50 to 120 words. Its first line is the kind and the title in bold. Its last line is the source. An elementary tale has one card, for the adult.

The cards come after the story and after the mathematics, and never in the middle of the reasoning. A card belongs to the one idea of its tale. If a fact is good and belongs to another idea, keep it for the tale where it fits.

## Sources

1. Start with the history notes of the section in the handbook. They name their sources.
2. Then use the biographies and the word pages of [MacTutor](https://mathshistory.st-andrews.ac.uk/), then the original paper or a history that names it.
3. Wikipedia helps you to find a source. It is not the source of a card, and also not its second source. `tales.py check` reports a source line that names it.
4. Open the source yourself on the day when you write the card. The short text in the result of a search is not enough.
5. A quotation is exact, letter by letter, and the card says where it stands.
6. If nobody can trace a story, write "it is said", or leave it out.
7. If two people had the idea, name both.
8. If the source and the handbook disagree, open an issue with the label `doubt`.

## People

- Say plainly what happened to a person: war, poverty, illness, persecution. Use one calm sentence for the level of the reader.
- For a child it is enough that a person died. Do not describe a suicide for any reader.
- Count the countries, the centuries, and the women and men in the cards of a volume. If the list is narrow, search again. Do not make a person more important than the source does.
- A card can name a living person, with a source. A living person never becomes a character.

## Residents with a real name

Some people of the tales have the name of a real mathematician. When such a person comes in for the first time, the tale has a card "The real ...". It says that the person of the tale is invented and then tells who the real one was. A resident with a real name does nothing shameful and claims no discovery.

## Check of a card

- [ ] I opened the source, and the date, the spelling and the numbers agree with it.
- [ ] A quotation agrees letter by letter.
- [ ] The card belongs to the idea of the tale.
- [ ] No sentence gives an invented act to a real person.
- [ ] The Vietnamese card says the same as the English card.
- [ ] The Vietnamese card has no English word from the list `site` in [style/banned.yaml](../style/banned.yaml), also not in a title or a quotation. Give the author and the place of the source, and say in Vietnamese what its title is.
