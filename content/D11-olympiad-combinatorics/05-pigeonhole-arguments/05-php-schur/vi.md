---
title: Thẻ cho ba cái thùng
form: 2
quote: "Tôi xin lại hai chiếc găng tay. Người ta đưa tôi một con cá nhồi trấu. Cá đẹp, nhưng không ấm tay."
by: "Một bà khách, trong sổ góp ý của căn hầm"
---

Ở Phố Thách Đố, ai đánh rơi thứ gì thì thứ ấy rơi xuống hầm. Hầm là một căn phòng thấp nằm giữa sàn gỗ và mặt biển, nơi bà Jorlisk cất những món không ai đến nhận. Tối nay, từ trên thang xuống trước tiên là một cây chổi, rồi đến một chùm chìa khóa, rồi mới đến bà Jorlisk, đi giật lùi, tạp dề ôm mười bảy món. Mỗi món đeo một tấm thẻ ghi số từ $1$ đến $17$, và tất cả chỉ có ba cái thùng để chứa.

Trên tường có một quy tắc, viết lên đó từ sau vụ con cá. Ai mất hai món thì đứng trên thang gọi xuống hai số, và người ở dưới nhỡ đem cộng hai số lại, rồi đưa lên một món thứ ba. Trong cùng một thùng thì không được để xảy ra chuyện ấy. Vì thế:

*Không thùng nào được chứa hai tấm thẻ cùng với tổng của chúng. Một số lấy hai lần cũng tính như vậy.*

Thùng có $3$, $5$ và $8$ là sai quy tắc, vì $3+5=8$. Thùng có $4$ và $8$ cũng sai, vì $4+4=8$.

![Hình 1. Mười bảy tấm thẻ, ba cái thùng và quy tắc trên tường. Hai thùng nhỏ bên dưới là hai thùng sai quy tắc.](figs/01-vi.svg)

Cậu bé Oliver nhận việc xếp thẻ vào thùng trong lúc bà Jorlisk quét nhà. Bạn hãy thử trước cậu. Viết các số từ $1$ đến $17$ lên những mẩu giấy rồi chia thành ba đống. Bạn xếp được bao nhiêu mẩu trước khi có một mẩu không đặt vào đâu được?

## Hai tấm thẻ trên tay

Oliver lấy thẻ lần lượt và đặt mỗi tấm vào thùng đầu tiên chịu nhận. Số $1$ vào thùng thứ nhất. Số $2$ không vào cùng được vì $1+1=2$, nên vào thùng thứ hai. Số $3$ lại vào được thùng thứ nhất. Số $4$ không vào được thùng thứ nhất vì $1+3$, không vào được thùng thứ hai vì $2+2$, nên mở hàng cho thùng thứ ba.

Một lúc sau cậu nhận ra các số lẻ đều vào thùng thứ nhất. Hai số lẻ có tổng chẵn, mà trong thùng ấy không có số chẵn nào. Đến số $7$ cậu đã huýt sáo. Rồi tới số $8$.

| Thùng | Thẻ | Vì sao không nhận 8 | Vì sao không nhận 16 |
|---|---|---|---|
| thứ nhất | 1, 3, 5, 7, 9, 11, 13, 15, 17 | 1 + 7 | 1 + 15 |
| thứ hai | 2, 6, 10, 14 | 2 + 6 | 6 + 10 |
| thứ ba | 4, 12 | 4 + 4 | 4 + 12 |

Mười lăm tấm đã nằm trong thùng, còn hai tấm vẫn nằm trong tay cậu.

![Hình 2. Buổi tối thứ nhất của Oliver. Số 8 và số 16 không vào được thùng nào.](figs/02-vi.svg)

Còn thừa hai tấm thẻ thì chưa chứng minh được gì. Có thể cậu đã bắt đầu không khéo. Cậu có thể đặt số $3$ hoặc số $5$ vào chỗ khác, và khi ấy mọi thứ phía sau đều thay đổi. Mỗi tấm trong $17$ tấm thẻ có ba thùng để chọn. Như vậy có $3^{17}=129\,140\,163$ cách. Mỗi giây thử một cách, cả ngày lẫn đêm, thì mất bốn năm.

Tối hôm sau cậu chuyển thẻ qua lại cho đến khi lò sưởi trên nhà tắt ngấm. Rồi cậu reo lên là xong. Cả mười bảy tấm đều nằm trong thùng.

