---
title: Ô cửa nhỏ có song sắt
form: 2
quote: "Cháu chào ông buổi tối. Ông ấy bảo không. Cháu phải nhận là ông ấy nói phải."
by: "Oliver, trong bưu thiếp gửi bà cô"
---

Người thư ký ngồi sau song sắt chỉ biết hai từ, và mỗi lần chỉ dùng một.

"Chào ông ạ," cậu Oliver nói.

"Không," người thư ký đáp.

Oliver hơi tủi. Nhưng người thư ký không có ý khiếm nhã. Người ta luồn giấy qua song sắt, ông so những gì viết trên giấy, rồi nói "được" hoặc "không". Lời chào của Oliver chẳng kèm lý do nào, nên ông không nhận. Lúc ấy là mười một giờ đêm. Chuyến tàu đêm đang đỗ ở sân ga số 2, mà muốn ra sân ga số 2 thì phải qua ô cửa này.

Cô bé Alice luồn tờ giấy đầu tiên. *Tàu chạy từ sân ga số 2. Chúng tôi hoàn toàn chắc chắn.* Không. Oliver viết lại bằng chữ to hơn, cũng chẳng ăn thua. Thế là hai bạn ngồi xem người thư ký nhận tờ nào và trả lại tờ nào.

| Tờ giấy | Người thư ký | Trên giấy có gì |
|---|:---:|---|
| Chào ông buổi tối | không | Không khẳng định gì, cũng không có chứng minh |
| Tàu chạy từ sân ga số 2, chúng tôi chắc chắn | không | Có khẳng định mà không có chứng minh |
| $2+2=5$, vì tính ra được | không | Có khẳng định, và một chứng minh không chứng minh được khẳng định ấy |
| $2+2=4$, vì tính ra được | được | Có khẳng định, và một chứng minh cho đúng khẳng định ấy |

Giờ thì thấy rõ công việc của ông. Tờ giấy phải có hai phần, khẳng định và chứng minh. Người thư ký không hỏi khẳng định ấy có hay, có mới, có làm ai vui không. Ông chỉ hỏi một điều: đây có phải là chứng minh cho đúng khẳng định này không? Một chứng minh viết chính xác đến mức người thư ký như thế kiểm tra được từng bước, theo những quy tắc cố định, gọi là **chứng minh hình thức**.

![Hình 1. Ô cửa nhỏ cạnh cánh cổng. Người thư ký so chứng minh với khẳng định, rồi nói được hoặc không.](figs/01-vi.svg)

## Tiếng "được" đầu tiên

