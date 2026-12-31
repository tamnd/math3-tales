---
title: Câu lạc bộ không có phòng
form: 2
quote: "Bốn mươi năm nay câu lạc bộ chúng tôi tối nào cũng họp. Chưa có hội viên nào, nên cũng chưa ai cãi ai."
by: "Biên bản của Câu lạc bộ Không Ai Cả"
---

Sáng hôm sau, bác trực đêm đưa ba vị khách sang nhà gác cổng cũ, xếp mỗi người một phòng, rồi nhờ họ lập ra mọi câu lạc bộ mà họ nghĩ ra được.

Nhà gác cổng chỉ có các phòng 0, 1 và 2, nên đó là ngôi nhà nhỏ nhất bác có trong tay. Bác giảng: muốn biết một câu lạc bộ thì chỉ cần biết hội viên của nó, ngoài ra không cần gì khác. Không cần cờ, cũng không cần mục đích. Nếu hội cờ vua và đội hợp xướng có cùng các hội viên thì đó là một câu lạc bộ thôi. Ba vị khách hăng hái lập hội, rồi vị ở phòng 2 sực nhớ đến Câu lạc bộ Không Ai Cả. Câu lạc bộ này không có hội viên nào, và chưa từng thua một trận nào.

| Hội viên | Các câu lạc bộ | Bao nhiêu |
|---|---|---:|
| không ai | Câu lạc bộ Không Ai Cả | 1 |
| một vị khách | riêng 0, riêng 1, riêng 2 | 3 |
| hai vị khách | 0 và 1, 0 và 2, 1 và 2 | 3 |
| cả ba | 0, 1 và 2 | 1 |

![Hình 1. Tám câu lạc bộ của ba vị khách. Chấm đặc là hội viên, vòng rỗng là người ngoài.](figs/01-vi.svg)

Tám câu lạc bộ mà chỉ có ba phòng! Con số tám không phải là ngẫu nhiên. Khi có thêm một vị khách, mỗi câu lạc bộ cũ có thể giữ nguyên, hoặc nhận thêm người mới. Vậy cứ thêm một vị khách thì số câu lạc bộ tăng gấp đôi.

| Số khách | 0 | 1 | 2 | 3 | 4 | 10 |
|---|---:|---:|---:|---:|---:|---:|
| Số câu lạc bộ | 1 | 2 | 4 | 8 | 16 | 1024 |

Ngay cả ngôi nhà trống cũng có Câu lạc bộ Không Ai Cả: một câu lạc bộ, mà chẳng có phòng nào. Mỗi vị khách mới đem đến thêm một phòng và ít nhất một câu lạc bộ. Vậy ở nhà nào có hữu hạn phòng, số câu lạc bộ cũng lớn hơn số phòng.

Rõ rồi, bác trực đêm nói, nhưng rõ là nhờ đếm. Khách sạn thì không đếm được như thế, và với khách sạn ta đã phải nhờ đến quyển sổ của người đánh trống. Còn một ngôi nhà có mỗi điệu trống một phòng thì sao? Phòng ở đó không đếm hết được, mà cũng không ghi được thành danh sách. Chẳng lẽ mỗi kiểu nhà mới lại phải tìm một lý lẽ mới? Bác e là vậy.

## Câu lạc bộ Mất Ngủ

Trước hết bác lập một bản xếp phòng cho nhà gác cổng. Tối đến, mỗi phòng có một câu lạc bộ tới họp, dù khách của phòng ấy có là hội viên hay không.

| Phòng | Câu lạc bộ họp ở đó | Khách của phòng có là hội viên không? |
|---|---|---|
| 0 | khách 0 và khách 1 | có |
| 1 | khách 0 và khách 2 | không |
| 2 | một mình khách 1 | không |

Buổi tối ấy chẳng ra sao. Khách 0 ngồi trong phòng ông với câu lạc bộ của ông và rất hài lòng. Khách 1 nằm trên giường, chăn trùm kín đầu, còn hai hội viên của một câu lạc bộ không có bà thì xê dịch bàn ghế của bà. Và ở phòng 2, hội viên duy nhất của câu lạc bộ thứ ba tập thổi kèn trombone.