![Hình 3. Buổi tối thứ hai của Oliver. Cả mười bảy tấm thẻ đều nằm trong thùng, và cậu đã kiểm tra hai lượt.](figs/03-vi.svg)

"Có một chỗ sai đấy," bà Jorlisk nói rồi quét tiếp. Bà còn chưa nhìn vào thùng. Bạn có tìm ra chỗ sai ấy không?

## Cái thùng đầy nhất

Cô bé Alice không tìm chỗ sai. Cô hỏi: có phải xếp kiểu gì cũng phải có một chỗ sai không?

Nếu mỗi thùng có nhiều nhất năm tấm thẻ thì tất cả nhiều nhất là mười lăm. Nhưng có mười bảy tấm. Vậy thùng đầy nhất chứa ít nhất sáu tấm. Nguyên lý Dirichlet chỉ nói được đến đó. Với cách xếp của Oliver thì thùng thứ nhất và thùng thứ hai đều có sáu tấm, và Alice chọn thùng thứ nhất: $2$, $7$, $8$, $11$, $12$, $17$.

Biết hai tấm thẻ nằm chung một thùng thì ta biết thêm được gì? Quy tắc nói về tổng, nhưng ta có thể đọc theo chiều ngược lại. Số $2$ và số $7$ nằm trong thùng thứ nhất. Khi ấy số $5$ không thể nằm ở đó, vì $2+5=7$. Vậy **hiệu** của hai tấm thẻ trong cùng một thùng không bao giờ được nằm trong thùng ấy.

Alice lấy từng số trong năm số còn lại trừ đi số nhỏ nhất là $2$.

| Từ thùng thứ nhất | Hiệu | Không thể nằm ở thùng thứ nhất vì | Trong cách xếp của Oliver, số ấy nằm ở |
|---|---|---|---|
| 7 − 2 | 5 | 2 + 5 = 7 | thùng thứ hai |
| 8 − 2 | 6 | 2 + 6 = 8 | thùng thứ hai |
| 11 − 2 | 9 | 2 + 9 = 11 | thùng thứ ba |
| 12 − 2 | 10 | 2 + 10 = 12 | thùng thứ ba |
| 17 − 2 | 15 | 2 + 15 = 17 | thùng thứ hai |

Năm hiệu này đôi một khác nhau, và chúng cũng là những số từ $1$ đến $17$. Vậy mỗi hiệu cũng là một tấm thẻ và phải nằm ở đâu đó, mà chỉ còn hai thùng cho chúng.

![Hình 4. Cái thùng đầy nhất. Từ tấm thẻ nhỏ nhất có một bước đến mỗi tấm khác, và những tấm thẻ mang độ dài các bước ấy phải nằm trong hai thùng kia.](figs/04-vi.svg)

Bây giờ ta có năm món và hai cái hộp. Vẫn là bài toán cũ, chỉ nhỏ hơn. Hai thùng, mỗi thùng nhiều nhất hai tấm, thì chỉ chứa được bốn, nên một trong hai thùng có ít nhất ba tấm. Ở đây đó là thùng thứ hai, với $5$, $6$ và $15$.

## Lần nữa, với hai thùng

Alice làm lại y như trước. Cô lấy hai số lớn trừ đi số nhỏ nhất trong ba số: $6-5=1$ và $15-5=10$. Vì $5$, $6$, $15$ nằm trong thùng thứ hai nên cả $1$ lẫn $10$ đều không được nằm ở đó.

"Thế thì cho vào thùng thứ nhất," Oliver nói, hai tấm thẻ đã cầm sẵn trên tay. Alice bảo cậu quay lại, và không phải vì chỗ ấy vừa quét xong. Hãy xem số $10$ từ đâu ra:

$$15-5=(17-2)-(7-2)=17-7.$$

Cả hai hiệu đều được đo từ số $2$, nên khi trừ nhau thì số $2$ biến mất. Còn lại là hiệu của hai tấm thẻ trong thùng thứ nhất, mà hiệu như thế thì thùng thứ nhất không nhận. Số $1$ cũng vậy, vì $6-5=(8-2)-(7-2)=8-7$. Thế nên vòng thứ hai không thể đưa tấm nào trở lại thùng thứ nhất.

