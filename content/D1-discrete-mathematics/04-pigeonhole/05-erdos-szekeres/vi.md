---
title: Hàng người chờ phà
form: 2
quote: "Tôi đến trước anh ấy, mà lúc đến tôi cũng đã cao hơn anh ấy rồi."
by: "Người đứng thứ tư trong hàng, nói với bác thợ ảnh"
---

Sáng thứ Ba, có mười người đứng thành một hàng ở bến phà, và không ai chịu nhúc nhích.

Người thợ máy đã theo phà sang và lên sửa đèn, nên phà phải đợi, và cả mười người cũng phải đợi. Đúng lúc ấy có một bác thợ ảnh đi xuống bến. Bác được Sở Bưu chính phái đến, vì Sở muốn có con tem mới để mừng cuộc đua. Trên tem phải có bốn người đứng thành một **cầu thang**: từ trái sang phải, người sau cao hơn người trước, hoặc từ trái sang phải, người sau thấp hơn người trước.

"Bốn người ấy không cần đứng sát nhau," bác thợ ảnh bảo. "Người ở giữa thì tôi xóa đi." Nhưng thứ tự thì phải giữ, mà cũng chẳng ai chịu đổi chỗ, vì lên phà ai đến trước được ngồi cạnh cửa sổ.

Ông Gurrisk, trưởng trạm bồ câu, ngại phải nhờ đến lần thứ hai. Trong hàng đã có sẵn cầu thang bốn người chưa? Nếu chưa thì ông có phải chờ một hàng khác đẹp hơn không?

Oliver cho từng người đứng cạnh cái cọc để đo, và không ai cao bằng ai. Điều này lát nữa sẽ quan trọng. Cô bé Alice gọi người thấp nhất là số 1, người thấp thứ hai là số 2, cứ thế đến người cao nhất là số 10. Người đến đầu tiên đứng ngoài cùng bên trái, và từ trái sang phải là các số

$$4,\;7,\;2,\;9,\;5,\;1,\;8,\;3,\;10,\;6.$$

![Hình 1. Hàng người chờ phà. Các số cho biết thứ tự chiều cao, từ 1 là thấp nhất đến 10 là cao nhất. Có cầu thang bốn người không?](figs/01-vi.svg)

Bạn thử tìm xem, rồi hẵng đọc tiếp.

Có đấy. Những người mang số 4, 7, 9 và 10 đứng đúng theo thứ tự ấy, và họ cao dần. Cầu thang thấp dần thì tìm được 7, 5, 3, nhưng mới có ba người.

![Hình 2. Một cầu thang cao dần bốn người và một cầu thang thấp dần ba người. Những người ở giữa vẫn đứng yên, ta chỉ bỏ qua họ.](figs/02-vi.svg)

## Oliver bày bừa

Vậy là hôm nay xong dễ dàng, và ông Gurrisk mừng lắm. Nhưng liệu có phải nhờ may không? Mười người có $10!=3\,628\,800$ cách đứng thành hàng (ký hiệu và quy tắc này ở Chương 2), và trong mỗi hàng lại có $210$ nhóm bốn người. Oliver tin chắc rằng ai khéo thì trộn được mười con số sao cho không còn cầu thang bốn người nào. Cậu lấy phấn viết lên sàn gỗ của bến.

| Ý của Oliver | Hàng của cậu | Cầu thang Alice tìm ra |
|---|---|---|
| Cao, thấp, cao, thấp | 10, 1, 9, 2, 8, 3, 7, 4, 6, 5 | 10, 9, 8, 7 thấp dần |
| Từ giữa ra hai phía | 5, 6, 4, 7, 3, 8, 2, 9, 1, 10 | 5, 6, 7, 8 cao dần |
| Nhắm mắt mà viết | 4, 2, 8, 5, 7, 1, 9, 3, 10, 6 | 2, 5, 7, 9 cao dần |

Cả đời cậu đã dọn dẹp không biết bao nhiêu thứ. Đây là lần đầu cậu muốn có một mớ lộn xộn, vậy mà cũng không xong.

::: {.verse}
**Mớ lộn xộn ngăn nắp**

