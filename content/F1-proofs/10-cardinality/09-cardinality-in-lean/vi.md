---
title: Người thư ký và danh sách vô tận
form: 2
quote: "Xin chỉ đẩy qua khe những gì ngắn hơn chuyến đi của quý khách."
by: "Bảng thông báo cạnh ô cửa nhỏ ở nhà ga"
---

Oliver ra ga với một va li đầy số chẵn.

Cậu đã viết suốt đêm. Trên tờ khai đi đường có nửa trang giấy để ghi những thứ mang theo, và cậu muốn mang theo một thứ vô tận. Trong va li có một trăm trang, mỗi trang năm mươi số, bắt đầu từ số 0. Trên cùng cậu đã ghi: *Đây là danh sách đủ mọi số chẵn.* Số cuối cùng là 9 998, và viết xong số ấy thì Oliver ngủ thiếp đi.

Cuối sân ga có một ô cửa nhỏ có song sắt. Bên trong thắp một ngọn đèn, dưới đèn là hai bàn tay thò ra từ ống tay áo xám. Đó là người thư ký. Khách đẩy qua khe một mệnh đề, tức một điều mình khẳng định, kèm theo chứng minh, và người ấy kiểm tra từng dòng một. Nếu bước nào cũng đúng, người ấy nói "được", nếu không thì nói "không được". Oliver đẩy qua khe trang thứ nhất, rồi mọi trang còn lại.

"Không được," người thư ký nói.

![Hình 1. Ô cửa nhỏ ở nhà ga. Tờ khai có nửa trang giấy, còn danh sách của Oliver dài một trăm trang.](figs/01-vi.svg)

Người ấy không nói vì sao. Bác trực đêm, người đã xách hành lý ra ga, thì biết lý do: 10 000 cũng là số chẵn, mà một trăm trang ấy không có nó. Mệnh đề ghi trên cùng là sai. Ở đó chỉ có phần đầu của danh sách.

Alice lấy tờ khai và viết lên đó một dòng duy nhất: *ở vị trí $n$ là số $2n$.* Đó là quy tắc cho cả danh sách. Ở vị trí 500 là số nào? Số 1000. Ở vị trí 7 triệu? 14 triệu. Dòng ấy trả lời được mọi câu hỏi loại này, dù chưa ai viết sẵn các câu trả lời ra. Và bây giờ mệnh đề kia đã có chứng minh: số chẵn nào cũng là $2n$ với một số $n$ nào đó, nên nó ở vị trí $n$.

| Thứ vô tận | Quy tắc trên một dòng | Một câu hỏi cho quy tắc | Trả lời |
|---|---|---|---|
| lần chuyển phòng đầu tiên trong khách sạn | khách phòng $n$ sang phòng $n+1$ | ai vào phòng 1000? | khách phòng 999 |
| các số chẵn | ở vị trí $n$ là $2n$ | ở vị trí 500 là số nào? | 1000 |
| một điệu trống | gõ nếu số của nhịp chia hết cho 3 | ở nhịp 900 thì sao? | gõ |

Vậy nửa trang giấy ghi được một danh sách vô tận, nếu có một **quy tắc** cho biết ở mỗi vị trí là thứ gì.

![Hình 2. Hai cách ghi một danh sách. Dải giấy phải dừng ở đâu đó. Quy tắc thì nhận một vị trí và cho ra con số.](figs/02-vi.svg)

::: {.verse}
**Một dòng**

| Dãy dài không có điểm dừng,
| Chép bao đêm trắng cũng chừng ấy thôi.
| Một dòng quy tắc viết rồi,
| Hỏi trang nào cũng có lời đáp ngay.
|
| Va li giấy nặng trĩu tay,
| Vẫn còn thiếu số, dẫu đầy trăm trang.
| Nửa tờ giấy nhỏ nhẹ nhàng
| Đủ cho mọi số xếp hàng đến sau.
:::

## Danh sách chẳng ai biết

Danh sách vô tận nào cũng có một quy tắc như thế chăng? Không. Quy tắc là một văn bản, mà mọi văn bản gộp lại thì đếm được. Các điệu trống thì không đếm được. Vậy phần lớn các điệu trống không có quy tắc nào viết ra được.

Thế thì Alice gặp khó. Cô muốn mang theo buổi tối với người đánh trống: *không danh sách nào chứa đủ mọi điệu trống.* Câu này nói về mọi danh sách, kể cả những danh sách không ai mô tả nổi. Nửa trang giấy làm sao nói về chúng được?

Làm được, nhờ một chữ cái. Alice viết $f$ thay cho một danh sách và không nói gì thêm về nó. Ai mang danh sách nào đến cũng có thể đặt vào chỗ của $f$. Với danh sách nào ta cũng hỏi được hai điều cùng lúc: trang nào, và nhịp nào? Câu trả lời là gõ hoặc nghỉ. Cô không bao giờ dùng đến điều gì khác.