![Hình 5. Số 10 sinh ra từ thùng thứ hai, là 15 − 5. Nhưng đó cũng là khoảng cách từ 7 đến 17, mà hai số này nằm trong thùng thứ nhất.](figs/05-vi.svg)

Vậy $1$ và $10$ chỉ còn thùng thứ ba, và chúng nằm ở đó thật. Alice lấy số lớn trừ số nhỏ lần cuối cùng: $10-1=9$. Số $9$ nằm được ở đâu?

Không ở thùng thứ ba, vì $1+9=10$. Không ở thùng thứ hai, vì $9=15-6$, mà cả hai số ấy nằm trong thùng thứ hai. Cũng không ở thùng thứ nhất, vì $9=17-8$, mà cả hai số ấy nằm trong thùng thứ nhất. Nhưng $9$ cũng là một tấm thẻ như mọi tấm khác và phải nằm ở đâu đó. Trong cách xếp của Oliver, số $9$ nằm ở thùng thứ ba, ngay cạnh số $1$ và số $10$. Chỗ sai chính là đây.

![Hình 6. Ba vòng: sáu tấm thẻ, rồi ba, rồi hai, rồi một. Ở mỗi hàng trong ba hàng trên, hai tấm tô màu cách nhau đúng 9, nên không thùng nào nhận số 9.](figs/06-vi.svg)

Với một cách xếp khác thì các số sẽ khác, và có khi các thùng đổi vai cho nhau. Nhưng ít nhất sáu, rồi ít nhất ba, rồi hai, rồi một: lần nào cũng vậy, và tấm cuối cùng không bao giờ có thùng. Cũng có khi một tấm thẻ gấp đúng hai lần tấm nhỏ nhất. Khi ấy hiệu chính là tấm nhỏ nhất, và vẫn không được. Đó là lý do quy tắc nói đến cả một số lấy hai lần.

::: {.verse}
**Số Chín tìm nhà**

| Chín đi gõ cửa thùng đầu:
| Tám và Mười Bảy trừ nhau ra mình.
| Thùng hai có Sáu đứng nhìn:
| Mười Lăm trừ Sáu lại mình. Đi ra!
|
| Thùng ba, Một cộng chính ta
| Ra Mười, Mười đã vào nhà ngồi chơi.
| Chín ra bậc cửa than trời:
| Giá thêm thùng nữa thì tôi có nhà.
:::

## Thêm một thùng, bớt một thùng

Alice cần bao nhiêu tấm thẻ? Với một thùng thì hai tấm đã là quá nhiều: $1$ và $2$, vì $1+1=2$. Với hai thùng, phải có một thùng chứa ba tấm, để còn hai hiệu cho thùng kia. Muốn thế thì $2\cdot2+1=5$ tấm là đủ. Với ba thùng, phải có một thùng chứa sáu tấm, để còn năm hiệu cho hai thùng kia.

Nhưng năm hiệu ấy đâu nhất thiết là $1$, $2$, $3$, $4$, $5$. Vì sao năm hiệu nào cũng dùng được? Hãy xem vòng thứ hai và vòng thứ ba đã dùng những gì. Năm số ấy khác nhau. Lấy chúng trừ cho nhau thì lại ra số của một tấm thẻ. Và mỗi kết quả ấy cũng là hiệu của hai tấm trong cái thùng đã đóng, nên không gì quay lại đó được. Năm hiệu nào lấy từ một thùng cũng có đủ ba điều này. Vậy với ba thùng, chỉ cần một thùng có $5+1=6$ tấm, và $3\cdot5+1=16$ tấm thẻ là đủ. Bà Jorlisk có mười bảy tấm, hơn một tấm so với số mà lập luận cần. Bước tiếp theo cũng thế: với bốn thùng, cần một thùng có $16+1=17$ tấm, và $4\cdot16+1=65$ tấm là đủ.

| Số thùng | Theo cách của Alice thì đủ | Số cuối cùng thật sự xếp tới được |
|---|---|---|
| 1 | 2 | 1 |
| 2 | 5 | 4, xếp thành {1, 4} và {2, 3} |
| 3 | 16 | 13 |
| 4 | 65 | 44 (tạm tin) |