| Oliver trộn số,
| Xáo ngược rồi xáo xuôi.
| Alice nhìn một thoáng:
| "Có cầu thang đây rồi!"
|
| "Thì trộn thêm lần nữa!"
| Phấn trắng cả bến phà.
| Thuyền trưởng qua, trượt ngã,
| Khen cậu khéo vẽ hoa.
:::

## Tấm thẻ có hai con số

Xem hết các nhóm bốn người trong mọi hàng thì một buổi sáng không thể đủ. Alice làm cách khác. Cô phát cho mỗi người một tấm thẻ ghi hai con số, và gọi chúng là số *Lên* và số *Xuống*.

Số Lên cho biết cầu thang cao dần dài nhất *kết thúc* ở người ấy có bao nhiêu người, tính cả người ấy. Số Xuống cũng thế, nhưng với cầu thang thấp dần.

Người thứ nhất, số 4, không có ai đứng trước. Một mình anh là một cầu thang một người, nên thẻ của anh là $(1,1)$. Tiếp theo là số 7, một cô cao hơn số 4. Cầu thang 4, 7 cao dần và có hai người, nên số Lên của cô là 2, còn số Xuống là 1. Rồi đến số 2. Đứng trước anh chẳng có ai thấp hơn, nên số Lên của anh là 1. Nhưng số 4 và số 7 đều cao hơn anh, và đứng sau người nào anh cũng làm thành một cầu thang thấp dần hai người, nên số Xuống là 2.

Người thứ tư là số 9. Có phải xem lại mọi cầu thang từ đầu không? Không cần. Trong một cầu thang cao dần kết thúc ở số 9, đứng ngay trước cô là một người thấp hơn, và tính đến người ấy thì cầu thang có nhiều nhất là bấy nhiêu người như số Lên của người ấy cho biết. Vậy ta tìm số Lên lớn nhất trong những người đứng trước và thấp hơn cô, rồi cộng thêm 1. Các số 4, 7 và 2 có số Lên là 1, 2 và 1. Lớn nhất là 2, nên số Lên của số 9 là 3, và cầu thang là 4, 7, 9. Đứng trước cô không có ai cao hơn, nên số Xuống là 1.

| Chiều cao | 4 | 7 | 2 | 9 | 5 | 1 | 8 | 3 | 10 | 6 |
|---|---|---|---|---|---|---|---|---|---|---|
| Lên | 1 | 2 | 1 | 3 | 2 | 1 | 3 | 2 | 4 | 3 |
| Xuống | 1 | 1 | 2 | 1 | 2 | 3 | 2 | 3 | 1 | 3 |

![Hình 3. Hàng người với các tấm thẻ. Số ở trên là số Lên, số ở dưới là số Xuống.](figs/03-vi.svg)

Bạn nên tự làm lấy một hai tấm thẻ. Rồi hãy nhìn cả mười tấm. Bạn có nhận ra điều gì không?

## Không có hai thẻ giống nhau

Cả mười tấm thẻ đều khác nhau. Đó không phải là nét riêng của hàng người này. Hàng nào gồm những người cao thấp khác nhau thì cũng phải như thế, và lý do rất ngắn.

Lấy hai người bất kỳ trong hàng. Có một người đứng trước, một người đứng sau. Người đứng sau hoặc cao hơn, hoặc thấp hơn người đứng trước, vì không ai cao bằng ai.

Giả sử người đứng sau cao hơn. Hãy lấy cầu thang cao dần dài nhất kết thúc ở người đứng trước. Người đứng sau có thể bước vào cuối cầu thang ấy, và cầu thang dài thêm một người. Vậy người đứng sau có số Lên lớn hơn. Còn nếu người đứng sau thấp hơn thì ta nói y như thế về cầu thang thấp dần, và người đứng sau có số Xuống lớn hơn.

Vậy hai tấm thẻ khác nhau ở ít nhất một con số. Chẳng hạn hãy nhìn số 7 và số 5. Cả hai đều có số Lên bằng 2. Nhưng số 5 đứng sau và thấp hơn, nên số Xuống tăng từ 1 lên 2.