Từ $f$, cô làm ra điệu mới bằng một quy tắc. Ở nhịp $n$, hãy nhìn trang $n$, đúng nhịp $n$ của trang ấy, rồi làm ngược lại. Quy tắc này dài một dòng, dù $f$ là danh sách nào.

![Hình 3. Ở trên là danh sách f có hai khe, một cho trang và một cho nhịp. Ở dưới là điệu mới. Nó có một khe, đặt cùng một số vào cả hai khe của f, rồi làm ngược lại.](figs/03-vi.svg)

## Năm dòng trên tờ khai

Người thư ký chỉ đọc một thứ tiếng mà mỗi từ có đúng một nghĩa. Thứ tiếng ấy tên là **Lean**. Hai bàn tay trong ống tay áo xám chỉ là hình ảnh của chúng ta. Thật ra sau song sắt không có ai cả, chỉ có một chương trình, và nó cũng tên là Lean. Đây là chứng minh ở Truyện 10.5, viết theo cách Lean đọc.

```lean
theorem diagonal (f : ℕ → ℕ → Bool) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨k, hk⟩ := hf (fun n => !f n n)
  have h := congrFun hk k
  simp at h
```

Bạn không cần biết viết những dòng này. Nhưng bạn đọc được, nếu có người chỉ vào từng ký hiệu. Dấu `¬` nghĩa là "không phải". `Function.Surjective f` nói rằng điệu nào cũng nằm ở một trang nào đó của $f$. Đến `:= by` thì mệnh đề kết thúc và các bước chứng minh bắt đầu. Đoạn `fun n => !f n n` là một quy tắc giống như quy tắc trên tờ khai của Alice: nó nhận $n$ và cho ra thứ viết sau mũi tên. Ở đó dấu `!` đổi gõ thành nghỉ và đổi nghỉ thành gõ. Trong `⟨k, hk⟩` có hai thứ đi với nhau, một trang và một điều đã biết về trang ấy. Còn `congrFun` là bước "nếu hai điệu bằng nhau thì chúng giống nhau ở mọi nhịp".

| Trên tờ khai | Bằng lời |
|---|---|
| `f : ℕ → ℕ → Bool` | $f$ nhận một trang và một nhịp, rồi cho một trong hai câu trả lời |
| `¬ Function.Surjective f` | mệnh đề: không phải điệu nào cũng nằm ở một trang nào đó |
| `intro hf` | giả sử điệu nào cũng nằm ở một trang nào đó, và gọi điều này là `hf` |
| `obtain ⟨k, hk⟩ := hf (fun n => !f n n)` | khi đó điệu ngược lại cũng vậy: gọi trang của nó là $k$, và gọi điều này là `hk` |
| `have h := congrFun hk k` | trang $k$ và điệu ngược lại giống nhau ở mọi nhịp, nên cũng giống nhau ở nhịp $k$ |
| `simp at h` | vậy ở đó gõ cũng là nghỉ: không thể như thế, và điều giả sử bị bác bỏ |

Trong `!f n n`, chữ `n` xuất hiện hai lần, một lần cho trang và một lần cho nhịp. Đó chính là đường chéo.

Lần đầu Alice quên mất bước cuối. Cô thấy như mọi điều đã nói đủ cả rồi. "Không được," người thư ký nói. Cô viết thêm bước ấy. "Được," người thư ký nói, vẫn bằng giọng cũ.

Vậy tiếng "không được" chưa chắc có nghĩa là mệnh đề sai. Mệnh đề của Oliver thì sai, nhưng mệnh đề này một phút trước cũng đúng y như bây giờ. Tiếng "không được" chỉ có nghĩa là tờ giấy chưa chứng minh được mệnh đề viết trên đó.

Còn người thư ký có xem hết các danh sách không? Có quá nhiều danh sách, mà danh sách nào cũng vô tận. Người ấy đọc năm dòng. Bước nào cũng đúng với *mọi* $f$, vì vậy mệnh đề cũng đúng với mọi $f$.

## Một từ cho các phân số

Bây giờ Oliver cũng muốn mang theo một thứ. Các phân số là đếm được, cậu bảo, ai mà chẳng biết. "Không được," người thư ký nói. "Ai mà chẳng biết" không phải là một bước.

Nhưng có một tờ giấy rất ngắn được người thư ký chấp nhận.

```lean
example : Countable ℚ := inferInstance
```

Ở đây ℚ là tên gọi của tập hợp mọi phân số. Bên trái dấu `:=` là mệnh đề, bên phải là một từ thay cho chứng minh. Thế thì có khác gì "ai mà chẳng biết"? Trông thì giống. Nhưng từ ấy là một mệnh lệnh. Nó bảo: hãy đến kệ và tìm một chứng minh cho điều này.