Cột cuối là một câu hỏi khác, và những cái hộp không trả lời được. Với mười ba tấm thẻ thì xếp được, như trong hình. Với mười bốn tấm thì không xếp được nữa. Ở đây ta không có lý do nào ngắn gọn cho điều đó; người ta đi hết mọi cách xếp và không lần nào vượt qua được $13$. Giữa $13$ và $16$ có một khoảng trống mà cách của Alice không nhìn thấy.

![Hình 7. Mười ba tấm thẻ không có chỗ sai nào. Dưới mỗi thùng ghi lý do thùng ấy không nhận số 14.](figs/07-vi.svg)

Khi **những cái hộp để lại một bài toán cùng loại, nhỏ hơn**, ta được dùng lại chúng. Chỉ cần để ý sao cho không có gì lọt trở lại một cái hộp đã đóng.

## Con đường đã đi

![Hình 8. Từ hai tấm thẻ trên tay Oliver đến tấm thẻ không có thùng.](figs/08-vi.svg)

Oliver đem mười ba tấm thẻ về đúng thùng, rồi quay lại với $14$, $15$, $16$ và $17$. Bà Jorlisk kéo từ gầm thang ra một cái thùng thứ tư. Trong thùng này bốn tấm ở chung được, vì gấp đôi tấm nhỏ nhất đã là $28$. Cậu hỏi sao bà không nói là có thùng thứ tư. "Cậu có hỏi đâu," bà đáp. "Cậu chỉ hỏi có xếp vừa ba thùng không."

Sáng mai sẽ có bác thợ mộc đến treo một bức tranh ở trên nhà. Trên ấy không có cái thùng nào, trên tường cũng chẳng có quy tắc nào. Nếu chỉ có một tấm gỗ với mấy cái đinh thì ta xếp cái gì vào hộp nào đây?

## Bí mật toán học

> **Ba cái thùng.** Nếu xếp các số từ $1$ đến $17$ vào ba thùng thì có một thùng chứa các số $x$, $y$ và $x+y$. Ở đây được phép $x=y$.
>
> **Vòng thứ nhất.** Có một thùng chứa ít nhất sáu số. Lấy năm số còn lại trừ đi số nhỏ nhất, ta được năm hiệu. Chúng không nằm trong thùng ấy, nên nằm trong hai thùng kia.
>
> **Vòng thứ hai.** Một trong hai thùng này chứa ít nhất ba hiệu. Lấy hai hiệu lớn trừ đi hiệu nhỏ nhất, ta được hai số không nằm trong thùng đó, và cũng không nằm trong thùng thứ nhất, vì $(a-s)-(b-s)=a-b$.
>
> **Vòng thứ ba.** Vậy cả hai số ấy nằm trong thùng cuối cùng. Hiệu của chúng không nằm trong thùng nào cả, và điều đó không thể xảy ra.
>
> **Tổng quát.** Với $k$ thùng, đặt $N_1=2$ và $N_k=k\cdot N_{k-1}+1$. Khi ấy $N_k$ tấm thẻ là đủ: $2$, $5$, $16$, $65$ và cứ thế. Đó là vì với ngần ấy tấm thẻ, có một thùng chứa ít nhất $N_{k-1}+1$ tấm. Thùng ấy cho $N_{k-1}$ hiệu để xếp vào $k-1$ thùng còn lại, và các vòng dành cho $k-1$ thùng dùng được với bất kỳ $N_{k-1}$ hiệu nào.

Cách đọc các ký hiệu: $x$ và $y$ là các số trên thẻ. Chữ $s$ là số nhỏ nhất trong thùng đầy nhất, còn $a$ và $b$ là hai số khác trong thùng ấy. Chữ $k$ nhỏ trong $N_k$ cho biết số $N_k$ dành cho bao nhiêu thùng.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Đọc tổng thành hiệu | Có 2 và 7 thì không có 5 | Rút ra điều gì đó từ hai tấm thẻ cùng thùng |
| Trừ đi số nhỏ nhất | Năm bước đi từ số 2 | Biến sáu tấm thẻ thành năm tấm mới |
| Dùng lại những cái hộp | Ba thùng, rồi hai, rồi một | Làm cho cùng một bài toán nhỏ đi |
| Số nhỏ nhất biến mất | 15 − 5 cũng là 17 − 7 | Không gì quay lại một thùng đã đóng |
| Đủ chưa phải là chính xác | 16 nhờ lập luận, 14 nhờ thử hết mọi cách | Không nói quá điều những cái hộp cho biết |