![Hình 2. Bản xếp phòng của nhà gác cổng. Khách 0 có chân trong câu lạc bộ ở phòng mình. Khách 1 và khách 2 nằm trên giường, trong khi câu lạc bộ của người khác họp ngay trong phòng.](figs/02-vi.svg)

::: {.verse}
**Bài ca mất ngủ**

| Phòng tôi có hội đến chơi,
| Mà tôi không được họ mời vào trong.
| Họ ăn, họ hát thong dong,
| Tôi trùm chăn kín, chờ mong sáng dần.
|
| Phòng bên gõ vách mấy lần:
| "Bên này khách lạ cũng gần hai mươi!"
| Ta cùng lập hội vài người,
| Xin riêng một chỗ ngồi cười với nhau.
:::

Họ làm thật. **Câu lạc bộ Mất Ngủ** gồm mọi vị khách không phải là hội viên của câu lạc bộ họp trong phòng mình, và chỉ gồm những người ấy. Ở nhà gác cổng, đó là khách 1 và khách 2. Hai người đến gặp bác trực đêm xin một phòng.

Bác xem lại bản xếp phòng. Hay là câu lạc bộ này đã có phòng rồi? Nó không họp ở phòng 0, vì câu lạc bộ ở phòng 0 có khách 0 là hội viên, còn Câu lạc bộ Mất Ngủ thì không. Nó không họp ở phòng 1, vì khách 1 thuộc Câu lạc bộ Mất Ngủ mà không thuộc câu lạc bộ ở phòng 1. Nó cũng không họp ở phòng 2, lý do giống hệt, chỉ thay bằng khách 2. Vậy câu lạc bộ này không có phòng.

Hay chỉ tại bản xếp phòng ấy dở? Mỗi phòng trong ba phòng có tám câu lạc bộ để chọn, nên có tất cả $8\cdot8\cdot8=512$ bản xếp phòng. Một chương trình đã thử hết, và lần nào Câu lạc bộ Mất Ngủ cũng không có phòng. Nhưng không chương trình nào thử hết được các bản xếp phòng của khách sạn. Ở đó ta cần một lý lẽ.

## Một lý lẽ cho mọi ngôi nhà

Hãy lấy một ngôi nhà bất kỳ, và một bản xếp phòng bất kỳ cho mỗi phòng một câu lạc bộ. Bây giờ giả sử Câu lạc bộ Mất Ngủ có phòng, chẳng hạn phòng 7. Ta gõ cửa phòng 7 và chỉ hỏi vị khách một câu: "Ông có thuộc Câu lạc bộ Mất Ngủ không?"

Nếu khách 7 đáp có, thì ông là hội viên của câu lạc bộ họp trong phòng 7. Nhưng ai là hội viên của câu lạc bộ trong phòng mình thì *không* thuộc Câu lạc bộ Mất Ngủ. Vậy câu trả lời phải là không.

Nếu khách 7 đáp không, thì câu lạc bộ trong phòng 7 là của người khác. Chính vì thế mà người ta mất ngủ. Vậy câu trả lời phải là có.

![Hình 3. Câu hỏi dành cho khách 7. Đáp có thì ra không, đáp không thì ra có, nên câu lạc bộ ấy không thể ở phòng 7.](figs/03-vi.svg)

Không thể có vị khách nào như thế, vậy câu lạc bộ ấy không ở phòng 7. Số 7 ở đây chỉ là tên một căn phòng. Nói y như vậy cũng đúng với phòng 0, với phòng 1000, và với một căn phòng mang tên một điệu trống. Không cần đếm, cũng không cần danh sách.