![Hình 4. Hai người, một trước một sau. Người đứng sau cao hơn thì số Lên tăng. Người đứng sau thấp hơn thì số Xuống tăng.](figs/04-vi.svg)

## Lại là bức tường ấy

Bây giờ giả sử ở đâu đó có một hàng mười người mà không có cầu thang bốn người nào. Khi ấy số Lên và số Xuống của ai cũng không quá 3. Mỗi thẻ có một trong ba số ở trên, một trong ba số ở dưới, nên có tất cả $3\cdot3=9$ thẻ.

Chín. Ông Gurrisk ngước lên đồi, nơi có bức tường ba hàng, mỗi hàng ba ô.

Có mười người mà chỉ có chín thẻ. Theo nguyên lý hôm thứ Năm thì phải có hai người mang thẻ giống nhau. Nhưng không có hai thẻ nào giống nhau cả! Vậy không thể có hàng như thế. Trong mọi hàng mười người cao thấp khác nhau, bao giờ cũng có một cầu thang cao dần bốn người hoặc một cầu thang thấp dần bốn người.

![Hình 5. Bức tường của chín tấm thẻ và hàng người sáng nay. Chín người vào kín chín ô, còn người cao nhất cần một thẻ có số 4.](figs/05-vi.svg)

Trong hàng sáng nay, chín tấm thẻ ghi các số không quá 3 quả thật đều có người dùng, còn số 10 đứng ngoài tường với thẻ $(4,1)$. Anh không phải người cuối hàng. Sau anh còn số 6, mang thẻ $(3,3)$. Các tấm thẻ còn biết cả những ai làm nên cầu thang. Số 10 có số Lên bằng 4, vậy trước anh có một người thấp hơn mang số Lên bằng 3. Đó là số 9. (Số 8 cũng được.) Trước số 9 có một người thấp hơn mang số Lên bằng 2, là số 7. Trước số 7 là số 4, với số Lên bằng 1. Đọc ngược lại, ta được cầu thang 4, 7, 9, 10.

## Chín người thì tránh được

Oliver vẫn chưa chịu thua. Cậu lau sàn gỗ và thử với chín con số thay vì mười. Lần này cậu nghĩ trước rồi mới viết:

$$3,\;2,\;1,\quad6,\;5,\;4,\quad9,\;8,\;7.$$

Có ba nhóm. Trong mỗi nhóm chỉ có thấp dần, nên cầu thang cao dần lấy được ở mỗi nhóm một người, nhiều nhất là ba. Từ nhóm này sang nhóm sau chỉ có cao lên, nên cầu thang thấp dần phải ở trong một nhóm, và nhiều nhất cũng là ba. Không có cầu thang bốn người nào! Với chín người thì vẫn chắc có cầu thang ba người, nhưng chưa hứa được cầu thang bốn người. Muốn hứa điều ấy thì phải có ít nhất mười người.

Cậu hãnh diện quá, bèn gọi thuyền trưởng. Thuyền trưởng lên bờ, đứng vào cuối hàng số bằng phấn để nhìn cho rõ. Thế là thành mười. Chẳng ai biết số 7 bằng phấn thì cao bao nhiêu, nhưng điều đó không quan trọng. Nếu thuyền trưởng cao hơn số 7 đứng cạnh, thì 3, 6, 7 và thuyền trưởng cao dần. Nếu thấp hơn, thì 9, 8, 7 và thuyền trưởng thấp dần.

![Hình 6. Chín người không có cầu thang bốn người. Người thứ mười, dù cao hơn hay thấp hơn người cuối, cũng làm thành một cầu thang.](figs/06-vi.svg)

## Những hàng dài hơn

Số 3 chẳng qua là cỡ của bức tường. Hãy lấy một hàng mà nhiều nhất 2 người cao dần và nhiều nhất 3 người thấp dần. Khi ấy số ở trên của mỗi thẻ là 1 hoặc 2, số ở dưới là 1, 2 hoặc 3. Như thế có $2\cdot3=6$ thẻ, nên có nhiều nhất sáu người. Trong bảy người thì có ba người cao dần hoặc bốn người thấp dần.