## Thử nghĩ xem

1. Vì sao ta trừ đi tấm thẻ nhỏ nhất, mà không phải tấm lớn nhất hay một tấm nào khác?
2. Nếu quy tắc chỉ cấm tổng của hai tấm thẻ khác nhau, tức là $4$ và $8$ được nằm chung một thùng, thì sao? Lập luận của Alice sẽ mắc ở đâu?
3. Nếu chỉ có hai thùng và các tấm thẻ từ $1$ đến $5$ thì sao? Hãy theo các vòng của Alice với một cách xếp tùy bạn.

::: {.answers}
**Lời giải.** 1. Chỉ khi trừ đi số nhỏ nhất thì hiệu nào cũng dương, tức là cũng có trên một tấm thẻ. Với số lớn nhất thì có thể làm ngược lại, lấy số ấy trừ đi các số khác. Cách ấy cũng được: $17-2$, $17-7$ và cứ thế. Với một số ở giữa thì hai hiệu có thể lớn bằng nhau, chẳng hạn $7-2=5$ và $12-7=5$, và khi ấy ta có ít hơn năm tấm mới. 2. Nếu một tấm thẻ gấp đôi tấm nhỏ nhất thì hiệu chính là tấm nhỏ nhất, như với $2$ và $4$. Mà $4=2+2$ không phải là tổng của hai tấm khác nhau, nên quy tắc mới không cấm, và hiệu được nằm trong cùng thùng. Vậy vòng thứ nhất có thể mất một hiệu. Vòng thứ hai còn có thể mất hai hiệu, một vì thùng thứ hai và một vì thùng thứ nhất. Khi ấy mười bảy tấm là quá ít cho lập luận này. Thật ra, với quy tắc nhẹ hơn ấy thì xếp được các tấm từ $1$ đến $17$ vào ba thùng, và một chương trình thử hết mọi cách xếp được tới số $23$. 3. Chẳng hạn $1$, $4$, $5$ và $2$, $3$. Thùng thứ nhất có ba tấm, và các hiệu với số $1$ là $3$ và $4$. Số $4$ nằm trong thùng thứ nhất, thế là thấy ngay chỗ sai: $1+4=5$. Nếu cả hai hiệu đều nằm trong thùng thứ hai thì hiệu của chúng không vào được thùng nào.
:::

## Ghi chú lịch sử

**Sáu nước.** Bài thứ sáu của kỳ Olympic Toán quốc tế năm 1978 nói về một hội có thành viên đến từ sáu nước. Danh sách của hội có $1978$ tên, đánh số từ $1$ đến $1978$. Phải chứng minh rằng có một thành viên mang số bằng tổng số của hai người cùng nước với mình, hoặc gấp đôi số của một người cùng nước. Các nước là những cái thùng, và sáu vòng đi y như ba vòng của chúng ta. Theo công thức trong khung bí mật thì với sáu nước chỉ cần $1957$ tên là đủ. Đề bài lấy $1978$ tên có lẽ chỉ vì ra vào năm 1978.

*Nguồn: [Olympic Toán quốc tế lần thứ 20, 1978](https://www.imo-official.org/assets/documents/problems/1978/1978_eng.pdf), bài 6.*

**Hai petabyte cho năm cái thùng.** Issai Schur công bố định lý về các tổng này vào đầu thế kỷ hai mươi. Định lý nói rằng với số thùng nào thì cũng có một số cuối cùng còn xếp tới được. Những số cuối cùng ấy gọi là **số Schur**, và rất khó tìm. Với bốn thùng, số cuối cùng là $44$; một bài báo năm 1965 đã tính ra. Với năm thùng, năm 2017 Marijn Heule tìm được số cuối cùng là $160$. Tổng thời gian tính của các bộ xử lý cộng lại là hơn mười bốn năm, và chứng minh ghi lại chiếm hơn hai petabyte. Cách của Alice cho số $326$ với năm thùng, và viết vừa trên một tấm thẻ.

*Nguồn: M. Heule, [Schur Number Five](https://arxiv.org/abs/1711.08076), 2017, trong đó có nhắc cả các kết quả trước.*