Nếu mọi khách đều ngủ ngon thì sao? Bác trực đêm cũng thử rồi. Bác cho câu lạc bộ chỉ có khách 0 họp ở phòng 0, câu lạc bộ của khách 0 và khách 1 ở phòng 1, câu lạc bộ của các khách từ 0 đến 2 ở phòng 2, và các phòng sau cũng theo cách ấy. Ai cũng được ngồi với câu lạc bộ của mình. Khi đó không ai mất ngủ, và Câu lạc bộ Mất Ngủ chính là Câu lạc bộ Không Ai Cả. Thế câu lạc bộ này họp ở đâu? Chẳng ở đâu cả, vì phòng nào cũng đang có một câu lạc bộ với ít nhất một hội viên.

Trong khách sạn, bác còn có thể dời mọi câu lạc bộ sang phòng kế tiếp rồi dành phòng 0 cho Câu lạc bộ Mất Ngủ. Nhưng đó là một bản xếp phòng mới. Theo bản mới, những vị khách khác lại thức trắng đêm, và câu lạc bộ của *họ* không có phòng.

## Lại là đường chéo

Alice cầm quyển sổ của người đánh trống và đọc nó như một bản xếp phòng cho khách sạn. Trang 4 gõ ở các số nguyên tố, vậy câu lạc bộ các số nguyên tố họp ở phòng 4.

| Phòng | Câu lạc bộ ở đó | Khách của phòng có là hội viên không? | Mất ngủ không? |
|---|---|---|---|
| 0 | mọi vị khách | có | không |
| 1 | không ai | không | có |
| 2 | các số chẵn | có | không |
| 3 | 0, 3, 6, 9, ... | có | không |
| 4 | các số nguyên tố | không | có |

Cô bé tô một chấm cho mỗi hội viên, rồi đóng khung những chỗ mà một vị khách gặp đúng phòng của mình. Hiện ra đường chéo tối qua, và những người mất ngủ làm thành điệu trống của chính cô: nghỉ, gõ, nghỉ, nghỉ, gõ. Trong một ngôi nhà mà các phòng không đánh số thì không vẽ được hình này. Nhưng vẫn hỏi được từng vị khách về phòng của mình, và ta chỉ cần có thế.

![Hình 4. Quyển sổ của người đánh trống đọc như một bản xếp phòng. Trong khung là câu hỏi cho từng vị khách về phòng của mình. Bên dưới là Câu lạc bộ Mất Ngủ, ngược với các khung.](figs/04-vi.svg)

Các nhà toán học gọi mỗi câu lạc bộ là một **tập con** của tập hợp các vị khách, và tập hợp gồm mọi câu lạc bộ là **tập lũy thừa**. Không bản xếp phòng nào cho mỗi câu lạc bộ một phòng: đó là **định lý Cantor**.

Người không có khách sạn cũng dùng được định lý này. Lấy một câu hỏi mà với mỗi số tự nhiên có câu trả lời là có hoặc không, chẳng hạn "Số này có phải là số nguyên tố không?" Những số được trả lời là có làm thành một câu lạc bộ, nên có bao nhiêu câu lạc bộ thì có bấy nhiêu câu hỏi như thế. Nhưng mỗi chương trình máy tính là một văn bản, mà mọi văn bản gộp lại là đếm được, như Truyện 10.4 đã cho thấy. Mỗi chương trình trả lời được cho mọi số nhiều nhất là một câu hỏi như thế. Vậy chương trình là phòng, câu hỏi là câu lạc bộ, và có những câu hỏi về các số tự nhiên mà không chương trình nào trả lời được cho mọi số. Máy tính có tốt lên thì điều ấy cũng không đổi.

## Lúc nào cũng còn thứ lớn hơn

Lần này Oliver muốn cẩn thận. Đêm đầu tiên cũng thừa ra một vị khách đấy, cậu nói, thế mà hai bên vẫn cùng cỡ. Vậy thừa ra một câu lạc bộ thì chưa chứng tỏ là hai bên khác cỡ!

