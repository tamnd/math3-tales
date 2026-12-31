---
title: Ô cửa nhỏ có song sắt
form: 2
quote: "Cháu chào ông ấy. Ông ấy bảo không. Cháu phải nhận là ông ấy nói phải."
by: "Oliver, trong bưu thiếp gửi dì"
---

Người thư ký ngồi sau song sắt chỉ biết hai từ, và mỗi lần chỉ dùng một.

"Chào ông ạ," cậu Oliver nói.

"Không," người thư ký đáp.

Oliver hơi tủi. Nhưng người thư ký không có ý thô lỗ. Người ta luồn giấy qua song sắt, ông so những gì viết trên giấy, rồi nói "được" hoặc "không". Lời chào của Oliver chẳng kèm lý do nào, nên ông không nhận. Lúc ấy là mười một giờ đêm. Chuyến tàu đêm đang đỗ ở sân ga số 2, mà muốn ra sân ga số 2 thì phải qua ô cửa này.

Cô bé Alice luồn tờ giấy đầu tiên. *Tàu chạy từ sân ga số 2. Chúng cháu chắc chắn lắm ạ.* Không. Oliver viết lại bằng chữ to hơn, cũng chẳng ăn thua. Thế là hai bạn ngồi xem người thư ký nhận tờ nào và trả lại tờ nào.

| Tờ giấy | Người thư ký | Trên giấy có gì |
|---|:---:|---|
| Chào ông ạ | không | Không khẳng định gì, cũng không có chứng minh |
| Tàu chạy từ sân ga số 2, chúng cháu chắc chắn | không | Có khẳng định mà không có chứng minh |
| $2+2=5$, vì tính ra thế | không | Có khẳng định, và một chứng minh không chứng minh được khẳng định ấy |
| $2+2=4$, vì tính ra thế | được | Có khẳng định, và một chứng minh cho đúng khẳng định ấy |

Giờ thì thấy rõ công việc của ông. Tờ giấy phải có hai phần, khẳng định và chứng minh. Người thư ký không hỏi khẳng định ấy có hay, có mới, có làm ai vui không. Ông chỉ hỏi một điều: đây có phải là chứng minh cho đúng khẳng định này không? Một chứng minh viết chính xác đến mức người thư ký như thế kiểm tra được từng bước, theo những quy tắc cố định, gọi là **chứng minh hình thức**.

![Hình 1. Ô cửa nhỏ cạnh cánh cổng. Người thư ký so chứng minh với khẳng định, rồi nói được hoặc không.](figs/01-vi.svg)

## Tiếng "được" đầu tiên

Ngoài Vương quốc Vì Sao cũng có những thư ký như vậy. Đó là các chương trình máy tính, và chương trình dùng trong sách này tên là **Lean**. Giấy đưa cho Lean phải viết bằng ngôn ngữ riêng của Lean. Đây là tờ giấy đã được nhận.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
```

Trông như một bức điện tín, nhưng chỉ có bốn phần. Từ `theorem`, nghĩa là định lý, báo rằng sắp có một khẳng định. Tiếp theo là tên, `two_plus_two`, để sau này còn tìm lại được. Sau dấu hai chấm là khẳng định, `2 + 2 = 4`. Còn sau dấu `:=` là chứng minh, `rfl`. Từ ngắn ngủn ấy nghĩa là: cứ tính cả hai vế, hai vế ra như nhau. Lean tính, thấy 4 và 4, thế là ưng. Khi nhận một dòng, Lean im lặng, còn kiệm lời hơn cả ông thư ký.

![Hình 2. Tờ giấy với bốn phần: từ khóa, tên, khẳng định và chứng minh.](figs/02-vi.svg)

Nếu viết số 5 vào chỗ số 4 thì khẳng định sai. Lean tính vế trái ra 4, vế phải ra 5, và báo lỗi. Từ `rfl` không phải là câu thần chú biến điều sai thành đúng. Đó là một bước, và người thư ký làm thử bước ấy.

## Chữ cái, cặp đôi và cỗ máy

Nhưng lý do để ra sân ga số 2 không phải là một phép cộng. Trong đó có chữ cái và có câu "nếu, thì". Vậy muốn đưa ra chứng minh cho một câu "nếu, thì", ta phải viết gì? Với mỗi phép nối của chương này, ta phải biết một chứng minh cho câu có phép nối ấy trông ra sao.

| Trong sách này | Ở ô cửa | Chứng minh của câu ấy là gì |
|---|---|---|
| $p\land q$ | `p ∧ q` | Một cặp: chứng minh của $p$ và chứng minh của $q$ |
| $p\lor q$ | `p ∨ q` | Chỉ cần chứng minh của một trong hai phần |
| $p\Rightarrow q$ | `p → q` | Một cỗ máy: bỏ vào chứng minh của $p$, lấy ra chứng minh của $q$ |
| $\lnot p$ | `¬p` | Một cỗ máy: bỏ vào chứng minh của $p$, lấy ra một mâu thuẫn |

Các ký hiệu gần như cũ, chỉ có mũi tên mảnh hơn. Cái mới nằm ở cột cuối. Ở hàng cuối cùng, "một mâu thuẫn" là một chứng minh cho câu kiểu như $q\land\lnot q$, câu mà chuyện 1.5 gọi bằng tên ấy. Không ai có được chứng minh như thế. Vậy ai có cỗ máy cho `¬p` thì biết rằng chẳng bao giờ có người đem được chứng minh của $p$ tới mà bỏ vào.

Ta lấy hàng đầu ra dùng ngay. Đã chắc là có "trà và bánh" thì cũng chắc là có "bánh và trà". Đến điều ấy người thư ký cũng đòi viết ra giấy.

```lean
theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Vẫn có tên, có khẳng định sau dấu hai chấm và chứng minh sau dấu `:=`. Giữa tên và dấu hai chấm là phần cho trước, đặt trong ngoặc tròn. Cặp ngoặc đầu nói rằng `p` và `q` là các mệnh đề, vì `Prop` là cách Lean gọi "mệnh đề". Cặp ngoặc thứ hai nói rằng ta đã có một chứng minh của `p ∧ q`, và chứng minh ấy tên là `h`. Đó là tiền đề. Chứng minh này là một cặp, nên tách ra được: `h.1` là nửa thứ nhất, `h.2` là nửa thứ hai. Hai dấu ngoặc nhọn ghép thành một cặp mới, lần này nửa thứ hai đứng trước.