Sau lưng người thư ký có một cái kệ dài tên là **Mathlib**, chất đầy những chứng minh do nhiều người viết. Trên đó có một chứng minh rằng các phân số là đếm được. Nó dựa trên những chứng minh khác, những chứng minh này lại dựa trên những chứng minh khác nữa, xuống đến một ít quy tắc gốc. Tất cả những chứng minh ấy cũng đã đi qua ô cửa này. Chỉ các quy tắc gốc được nhận mà không chứng minh. Nếu trên kệ không có chứng minh như vậy thì từ kia đã nhận tiếng "không được".

![Hình 4. Từ ấy đi đến kệ. Chứng minh nằm ở đó dựa trên những chứng minh khác, và cuối cùng tất cả dựa trên các quy tắc gốc.](figs/04-vi.svg)

Vậy "điều này đã biết" có thể là một lý do chính đáng, miễn là có người lấy được chứng minh ra.

## Tiếng "được" cho năm chiếc mũ

Sau cùng Oliver nhớ đến cái giá ô. Mười ba chiếc ô, mười hai lỗ, vậy phải có hai chiếc chung một lỗ. Cậu thấy một tờ giấy ai bỏ lại trên ghế, và hình như nó nói đúng điều ấy.

```lean
example (f : Fin 5 → Fin 4) : ∃ x y, x ≠ y ∧ f x = f y :=
  Fintype.exists_ne_map_eq_of_card_lt f (by simp)
```

"Được," người thư ký nói. Oliver tung mũ lên trời. Người thư ký đã chấp nhận chuyện những chiếc ô!

Có thật vậy không? Hãy đọc dòng đầu. `Fin 5` là năm vật mang các số từ 0 đến 4, còn `Fin 4` là bốn chỗ. Dấu `∃` nghĩa là "có", dấu `∧` nghĩa là "và". Vậy phần còn lại của dòng nói: có các vật $x$ và $y$, chúng khác nhau, và chúng được xếp vào cùng một chỗ. Dòng thứ hai lấy nguyên lý Dirichlet trên kệ xuống, gọi nó bằng cái tên dài của nó, và `by simp` kiểm tra rằng 4 nhỏ hơn 5. Mọi điều ấy đều ổn. Nhưng ở đó không có số 13, cũng không có số 12. Ai đó đã chứng minh điều này cho năm chiếc mũ trên bốn cái móc.

| Điều Oliver nghĩ | Điều viết trên giấy |
|---|---|
| 13 chiếc ô | năm vật |
| 12 cái lỗ | bốn chỗ |
| hai chiếc ô chung một lỗ | hai vật chung một chỗ |
| không có trên giấy | đã chứng minh, và người thư ký nói "được" |

![Hình 5. Bên trái là điều tờ giấy nói, và tiếng "được" thuộc về nó. Bên phải là điều Oliver nghĩ trong đầu. Người thư ký chưa hề thấy điều đó.](figs/05-vi.svg)

Tiếng "được" thuộc về câu viết trên giấy, từng chữ một. Đó có phải là câu mà người ta muốn nói không thì người thư ký không hỏi. Câu hỏi ấy, và chỉ câu ấy thôi, người thư ký để lại cho chúng ta. Với những chiếc ô thì phải viết 13 và 12 vào dòng đầu, rồi đến hỏi ô cửa một lần nữa.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Một quy tắc ghi được cả danh sách vô tận, một chữ cái thay cho mọi danh sách, và tiếng "được" thuộc về đúng điều đã viết.](figs/06-vi.svg)

Alice gấp nửa trang giấy của mình lại và cất vào túi chiếc váy vàng. Trên giấy thậm chí vẫn còn chỗ.

::: {.verse}
**Bên ô cửa nhỏ**

| Người đọc từng dòng một,
| Không khen cũng chẳng chê.
| Chẳng hỏi ta đi đâu,
| Cũng không chúc đường về.
|
| Tiếng "được" kia chỉ nói
| Về những chữ trên tờ.
| Điều ta nghĩ mà quên
| Vẫn đứng ngoài ngẩn ngơ.
:::

Bác trực đêm bắt tay từng người, bắt cả chân Euclid. Alice đã cầm ô của mình đi, nên giờ còn mười hai chiếc ô cho mười hai cái lỗ, và trông bác nhẹ cả người. Rồi tàu đến. Trong toa ăn, người đánh trống đã ngồi sẵn, đôi dùi đặt cạnh đĩa. Anh đã viết sáu điệu trống lên sáu tấm thẻ và úp chúng xuống khăn trải bàn. Ai nói được cho anh một điệu không có trên tấm thẻ nào? Và muốn thế thì phải xem bao nhiêu nhịp?

## Bí mật toán học