Với các số khác cũng vậy. Cho một hàng không có cầu thang cao dần nào quá $r$ người, và không có cầu thang thấp dần nào quá $s$ người. Khi ấy chỉ có thể có $r\cdot s$ thẻ, nên có nhiều nhất $rs$ người. Thêm một người nữa, thành $rs+1$, thì có cầu thang cao dần $r+1$ người hoặc cầu thang thấp dần $s+1$ người.

Nếu muốn hai loại cầu thang dài như nhau thì bức tường là hình vuông.

| Số người trong hàng | Vì | Có cầu thang ít nhất |
|---|---|---|
| 5 | $2\cdot2+1$ | 3 |
| 10 | $3\cdot3+1$ | 4 |
| 17 | $4\cdot4+1$ | 5 |
| 26 | $5\cdot5+1$ | 6 |
| 101 | $10\cdot10+1$ | 11 |

Có thể bạn nghĩ một trăm người thì phải làm nên một cầu thang rất dài, nhưng lời hứa lớn lên chậm lắm. Với $n$ người, lời hứa là $\lceil\sqrt n\,\rceil$, có dấu trần của hôm thứ Bảy: số nguyên nhỏ nhất không bé hơn căn bậc hai của $n$. Với $n=10$, căn bậc hai chừng $3{,}16$, và trần của nó là 4. Nhiều hàng có cầu thang dài hơn thế. Nhưng với số người nào cũng có một hàng mà không cầu thang nào dài hơn lời hứa. Với một trăm người, ta lấy mười nhóm thấp dần, mỗi nhóm mười người, cũng như Oliver đã lấy ba nhóm ba người.

## Con đường đã đi

![Hình 7. Con đường của truyện này. Câu hỏi về bốn người đã trở thành câu hỏi về hai tấm thẻ.](figs/07-vi.svg)

Bác thợ ảnh chụp số 4, số 7, số 9 và số 10, và họ cứ đứng yên tại chỗ. Ông Gurrisk đi thu lại thẻ, và ở mặt sau tấm cuối cùng ông thấy mấy câu thơ.

::: {.verse}
**Hai con số trên thẻ**

| Ai cao hơn người trước,
| Số Lên hơn người ta.
| Ai thấp hơn người trước,
| Số Xuống cũng vượt qua.
|
| Nên chẳng ai trùng thẻ,
| Dù đứng trước hay sau.
| Mười người cầm mười tấm,
| Không tấm nào giống nhau.
|
| Nếu chỉ ghi đến ba
| Thì có chín tấm thôi.
| Đã đủ mười người đứng,
| Phải có số bốn rồi!
:::

Phà rời bến với mười người khách, và ông Gurrisk vẫy tay cho đến khi phà chỉ còn bé tí. Rồi ông đứng nhìn bến vắng một lúc. Mười người có bốn, một trăm linh một người có mười một: càng đông người thì càng có trật tự. Thế nếu sau người cuối cùng lại có một người, sau người ấy lại một người nữa, và hàng cứ dài mãi không hết thì sao?

## Bí mật toán học

> **Cầu thang trong một dãy số.** Một dãy con của $a_1,\dots,a_N$ có được khi ta bỏ bớt vài số và giữ nguyên thứ tự của những số còn lại. Dãy con tăng nếu mỗi số trong đó lớn hơn số đứng trước, và giảm nếu mỗi số nhỏ hơn số đứng trước.
>
> **Định lý Erdős và Szekeres.** Cho $r,s\ge1$ là các số nguyên. Mọi dãy gồm $rs+1$ số thực khác nhau đều có một dãy con tăng độ dài $r+1$ hoặc một dãy con giảm độ dài $s+1$.
>
> **Các tấm thẻ.** Gọi $u_i$ và $d_i$ là độ dài của dãy con tăng dài nhất và dãy con giảm dài nhất kết thúc ở $a_i$. Nếu $i<j$ thì $u_i<u_j$ hoặc $d_i<d_j$. Vậy các cặp $(u_i,d_i)$ đều khác nhau.
>
> **Không thể tốt hơn.** Với $rs$ số thì định lý không còn đúng.