![Hình 3. Chứng minh của "p và q" là một cặp. Cặp mới có đúng hai nửa ấy, xếp theo thứ tự ngược lại.](figs/03-vi.svg)

::: {.verse}
**Người thư ký**

| Chẳng cười mà cũng chẳng cau,
|     Ông cầm tờ giấy, từ đầu dò ra.
| Từng dòng, từng chữ, không tha,
|     Gật hay là lắc, thế là đã xong.
| Khen hay, chẳng có một dòng,
|     Khóc vì xúc động, cũng không bao giờ.
| "Đương nhiên" ai viết lơ mơ,
|     Ông tìm thấy chỗ hổng chờ ở trong.
:::

## Ngọn đèn tắt, từng chữ một

Bây giờ đến tờ giấy về ngọn đèn. Nói bằng lời thì thế này: nếu ghi kẹt thì đèn sáng, mà đèn không sáng, vậy ghi không kẹt. Gọi `p` là *ghi kẹt*, `q` là *đèn sáng*. Alice viết:

```lean
theorem mt_example (p q : Prop) (hpq : p → q) (hnq : ¬q) : ¬p :=
  fun hp => hnq (hpq hp)
```

Hai chữ "mt" là viết tắt của modus tollens. Dòng đầu không có gì mới. Có hai tiền đề, tiền đề nào cũng có tên. `hpq` là tấm biển cạnh chỗ bẻ ghi, một cỗ máy đi từ "kẹt" đến "sáng". `hnq` là ngọn đèn tắt. Tiền đề này nói *đèn không sáng*, nên theo bảng trên thì cũng là một cỗ máy: ai mà đem tới một chứng minh rằng đèn sáng, `hnq` sẽ biến chứng minh ấy thành một mâu thuẫn. Khẳng định là `¬p`, *ghi không kẹt*. Vậy thứ Alice phải trao cũng là một cỗ máy, nhận vào "kẹt" và kết thúc bằng một mâu thuẫn.

Dòng thứ hai lắp cỗ máy ấy. Từ `fun` mở đầu một cỗ máy, còn `hp` là thứ bỏ vào: giả sử có ai đem đến một chứng minh rằng ghi kẹt. Dấu `=>` đứng giữa thứ bỏ vào và thứ lấy ra. Đó không phải là mũi tên $\Rightarrow$ của câu "nếu, thì". Phần sau dấu ấy, ta đọc từ trong ra ngoài. `hpq hp` nghĩa là bỏ `hp` vào cỗ máy thứ nhất. Lấy ra được một chứng minh rằng đèn sáng, và riêng bước này là modus ponens. `hnq (hpq hp)` nghĩa là bỏ tiếp thứ ấy vào cỗ máy thứ hai. Lấy ra được một mâu thuẫn. Đó chính là ý nghĩ của bác tài hồi chiều, chỉ chậm hơn. Ghi mà kẹt thì đèn đã sáng, mà đèn thì không sáng.