Ngoài Vương quốc Vì sao cũng có những thư ký như vậy. Đó là các chương trình máy tính, và chương trình dùng trong sách này tên là **Lean**. Giấy đưa cho Lean phải viết bằng ngôn ngữ riêng của Lean. Đây là tờ giấy đã được nhận.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
```

Trông như một bức điện tín, nhưng chỉ có bốn phần. Từ `theorem`, nghĩa là định lý, báo rằng sắp có một khẳng định. Tiếp theo là tên, `two_plus_two`, để sau này còn tìm lại được. Sau dấu hai chấm là khẳng định, `2 + 2 = 4`. Còn sau dấu `:=` là chứng minh, `rfl`. Từ ngắn ngủn ấy nghĩa là: cứ tính cả hai vế, hai vế ra như nhau. Lean tính, thấy 4 và 4, thế là ưng. Khi nhận một dòng, Lean chẳng nói câu nào, đến thư ký mà như vậy cũng là ít lời.

![Hình 2. Tờ giấy với bốn phần: từ khóa, tên, khẳng định và chứng minh.](figs/02-vi.svg)

Nếu viết số 5 vào chỗ số 4 thì khẳng định sai. Lean tính vế trái ra 4, vế phải ra 5, và báo lỗi. Từ `rfl` không phải là câu thần chú biến điều sai thành đúng. Đó là một bước, và người thư ký làm thử bước ấy.

## Chữ cái, cặp đôi và cỗ máy

Nhưng lý do để ra sân ga số 2 không phải là một phép cộng. Trong đó có chữ cái và có câu "nếu, thì". Chứng minh của một câu "nếu, thì" thì trao tay thế nào? Với mỗi từ ngắn của chương này, ta phải biết một chứng minh cho câu có từ ấy trông ra sao.

| Trong sách này | Ở ô cửa | Chứng minh của câu ấy là gì |
|---|---|---|
| $p\land q$ | `p ∧ q` | Một cặp: chứng minh của $p$ và chứng minh của $q$ |
| $p\lor q$ | `p ∨ q` | Chỉ cần chứng minh của một trong hai phần |
| $p\Rightarrow q$ | `p → q` | Một cỗ máy: bỏ vào chứng minh của $p$, lấy ra chứng minh của $q$ |
| $\lnot p$ | `¬p` | Một cỗ máy: bỏ vào chứng minh của $p$, lấy ra một mâu thuẫn |

Các ký hiệu gần như cũ, chỉ có mũi tên mảnh hơn. Cái mới nằm ở cột cuối. Ta lấy hàng đầu ra dùng ngay. Đã chắc là có "trà và bánh" thì cũng chắc là có "bánh và trà". Đến điều ấy người thư ký cũng đòi viết ra giấy.

```lean
theorem swap_parts (p q : Prop) (h : p ∧ q) : q ∧ p := ⟨h.2, h.1⟩
```

Vẫn có tên, có khẳng định sau dấu hai chấm và chứng minh sau dấu `:=`. Giữa tên và dấu hai chấm là những điều cho sẵn, đặt trong ngoặc tròn. Cặp ngoặc đầu nói rằng `p` và `q` là các mệnh đề, vì `Prop` là cách Lean gọi "mệnh đề". Cặp ngoặc thứ hai nói rằng ta đã có một chứng minh của `p ∧ q`, và chứng minh ấy tên là `h`. Đó là một cặp, nên tách ra được: `h.1` là nửa thứ nhất, `h.2` là nửa thứ hai. Hai dấu ngoặc nhọn ghép thành một cặp mới, lần này nửa thứ hai đứng trước.

![Hình 3. Chứng minh của "p và q" là một cặp. Cặp mới có đúng hai nửa ấy, xếp theo thứ tự ngược lại.](figs/03-vi.svg)

::: {.verse}
**Người thư ký**

| Chẳng cười mà cũng chẳng cau,
|     Ông cầm tờ giấy, từ đầu đọc qua.
| Từng dòng, từng chữ soi ra,
|     Gật hay là lắc, thế là đã xong.
| Khen hay, chẳng có một dòng,
|     Khóc vì xúc động, cũng không bao giờ.
| Viết "đương nhiên" để làm ngơ,
|     Ông tìm thấy chỗ hổng chờ ở trong.
:::

## Ngọn đèn tắt, từng chữ một

Bây giờ đến tờ giấy về ngọn đèn. Nói bằng lời thì thế này: nếu ghi kẹt thì đèn sáng, mà đèn không sáng, vậy ghi không kẹt. Gọi `p` là *ghi kẹt*, `q` là *đèn sáng*. Alice viết:

```lean
theorem mt_example (p q : Prop) (hpq : p → q) (hnq : ¬q) : ¬p :=
  fun hp => hnq (hpq hp)