> **Danh sách vô tận là một hàm.** Một danh sách các điệu trống là một hàm $f$ cho ứng với mỗi trang $k$ và mỗi nhịp $n$ một giá trị $f(k)_n$, gõ hoặc nghỉ. Ta dùng được nó trong chứng minh mà không cần viết nó ra.
>
> **Lập luận đường chéo, dạng máy kiểm tra được.** Với mỗi $f$ như thế, điệu $d$ với
> $$d_n=1-f(n)_n$$
> không có trong danh sách. Nếu $d$ là $f(k)$ thì ở nhịp $k$ ta có $f(k)_k=1-f(k)_k$, mà cả 0 lẫn 1 đều không thỏa mãn điều này.
>
> **Tiếng "được" nghĩa là gì.** Nếu chương trình chấp nhận một chứng minh thì mệnh đề đã gõ vào suy ra được từ các quy tắc gốc của nó. Mệnh đề ấy có nói đúng điều ta nghĩ hay không thì con người phải đọc để kiểm tra.

Trong thứ tiếng của ô cửa, $f(k)_n$ được viết là `f k n`, không có dấu ngoặc, và `!` làm đúng việc mà phép lấy 1 trừ đi làm trong công thức. Dòng `intro hf` mở đầu một chứng minh phản chứng như ở Chương 3: ta giả sử điều ngược lại và đi đến một điều không thể xảy ra.

Trong bí mật này ta còn tin vào chính chương trình. Người ta cố ý làm cho phần quyết định cuối cùng của nó thật nhỏ, để con người xem xét được.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Quy tắc thay cho danh sách | Một dòng so với một trăm trang | Cầm được một thứ vô tận trong tay |
| Một chữ cái cho mọi danh sách | Chỗ trống $f$ trên tờ khai | Nói về mọi danh sách cùng một lúc |
| Tiếng "không được" | Tờ giấy thiếu bước cuối | Biết rằng chứng minh có chỗ hở, còn mệnh đề vẫn có thể đúng |
| Một từ | Lối đi đến kệ | Dùng điều người khác đã chứng minh |
| Tiếng "được" | Năm chiếc mũ trên bốn cái móc | Đọc lại một lần nữa xem trên giấy viết gì |

## Thử nghĩ xem

1. Hãy viết trên một dòng quy tắc cho các số lẻ 1, 3, 5, ... với các vị trí 0, 1, 2, ... Ở vị trí 100 là số nào?
2. Trong chứng minh, điều giả sử được áp dụng cho `fun n => !f n n`. Nếu thay bằng `fun n => f n n` thì hỏng ở đâu?
3. Người thư ký nói "không được" với một tờ giấy. Có người kết luận rằng mệnh đề ấy sai. Hãy lấy một ví dụ trong truyện để bác bỏ.
4. Oliver muốn chứng minh chuyện những chiếc ô. Cậu phải đổi hai số nào ở dòng đầu, và đổi thành số nào?
5. Có người có một chứng minh, đã được người thư ký chấp nhận, cho câu "Mọi danh sách gồm 10 điệu trống đều thiếu ít nhất một điệu." Từ tiếng "được" ấy có suy ra rằng mọi danh sách vô tận cũng thiếu ít nhất một điệu không?

::: {.answers}
**Lời giải.** 1. Ở vị trí $n$ là $2n+1$, nên ở vị trí 100 là 201. 2. Khi đó trang $k$ và điệu mới giống nhau ở nhịp $k$, và chẳng có mâu thuẫn nào. Chứng minh dừng lại ở đó. 3. Tờ giấy của Alice thiếu bước cuối đã nhận tiếng "không được", mà mệnh đề thì đúng. 4. Số 5 thành 13, số 4 thành 12. 5. Không. Tiếng "được" ấy dành cho danh sách mười điệu. Với danh sách vô tận thì cần chứng minh có chữ $f$, trong đó mỗi số tự nhiên có một trang.
:::

## Ghi chú lịch sử

**Tiếng "được" cho con dấu.** Leonardo de Moura bắt đầu làm Lean năm 2013. Thư viện Mathlib của nó lớn dần nhờ công sức của một cộng đồng đông đảo. Năm 2021, Jesse Michael Han và Floris van Doorn trình bày một chứng minh, được Lean kiểm tra, rằng từ các tiên đề thông thường không thể chứng minh cũng không thể bác bỏ giả thuyết continuum. Vậy con dấu của bác trực đêm cũng đã đi qua ô cửa nhỏ: Lean đã kiểm tra rằng các quy tắc không trả lời được câu hỏi trên tấm thẻ.

*Nguồn: Jesse Michael Han và Floris van Doorn, "A Formal Proof of the Independence of the Continuum Hypothesis", arXiv 2102.02901; Lean FRO, "About", lean-lang.org.*