![Hình 4. Hai cỗ máy nối tiếp nhau. Ghép lại thì thành cỗ máy mà khẳng định đòi hỏi.](figs/04-vi.svg)

Một lúc lâu chỉ nghe tiếng bút chì của người thư ký. "Được," ông nói.

Còn thiếu bước thứ hai: sân ga số 2 hoặc ghi kẹt, ghi không kẹt, vậy sân ga số 2. Hai bạn viết bước ấy cũng theo lối này, và cũng được nhận. Ở đây ta không chép tờ giấy đó, nhưng ý thì ngắn thôi. Người được cho một câu "hoặc" không biết phần nào có chứng minh, nên phải lo cả hai trường hợp. Nếu đó là chứng minh của "sân ga số 2" thì được đúng điều mình muốn. Nếu đó là chứng minh của "ghi kẹt" thì cỗ máy "ghi không kẹt" biến chứng minh ấy thành mâu thuẫn, nên trường hợp này không thể xảy ra.

Không phải bước nào cũng phải tự tay lắp. Nhiều chứng minh đã kiểm tra có sẵn trong Lean, và nhiều hơn nữa nằm trong một thư viện lớn, tên là **Mathlib**. Mỗi chứng minh có một tên, và ai cũng dùng được. Định luật De Morgan thứ hai tên là `not_or`.

Bảng giờ tàu trong khung mạ vàng, $p\lor\lnot p$, tên là `Classical.em`, và đây là một trường hợp riêng. Theo bảng của ta, chứng minh của câu này phải là chứng minh của $p$ hoặc chứng minh của $\lnot p$. Nhưng có những mệnh đề mà chưa ai có được chứng minh nào trong hai thứ ấy. Vì thế Lean không ghép chứng minh này từ các phần. Lean lấy từ một nguyên lý mà phần lớn toán học chấp nhận, sách này cũng vậy: mỗi mệnh đề hoặc đúng hoặc sai, dù chưa ai biết là đúng hay sai. Với mỗi chứng minh, Lean cho biết được có dùng đến nguyên lý ấy hay không.

## Điều người thư ký không thấy

Oliver muốn cảm ơn người thư ký đã tìm ra rằng ghi không kẹt. Nhưng người thư ký có tìm ra điều ấy đâu. Ông chưa hề trông thấy chỗ bẻ ghi. Ông chỉ biết rằng từ `p → q` và `¬q` suy ra được `¬p`, với hai mệnh đề bất kỳ. Còn `p` nói về ghi tàu, tấm biển nói đúng, ngọn đèn đang tắt, những điều ấy ông lấy từ tờ giấy. Người đi tới tận ngọn đèn là Alice.

![Hình 5. Hai loại việc. Người thư ký so chứng minh với khẳng định, phần còn lại là việc của con người.](figs/05-vi.svg)

Tờ giấy còn có thể sai theo kiểu khác. Giả sử Oliver viết lẫn hai chữ cái, và viết `¬q`, *đèn không sáng*, vào chỗ của `¬p`. Câu ấy là một trong hai tiền đề, nên `hnq` chứng minh được đúng câu ấy. Người thư ký vẫn sẽ nói "được", và đó sẽ là một chứng minh hoàn hảo, nhưng cho nhầm câu. Ông không thể biết người viết định nói gì. Ông cũng không bao giờ nói vì sao một điều là đúng. Muốn biết vì sao thì phải tìm trong lời của Alice và trong hình có hai vòng.

Vậy hai loại người đọc cần đến nhau. Con người thấy được lý do, nhưng dễ bỏ sót một chỗ hổng trong chứng minh. Người thư ký tìm ra mọi chỗ hổng, nhưng không thấy lý do.

## Con đường đã đi

![Hình 6. Cái gì dựa vào cái gì. Tiếng "được" của người thư ký đỡ cho lập luận, còn điều con người đã thấy đỡ cho các tiền đề.](figs/06-vi.svg)

Cánh cổng mở ra. Ở đầu cầu thang, cô Vernaxa bấm lỗ đầu tiên lên vé, và còn một phút nữa là nửa đêm thì mọi người lên tàu. Cô đi dọc sân ga phía sau họ và gọi to: "Mọi cánh cửa đều đã khóa!"

Người thư ký sẽ viết `p` cho câu ấy, một chữ cái cho cả đoàn tàu. Nhưng phải thử bao nhiêu cánh cửa thì chữ cái ấy mới đúng, và muốn cho thấy câu ấy sai thì phải làm gì?

## Bí mật toán học

