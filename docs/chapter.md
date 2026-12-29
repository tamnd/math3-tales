# How to write a chapter

One person writes one chapter, in one pull request. The voice then stays the same from the first tale to the last.

## The knowledge list

Write `plan.md` before any story. It has one table with a line for each idea of each section:

| Column | Question |
| --- | --- |
| Section | Which section of the handbook? |
| Idea | What must the reader be able to explain afterwards, in one sentence? |
| Wrong belief | What do most people think first? |
| Scene | What does the reader see that makes the idea plain? |

A section has five to eight ideas. If the scene can go away and the explanation is still complete, the scene is wrong. If two ideas can use the same scene, use the same scene.

The plan is a document for writers. It is not in the books.

## The scenes

- The handbook fixes the order of the sections and what is true.
- For A1, G1 and T1 there are drafts by the author of the handbook. A scene of a draft is the first choice. Keep its place, its people and its tone, and correct its mathematics where it is wrong.
- The [plan of the volume](../content/A1-linear-algebra/plan.md) gives each chapter its place and its guest.
- A tale has one to three scenes. They come from daily life: a boat, a shop, a garden, a pair of scales.
- The tales of a chapter share a place and the people. They do not share a plot that the reader must follow.
- The last lines of a tale open the next one with a question that the reader now has.

## The workshop

The last page of a chapter is the workshop. It is in the folder after the last section, for example `14-data-pca/07-workshop`. It has these headings:

| English | Vietnamese | What it has |
| --- | --- | --- |
| The laboratory | Phòng thí nghiệm | Three experiments. At least one is a [play](plays.md), and at least one needs only things from the kitchen |
| Puzzles | Câu đố | Five to ten puzzles about the ideas, from easy to hard, with answers |
| The notebook of the chapter | Sổ tay của cả chương | One table with the main ideas of all the tales, and one poem |
| The next door | Cánh cửa tiếp theo | Some lines that lead to the next chapter |

## The order of work

1. Read the chapter in the handbook and in the draft. Write the knowledge list.
2. Write `sums.py` for the first tale. Compute each number before you use it.
3. Write the English text and the Vietnamese text of the tale, each from the scene.
4. Draw the pictures and look at them.
5. Do steps 2 to 4 for the other tales, and then write the workshop.
6. Give each tale to a cold reader. This reader gets the text and the pictures and nothing else: no handbook, no list. The reader explains each idea in their own words and marks each sentence that they had to read twice. A missing idea or a marked sentence goes back to the writer.
7. Give the Vietnamese text alone to a second reader, who looks only for sentences that a Vietnamese would not say.
8. Compare each statement with the handbook.
9. Read the chapter a last time, and only cut.

A cold reader can be a program. A program finds an unclear sentence, but it does not prove that a frightened reader understands. For that we need [real readers](https://github.com/tamnd/math3-tales/labels/kind%2Freading).