Cậu nói đúng, và vì thế ta phải nói rõ "lớn hơn" nghĩa là gì. Trước hết, các câu lạc bộ ít nhất cũng nhiều bằng các vị khách, vì mỗi vị khách $n$ có thể lập một câu lạc bộ chỉ có riêng $n$, và các câu lạc bộ ấy khác nhau. Đó là nửa thứ nhất. Nửa còn lại: *không* cách nào ghép cặp được các câu lạc bộ với các phòng. Đêm đầu tiên, một cách ghép hỏng nhưng một cách khác lại được. Ở đây cách nào cũng hỏng. Chỉ khi có đủ cả hai nửa ta mới nói tập hợp các câu lạc bộ **lớn hơn** tập hợp các vị khách.

Bây giờ cho chính các câu lạc bộ họp lại với nhau. Một liên đoàn có các câu lạc bộ làm thành viên, cũng như một câu lạc bộ có các vị khách làm hội viên. Hai vị khách lập được 4 câu lạc bộ, và 4 câu lạc bộ lập được $2\cdot2\cdot2\cdot2=16$ liên đoàn. Còn ở khách sạn? Hãy tưởng tượng một ngôi nhà có mỗi câu lạc bộ một phòng, và khách trọ chính là câu lạc bộ. Với hai vị khách thì nhà ấy có bốn phòng, một phòng dành cho Câu lạc bộ Không Ai Cả. Ở nhà ấy ta cũng gõ cửa hỏi được, nên tập hợp các liên đoàn lớn hơn tập hợp các câu lạc bộ. Tập hợp các câu lạc bộ của liên đoàn lại lớn hơn nữa.

![Hình 5. Hai vị khách, bốn câu lạc bộ, mười sáu liên đoàn. Mỗi chấm trong một liên đoàn là một trong bốn câu lạc bộ. Tầng nào cũng lớn hơn tầng ngay bên dưới.](figs/05-vi.svg)

Vậy không có cỡ nào là lớn nhất. Bạn có tập hợp nào đi nữa, các câu lạc bộ của nó cũng làm thành một tập hợp lớn hơn.

## Mẩu giấy ở trang cuối

Bác trực đêm còn một hy vọng cuối cùng. Nếu có một Câu lạc bộ Vạn Vật, gồm mọi vị khách, mọi câu lạc bộ và mọi thứ khác trên đời, thì sao? Còn gì lớn hơn thế được nữa.

Nhưng ở trang cuối quyển sổ ghi các câu lạc bộ, ai đó đã dán một mẩu giấy. *Câu lạc bộ này gồm mọi câu lạc bộ không phải là hội viên của chính nó.* Câu lạc bộ Không Ai Cả được vào: nó không có hội viên nào, nên cũng không phải là hội viên của chính nó. Câu lạc bộ Vạn Vật thì không được vào, vì nó gồm mọi thứ, kể cả chính nó. Còn câu lạc bộ trên mẩu giấy? Nó có là hội viên của chính nó không? Nếu có thì nó không được vào. Nếu không thì nó phải vào.

Vẫn là câu hỏi dành cho khách 7, nhưng kết cục thì khác. Câu lạc bộ Mất Ngủ là một câu lạc bộ có thật, vì hội viên được chọn ra từ khách của một ngôi nhà, và nó chỉ không có phòng thôi. Câu lạc bộ trên mẩu giấy thì hoàn toàn không thể tồn tại. Vì vậy toán học đặt ra một quy định: chỉ được chọn hội viên từ một tập hợp đã có. Mà nếu có Câu lạc bộ Vạn Vật thì ta chọn được từ đó ra câu lạc bộ trên mẩu giấy. Vậy tập hợp gồm mọi thứ trên đời cũng không tồn tại.

## Con đường đã đi

![Hình 6. Cái gì dựa trên cái gì. Câu hỏi về phòng của chính mình đỡ cho tất cả: nhà nhỏ, khách sạn, và mọi ngôi nhà lớn hơn nữa.](figs/06-vi.svg)

Đến trưa, Câu lạc bộ Mất Ngủ họp buổi đầu tiên ngoài hành lang, ai cũng đi dép lê, vì bác trực đêm vẫn chưa có phòng cho họ.