> **Định nghĩa.** **Chứng minh hình thức** là một chứng minh viết bằng ngôn ngữ chính xác, trong đó một chương trình kiểm tra được từng bước theo các quy tắc cố định.
>
> **Một dòng Lean** có dạng `theorem` *tên* `(`*phần cho trước*`)` `:` *khẳng định* `:=` *chứng minh*. Tiền đề nào cũng có tên. Lean chỉ nhận dòng ấy khi chứng minh đi từ các tiền đề tới đúng khẳng định này.
>
> **Chứng minh là gì.** Chứng minh của `p ∧ q` là một cặp. Chứng minh của `p → q` biến mỗi chứng minh của `p` thành một chứng minh của `q`. Chứng minh của `¬p` biến mỗi chứng minh của `p` thành một mâu thuẫn.
>
> **Điều mà việc kiểm tra không cho biết.** Các tiền đề có đúng ngoài đời không, khẳng định có nói đúng ý người viết không, và vì sao khẳng định ấy đúng.

Đọc `h : p ∧ q` là "h là một chứng minh của p và q", đọc `hpq hp` là "áp dụng hpq cho hp". Trong sách này, lý do nói bằng lời luôn đi trước. Một đoạn Lean chỉ cho thấy rằng không thiếu bước nào. Bạn nào muốn thử ba đoạn trên thì gõ vào trang live.lean-lang.org, không phải cài đặt gì. Ký hiệu nào không có trên bàn phím thì gõ dấu gạch chéo ngược, liền sau là một từ ngắn, rồi dấu cách. Từ ấy là `and` cho `∧`, `or` cho `∨`, `to` cho `→` và `not` cho `¬`. Với hai dấu ngoặc nhọn thì chỉ cần dấu `<` hoặc `>`.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Chứng minh hình thức | Tờ giấy mà người thư ký đọc được | Kiểm tra một chứng minh mà không cần hiểu gì về tàu |
| Khẳng định và chứng minh | Dấu hai chấm và dấu `:=` | Tìm được lối đi trong một dòng Lean |
| Chứng minh của "và" | Một cặp tách ra được | Dùng một nửa, hoặc ghép thành cặp mới |
| Chứng minh của "nếu, thì" | Cỗ máy nhận vào một chứng minh | Modus ponens: bỏ vào, lấy ra |
| Chứng minh của "không" | Cỗ máy kết thúc bằng mâu thuẫn | Ngọn đèn tắt |
| Giới hạn của việc kiểm tra | Người thư ký chưa hề thấy ngọn đèn | Biết điều gì con người vẫn phải tự xem |

## Thử nghĩ xem

1. Trong tờ giấy `swap_parts`, phần nào là tên, những gì cho trước, khẳng định là gì, chứng minh là gì?
2. Có người viết `example : 3 + 4 = 7 := rfl`, rồi viết lại đúng dòng ấy với số 8 ở chỗ số 7. Lean trả lời mỗi dòng ra sao? (Từ `example` là một `theorem` không có tên.)
3. Dòng này khẳng định điều gì, và vì sao `h.1` là chứng minh của điều ấy? `example (p q : Prop) (h : p ∧ q) : p := h.1`. Nếu viết `p ∨ q` vào chỗ `p ∧ q` thì có được không?

::: {.answers}
**Lời giải.** 1. Tên là `swap_parts`. Cho trước hai mệnh đề `p`, `q` và một chứng minh `h` của `p ∧ q`. Khẳng định là `q ∧ p`, còn chứng minh là cặp gồm `h.2` và `h.1`. 2. Dòng đầu được nhận, vì hai vế đều tính ra 7. Dòng sau báo lỗi, vì 7 khác 8. 3. Dòng ấy khẳng định rằng từ "p và q" suy ra "p". Chứng minh `h` là một cặp, nửa thứ nhất của cặp là chứng minh của `p`. Với chữ "hoặc" thì không được, vì từ "p hoặc q" không suy ra "p": có thể "p" sai mà "q" đúng.
:::

## Ghi chú lịch sử

**Cả nhà đóng vai máy tính.** Trong hai năm 1955 và 1956, Allen Newell, Herbert Simon và Cliff Shaw làm một chương trình biết tìm chứng minh trong logic, tên là Logic Theorist. Tháng 1 năm 1956, chương trình chưa chạy được trên máy tính. Simon bèn phát cho vợ, cho ba người con và mấy sinh viên mỗi người một tấm thẻ. Trên mỗi thẻ ghi việc của một phần chương trình, và mọi người cùng nhau đóng vai cỗ máy. Về sau chương trình chạy trên máy thật và chứng minh được 38 trong 52 định lý đầu tiên của một cuốn sách logic nổi tiếng, Principia Mathematica. Những người cầm thẻ chỉ phải làm đúng quy tắc ghi trên đó, và người thư ký cũng chỉ làm có thế.

*Nguồn: Jeremy Norman, HistoryofInformation.com, "Newell, Simon and Shaw Develop the First Artificial Intelligence Program".*