Cách đọc các ký hiệu: $a_i$ là số ở vị trí $i$, và $N$ là số lượng các số trong dãy. Cặp $(u_i,d_i)$ là tấm thẻ có số Lên và số Xuống. Độ dài của một dãy con là số các số trong đó. Với $r=s=3$, đây là hàng mười người chờ phà.

## Sổ tay của Alice

| Ý tưởng | Hình ảnh để nhớ | Dùng để làm gì |
|---|---|---|
| Cầu thang | Bốn người, những người khác xóa đi | Thấy được trật tự trong một hàng |
| Thẻ có số Lên và số Xuống | Cầu thang dài nhất kết thúc ở tôi | Biến một người thành một cặp số |
| Các thẻ khác nhau | Người đứng sau cao hơn hoặc thấp hơn | Biết chắc không ai trùng thẻ |
| Bức tường thẻ | Ba hàng, mỗi hàng ba ô | Đếm số thẻ có thể có |
| Chín số của Oliver | 3 2 1, 6 5 4, 9 8 7 | Cho thấy chín người là chưa đủ |
| Căn bậc hai của $n$ | Bức tường hình vuông | Biết cầu thang phải dài đến đâu |

## Thử nghĩ xem

1. Hãy làm thẻ cho hàng 3, 1, 4, 5, 9, 2, 6. Cầu thang cao dần dài nhất có mấy người, và có thể gồm những ai?
2. Cần bao nhiêu người cao thấp khác nhau trong hàng để chắc chắn có bốn người cao dần hoặc năm người thấp dần? Hãy đưa ra một hàng ít hơn một người mà cả hai điều ấy đều không xảy ra.
3. Lập luận trên cần mọi người cao thấp khác nhau. Nếu có hai người cao bằng nhau thì hỏng ở đâu? Hãy đưa ra một hàng mười người mà đến cầu thang hai người cũng không có.

::: {.answers}
**Lời giải.** 1. Các thẻ là $(1,1)$, $(1,2)$, $(2,1)$, $(3,1)$, $(4,1)$, $(2,2)$ và $(4,2)$. Cầu thang cao dần dài nhất có bốn người, chẳng hạn 3, 4, 5, 9 hoặc 1, 4, 5, 6. Trừ số 2, ai cũng có thể ở trong một cầu thang như thế. 2. Mười ba người, vì $r=3$ và $s=4$ cho $3\cdot4+1$. Với mười hai người thì tránh được nhờ ba nhóm thấp dần, mỗi nhóm bốn người: 4, 3, 2, 1, rồi 8, 7, 6, 5, rồi 12, 11, 10, 9. 3. Nếu người đứng sau cao bằng người đứng trước thì không cầu thang nào dài thêm, và hai người có thể mang thẻ giống nhau. Mười người cao bằng nhau đều có thẻ $(1,1)$, và không có cầu thang hai người nào.
:::

## Ghi chú lịch sử

**Năm điểm và một đám cưới.** Có một nhóm bạn trẻ ở Hungary hay gặp nhau để giải toán, và một hôm Esther Klein đem đến bài này. Cho năm điểm trên mặt phẳng, trong đó không có ba điểm nào thẳng hàng. Bao giờ cũng tìm được bốn điểm là đỉnh của một tứ giác không có góc nào lõm vào (tứ giác lồi). George Szekeres và Paul Erdős hỏi tiếp cần bao nhiêu điểm thì được nhiều đỉnh hơn, và trong bài báo năm 1935 hai ông cũng chứng minh định lý của truyện này. Esther Klein và George Szekeres cưới nhau năm 1937, vì thế Erdős gọi bài ấy là bài toán kết thúc có hậu. Chứng minh bằng hai con số được Abraham Seidenberg công bố năm 1959.

*Nguồn: P. Erdős và G. Szekeres, "A combinatorial problem in geometry", Compositio Mathematica 2 (1935), trang 463 đến 470; MacTutor History of Mathematics, "George Szekeres"; S. Ault và B. Shemmer, "Erdős-Szekeres Tableaux" (arXiv:1407.0579), về chứng minh của Seidenberg.*