::: {.verse}
**Phòng mười**

| Hội Mất Ngủ xin phòng.
| "Lấy phòng mười là xong."
| Khách phòng mười ngẫm nghĩ:
| "Tôi vào hội hay không?
|
| Nếu vào thì hội ấy
| Đang họp ở phòng tôi.
| Tôi ngồi chung với họ,
| Đâu mất ngủ nữa rồi.
|
| Nếu không, hội người lạ
| Kéo đến chiếm phòng mình.
| Thế là tôi mất ngủ,
| Phải vào hội. Rối tinh!"
|
| Mười chỉ là tên gọi,
| Phòng nào cũng thế thôi.
| Hỏi khắp nhà, khắp phố,
| Vẫn không có chỗ ngồi.
:::

Sau nhà gác cổng là một khu vườn, có bức tường chia vườn làm hai nửa. Mỗi nửa có một dãy nhà nhỏ kéo dài vô tận. Trong mỗi nhà bên đông treo một chiếc chìa khóa mở một nhà bên tây, và không có hai chiếc nào mở cùng một nhà. Trong mỗi nhà bên tây cũng treo một chiếc chìa khóa mở một nhà bên đông, và cũng không có hai chiếc nào mở cùng một nhà. Vậy mà bên nào cũng còn những nhà chẳng có chìa nào mở. Thế là bên nào cũng xếp vừa vào một phần của bên kia. Bên nào lớn hơn?

## Bí mật toán học

> **Tập con và tập lũy thừa.** Tập hợp $S$ là một **tập con** của $A$ nếu mỗi phần tử của $S$ là một phần tử của $A$. **Tập lũy thừa** $\mathcal P(A)$ là tập hợp gồm mọi tập con của $A$. Nếu $A$ có $n$ phần tử thì $\mathcal P(A)$ có $2^n$ phần tử, vì ta bắt đầu từ 1 và nhân đôi đúng $n$ lần.
>
> **Định lý Cantor.** Giả sử $f$ cho ứng mỗi phần tử $a$ của $A$ với một tập con $f(a)$ của $A$. Khi đó tập con
> $$D=\{a\in A : a\notin f(a)\}$$
> khác $f(a)$ với mọi $a$. Vậy không có hàm nào từ $A$ đến $\mathcal P(A)$ là toàn ánh.
>
> **So sánh cỡ.** Ta viết $A\preceq B$ nếu có một đơn ánh từ $A$ vào $B$. Ta viết $A\prec B$ nếu $A\preceq B$ và không có phép ghép cặp nào giữa $A$ và $B$. Với mọi tập hợp $A$ ta có
> $$A\prec\mathcal P(A).$$

Đọc $a\notin f(a)$ là "$a$ không thuộc $f$ của $a$", tức là vị khách không thuộc câu lạc bộ trong phòng mình. Chứng minh chỉ dài một dòng. Nếu $D=f(d)$ với một $d$ nào đó, thì $d$ thuộc $D$ khi và chỉ khi $d$ không thuộc $f(d)=D$, và điều này không thể xảy ra.

Đơn ánh là hàm đưa hai phần tử khác nhau đến hai chỗ khác nhau. Toàn ánh là hàm không bỏ sót phần tử nào của tập đích, ở đây là không bỏ sót tập con nào. Phép ghép cặp phải là toàn ánh, nên ở đây không có phép ghép cặp. Hàm đưa $a$ đến tập con $\{a\}$ là đơn ánh, và từ đó có $A\preceq\mathcal P(A)$. Trên chiếc thang $\mathbb N\prec\mathcal P(\mathbb N)\prec\mathcal P(\mathcal P(\mathbb N))$, bậc nào cũng lớn hơn bậc ngay dưới nó. Nó còn lớn hơn mọi bậc thấp hơn nữa, và định lý của truyện sau giúp ta chứng minh điều ấy.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Tập con | Biết hội viên là biết câu lạc bộ | Nói về các phần của một tập hợp |
| Tập lũy thừa | Tám câu lạc bộ cho ba vị khách | Từ một tập hợp làm ra một tập hợp lớn hơn |
| Tập con $D$ | Những người mất ngủ đi xin phòng | Bác bỏ mọi bản xếp phòng bằng một câu hỏi |
| Lớn hơn | Xếp vừa vào trong, mà không ghép cặp được | So sánh cỡ không cần con số |
| Không có tập hợp của mọi thứ | Mẩu giấy ở trang cuối | Biết ta được chọn phần tử từ đâu |