```

Hai chữ "mt" là viết tắt của modus tollens. Dòng đầu không có gì mới. Có hai điều cho sẵn, điều nào cũng có tên. `hpq` là tấm biển cạnh chỗ bẻ ghi, một cỗ máy đi từ "kẹt" đến "sáng". `hnq` là điều hai bạn đã thấy ở ngọn đèn, một cỗ máy biến "sáng" thành mâu thuẫn. Khẳng định là `¬p`, *ghi không kẹt*. Vậy thứ Alice phải trao cũng là một cỗ máy, nhận vào "kẹt" và kết thúc bằng một mâu thuẫn.

Dòng thứ hai lắp cỗ máy ấy. Từ `fun` mở đầu một cỗ máy, còn `hp` là thứ bỏ vào: giả sử có ai đem đến một chứng minh rằng ghi kẹt. Rồi ta đọc từ trong ra ngoài. `hpq hp` nghĩa là bỏ `hp` vào cỗ máy thứ nhất. Lấy ra được một chứng minh rằng đèn sáng, và riêng bước này là modus ponens. `hnq (hpq hp)` nghĩa là bỏ tiếp thứ ấy vào cỗ máy thứ hai. Lấy ra được một mâu thuẫn. Đó chính là ý nghĩ của bác tài hồi chiều, chỉ chậm hơn. Ghi mà kẹt thì đèn đã sáng, mà đèn thì không sáng.

![Hình 4. Hai cỗ máy nối tiếp nhau. Ghép lại thì thành cỗ máy mà khẳng định đòi hỏi.](figs/04-vi.svg)

Một lúc lâu chỉ nghe tiếng bút chì của người thư ký. "Được," ông nói.

Còn thiếu bước thứ hai: sân ga số 2 hoặc ghi kẹt, ghi không kẹt, vậy sân ga số 2. Hai bạn viết bước ấy cũng theo lối này, và cũng được nhận. Ở đây ta không chép tờ giấy đó. Lý do của bước ấy là bảng tám hàng trong chuyện 1.5, nơi bước ấy là một phần của chuỗi thứ ba.

Không phải bước nào cũng phải tự tay lắp. Lean có một thư viện lớn, tên là **Mathlib**, trong đó các chứng minh đã kiểm tra được cất theo tên, và ai cũng dùng được. Luật De Morgan thứ hai ở đó tên là `not_or`. Bảng giờ tàu trong khung mạ vàng, $p\lor\lnot p$, cũng nằm ở đó với cái tên `Classical.em`. Từ "classical", nghĩa là cổ điển, nhắc tới một lựa chọn. Trong sách này, mỗi mệnh đề đều hoặc đúng hoặc sai. Có những nhà logic không bắt đầu từ điều ấy, nên Lean ghi lại những chứng minh nào có dùng đến.

## Điều người thư ký không thấy

Oliver muốn cảm ơn người thư ký đã tìm ra rằng ghi không kẹt. Nhưng người thư ký có tìm ra điều ấy đâu. Ông chưa hề trông thấy chỗ bẻ ghi. Ông chỉ biết rằng từ `p → q` và `¬q` suy ra được `¬p`, với hai mệnh đề bất kỳ. Còn `p` nói về ghi tàu, tấm biển nói đúng, ngọn đèn đang tắt, những điều ấy ông lấy từ tờ giấy. Người đi tới tận ngọn đèn là Alice.

![Hình 5. Hai loại việc. Người thư ký so chứng minh với khẳng định, phần còn lại là việc của con người.](figs/05-vi.svg)

Tờ giấy còn có thể sai theo kiểu khác. Giả sử Oliver viết lẫn hai chữ cái và khẳng định một điều đúng về ngọn đèn. Người thư ký vẫn sẽ nói "được", và đó sẽ là một chứng minh hoàn hảo cho nhầm câu. Ông không thể biết người viết định nói gì. Ông cũng không bao giờ nói vì sao một điều là đúng. Cái "vì sao" nằm trong lời của Alice và trong hình có hai vòng, không nằm trong tiếng "được" của ông.

Vậy hai loại người đọc cần đến nhau. Con người thấy được lý do, và dễ bước qua một chỗ hổng mà không biết. Người thư ký không thấy lý do, và không bước qua chỗ nào cả.

## Con đường đã đi

![Hình 6. Điều gì dựa trên điều gì. Tiếng "được" của người thư ký đỡ cho lập luận, còn điều con người đã thấy đỡ cho các tiền đề.](figs/06-vi.svg)

Cánh cổng mở ra. Ở đầu cầu thang, cô Vernaxa bấm lỗ đầu tiên lên vé, và còn một phút nữa là nửa đêm thì mọi người lên tàu. Cô đi dọc sân ga phía sau họ và gọi to: "Mọi cánh cửa đều đã khóa!"

Người thư ký sẽ viết `p` cho câu ấy, một chữ cái cho cả đoàn tàu. Nhưng phải thử bao nhiêu cánh cửa thì chữ cái ấy mới đúng, và muốn cho thấy câu ấy sai thì phải làm gì?

## Bí mật toán học

> **Định nghĩa.** **Chứng minh hình thức** là một chứng minh viết bằng ngôn ngữ chính xác, trong đó một chương trình kiểm tra được từng bước theo các quy tắc cố định.
>
> **Một dòng Lean** có dạng `theorem tên (điều cho sẵn) : khẳng định := chứng minh`. Điều cho sẵn nào cũng có tên. Lean chỉ nhận dòng ấy khi chứng minh đi từ những điều cho sẵn tới đúng khẳng định này.
>
> **Chứng minh là gì.** Chứng minh của `p ∧ q` là một cặp. Chứng minh của `p → q` biến mỗi chứng minh của `p` thành một chứng minh của `q`. Chứng minh của `¬p` biến mỗi chứng minh của `p` thành một mâu thuẫn.
>
> **Điều mà việc kiểm tra không cho biết.** Những điều cho sẵn có đúng ngoài đời không, khẳng định có nói đúng ý người viết không, và vì sao khẳng định ấy đúng.

Đọc `h : p ∧ q` là "h là một chứng minh của p và q", đọc `hpq hp` là "áp dụng hpq cho hp". Trong sách này, lý do nói bằng lời luôn đi trước. Một đoạn Lean chỉ cho thấy rằng không thiếu bước nào. Bạn nào muốn thử ba đoạn trên thì gõ vào trang live.lean-lang.org, không phải cài đặt gì.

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

1. Trong tờ giấy `swap_parts`, phần nào là tên, những gì cho sẵn, khẳng định là gì, chứng minh là gì?
2. Có người viết `example : 3 + 4 = 7 := rfl`, rồi viết lại đúng dòng ấy với số 8 ở chỗ số 7. Lean trả lời mỗi dòng ra sao? (Từ `example` là một `theorem` không có tên.)
3. Dòng này khẳng định điều gì, và vì sao `h.1` là chứng minh của điều ấy? `example (p q : Prop) (h : p ∧ q) : p := h.1`. Nếu viết `p ∨ q` vào chỗ `p ∧ q` thì có được không?

::: {.answers}
**Lời giải.** 1. Tên là `swap_parts`. Cho sẵn hai mệnh đề `p`, `q` và một chứng minh `h` của `p ∧ q`. Khẳng định là `q ∧ p`, còn chứng minh là cặp gồm `h.2` và `h.1`. 2. Dòng đầu được nhận, vì hai vế đều tính ra 7. Dòng sau báo lỗi, vì 7 khác 8. 3. Dòng ấy khẳng định rằng từ "p và q" suy ra "p". Chứng minh `h` là một cặp, nửa thứ nhất của cặp là chứng minh của `p`. Với chữ "hoặc" thì không được, vì từ "p hoặc q" không suy ra "p": có thể "p" sai mà "q" đúng.
:::

## Ghi chú lịch sử

**Chương trình máy tính gồm cả một gia đình.** Trong hai năm 1955 và 1956, Allen Newell, Herbert Simon và Cliff Shaw làm một chương trình biết tìm chứng minh trong logic, tên là Logic Theorist. Tháng 1 năm 1956, chương trình chưa chạy được trên máy tính. Simon bèn phát cho vợ, cho ba người con và mấy sinh viên mỗi người một tấm thẻ. Trên mỗi thẻ ghi việc của một phần chương trình, và mọi người cùng nhau đóng vai cỗ máy. Về sau chương trình chạy trên máy thật và chứng minh được 38 trong 52 định lý đầu tiên của một cuốn sách logic nổi tiếng, Principia Mathematica. Những người cầm thẻ chỉ phải làm đúng quy tắc ghi trên đó, và người thư ký cũng chỉ làm có thế.

*Nguồn: Jeremy Norman, HistoryofInformation.com, "Newell, Simon and Shaw Develop the First Artificial Intelligence Program".*