## Thử nghĩ xem

1. Một ngôi nhà có các phòng từ 0 đến 3. Phòng 0 có khách 0 và khách 2 họp, phòng 1 không có ai, phòng 2 có khách 2 và khách 3, phòng 3 có các khách 0, 1 và 2. Ai mất ngủ?
2. Năm vị khách lập được bao nhiêu câu lạc bộ? Trong đó bao nhiêu câu lạc bộ có vị khách đầu tiên?
3. Trong ngôi nhà có các phòng 0, 1, 2, ..., câu lạc bộ ở phòng $n$ gồm mọi vị khách mang số nhỏ hơn $n$. Câu lạc bộ nào không có phòng?
4. Có người xếp cho khách $n$ câu lạc bộ chỉ có riêng $n$, rồi bảo: "Còn thừa bao nhiêu câu lạc bộ, vậy tập hợp các câu lạc bộ lớn hơn." Vì sao nói thế chưa đủ?
5. Bây giờ làm ngược lại. Mỗi câu lạc bộ chọn một vị khách trong nhà làm người bảo trợ. Có cách chọn nào để vị khách nào cũng bảo trợ ít nhất một câu lạc bộ không?

::: {.answers}
**Lời giải.** 1. Khách 1 và khách 3. 2. Có 32 câu lạc bộ, và 16 câu lạc bộ có vị khách ấy, vì mỗi câu lạc bộ không có ông ghép cặp với một câu lạc bộ có thêm ông. 3. Không số $n$ nào nhỏ hơn chính nó, nên ai cũng mất ngủ. Câu lạc bộ gồm mọi vị khách không có phòng. 4. Một cách xếp còn thừa ra chưa chứng tỏ là hai bên khác cỡ. Ở Truyện 10.1 cũng thừa ra một phòng mà hai bên vẫn cùng cỡ. Phải chỉ ra rằng cách nào cũng hỏng. 5. Có, miễn là nhà có khách. Câu lạc bộ chỉ có riêng $n$ chọn $n$, mọi câu lạc bộ khác chọn khách 0. Vậy có toàn ánh từ tập hợp các câu lạc bộ đến tập hợp các vị khách, nhưng theo chiều ngược lại thì không.
:::

## Ghi chú lịch sử

**Một định lý cho mọi tập hợp.** Trong chính bài báo ngắn có lập luận đường chéo, Georg Cantor còn chứng minh kết quả tổng quát. Với mỗi tập hợp $S$ có một tập hợp lớn hơn, đó là tập hợp các hàm từ $S$ đến hai giá trị 0 và 1. Mỗi hàm như thế là một câu lạc bộ: hội viên thì nhận giá trị 1.

*Nguồn: Stanford Encyclopedia of Philosophy, "The Early Development of Set Theory".*

**Bức thư đến muộn.** Năm 1901, khi nghiên cứu chứng minh của Cantor rằng không có cỡ lớn nhất, Bertrand Russell tìm ra mâu thuẫn trên mẩu giấy kia. Ngày 16 tháng 6 năm 1902, ông viết thư báo cho Gottlob Frege. Lúc ấy tập hai bộ sách lớn của Frege về các quy luật của số học đang được in, và một quy luật trong đó sai. Frege thừa nhận điều ấy trong thư trả lời.

*Nguồn: Stanford Encyclopedia of Philosophy, "Russell's Paradox".*
